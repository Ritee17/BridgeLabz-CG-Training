"""
Exact Change Coin & Note Minimum Breakdown

Computes the change owed (paid - fare) and breaks it into the fewest Indian
notes and coins using a greedy approach: for each denomination from Rs 500
down to Re 1, take as many as fit (integer division), then carry the
remainder (modulo) to the next smaller denomination.
"""

DENOMINATIONS = [500, 200, 100, 50, 20, 10, 5, 2, 1]


def change_breakdown(amount):
    """Return a list of (denomination, count) pairs for the given amount."""
    breakdown = []

    for denomination in DENOMINATIONS:
        count = amount // denomination
        amount = amount % denomination
        if count > 0:
            breakdown.append((denomination, count))

    return breakdown


def main():
    try:
        paid = int(input("Paid: Rs "))
        fare = int(input("Ticket Fare: Rs "))
    except ValueError:
        print("Invalid input. Please enter whole rupee amounts.")
        return

    if paid < 0 or fare < 0:
        print("Amounts cannot be negative.")
        return
    if paid < fare:
        print(f"Insufficient payment. Rs {fare - paid} more is needed.")
        return

    change = paid - fare
    print(f"Change Owed: Rs {change}")

    if change == 0:
        print("No change due.")
        return

    breakdown = change_breakdown(change)
    print(" | ".join(f"{denomination}x{count}" for denomination, count in breakdown))


if __name__ == "__main__":
    main()
