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

---

## Day 3

| # | Problem | File | Concepts |
|---|---------|------|----------|
| 10 | Combined Access Rights Checker (View, Edit, Delete) | [q10_access_rights_checker.py](Day3/q10_access_rights_checker.py) | Bit flags, bitwise AND |
| 11 | University Ending Score & Honors Standing Converter | [q11_honors_standing_converter.py](Day3/q11_honors_standing_converter.py) | Percentage, subject floors, `min()` |
| 12 | Water Supply Meter Tiered Commercial Bill | [q12_water_bill_calculator.py](Day3/q12_water_bill_calculator.py) | Progressive slabs, rebate / levy |
| 13 | Exact Change Coin & Note Minimum Breakdown | [q13_exact_change_breakdown.py](Day3/q13_exact_change_breakdown.py) | Greedy algorithm, `//` and `%` |
| 14 | Train Arrival 24-Hour Time Addition With Day Wrap | [q14_train_arrival_time.py](Day3/q14_train_arrival_time.py) | Time arithmetic, day rollover |
| 15 | Parcel Delivery Priority Lane Score Assigner | [q15_parcel_priority_score.py](Day3/q15_parcel_priority_score.py) | Additive scoring, tier thresholds |

### Q10. Access Rights Checker
Decodes a permission code where View = 1, Edit = 2 and Delete = 4. Each right is checked on its own with `code & flag`.

**Sample:** Code 5 gives View: Yes, Edit: No, Delete: Yes.

### Q11. Honors Standing Converter
Turns 3 marks into a percentage and a 10-point score. Any subject below 40 is a Fail. Distinction needs a score ≥ 8.5 and every subject ≥ 50. Otherwise it's First Division (≥ 6.0), Pass (≥ 4.0) or Fail.

**Sample:** 92, 88, 90 gives 90.00%, 9.00/10 and First Division with Distinction.

### Q12. Water Supply Tiered Bill
Charges the first 20 kL at Rs 15, the next 30 kL at Rs 28 and the rest at Rs 42. Usage under 15 kL gets a Rs 100 rebate; usage above 60 kL pays a 12% levy.

**Sample:** 65 kL gives Usage Charge Rs 1770.00, Levy Rs 212.40 and Total Rs 1982.40.

### Q13. Exact Change Breakdown
Breaks the change into the fewest notes and coins (500 down to 1) using a greedy method with integer division and remainder.

**Sample:** Paid Rs 2000, fare Rs 637 gives Rs 1363: 500x2 | 200x1 | 100x1 | 50x1 | 10x1 | 2x1 | 1x1.

### Q14. Train Arrival Time
Converts the departure time to minutes, adds the journey, then uses `// 1440` for the days ahead and `% 1440` for the arrival clock time.

**Sample:** 22:45 + 195 minutes gives Arrival Time 02:00 (+1 day).

### Q15. Parcel Priority Score
Adds points for fragile (+40), perishable (+50), express (+30) and distance over 200 km (+20), then assigns Tier-1 Urgent (≥ 80), Tier-2 Fast (≥ 40) or Tier-3 Standard.

**Sample:** Fragile, express, 250 km gives Score 90 and Tier-1 Urgent.
