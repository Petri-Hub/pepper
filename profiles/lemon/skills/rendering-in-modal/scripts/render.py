"""Render views of one packed Blender scene on a short-lived Modal T4 container."""

import json
import time
from pathlib import Path

import modal

app = modal.App("lemon-blender-render")
image = modal.Image.from_registry("ghcr.io/petri-hub/lemon-render:latest")


def enable_gpu(bpy) -> str:
    preferences = bpy.context.preferences.addons["cycles"].preferences
    for backend in ("OPTIX", "CUDA"):
        try:
            preferences.compute_device_type = backend
        except TypeError:
            continue
        preferences.get_devices()
        devices = [device for device in preferences.devices if device.type == backend]
        if devices:
            for device in preferences.devices:
                device.use = device.type == backend
            return f"{backend}: {', '.join(device.name for device in devices)}"
    raise RuntimeError("No OptiX or CUDA device available to Cycles; refusing CPU fallback")


@app.function(
    image=image,
    gpu="T4",
    max_containers=1,
    min_containers=0,
    buffer_containers=0,
    single_use_containers=True,
    scaledown_window=2,
    timeout=600,
    retries=0,
)
def render_scene(
    scene_bytes: bytes, frame: int, samples: int, resolution: int, cameras: list[str]
) -> dict:
    started_at = time.time()

    import tempfile

    import bpy

    with tempfile.TemporaryDirectory() as directory:
        source = Path(directory) / "scene.blend"
        output = Path(directory) / "render.png"
        source.write_bytes(scene_bytes)
        clock = time.perf_counter()
        bpy.ops.wm.open_mainfile(filepath=str(source), load_ui=False, use_scripts=False)
        scene_load = time.perf_counter() - clock
        scene = bpy.context.scene
        views = [bpy.data.objects[name] for name in cameras] or [scene.camera]
        if None in views:
            raise ValueError("The active scene has no camera")
        scene.frame_set(frame)

        render = scene.render
        render.engine = "CYCLES"
        scale = resolution / max(render.resolution_x, render.resolution_y)
        render.resolution_x = round(render.resolution_x * scale)
        render.resolution_y = round(render.resolution_y * scale)
        render.resolution_percentage = 100
        render.use_persistent_data = True
        render.image_settings.media_type = "IMAGE"
        render.image_settings.file_format = "PNG"
        render.filepath = str(output)
        scene.cycles.samples = samples
        scene.cycles.use_denoising = True
        scene.cycles.denoiser = "OPENIMAGEDENOISE"
        scene.cycles.denoising_use_gpu = True
        scene.cycles.device = "GPU"
        device = enable_gpu(bpy)
        print("Cycles GPU device:", device)

        images, render_times = [], []
        for camera in views:
            scene.camera = camera
            clock = time.perf_counter()
            bpy.ops.render.render(write_still=True)
            render_times.append(time.perf_counter() - clock)
            images.append(output.read_bytes())
        return {
            "images": images,
            "render_times": render_times,
            "scene_load": scene_load,
            "device": device,
            "started_at": started_at,
        }


@app.local_entrypoint()
def main(
    input: str,
    output: str,
    frame: int = 1,
    samples: int = 64,
    resolution: int = 1024,
    cameras: str = "",
):
    source = Path(input).expanduser().resolve()
    destination = Path(output).expanduser().resolve()
    if source == destination:
        raise ValueError("Input and output must be different files")
    if not source.is_file() or source.suffix.lower() != ".blend":
        raise ValueError("Input must be an existing .blend file")
    if destination.suffix.lower() != ".png":
        raise ValueError("Output must be a .png file")
    if frame < 1 or not 1 <= samples <= 4096 or not 64 <= resolution <= 4096:
        raise ValueError("Frame must be positive, samples 1–4096, resolution 64–4096")
    names = [name for name in cameras.split(",") if name]
    destinations = [destination.with_stem(f"{destination.stem}-{name}") for name in names]
    destinations = destinations or [destination]
    timing_path = destination.with_suffix(".timing.json")
    for path in [*destinations, timing_path]:
        if path.exists():
            raise FileExistsError(f"Refusing to overwrite {path}")

    submitted_at = time.time()
    result = render_scene.remote(source.read_bytes(), frame, samples, resolution, names)
    destination.parent.mkdir(parents=True, exist_ok=True)
    for path, image in zip(destinations, result["images"]):
        with path.open("xb") as result_file:
            result_file.write(image)
        print(f"Saved render to {path}")

    timing = {
        "device": result["device"],
        "resolution": resolution,
        "samples": samples,
        # Upload, queue and cold start together, measured across two clocks.
        "time_to_container_start_seconds": round(max(0.0, result["started_at"] - submitted_at), 1),
        "scene_load_seconds": round(result["scene_load"], 1),
        "render_seconds": {
            path.name: round(seconds, 1) for path, seconds in zip(destinations, result["render_times"])
        },
        "total_wall_seconds": round(time.time() - submitted_at, 1),
    }
    with timing_path.open("x") as timing_file:
        json.dump(timing, timing_file, indent=2)
    print(json.dumps(timing, indent=2))
    print(f"Saved timing to {timing_path}")
