"""
Annual Personal Income Tax Progressive Slab Calculator

Computes progressive income tax across four slabs, adds a 4% health-and-education
cess on the base tax, and reports the net annual take-home income.

Slabs:
    0       - 3,00,000   @ 0%
    3,00,001 - 7,00,000  @ 5%
    7,00,001 - 12,00,000 @ 10%
    above 12,00,000      @ 15%
"""

# Each slab is (upper limit of the slab, tax rate). None means no upper limit.
TAX_SLABS = [
    (300000, 0.00),
    (700000, 0.05),
    (1200000, 0.10),
    (None, 0.15),
]
CESS_RATE = 0.04


def calculate_base_tax(income):
    """Return the progressive base tax for the given annual income."""
    base_tax = 0.0
    lower_limit = 0

    for upper_limit, rate in TAX_SLABS:
        if income <= lower_limit:
            break
        if upper_limit is None:
            taxable_in_slab = income - lower_limit
        else:
            taxable_in_slab = min(income, upper_limit) - lower_limit
        base_tax += taxable_in_slab * rate
        lower_limit = upper_limit

    return base_tax


def main():
    try:
        income = float(input("Annual Taxable Income: Rs "))
    except ValueError:
        print("Invalid input. Please enter a numeric income.")
        return

    if income < 0:
        print("Income cannot be negative.")
        return

    base_tax = calculate_base_tax(income)
    cess = base_tax * CESS_RATE
    total_tax = base_tax + cess
    net_take_home = income - total_tax

    print(f"Base Tax       : Rs {base_tax:.2f}")
    print(f"Cess (4%)      : Rs {cess:.2f}")
    print(f"Total Tax      : Rs {total_tax:.2f}")
    print(f"Net Take-Home  : Rs {net_take_home:.2f}")


if __name__ == "__main__":
    main()
