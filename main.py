# Smart Electricity Billing for Multiple Apartments

# Progressive tariff calculation
def calculate_energy_charge(units):
    charge = 0

    if units <= 100:
        charge = units * 1.50

    elif units <= 200:
        charge = (100 * 1.50) + (units - 100) * 2.50

    elif units <= 300:
        charge = (100 * 1.50) + (100 * 2.50) + (units - 200) * 4.00

    else:
        charge = (100 * 1.50) + (100 * 2.50) + (100 * 4.00) + (units - 300) * 6.00

    return charge


# Calculate total bill
def calculate_bill(units):
    energy_charge = calculate_energy_charge(units)
    fixed_charge = 100

    subtotal = energy_charge + fixed_charge

    # Rebate of 5% for consumption up to 100 units
    rebate = 0

    if units <= 100:
        rebate = subtotal * 0.05

    final_bill = subtotal - rebate

    return energy_charge, fixed_charge, rebate, final_bill


# Apartment data
apartments = [
    {"name": "Apartment A", "units": 85, "recorded_bill": 215},
    {"name": "Apartment B", "units": 150, "recorded_bill": 475},
    {"name": "Apartment C", "units": 240, "recorded_bill": 960},
    {"name": "Apartment D", "units": 350, "recorded_bill": 1750},
    {"name": "Apartment E", "units": 95, "recorded_bill": 240}
]

print("SMART ELECTRICITY BILLING SYSTEM")
print("=" * 75)

# Calculate bills and identify discrepancies
for apartment in apartments:
    units = apartment["units"]

    energy, fixed, rebate, total = calculate_bill(units)

    apartment["energy_charge"] = energy
    apartment["fixed_charge"] = fixed
    apartment["rebate"] = rebate
    apartment["calculated_bill"] = total

    difference = apartment["recorded_bill"] - total
    apartment["difference"] = difference

    print("\nApartment:", apartment["name"])
    print("Units Consumed:", units)
    print("Energy Charge: Rs.", round(energy, 2))
    print("Fixed Charge: Rs.", fixed)
    print("Rebate: Rs.", round(rebate, 2))
    print("Calculated Bill: Rs.", round(total, 2))
    print("Recorded Bill: Rs.", apartment["recorded_bill"])

    if abs(difference) > 1:
        print("Status: BILLING DISCREPANCY DETECTED")
        print("Difference: Rs.", round(difference, 2))
    else:
        print("Status: BILL MATCHED")

# Rank apartments based on consumption
apartments.sort(key=lambda x: x["units"], reverse=True)

print("\n" + "=" * 75)
print("APARTMENT RANKING BY ELECTRICITY CONSUMPTION")
print("=" * 75)

for rank, apartment in enumerate(apartments, start=1):
    print(rank, ".", apartment["name"],
          "-", apartment["units"], "units")

print("\nBilling process completed successfully.")
