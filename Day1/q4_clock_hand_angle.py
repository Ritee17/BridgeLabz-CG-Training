"""
Clock Angle Between Hour and Minute Hands

Computes the smaller angle (0 to 180 degrees) between the hour hand and the
minute hand of an analog clock for a time given as H:MM.

    Minute hand angle = minute * 6
    Hour hand angle   = (hour % 12) * 30 + minute * 0.5
"""


def clock_angle(hour, minute):
    """Return the smaller angle in degrees between the hour and minute hands."""
    hour_angle = (hour % 12) * 30 + minute * 0.5
    minute_angle = minute * 6

    angle = abs(hour_angle - minute_angle)
    if angle > 180:
        angle = 360 - angle

    return angle


def main():
    time_text = input("Time (H:MM): ").strip()

    try:
        hour_text, minute_text = time_text.split(":")
        hour = int(hour_text)
        minute = int(minute_text)
    except ValueError:
        print("Invalid format. Please enter the time as H:MM, for example 3:30.")
        return

    if not (0 <= hour <= 23 and 0 <= minute <= 59):
        print("Invalid time. Hour must be 0-23 and minute must be 0-59.")
        return

    angle = clock_angle(hour, minute)
    print(f"Smaller Hand Angle at {hour}:{minute:02d} -> {angle:.1f} degrees")


if __name__ == "__main__":
    main()
