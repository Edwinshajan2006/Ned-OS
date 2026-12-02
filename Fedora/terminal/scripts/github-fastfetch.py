
#!/usr/bin/env python3
import json
import urllib.request
from pathlib import Path
from datetime import date, datetime, timedelta

USER = "Edwinshajan2006"
CACHE = Path.home() / ".cache/github-streak/data.json"

RESET = "\033[0m"
GREEN = "\033[1;92m"
CYAN = "\033[1;96m"
YELLOW = "\033[1;93m"
RED = "\033[1;91m"
MUTED = "\033[38;5;245m"

RED_EMPTY = "\033[38;2;235;65;75m"
DARK_GREEN = "\033[38;2;22;45;30m"
GREEN_1 = "\033[38;2;14;100;50m"
GREEN_2 = "\033[38;2;20;150;65m"
GREEN_3 = "\033[38;2;45;190;80m"
GREEN_4 = "\033[38;2;100;240;130m"


def fetch_data():
    CACHE.parent.mkdir(parents=True, exist_ok=True)

    if CACHE.exists():
        try:
            cached = json.loads(CACHE.read_text())
            age = datetime.now().timestamp() - cached["saved_at"]
            if age < 300:
                return cached["data"]
        except (ValueError, KeyError, OSError):
            pass

    url = f"https://github-contributions-api.jogruber.de/v4/{USER}?y=all"
    request = urllib.request.Request(
        url, headers={"User-Agent": "NED-OS-Fastfetch"}
    )

    with urllib.request.urlopen(request, timeout=5) as response:
        data = json.load(response)

    temporary = CACHE.with_suffix(".tmp")
    temporary.write_text(json.dumps({
        "saved_at": datetime.now().timestamp(),
        "data": data
    }))
    temporary.replace(CACHE)
    return data


def main():
    try:
        data = fetch_data()

        contributions = {
            date.fromisoformat(item["date"]): item["count"]
            for item in data["contributions"]
        }

        today = date.today()
        active_days = {
            day for day, count in contributions.items() if count > 0
        }
        today_count = contributions.get(today, 0)

        # Current streak, allowing yesterday as the latest active day.
        cursor = today if today in active_days else today - timedelta(days=1)
        current_streak = 0

        while cursor in active_days:
            current_streak += 1
            cursor -= timedelta(days=1)

        # Longest historical streak.
        longest_streak = 0
        run = 0
        previous = None

        for day in sorted(active_days):
            if previous and day == previous + timedelta(days=1):
                run += 1
            else:
                run = 1

            longest_streak = max(longest_streak, run)
            previous = day

        yearly_total = data.get("total", {}).get(str(today.year), 0)

        # Dashboard.
        print(f"{GREEN}╭── NED-OS / GITHUB ─────────────────╮{RESET}")

        if today_count > 0:
            print(
                f"{GREEN}│ ● ACTIVE TODAY{RESET}"
                f"  {today_count} contribution(s)"
            )
        else:
            print(f"{RED}│ ⚠ WARNING: NO ACTIVITY TODAY{RESET}")
            print(f"{RED}│   Remember to push your work!{RESET}")

        print(f"{GREEN}├────────────────────────────────────┤{RESET}")
        print(f"{GREEN}│{RESET}  {CYAN}@{USER}{RESET}")
        print(f"{GREEN}│{RESET}")
        print(
            f"{GREEN}│{RESET}  {YELLOW}🔥 {current_streak} DAYS{RESET}"
            f"  {MUTED}CURRENT STREAK{RESET}"
        )
        print(
            f"{GREEN}│{RESET}  {CYAN}★ {longest_streak} DAYS{RESET}"
            f"  {MUTED}PERSONAL BEST{RESET}"
        )
        print(f"{GREEN}│{RESET}  {yearly_total} contributions in {today.year}")
        print(f"{GREEN}│{RESET}")
        print(f"{GREEN}│{RESET}  {CYAN}CONTRIBUTION HISTORY{RESET}")

        # Exactly 12 week columns, ending today.
        graph_start = today - timedelta(days=83)
        graph_start -= timedelta(days=graph_start.weekday())

        weeks = [graph_start + timedelta(weeks=i) for i in range(12)]

        # Month labels align to the week containing each month's first day.
        labels = [""] * 12

        for i, week in enumerate(weeks):
            if i == 0 or week.month != weeks[i - 1].month:
                labels[i] = week.strftime("%b")

        label_line = "".join(f"{label:<4}" for label in labels)
        print(f"{GREEN}│{RESET}  {MUTED}{label_line}{RESET}")

        shades = [DARK_GREEN, GREEN_1, GREEN_2, GREEN_3, GREEN_4]
        day_names = ["Mo", "Tu", "We", "Th", "Fr", "Sa", "Su"]

        for weekday, name in enumerate(day_names):
            cells = []

            for week in weeks:
                day = week + timedelta(days=weekday)

                # Hide dates outside the 12-week window and future dates.
                if day < today - timedelta(days=83) or day > today:
                    cells.append("    ")
                    continue

                count = contributions.get(day, 0)

                if count == 0:
                    cells.append(f"{RED_EMPTY}■{RESET}   ")
                else:
                    level = (
                        1 if count == 1 else
                        2 if count <= 3 else
                        3 if count <= 6 else 4
                    )
                    cells.append(f"{shades[level]}■{RESET}   ")

            print(f"{GREEN}│{RESET} {MUTED}{name}{RESET} " + "".join(cells))

        print(f"{GREEN}│{RESET}")
        print(
            f"{GREEN}│{RESET}  {RED}■{RESET} No activity   "
            f"{GREEN_4}■{RESET} Contributions"
        )
        print(f"{GREEN}╰────────────────────────────────────╯{RESET}")

    except Exception:
        print(f"{RED}│ GitHub data unavailable{RESET}")
        print(f"{MUTED}│ Check your internet connection and retry.{RESET}")


if __name__ == "__main__":
    main()

