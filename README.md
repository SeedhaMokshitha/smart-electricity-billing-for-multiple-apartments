# smart-electricity-billing-for-multiple-apartments
# Case Study: Smart Electricity Billing for Multiple Apartments

## Problem Statement
Develop a Python program to calculate electricity bills for multiple apartments based on electricity consumption. The program uses progressive tariff slabs, fixed charges, and rebates. It also compares recorded bills with calculated bills to identify discrepancies and ranks apartments based on electricity consumption.

## Objectives
- Calculate electricity charges using progressive tariff slabs.
- Add fixed charges to each apartment's bill.
- Apply rebates based on consumption.
- Detect discrepancies between recorded and calculated bills.
- Rank apartments according to electricity consumption.

## Assumptions
- Electricity consumption is measured in units (kWh).
- Tariff rates are:
  - First 100 units: ₹1.50 per unit
  - 101–200 units: ₹2.50 per unit
  - 201–300 units: ₹4.00 per unit
  - Above 300 units: ₹6.00 per unit
- Fixed charge is ₹100 per apartment.
- Apartments consuming up to 100 units receive a 5% rebate on the energy charge plus fixed charge.
- A difference greater than ₹1 between the recorded and calculated bill is considered a discrepancy.
- Sample apartment data is used for demonstration.

## Algorithm
1. Start the program.
2. Define a function to calculate progressive energy charges.
3. Define a function to calculate fixed charges, rebate, and total bill.
4. Store apartment details, electricity units, and recorded bills.
5. For each apartment, calculate the electricity bill.
6. Compare the calculated bill with the recorded bill.
7. Display billing discrepancies if the difference exceeds ₹1.
8. Sort apartments in descending order of electricity consumption.
9. Display the apartment rankings.
10. Stop.

## Pseudocode

```text
START

DEFINE calculate_energy_charge(units)

    IF units <= 100
        charge = units * 1.50
    ELSE IF units <= 200
        charge = 100 * 1.50 + (units - 100) * 2.50
    ELSE IF units <= 300
        charge = 100 * 1.50 + 100 * 2.50
                 + (units - 200) * 4.00
    ELSE
        charge = 100 * 1.50 + 100 * 2.50
                 + 100 * 4.00 + (units - 300) * 6.00
    END IF

    RETURN charge

END FUNCTION

DEFINE calculate_bill(units)

    energy_charge = calculate_energy_charge(units)
    fixed_charge = 100
    subtotal = energy_charge + fixed_charge
    rebate = 0

    IF units <= 100
        rebate = subtotal * 0.05
    END IF

    final_bill = subtotal - rebate
    RETURN bill details

END FUNCTION

STORE apartment data

FOR EACH apartment
    CALCULATE bill
    COMPARE recorded bill with calculated bill

    IF difference > 1 OR difference < -1
        DISPLAY billing discrepancy
    ELSE
        DISPLAY bill matched
    END IF
END FOR

SORT apartments by units in descending order
DISPLAY consumption ranking

STOP
```

## Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[Enter Apartment Data]
    B --> C[Read Electricity Units]
    C --> D{Units <= 100?}
    D -- Yes --> E[Calculate at Rs 1.50]
    D -- No --> F{Units <= 200?}
    F -- Yes --> G[Calculate Progressive Slab 2]
    F -- No --> H{Units <= 300?}
    H -- Yes --> I[Calculate Progressive Slab 3]
    H -- No --> J[Calculate Progressive Slab 4]
    E --> K[Add Fixed Charge]
    G --> K
    I --> K
    J --> K
    K --> L{Units <= 100?}
    L -- Yes --> M[Apply 5% Rebate]
    L -- No --> N[No Rebate]
    M --> O[Calculate Final Bill]
    N --> O
    O --> P[Compare Recorded Bill]
    P --> Q{Discrepancy > Rs 1?}
    Q -- Yes --> R[Display Discrepancy]
    Q -- No --> S[Display Bill Matched]
    R --> T[Process Next Apartment]
    S --> T
    T --> U{More Apartments?}
    U -- Yes --> C
    U -- No --> V[Sort by Consumption]
    V --> W[Display Rankings]
    W --> X([Stop])
```

## Tariff Details

| Units | Rate |
|---|---:|
| 0–100 | ₹1.50/unit |
| 101–200 | ₹2.50/unit |
| 201–300 | ₹4.00/unit |
| Above 300 | ₹6.00/unit |

- Fixed charge: ₹100
- Rebate: 5% for consumption up to 100 units
- Discrepancy tolerance: ₹1

## Test Cases

| Apartment | Units | Expected Bill (₹) | Recorded Bill (₹) | Result |
|---|---:|---:|---:|---|
| A | 85 | 216.63 | 215 | Discrepancy |
| B | 150 | 375 | 475 | Discrepancy |
| C | 240 | 810 | 960 | Discrepancy |
| D | 350 | 1,450 | 1,750 | Discrepancy |
| E | 95 | 235.13 | 240 | Discrepancy |

## Sample Output

```text
SMART ELECTRICITY BILLING SYSTEM
===========================================================================

Apartment: Apartment A
Units Consumed: 85
Energy Charge: Rs. 127.50
Fixed Charge: Rs. 100
Rebate: Rs. 11.38
Calculated Bill: Rs. 216.13
Recorded Bill: Rs. 215
Status: BILLING DISCREPANCY DETECTED

Apartment: Apartment B
Units Consumed: 150
Energy Charge: Rs. 275.00
Fixed Charge: Rs. 100
Calculated Bill: Rs. 375.00
Recorded Bill: Rs. 475
Status: BILLING DISCREPANCY DETECTED

Apartment: Apartment C
Units Consumed: 240
Energy Charge: Rs. 710.00
Fixed Charge: Rs. 100
Calculated Bill: Rs. 810.00
Recorded Bill: Rs. 960
Status: BILLING DISCREPANCY DETECTED

Apartment: Apartment D
Units Consumed: 350
Energy Charge: Rs. 1350.00
Fixed Charge: Rs. 100
Calculated Bill: Rs. 1450.00
Recorded Bill: Rs. 1750
Status: BILLING DISCREPANCY DETECTED

Apartment: Apartment E
Units Consumed: 95
Energy Charge: Rs. 142.50
Fixed Charge: Rs. 100
Rebate: Rs. 12.13
Calculated Bill: Rs. 230.88
Recorded Bill: Rs. 240
Status: BILLING DISCREPANCY DETECTED

APARTMENT RANKING BY ELECTRICITY CONSUMPTION

1. Apartment D - 350 units
2. Apartment C - 240 units
3. Apartment B - 150 units
4. Apartment E - 95 units
5. Apartment A - 85 units

Billing process completed successfully.
```

## Conclusion

The Smart Electricity Billing System successfully calculates apartment-wise electricity bills using progressive tariff rates, fixed charges, and rebates. It identifies billing discrepancies by comparing recorded and calculated amounts and ranks apartments based on electricity consumption. This program demonstrates the use of Python functions, conditions, loops, lists, dictionaries, and sorting.

## Technologies Used
- Python 3
- Conditional statements
- Functions
- Lists and dictionaries
- Loops
- Sorting

## How to Run

```bash
python main.py
```

## Project Structure

```text
Case-Study-XX/
│
├── main.py
├── README.md
└── output.png
```
