def Ren_calc():
    rent=float(input("How much flat Total Rent:"))
    food=float(input("Total Expenses of groceries:"))
    electricity_unit=float(input("Electricity Unit:"))
    charge_per_unit=float(input("Per Unit Electricity Rate:"))
    persons=int(input("Number of Persons:"))
    electricity_bill=electricity_unit+charge_per_unit
    Total_expenses=rent+food+electricity_bill
    per_person_share=Total_expenses/ persons
    print(f"\n Total Electricity Bill: {electricity_bill:.2f}")
    print(f"\n Total Expenses: {Total_expenses:.2f}")
    print(f"\n Total Persons: {per_person_share:.2f}")
Ren_calc()
