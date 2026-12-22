#!/usr/bin/env python3
"""Print whether spot forex is open and which sessions are active now."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "sessions.json").read_text(encoding="utf-8"))
NY = ZoneInfo("America/New_York")


def market_week_open(now: datetime) -> bool:
    local = now.astimezone(NY)
    minutes = local.hour * 60 + local.minute
    weekday = local.weekday()  # Monday=0 ... Sunday=6
    if weekday == 5:
        return False
    if weekday == 6 and minutes < 17 * 60:
        return False
    if weekday == 4 and minutes >= 17 * 60:
        return False
    return True


def session_open(session: dict, now: datetime) -> bool:
    local = now.astimezone(ZoneInfo(session["ianaTimezone"]))
    if local.weekday() >= 5:
        return False
    open_h, open_m = map(int, session["localOpen"].split(":"))
    close_h, close_m = map(int, session["localClose"].split(":"))
    current = local.hour * 60 + local.minute
    return open_h * 60 + open_m <= current < close_h * 60 + close_m


def main() -> None:
    now = datetime.now(timezone.utc)
    week_open = market_week_open(now)
    print(f"UTC now: {now:%Y-%m-%d %H:%M}")
    print(f"Forex week open: {week_open}")
    if not week_open:
        print("Spot forex is closed until Sunday 17:00 America/New_York.")
        return
    active = []
    for session in DATA["sessions"]:
        is_open = session_open(session, now)
        print(f"{session['name']}: {'OPEN' if is_open else 'closed'}")
        if is_open:
            active.append(session["name"])
    print("Active sessions:", ", ".join(active) if active else "none")


if __name__ == "__main__":
    main()
