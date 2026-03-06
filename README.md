# Investment Portfolio Analyzer

A Python-based investment portfolio analysis tool that reads a multi-asset portfolio from CSV, models each investment using an **OOP inheritance hierarchy**, computes financial metrics, and produces visualizations and a summary report.

Built as a PSC course project (Semester 5), B.Tech ECE, Nirma University — October 2025.

---

## Features

- **OOP Design** — `Investment` base class with 5 subclasses: `Stock`, `RealEstate`, `BankDeposit`, `MutualFund`, `DebtBond`
- **Portfolio Metrics** — total value, predicted end-of-FY value, average growth rate, median, standard deviation
- **Asset Aggregation** — groups investments by type using pandas `groupby`
- **Visualizations** — pie chart (portfolio composition) and bar chart (average growth by asset class)
- **Performance Flagging** — automatically identifies best and worst performing assets
- **Report Export** — saves summary to `report.txt`

---

## Results

```
Portfolio Summary:
  Total Current Value:       92,130,621.41
  Predicted End-of-FY Value: 100,135,250.86
  Average Growth Rate:       0.09
  Median Value:              741,723.78
  Std. Dev of Growth:        0.13

Best Performer:  Stock #21  — Growth: +39.83%
Worst Performer: Stock #8   — Growth: −21.16%
```

**Portfolio Composition (Bank Deposits dominate at 33.4%):**

![Portfolio Composition](portfolio_composition.png)

**Average Growth Rate by Asset Class (Mutual Funds lead):**

![Growth by Type](growth_by_type.png)

---

## Project Structure

```
investment-portfolio-analyzer/
│
├── portfolio_analyzer.py                       # Main analysis script
├── synthetic_portfolio_dataset_extended.csv    # Sample portfolio dataset (50 assets)
├── report.txt                                  # Auto-generated summary report (after running)
├── portfolio_composition.png                   # Auto-generated pie chart (after running)
├── growth_by_type.png                          # Auto-generated bar chart (after running)
└── README.md
```

---

## Setup

### Prerequisites
```bash
pip install pandas numpy matplotlib
```

### Run
```bash
python portfolio_analyzer.py
```

The script will:
1. Load `synthetic_portfolio_dataset_extended.csv`
2. Print the portfolio summary to terminal
3. Display and save both charts as PNG files
4. Save the full report to `report.txt`

---

## OOP Design

```
Investment (base class)
├── computed_growth()     → absolute and percentage growth
├── predict_value()       → value × (1 + growth_rate)
└── info()                → formatted string summary
    │
    ├── Stock
    ├── RealEstate
    ├── BankDeposit
    ├── MutualFund
    └── DebtBond
```

Each subclass inherits all methods from `Investment`. The factory pattern in the data loading loop instantiates the correct subclass based on the `type_of_investment` column.

---

## Dataset Format

The CSV must contain these columns:

| Column | Type | Description |
|---|---|---|
| `serial_no` | int | Unique asset ID |
| `type_of_investment` | str | Stock / Real Estate / Bank Deposit / Mutual Fund / Debt Bond |
| `value` | float | Current value (₹) |
| `growth_rate` | float | Growth rate as decimal (e.g., 0.09 = 9%) |
| `previous_value` | float | Value at last period |
| `time_since_investment` | float | Years since investment |

---

## Authors

| Name | Roll No |
|---|---|
| Kush Mehta | 23BEC096 |
| Param Mankad | 23BME052 |

B.Tech Electronics and Communication Engineering  
Institute of Technology, Nirma University  
October 2025
