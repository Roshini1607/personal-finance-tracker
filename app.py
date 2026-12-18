print("=" * 50)
print("    PERSONAL FINANCE CALCULATOR")
print("=" * 50)

print("\nIncome Details")
name = input("Enter your full name: ")
salary = float(input("Monthly Salary ($): "))
bonus = float(input("Annual Bonus ($): "))
side_income = float(input("Monthly Side Income ($): "))

print("\nExpense Details")
rent = float(input("Monthly Rent ($): "))
food = float(input("Monthly Food Budget ($): "))
transport = float(input("Monthly Transport Cost ($): "))
utilities = float(input("Monthly Utilities ($): "))
entertainment = float(input("Monthly Entertainment Budget ($): "))

print("\nSavings Goal")
current_savings = float(input("Current Savings ($): "))
target_savings = float(input("Target Savings ($): "))
goal_months = float(input("In how many months do you want to reach your goal? "))

print("\nCalculating...")

monthly_bonus = bonus / 12
monthly_income = salary + side_income + monthly_bonus
monthly_expenses = rent + food + transport + utilities + entertainment
monthly_savings = monthly_income - monthly_expenses

annual_income = monthly_income * 12
annual_expenses = monthly_expenses * 12
annual_savings = annual_income - annual_expenses

rent_pct = (rent / monthly_income) * 100
food_pct = (food / monthly_income) * 100
savings_pct = (monthly_savings / monthly_income) * 100
expense_ratio = monthly_expenses / monthly_income

savings_gap = target_savings - current_savings
estimated_months = savings_gap / monthly_savings
required_monthly = savings_gap / goal_months

status_list = ["Already Reached", f"{estimated_months:.1f} months"]
status = status_list[savings_gap > 0]

weekly_income = monthly_income / 4
weekly_expenses = monthly_expenses / 4
daily_income = monthly_income / 30
daily_expenses = monthly_expenses / 30

print("\n" + "=" * 60)
print(f"{name}'s Financial Summary")
print("=" * 60)

print("\nIncome Breakdown:")
print(f"  Salary:         ${salary:.2f}")
print(f"  Monthly Bonus:  ${monthly_bonus:.2f}")
print(f"  Side Income:    ${side_income:.2f}")
print(f"  Total Income:   ${monthly_income:.2f}")

print("\nExpenses:")
print(f"  Rent:           ${rent:.2f} ({rent_pct:.1f}%)")
print(f"  Food:           ${food:.2f} ({food_pct:.1f}%)")
print(f"  Transport:      ${transport:.2f}")
print(f"  Utilities:      ${utilities:.2f}")
print(f"  Entertainment:  ${entertainment:.2f}")
print(f"  Total Expenses: ${monthly_expenses:.2f}")

print("\nSavings & Analysis:")
print(f"  Monthly Savings:         ${monthly_savings:.2f}")
print(f"  Savings Rate:            {savings_pct:.1f}%")
print(f"  Expense Ratio:           {expense_ratio:.2f}")
print(f"  Annual Savings Potential: ${annual_savings:.2f}")

print("\nSavings Goal Planning:")
print(f"  Current Savings:         ${current_savings:.2f}")
print(f"  Target Savings:          ${target_savings:.2f}")
print(f"  Savings Gap:             ${savings_gap:.2f}")
print(f"  Desired Time:            {goal_months:.0f} months")
print(f"  Needed Monthly Saving:   ${required_monthly:.2f}")
print(f"  You Can Reach in:        {status}")

print("\nWeekly & Daily View:")
print(f"  Weekly Income:           ${weekly_income:.2f}")
print(f"  Weekly Expenses:         ${weekly_expenses:.2f}")
print(f"  Daily Income:            ${daily_income:.2f}")
print(f"  Daily Expenses:          ${daily_expenses:.2f}")

print("\nAnnual Overview:")
print(f"  Annual Income:           ${annual_income:.2f}")
print(f"  Annual Expenses:         ${annual_expenses:.2f}")
print(f"  Estimated Annual Savings: ${annual_savings:.2f}")

print("\n" + "=" * 60)
print("Thanks for using the calculator!")
print("=" * 60)
