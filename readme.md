# Personal Finance Tracker

A simple command-line Python application that helps you understand your monthly income, expenses, and savings, and shows how long it will take to reach a savings goal.

You enter your salary, bonus, side income, monthly expenses, and savings goal. The program then calculates your savings rate, expense ratio, weekly/daily/annual figures, and goal progress.

---

## Table of Contents

- [Features](#features)
- [Requirements](#requirements)
- [Installation](#installation)
- [User Guide](#user-guide)
- [Sample Run](#sample-run)
- [Understanding the Output](#understanding-the-output)
- [Formulas Used](#formulas-used)
- [Known Limitations](#known-limitations)
- [Future Improvements](#future-improvements)
- [Contributing](#contributing)
- [License](#license)

---

## Features

- Captures personal and income details (salary, annual bonus, side income)
- Tracks five expense categories: rent, food, transport, utilities, entertainment
- Calculates total monthly income, expenses, and savings
- Shows rent %, food %, savings %, and overall expense ratio
- Breaks income and expenses into weekly, daily, and annual views
- Savings goal analysis: gap, required monthly saving, and estimated months to goal
- Works in any terminal, with no external libraries needed

---

## Requirements

- Python 3.6 or higher
- Any operating system (Windows, macOS, Linux)
- No third-party packages

Check your Python version:

```bash
python --version
```

---

## Installation

### 1. Install Python

Download Python from [python.org/downloads](https://www.python.org/downloads/). On Windows, tick **"Add Python to PATH"** during installation.

### 2. Get the project

**Option A: Clone with Git**

```bash
git clone https://github.com/<your-username>/personal-finance-tracker.git
cd personal-finance-tracker
```

**Option B: Download ZIP**

Click **Code → Download ZIP** on the GitHub page, extract it, and open the folder in a terminal.

### 3. Run the program

```bash
python app.py
```

On macOS/Linux you may need:

```bash
python3 app.py
```

---

## User Guide

When you run the program, it asks for details in three sections. Type a number and press **Enter** after each prompt.

### Section 1: Personal & Income Details

| Prompt | What to enter |
|---|---|
| Full Name | Your name (text) |
| Monthly Salary | Your monthly take-home salary |
| Annual Bonus | Total bonus you receive per year (use `0` if none) |
| Monthly Side Income | Freelance or other monthly income (use `0` if none) |

### Section 2: Monthly Expenses

| Prompt | What to enter |
|---|---|
| Monthly Rent | Rent or EMI paid per month |
| Food Budget | Groceries and eating out per month |
| Transport Cost | Fuel, public transport, cabs per month |
| Monthly Utilities | Electricity, water, internet, phone |
| Monthly Entertainment Budget | Subscriptions, movies, outings |

### Section 3: Savings Goal

| Prompt | What to enter |
|---|---|
| Current Savings | Amount you have saved right now |
| Target Savings | Amount you want to reach |
| Number of Months to reach your Goal | Your desired timeline in months |

### Tips

- Enter numbers only. Do not type currency symbols or commas (type `50000`, not `₹50,000`).
- Use `0` for any category that does not apply to you.
- All amounts are in one currency of your choice; the program does not convert currencies.

---

## Sample Run

```
==================================================
Personal & Income Details
==================================================

Enter your Full Name: Asha
Enter your Montly Salary: 60000
Enter your Annual Bonus: 120000
Enter your Monthly Side Income: 5000

Monthly Expenses Details
Enter your Monthly Rent: 18000
Enter your Food Budget: 8000
Enter your Transport Cost: 3000
Enter your Monthly Utilities: 2000
Enter your Monthly Entertainment Budget: 4000

Savings Goal Details
Enter your current Savings: 50000
Enter your Target Savings: 300000
Number of Months to reach your Goal: 10
```

With these inputs the program reports (among other values):

- Total Monthly Income: 75000
- Total Monthly Expenses: 35000
- Total Monthly Savings: 40000
- Required Monthly Saving: 25000
- Estimated Months to reach your Goal: 6.25

---

## Understanding the Output

After you enter your details, the program prints a quick calculation summary followed by a structured report:

1. **Income Breakdown**: salary, monthly share of bonus, side income, total income
2. **Expense Breakdown**: each category and the total
3. **Savings & Analysis**: monthly savings, saving rate, expense rate, annual savings potential
4. **Savings Goal Analysis**: current vs target savings, gap, needed monthly saving, estimated time to reach goal
5. **Weekly & Daily View**: income and expenses per week and per day
6. **Annual Overview**: annual income, expenses, and estimated annual saving

---

## Formulas Used

| Metric | Formula |
|---|---|
| Monthly Bonus | Annual Bonus ÷ 12 |
| Total Monthly Income | Salary + Side Income + Monthly Bonus |
| Total Monthly Expenses | Rent + Food + Transport + Utilities + Entertainment |
| Monthly Savings | Income − Expenses |
| Saving Rate (%) | (Monthly Savings ÷ Income) × 100 |
| Expense Ratio | Expenses ÷ Income |
| Savings Gap | Target Savings − Current Savings |
| Required Monthly Saving | Savings Gap ÷ Months to reach goal |
| Estimated Months to Goal | Savings Gap ÷ Monthly Savings |
| Weekly values | Monthly value ÷ 4 |
| Daily values | Monthly value ÷ 30 |
| Annual values | Monthly value × 12 |

---

## Known Limitations

- **No input validation.** Entering text where a number is expected crashes the program.
- **Division by zero.** If monthly savings are `0`, or months to goal is `0`, the program raises an error.
- **Negative savings.** If expenses exceed income, the estimated months to goal will be negative and not meaningful.
- **`eval()` is used for some inputs.** This is unsafe because `eval` can execute arbitrary code. Only run the program with input you type yourself, and consider replacing `eval(input(...))` with `float(input(...))`.
- **Approximations.** A week is treated as 1/4 of a month and a month as 30 days.
- **Results are not saved.** Output appears only in the terminal.

---

## Future Improvements

- Replace `eval()` with `float()` and add input validation
- Handle zero or negative savings gracefully
- Wrap logic in functions and add a `main()` entry point
- Format currency and round values to two decimals
- Save reports to CSV or text files
- Add budgeting recommendations (for example the 50/30/20 rule)
- Build a GUI or web interface
- Add unit tests

---

## Contributing

Contributions are welcome.

1. Fork the repository
2. Create a branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "Add your feature"`
4. Push the branch: `git push origin feature/your-feature`
5. Open a Pull Request

---

## License

This project is licensed under the MIT License. Add a `LICENSE` file to your repository to apply it.
