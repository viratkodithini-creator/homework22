import calendar

# Year to display
year = 2026
calendar.setfirstweekday(calendar.MONDAY)

# ANSI colors
CYAN = "\033[96m"
BLUE = "\033[94m"
RED = "\033[91m"
RESET = "\033[0m"

# Prepare months
months = [calendar.monthcalendar(year, m) for m in range(1, 13)]
names = [calendar.month_name[m] for m in range(1, 13)]

# Print 3 months per row
for row in range(0, 12, 3):

    # Print month names
    print(f"{CYAN}{names[row]:^20}{names[row+1]:^20}{names[row+2]:^20}{RESET}")
    # Print day headers
    print("Mo Tu We Th Fr Sa Su   Mo Tu We Th Fr Sa Su   Mo Tu We Th Fr Sa Su")

    # Max weeks in this block
    max_weeks = max(len(months[row]), len(months[row+1]), len(months[row+2]))

    for week_idx in range(max_weeks):

        line = ""

        for m in [row, row+1, row+2]:

            if week_idx < len(months[m]):
                week = months[m][week_idx]
            else:
                week = [0]*7

            for i, day in enumerate(week):
                if day == 0:
                    line += "   "
                elif i == 5:  # Saturday
                    line += f"{BLUE}{day:2}{RESET} "
                elif i == 6:  # Sunday
                    line += f"{RED}{day:2}{RESET} "
                else:
                    line += f"{day:2} "
            line += "  "  # space between months

        print(line)
    print()