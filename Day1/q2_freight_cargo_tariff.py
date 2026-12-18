"""
Freight Cargo Multi-Zone Distance and Hazard Tariff

Computes the total freight charge for a shipment by combining:
    - Zone base charge   : weight x zone rate (N:12, S:15, E:18, W:14 per kg)
    - Heavy-load fee     : 10% of base charge if weight > 50 kg
    - Hazard escort fee  : flat Rs 500.00 if cargo is hazardous
    - Priority multiplier: combined charge x 1.25 for overnight priority
"""

ZONE_RATES = {"N": 12, "S": 15, "E": 18, "W": 14}
HEAVY_WEIGHT_LIMIT = 50
HEAVY_FEE_RATE = 0.10
HAZARD_ESCORT_FEE = 500.00
PRIORITY_MULTIPLIER = 1.25


def read_yes_no(prompt):
    """Keep asking until the user answers yes or no; return True for yes."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("yes", "y"):
            return True
        if answer in ("no", "n"):
            return False
        print("Please answer Yes or No.")


def calculate_tariff(zone, weight, is_hazardous, is_priority):
    """Return (base charge, heavy fee, hazard fee, final total) for a shipment."""
    base_charge = weight * ZONE_RATES[zone]
    heavy_fee = base_charge * HEAVY_FEE_RATE if weight > HEAVY_WEIGHT_LIMIT else 0.0
    hazard_fee = HAZARD_ESCORT_FEE if is_hazardous else 0.0

    total = base_charge + heavy_fee + hazard_fee
    if is_priority:
        total *= PRIORITY_MULTIPLIER

    return base_charge, heavy_fee, hazard_fee, total


def main():
    zone = input("Zone (N/S/E/W): ").strip().upper()
    if zone not in ZONE_RATES:
        print("Invalid zone. Please enter N, S, E or W.")
        return

    try:
        weight = float(input("Weight (kg): "))
    except ValueError:
        print("Invalid input. Please enter a numeric weight.")
        return

    if weight <= 0:
        print("Weight must be greater than zero.")
        return

    is_hazardous = read_yes_no("Hazardous (Yes/No): ")
    is_priority = read_yes_no("Priority (Yes/No): ")

    base_charge, heavy_fee, hazard_fee, total = calculate_tariff(
        zone, weight, is_hazardous, is_priority
    )

    total_label = "Priority Total" if is_priority else "Total Charge"

    print(f"Zone Base Charge  : Rs {base_charge:.2f}")
    print(f"Heavy Fee (10%)   : Rs {heavy_fee:.2f}")
    print(f"Hazard Escort Fee : Rs {hazard_fee:.2f}")
    print(f"{total_label:<18}: Rs {total:.2f}")


if __name__ == "__main__":
    main()
