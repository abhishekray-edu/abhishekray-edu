#!/usr/bin/env python3
"""Render the "This year on GitHub" card from the contribution calendar.

The contribution calendar counts private-repo contributions (as numbers only)
when "Include private contributions on my profile" is enabled, so this card
works with the built-in GITHUB_TOKEN.

Env: GITHUB_TOKEN (required), GH_LOGIN (required).
Writes profile/activity-light.svg and profile/activity-dark.svg. If the API
call fails, exits non-zero and leaves existing files untouched.
"""

import json
import os
import sys
import tempfile
import urllib.error
import urllib.request
from collections import defaultdict
from datetime import date
from xml.sax.saxutils import escape

API_URL = "https://api.github.com/graphql"
OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "profile")

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount weekday } }
      }
    }
  }
}
"""

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
WEEKDAYS = ["Sundays", "Mondays", "Tuesdays", "Wednesdays",
            "Thursdays", "Fridays", "Saturdays"]  # GitHub: 0 = Sunday

THEMES = {
    "light": {"bg": "#FFFFFF", "accent": "#0969DA", "text": "#1F2328",
              "muted": "#59636E", "rule": "#D1D9E0"},
    "dark": {"bg": "#0D1117", "accent": "#4493F8", "text": "#F0F6FC",
             "muted": "#9198A1", "rule": "#3D444D"},
}

FONT = "Segoe UI, Ubuntu, sans-serif"


def fetch_calendar(token, login):
    body = json.dumps({"query": QUERY, "variables": {"login": login}}).encode()
    req = urllib.request.Request(API_URL, data=body, method="POST", headers={
        "Authorization": f"bearer {token}",
        "Content-Type": "application/json",
        "User-Agent": "profile-activity-card",
    })
    with urllib.request.urlopen(req, timeout=30) as resp:
        payload = json.load(resp)
    if payload.get("errors"):
        raise RuntimeError(f"GraphQL errors: {payload['errors']}")
    user = (payload.get("data") or {}).get("user")
    if not user:
        raise RuntimeError(f"user {login!r} not found")
    return user["contributionsCollection"]["contributionCalendar"]


def compute(calendar):
    days = [d for w in calendar["weeks"] for d in w["contributionDays"]]
    if not days:
        raise RuntimeError("contribution calendar is empty")
    active = sum(1 for d in days if d["contributionCount"] > 0)
    # Busiest day: highest count; on a tie, the most recent day.
    busiest = max(days, key=lambda d: (d["contributionCount"], d["date"]))
    by_weekday = defaultdict(int)
    for d in days:
        by_weekday[d["weekday"]] += d["contributionCount"]
    top_weekday = max(sorted(by_weekday), key=lambda k: by_weekday[k])
    busiest_date = date.fromisoformat(busiest["date"])
    return {
        "Contributions": f"{calendar['totalContributions']:,}",
        "Active days": f"{active:,} of {len(days):,}",
        "Busiest day": (f"{busiest['contributionCount']:,} on "
                        f"{MONTHS[busiest_date.month - 1]} {busiest_date.day}"),
        "Most active day": WEEKDAYS[top_weekday],
    }


def render(rows, theme):
    c = THEMES[theme]
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="400" height="170" '
        'viewBox="0 0 400 170" role="img" aria-labelledby="title">',
        '<title id="title">This year on GitHub</title>',
        f'<rect width="400" height="170" rx="4.5" fill="{c["bg"]}"/>',
        f'<text x="25" y="36" fill="{c["accent"]}" font-family="{FONT}" '
        'font-size="18" font-weight="700">This year on GitHub</text>',
        f'<line x1="25" y1="51.5" x2="375" y2="51.5" stroke="{c["rule"]}" '
        'stroke-width="1"/>',
    ]
    y = 78
    for label, value in rows.items():
        parts.append(
            f'<text x="25" y="{y}" fill="{c["muted"]}" font-family="{FONT}" '
            f'font-size="14" font-weight="400">{escape(label)}</text>')
        parts.append(
            f'<text x="375" y="{y}" text-anchor="end" fill="{c["text"]}" '
            f'font-family="{FONT}" font-size="14" font-weight="700">'
            f'{escape(value)}</text>')
        y += 26
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def write_atomic(path, text):
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path), suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text)
        os.replace(tmp, path)
    except BaseException:
        os.unlink(tmp)
        raise


def main():
    token = os.environ.get("GITHUB_TOKEN")
    login = os.environ.get("GH_LOGIN")
    if not token or not login:
        print("GITHUB_TOKEN and GH_LOGIN must be set", file=sys.stderr)
        return 2
    try:
        rows = compute(fetch_calendar(token, login))
    except (urllib.error.URLError, RuntimeError, KeyError, TypeError,
            ValueError) as exc:
        print(f"Failed to build activity card: {exc}", file=sys.stderr)
        return 1
    svgs = {theme: render(rows, theme) for theme in THEMES}
    os.makedirs(OUT_DIR, exist_ok=True)
    for theme, svg in svgs.items():
        write_atomic(os.path.join(OUT_DIR, f"activity-{theme}.svg"), svg)
    for label, value in rows.items():
        print(f"{label}: {value}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
