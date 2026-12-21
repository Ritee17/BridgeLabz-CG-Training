"""
Water Supply Meter Tiered Commercial Bill

Computes a shop's monthly water bill in kiloliters (kL):
    Progressive slabs : first 20 kL @ Rs 15, next 30 kL @ Rs 28, above 50 kL @ Rs 42
    Rebate            : usage under 15 kL gets Rs 100 off
    Levy              : usage above 60 kL pays 12% extra on the usage charge
"""

# Each slab is (upper limit of the slab in kL, rate per kL). None means no upper limit.
WATER_SLABS = [
    (20, 15),
    (50, 28),
    (None, 42),
]
REBATE_BELOW_KL = 15
REBATE_AMOUNT = 100.00
LEVY_ABOVE_KL = 60
LEVY_RATE = 0.12


def usage_charge(usage):
    """Return the progressive slab charge for the given usage in kL."""
    charge = 0.0
    lower_limit = 0

    for upper_limit, rate in WATER_SLABS:
        if usage <= lower_limit:
            break
        if upper_limit is None:
            units_in_slab = usage - lower_limit
        else:
            units_in_slab = min(usage, upper_limit) - lower_limit
        charge += units_in_slab * rate
        lower_limit = upper_limit

    return charge


def main():
    try:
        usage = float(input("Usage (kL): "))
    except ValueError:
        print("Invalid input. Please enter a numeric usage.")
        return

    if usage < 0:
        print("Usage cannot be negative.")
        return

    charge = usage_charge(usage)
    parts = [f"Usage Charge: Rs {charge:.2f}"]
    total = charge

    if usage < REBATE_BELOW_KL:
        rebate = min(REBATE_AMOUNT, charge)  # the bill never goes below zero
        total -= rebate
        parts.append(f"Rebate: Rs {rebate:.2f}")
    elif usage > LEVY_ABOVE_KL:
        levy = charge * LEVY_RATE
        total += levy
        parts.append(f"Levy (12%): Rs {levy:.2f}")

    parts.append(f"Total: Rs {total:.2f}")
    print(" | ".join(parts))


if __name__ == "__main__":
    main()
