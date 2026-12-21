"""
Warehouse Four-Corner Overlap Rectangle Checker

Checks whether two axis-aligned rectangular zones overlap, and reports the
overlapping area if they do. Each zone is given by its bottom-left (x1, y1)
and top-right (x2, y2) corners.

    overlap width  = min(x2, x4) - max(x1, x3)
    overlap height = min(y2, y4) - max(y1, y3)
The zones overlap only when both width > 0 and height > 0
(zones that only touch along an edge or at a corner do not overlap).
"""


def read_zone(name):
    """Read a zone's corners as 'x1 y1 x2 y2' and return them as floats."""
    values = input(f"{name} (x1 y1 x2 y2): ").replace(",", " ").split()
    if len(values) != 4:
        raise ValueError("Exactly four numbers are required.")

    x1, y1, x2, y2 = (float(value) for value in values)
    if x1 >= x2 or y1 >= y2:
        raise ValueError("Bottom-left corner must be below and left of top-right corner.")

    return x1, y1, x2, y2


def overlap_area(zone1, zone2):
    """Return the overlapping area of two zones, or 0 if they do not overlap."""
    x1, y1, x2, y2 = zone1
    x3, y3, x4, y4 = zone2

    width = min(x2, x4) - max(x1, x3)
    height = min(y2, y4) - max(y1, y3)

    if width > 0 and height > 0:
        return width * height
    return 0


def main():
    try:
        zone1 = read_zone("Zone 1")
        zone2 = read_zone("Zone 2")
    except ValueError as error:
        print(f"Invalid input. {error}")
        return

    area = overlap_area(zone1, zone2)

    if area > 0:
        print(f"Zones Overlap: Yes | Overlap Area: {area:g} sq.m")
    else:
        print("Zones Overlap: No | Overlap Area: 0 sq.m")


if __name__ == "__main__":
    main()
