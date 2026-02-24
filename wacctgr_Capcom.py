import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# ---------------------------------------------------------
# 1. INPUTS (From your User Data)
# ---------------------------------------------------------
# Explicit Period Unlevered Free Cash Flows (2026-2030)
ufcf_projections = [48.37, 53.21, 58.49, 64.25, 70.53] # Years 1-5

cash = 111.77           # Cash
debt = 11.92            # Debt
shares_out = 418.3      # Shares (Millions)

# Base Case Assumptions
base_wacc = 0.0859632   # 8.60%
base_tgr = 0.02         # 2.0%

# ---------------------------------------------------------
# 2. DEFINE SENSITIVITY RANGES
# ---------------------------------------------------------
# WACC: +/- 1.0% (Steps of 0.5%)
wacc_range = [base_wacc - 0.01, base_wacc - 0.005, base_wacc, 
              base_wacc + 0.005, base_wacc + 0.01]
wacc_labels = [f"{x:.1%}" for x in wacc_range]

# Terminal Growth Rate: +/- 1.0% (Steps of 0.5%)
tgr_range = [base_tgr - 0.01, base_tgr - 0.005, base_tgr, 
             base_tgr + 0.005, base_tgr + 0.01]
tgr_labels = [f"{x:.1%}" for x in tgr_range]

# ---------------------------------------------------------
# 3. CALCULATE SHARE PRICES
# ---------------------------------------------------------
data = []

for wacc in wacc_range:
    row = []
    for tgr in tgr_range:
        # A. PV of Explicit Period (Depends on WACC)
        pv_explicit = 0
        for t, flow in enumerate(ufcf_projections, 1): # t starts at 1
            pv_explicit += flow / ((1 + wacc) ** t)
            
        # B. Terminal Value (Gordon Growth Method)
        # TV = UFCF_final * (1+g) / (WACC - g)
        ufcf_final = ufcf_projections[-1]
        terminal_value = (ufcf_final * (1 + tgr)) / (wacc - tgr)
        
        # C. PV of Terminal Value
        pv_terminal = terminal_value / ((1 + wacc) ** 5)
        
        # D. Enterprise Value
        ev = pv_explicit + pv_terminal
        
        # E. Equity Value & Price
        equity_value = ev + cash - debt
        share_price = (equity_value / shares_out) * 1000 # Convert to JPY
        
        row.append(share_price)
    data.append(row)

# Create DataFrame
df = pd.DataFrame(data, index=wacc_labels, columns=tgr_labels)

# ---------------------------------------------------------
# 4. PLOT HEATMAP
# ---------------------------------------------------------
plt.figure(figsize=(10, 6))

# Create Heatmap
sns.set(font_scale=1.2)
ax = sns.heatmap(df, annot=True, fmt=".0f", cmap="RdYlGn", 
                 linewidths=1, linecolor='white', cbar_kws={'label': 'Implied Share Price (JPY)'})

# Formatting
plt.title(f'Capcom DCF Sensitivity Analysis\nBase Case: ¥2,511 @ 8.6% WACC / 2.0% Growth', fontsize=14, pad=20)
plt.xlabel('Terminal Growth Rate (TGR)', fontsize=12)
plt.ylabel('WACC (Discount Rate)', fontsize=12)

plt.show()