"""
Quadratic Equation Roots Nature and Value Finder

For an equation ax^2 + bx + c = 0 (a != 0), computes the discriminant
D = b*b - 4*a*c and uses it to find the nature of the roots:
    D > 0  -> two distinct real roots
    D == 0 -> one repeated real root
    D < 0  -> complex roots (no real roots)
Real roots are printed to two decimal places.
"""

import math


def find_roots(a, b, c):
    """Return (discriminant, nature, list of real roots) for the equation."""
    discriminant = b * b - 4 * a * c

    if discriminant > 0:
        sqrt_d = math.sqrt(discriminant)
        root1 = (-b + sqrt_d) / (2 * a)
        root2 = (-b - sqrt_d) / (2 * a)
        return discriminant, "Two Real Roots", [root1, root2]

    if discriminant == 0:
        root = -b / (2 * a)
        return discriminant, "One Repeated Real Root", [root]

    return discriminant, "Complex (No Real Roots)", []


def format_number(value):
    """Format to 2 decimal places, avoiding a confusing '-0.00'."""
    return f"{value + 0.0:.2f}" if round(value, 2) != 0 else "0.00"


def main():
    try:
        a = float(input("a = "))
        b = float(input("b = "))
        c = float(input("c = "))
    except ValueError:
        print("Invalid input. Please enter numeric coefficients.")
        return

    if a == 0:
        print("Coefficient 'a' cannot be zero for a quadratic equation.")
        return

    discriminant, nature, roots = find_roots(a, b, c)

    print(f"Discriminant: {format_number(discriminant)} | Nature: {nature}")

    if len(roots) == 2:
        print(f"Root 1: {format_number(roots[0])} | Root 2: {format_number(roots[1])}")
    elif len(roots) == 1:
        print(f"Root: {format_number(roots[0])}")


if __name__ == "__main__":
    main()
