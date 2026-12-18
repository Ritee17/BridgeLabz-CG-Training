"""
Calendar Next-Day Date Rollover Calculator

Given a date in DD-MM-YYYY format, computes the next calendar date while
correctly handling:
    - 30-day and 31-day months
    - February with 28 days, or 29 days in a leap year
    - December 31 rolling over to January 1 of the next year
"""


def is_leap_year(year):
    """A year is a leap year if divisible by 4, except centuries not divisible by 400."""
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0


def days_in_month(month, year):
    """Return the number of days in the given month of the given year."""
    if month == 2:
        return 29 if is_leap_year(year) else 28
    if month in (4, 6, 9, 11):
        return 30
    return 31


def is_valid_date(day, month, year):
    """Check that the day, month and year form a real calendar date."""
    if year < 1 or month < 1 or month > 12:
        return False
    return 1 <= day <= days_in_month(month, year)


def next_date(day, month, year):
    """Return (day, month, year) for the day after the given date."""
    day += 1

    if day > days_in_month(month, year):
        day = 1
        month += 1

        if month > 12:
            month = 1
            year += 1

    return day, month, year


def main():
    date_text = input("Current Date (DD-MM-YYYY): ").strip()

    try:
        day, month, year = (int(part) for part in date_text.split("-"))
    except ValueError:
        print("Invalid format. Please enter the date as DD-MM-YYYY.")
        return

    if not is_valid_date(day, month, year):
        print("Invalid date. Please enter a real calendar date.")
        return

    day, month, year = next_date(day, month, year)
    print(f"Next Date: {day:02d}-{month:02d}-{year:04d}")


if __name__ == "__main__":
    main()
