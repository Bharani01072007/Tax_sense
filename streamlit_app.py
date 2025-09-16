<<<<<<< HEAD
import streamlit as st
import pandas as pd

# Load mock tax data
df = pd.read_csv("data/tax_changes.csv")

st.title("💰 TaxSense - Real-Time Tax Impact Planner")

# User input
salary = st.number_input("Enter your monthly salary (₹):", min_value=0, value=40000)

# Select an item
item = st.selectbox("Select an expense category:", df['item'].unique())

# Find tax impact for selected item
tax_info = df[df['item'] == item].iloc[0]
price_change = tax_info['price_change_per_unit']

# Assume monthly quantity (for demo)
quantity = st.number_input(f"Enter your monthly {item} consumption:", min_value=1, value=200)

# Calculate impact
impact = price_change * quantity
st.metric(label="Monthly expense impact due to tax", value=f"₹{impact}")

# Show dashboard
st.write("### Before vs After Tax Spending")
before_tax_percent = 0.65  # demo value
after_tax_percent = min(1, before_tax_percent + (impact/salary))
st.bar_chart({"Before Tax": [before_tax_percent*salary], "After Tax": [after_tax_percent*salary]})

# Suggested action
st.write("### Suggested Financial Actions")
if impact > 0.1 * salary:
    st.write(f"- Consider reducing {item} usage or switch to alternatives.")
else:
    st.write(f"- Small impact, no major changes needed.")
=======

>>>>>>> 4bed9d00de169379cb4df8a77220d7b4375aafb0
