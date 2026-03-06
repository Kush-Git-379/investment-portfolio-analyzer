import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv('synthetic_portfolio_dataset_extended.csv')

# --- OOP Implementation ---
class Investment:
    def __init__(self, serial_no, inv_type, value, growth_rate,
                 previous_value, time_since_investment):
        self.serial_no = serial_no
        self.inv_type = inv_type
        self.value = value
        self.growth_rate = growth_rate
        self.previous_value = previous_value
        self.time_since_investment = time_since_investment

    def computed_growth(self):
        abs_growth = self.value - self.previous_value
        pct_growth = (abs_growth / self.previous_value) * 100
        return abs_growth, pct_growth

    def predict_value(self):
        return self.value * (1 + self.growth_rate)

    def info(self):
        abs_g, pct_g = self.computed_growth()
        return (f"{self.inv_type} (Value={self.value:.2f}, "
                f"Growth={pct_g:.2f}%, "
                f"Predicted={self.predict_value():.2f})")

# Derived classes for each investment type
class Stock(Investment):       pass
class RealEstate(Investment):  pass
class BankDeposit(Investment): pass
class MutualFund(Investment):  pass
class DebtBond(Investment):    pass

# --- Data Processing and Object Creation ---
investment_objects = []
for i, row in df.iterrows():
    common_args = {
        'serial_no':            int(row['serial_no']),
        'inv_type':             row['type_of_investment'],
        'value':                float(row['value']),
        'growth_rate':          float(row['growth_rate']),
        'previous_value':       float(row['previous_value']),
        'time_since_investment':float(row['time_since_investment'])
    }
    inv_type = row['type_of_investment']
    if inv_type == 'Stock':
        obj = Stock(**common_args)
    elif inv_type == 'Real Estate':
        obj = RealEstate(**common_args)
    elif inv_type == 'Bank Deposit':
        obj = BankDeposit(**common_args)
    elif inv_type == 'Mutual Fund':
        obj = MutualFund(**common_args)
    else:
        obj = DebtBond(**common_args)
    investment_objects.append(obj)

# --- Analysis and Calculations ---
for inv in investment_objects:
    df.loc[df['serial_no'] == inv.serial_no, 'predicted_value'] = inv.predict_value()

portfolio_value     = df['value'].sum()
portfolio_predicted = df['predicted_value'].sum()

summary = {
    'Total Current Value':      portfolio_value,
    'Predicted End-of-FY Value':portfolio_predicted,
    'Average Growth Rate':      df['growth_rate'].mean(),
    'Median Value':             df['value'].median(),
    'Std. Dev of Growth':       df['growth_rate'].std()
}

print("\n=== Portfolio Summary ===")
for k, v in summary.items():
    print(f"  {k}: {v:,.4f}")

# --- Aggregation and Visualization ---
agg_by_type = df.groupby('type_of_investment').agg(
    Total_Value    =('value',          'sum'),
    Avg_Growth     =('growth_rate',    'mean'),
    Predicted_Value=('predicted_value','sum')
).reset_index()

# Pie chart — portfolio composition by value
plt.figure(figsize=(8, 6))
plt.pie(agg_by_type['Total_Value'],
        labels=agg_by_type['type_of_investment'],
        autopct='%1.1f%%', startangle=140)
plt.title('Portfolio Composition by Value')
plt.tight_layout()
plt.savefig('portfolio_composition.png', dpi=150)
plt.show()

# Bar chart — average growth rate by asset class
plt.figure(figsize=(8, 5))
plt.bar(agg_by_type['type_of_investment'], agg_by_type['Avg_Growth'])
plt.title('Average Growth Rate by Investment Type')
plt.ylabel('Growth Rate (fraction)')
plt.tight_layout()
plt.savefig('growth_by_type.png', dpi=150)
plt.show()

# --- Best / Worst Performers ---
best  = df.loc[df['growth_rate'].idxmax()]
worst = df.loc[df['growth_rate'].idxmin()]

print("\n=== Best Performer ===")
print(best.to_string())
print("\n=== Worst Performer ===")
print(worst.to_string())

# --- Save Report ---
with open('report.txt', 'w') as f:
    f.write("Portfolio Summary:\n")
    for k, v in summary.items():
        f.write(f"  - {k}: {v:,.2f}\n")
    f.write("\nBest Performer:\n")
    f.write(best.to_string() + '\n')
    f.write("\nWorst Performer:\n")
    f.write(worst.to_string() + '\n')

print("\nReport saved to report.txt")
