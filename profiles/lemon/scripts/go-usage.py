"""Prints Lemon's OpenCode Go usage as a Discord message, for a Hermes no-agent cron job."""

import json
import urllib.request
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ENV_FILE = Path(__file__).resolve().parents[1] / ".env"
KEY_NAME = "OPENCODE_GO_API_KEY"
USAGE_URL = "https://opencode.ai/zen/go/v1/usage"
TIMEZONE = ZoneInfo("America/Sao_Paulo")

WINDOWS = (("rolling", "5 horas"), ("weekly", "Semana"), ("monthly", "Mês"))
WEEKDAYS = ("segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo")
MONTHS = (
    "janeiro", "fevereiro", "março", "abril", "maio", "junho",
    "julho", "agosto", "setembro", "outubro", "novembro", "dezembro",
)


def read_api_key():
    for line in ENV_FILE.read_text().splitlines():
        name, _, value = line.partition("=")
        if name == KEY_NAME and value:
            return value.strip().strip("\"'")
    raise SystemExit(f"{KEY_NAME} is not set in {ENV_FILE}")


def fetch_usage(api_key):
    request = urllib.request.Request(
        USAGE_URL,
        headers={"Authorization": f"Bearer {api_key}", "User-Agent": "lemon-go-usage"},
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        return json.load(response)["usage"]


def describe_reset(reset, now):
    days = (reset.date() - now.date()).days
    if days == 0:
        return f"hoje às {reset:%H:%M}"
    if days == 1:
        return f"amanhã às {reset:%H:%M}"
    if days < 7:
        return f"{WEEKDAYS[reset.weekday()]} às {reset:%H:%M}"
    return f"em {reset.day} de {MONTHS[reset.month - 1]}"


def usage_color(percent):
    if percent >= 80:
        return "🟥"
    if percent >= 50:
        return "🟨"
    return "🟩"


def usage_bar(percent):
    # At least one square stays colored, since a row of only empty ones looks broken.
    filled = min(10, max(1, round(percent / 10)))
    return usage_color(percent) * filled + "⬛" * (10 - filled)


def describe_window(label, window, now):
    percent = round(window["percent"])
    reset = datetime.fromisoformat(window["resetsAt"]).astimezone(TIMEZONE)
    return f"{usage_bar(percent)}  **{label}**, {percent}% utilizado · reseta {describe_reset(reset, now)}"


def build_message(usage, now):
    lines = [describe_window(label, usage[key], now) for key, label in WINDOWS]
    return "\n".join([f"# [🍋] Uso do OpenCode Go ({now:%H:%M})", *lines])


if __name__ == "__main__":
    print(build_message(fetch_usage(read_api_key()), datetime.now(TIMEZONE)))
