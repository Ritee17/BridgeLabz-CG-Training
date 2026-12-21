"""
Train Arrival 24-Hour Time Addition With Day Wrap

Adds a travel duration (in minutes) to a 24-hour departure time and reports
the arrival time and how many days later the train arrives.
    total minutes = (hour * 60 + minute) + duration
    days ahead    = total // 1440         (1440 minutes in a day)
    arrival time  = (total % 1440) split back into HH and MM
"""

MINUTES_PER_HOUR = 60
MINUTES_PER_DAY = 24 * MINUTES_PER_HOUR


def arrival_time(hour, minute, duration):
    """Return (days ahead, arrival hour, arrival minute)."""
    total_minutes = hour * MINUTES_PER_HOUR + minute + duration

    days_ahead = total_minutes // MINUTES_PER_DAY
    minutes_of_day = total_minutes % MINUTES_PER_DAY

    return (days_ahead,
            minutes_of_day // MINUTES_PER_HOUR,
            minutes_of_day % MINUTES_PER_HOUR)


def day_label(days_ahead):
    """Return a readable label for the day offset."""
    if days_ahead == 0:
        return "(same day)"
    if days_ahead == 1:
        return "(+1 day)"
    return f"(+{days_ahead} days)"


def main():
    departure_text = input("Departure (HH:MM): ").strip()

    try:
        hour_text, minute_text = departure_text.split(":")
        hour = int(hour_text)
        minute = int(minute_text)
        duration = int(input("Travel Duration (minutes): "))
    except ValueError:
        print("Invalid input. Enter departure as HH:MM and duration in whole minutes.")
        return

    if not (0 <= hour <= 23 and 0 <= minute <= 59):
        print("Invalid time. Hour must be 0-23 and minute must be 0-59.")
        return
    if duration < 0:
        print("Travel duration cannot be negative.")
        return

    days_ahead, arrival_hour, arrival_minute = arrival_time(hour, minute, duration)
    print(f"Arrival Time: {arrival_hour:02d}:{arrival_minute:02d} {day_label(days_ahead)}")


if __name__ == "__main__":
    main()
