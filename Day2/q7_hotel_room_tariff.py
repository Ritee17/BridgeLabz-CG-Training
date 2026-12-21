"""
Hotel Room Tariff With Season, Weekend & Breakfast Rules

Computes the total bill for a multi-night hotel stay:
    - Base nightly rate by room type: S = Rs 2500, D = Rs 4000, U = Rs 7000
    - Peak season adds 25% onto the base rate
    - Weekend adds Rs 500 per night
    - Breakfast adds Rs 350 per night
Total bill = nightly rate x number of nights.
"""

ROOM_RATES = {"S": 2500, "D": 4000, "U": 7000}
PEAK_UPLIFT_RATE = 0.25
WEEKEND_FEE = 500
BREAKFAST_FEE = 350


def read_yes_no(prompt):
    """Keep asking until the user answers yes or no; return True for yes."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("yes", "y"):
            return True
        if answer in ("no", "n"):
            return False
        print("Please answer Yes or No.")


def nightly_rate(room, is_peak, is_weekend, has_breakfast):
    """Return the charge for one night with all applicable add-ons."""
    rate = ROOM_RATES[room]

    if is_peak:
        rate += rate * PEAK_UPLIFT_RATE
    if is_weekend:
        rate += WEEKEND_FEE
    if has_breakfast:
        rate += BREAKFAST_FEE

    return rate


def main():
    room = input("Room Type (S/D/U): ").strip().upper()
    if room not in ROOM_RATES:
        print("Invalid room type. Please enter S, D or U.")
        return

    try:
        nights = int(input("Nights: "))
    except ValueError:
        print("Invalid input. Please enter a whole number of nights.")
        return

    if nights <= 0:
        print("Number of nights must be at least 1.")
        return

    is_peak = read_yes_no("Peak Season (Yes/No): ")
    is_weekend = read_yes_no("Weekend (Yes/No): ")
    has_breakfast = read_yes_no("Breakfast (Yes/No): ")

    rate = nightly_rate(room, is_peak, is_weekend, has_breakfast)
    total = rate * nights

    print(f"Nightly Rate : Rs {rate:.2f}")
    print(f"{nights}-Night Total: Rs {total:.2f}")


if __name__ == "__main__":
    main()
