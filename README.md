# BridgeLabz-CG-Training

Daily problem-solving practice for the BridgeLabz CG training program, written in **Python**.

## Structure

Each day has its own branch (`Day1`, `Day2`, ...) and folder. Every question is a standalone script that reads input from the user and prints the result.

```
BridgeLabz-CG-Training/
├── README.md
├── Day1/
│   ├── q1_income_tax_calculator.py
│   └── ...
└── ...
```

## How to Run

```bash
python3 Day1/q1_income_tax_calculator.py
```

---

## Day 1

| # | Problem | File | Concepts |
|---|---------|------|----------|
| 1 | Annual Personal Income Tax Progressive Slab Calculator | [q1_income_tax_calculator.py](Day1/q1_income_tax_calculator.py) | Progressive slabs, loops, percentage calculation |
| 2 | Freight Cargo Multi-Zone Distance and Hazard Tariff | [q2_freight_cargo_tariff.py](Day1/q2_freight_cargo_tariff.py) | Dictionary lookup, conditional surcharges |
| 3 | Calendar Next-Day Date Rollover Calculator | [q3_next_day_date_calculator.py](Day1/q3_next_day_date_calculator.py) | Leap years, month lengths, date rollover |
| 4 | Clock Angle Between Hour and Minute Hands | [q4_clock_hand_angle.py](Day1/q4_clock_hand_angle.py) | Angle math, modulo, input parsing |

### Q1. Income Tax Progressive Slab Calculator
Calculates tax across four progressive slabs (0% up to 3L, 5% for 3L–7L, 10% for 7L–12L, 15% above 12L), adds a 4% cess on the base tax and reports net take-home income.

**Sample:** Income Rs 1400000.00 gives Base Tax Rs 100000.00, Cess Rs 4000.00, Total Tax Rs 104000.00 and Net Take-Home Rs 1296000.00.

### Q2. Freight Cargo Multi-Zone Tariff
Prices a shipment from its zone rate (N:12, S:15, E:18, W:14 per kg), adds a 10% heavy-load fee above 50 kg and a Rs 500 hazard escort fee, then applies a 1.25× priority multiplier.

**Sample:** Zone E, 60 kg, hazardous, priority gives Base Rs 1080.00, Heavy Fee Rs 108.00, Hazard Fee Rs 500.00 and Priority Total Rs 2110.00.

### Q3. Next-Day Date Rollover Calculator
Finds the next calendar date, handling 30- and 31-day months, leap-year February (including century years such as 1900 and 2000) and the year-end rollover from 31 December. Invalid dates are rejected.

**Sample:** 28-02-2024 gives 29-02-2024.

### Q4. Clock Hand Angle
Computes the smaller angle (0–180°) between the hour and minute hands using hour angle = (hour % 12) × 30 + minute × 0.5 and minute angle = minute × 6.

**Sample:** 3:30 gives 75.0 degrees.

---

## Day 2

| # | Problem | File | Concepts |
|---|---------|------|----------|
| 5 | Three-Factor Loan Approval Risk Tier Screener | [q5_loan_approval_screener.py](Day2/q5_loan_approval_screener.py) | Priority-ordered conditions, compound logic |
| 6 | Quadratic Equation Roots Nature and Value Finder | [q6_quadratic_roots_finder.py](Day2/q6_quadratic_roots_finder.py) | Discriminant, `math.sqrt`, case handling |
| 7 | Hotel Room Tariff With Season, Weekend & Breakfast Rules | [q7_hotel_room_tariff.py](Day2/q7_hotel_room_tariff.py) | Dictionary lookup, optional add-ons |
| 8 | Warehouse Four-Corner Overlap Rectangle Checker | [q8_rectangle_overlap_checker.py](Day2/q8_rectangle_overlap_checker.py) | Coordinate geometry, `min`/`max` |
| 9 | Smart Thermostat Seasonal Energy Mode Selector | [q9_thermostat_mode_selector.py](Day2/q9_thermostat_mode_selector.py) | Nested branching, temperature bands |

### Q5. Loan Approval Risk Tier Screener
Classifies an application as Rejected (score < 600), Prime 9.0% (score ≥ 750 and debt ≤ 40%), Standard 11.5% (score 600–749, debt ≤ 35% and income ≥ Rs 400000) or Manual Review, checked in that order.

**Sample:** Score 780, income Rs 900000, debt 32% gives Approved (Prime 9.0%).

### Q6. Quadratic Roots Finder
Uses the discriminant D = b² − 4ac to report two real roots, one repeated root or complex roots, printing real roots to two decimal places.

**Sample:** a = 1, b = −5, c = 6 gives Discriminant 1.00, Two Real Roots, 3.00 and 2.00.

### Q7. Hotel Room Tariff
Applies a 25% peak-season uplift to the room's base rate (S: 2500, D: 4000, U: 7000), adds Rs 500 for weekends and Rs 350 for breakfast per night, then multiplies by the number of nights.

**Sample:** Deluxe, 3 nights, peak, weekend, breakfast gives Nightly Rate Rs 5850.00 and 3-Night Total Rs 17550.00.

### Q8. Rectangle Overlap Checker
Finds the overlap width and height of two zones with `min`/`max`. The zones overlap only when both are positive, so zones that just touch at an edge don't count.

**Sample:** (0,0)–(5,5) and (3,3)–(8,8) gives Overlap Yes, Area 4 sq.m.

### Q9. Thermostat Mode Selector
Branches on season, then on temperature bands: Summer gives High Cool / Eco Cool / Fan Only and Winter gives High Heat / Eco Heat / Fan Only. It also shows a recommended target temperature for the mode.

**Sample:** Summer, 26 C gives Mode Eco Cool.
