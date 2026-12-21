"""
Smart Thermostat Seasonal Energy Mode Selector

Selects an air-conditioning mode from the season and room temperature (Celsius).
    Summer: > 28 -> High Cool,  23-28 -> Eco Cool,  < 23 -> Fan Only
    Winter: < 16 -> High Heat,  16-22 -> Eco Heat,  > 22 -> Fan Only

The question does not give target temperatures, so the recommended targets
below are assumed comfort values for each mode.
"""

SEASON_NAMES = {"S": "Summer", "W": "Winter"}

# Assumed recommended target temperature for each mode (None = no target).
TARGET_TEMPERATURES = {
    "High Cool": 24,
    "Eco Cool": 26,
    "High Heat": 22,
    "Eco Heat": 20,
    "Fan Only": None,
}


def select_mode(season, temperature):
    """Return the thermostat mode for the given season letter and temperature."""
    if season == "S":
        if temperature > 28:
            return "High Cool"
        if temperature >= 23:
            return "Eco Cool"
        return "Fan Only"

    # Winter
    if temperature < 16:
        return "High Heat"
    if temperature <= 22:
        return "Eco Heat"
    return "Fan Only"


def main():
    season = input("Season (S = Summer, W = Winter): ").strip().upper()
    if season not in SEASON_NAMES:
        print("Invalid season. Please enter S or W.")
        return

    try:
        temperature = float(input("Room Temp (C): "))
    except ValueError:
        print("Invalid input. Please enter a numeric temperature.")
        return

    mode = select_mode(season, temperature)
    target = TARGET_TEMPERATURES[mode]

    print(f"Season: {SEASON_NAMES[season]} | Temp: {temperature:g} C -> Mode: {mode}")
    if target is None:
        print("Recommended Target: None (fan circulation only)")
    else:
        print(f"Recommended Target: {target} C")


if __name__ == "__main__":
    main()
