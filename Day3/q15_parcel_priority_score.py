"""
Parcel Delivery Priority Lane Score Assigner

Adds up priority points for a parcel and assigns an urgency tier:
    Fragile +40, Perishable +50, Express +30, Distance over 200 km +20
    Score >= 80 -> Tier-1 Urgent
    Score >= 40 -> Tier-2 Fast
    Score <  40 -> Tier-3 Standard
"""

FRAGILE_POINTS = 40
PERISHABLE_POINTS = 50
EXPRESS_POINTS = 30
LONG_DISTANCE_POINTS = 20
LONG_DISTANCE_KM = 200


def read_yes_no(prompt):
    """Keep asking until the user answers yes or no; return True for yes."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("yes", "y"):
            return True
        if answer in ("no", "n"):
            return False
        print("Please answer Yes or No.")


def priority_score(is_fragile, is_perishable, is_express, distance):
    """Return the total priority points for a parcel."""
    score = 0
    if is_fragile:
        score += FRAGILE_POINTS
    if is_perishable:
        score += PERISHABLE_POINTS
    if is_express:
        score += EXPRESS_POINTS
    if distance > LONG_DISTANCE_KM:
        score += LONG_DISTANCE_POINTS
    return score


def priority_tier(score):
    """Return the tier label for a priority score."""
    if score >= 80:
        return "Tier-1 Urgent"
    if score >= 40:
        return "Tier-2 Fast"
    return "Tier-3 Standard"


def main():
    is_fragile = read_yes_no("Fragile (Yes/No): ")
    is_perishable = read_yes_no("Perishable (Yes/No): ")
    is_express = read_yes_no("Express (Yes/No): ")

    try:
        distance = float(input("Distance (km): "))
    except ValueError:
        print("Invalid input. Please enter a numeric distance.")
        return

    if distance < 0:
        print("Distance cannot be negative.")
        return

    score = priority_score(is_fragile, is_perishable, is_express, distance)
    print(f"Priority Score: {score} | Tier: {priority_tier(score)}")


if __name__ == "__main__":
    main()
