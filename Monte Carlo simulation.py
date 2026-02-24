import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 1. Fixed Inputs (from your spreadsheet)
sum_pv_explicit = 228.22
fcf_final_year = 72.45 # Estimated based on your TV and WACC/Growth
cash = 111.77
debt = 11.92
shares_outstanding = 418.299
iterations = 10000

# 2. Define Distributions for Uncertain Variables
# We'll use a Normal distribution for WACC and a Uniform one for Growth
wacc_sim = np.random.normal(0.0859, 0.005, iterations) # Mean 8.59%, Std Dev 0.5%
growth_sim = np.random.uniform(0.01, 0.03, iterations) # Range between Bear (1%) and Bull (3%)

# 3. The Simulation Loop
results = []

for i in range(iterations):
    w = wacc_sim[i]
    g = growth_sim[i]
    
    # Calculate Terminal Value
    # Note: Ensure (w - g) is never zero or negative to avoid errors
    tv = (fcf_final_year * (1 + g)) / (w - g)
    
    # Discount TV back (assuming 5-year explicit period based on your Discounted TV)
    discounted_tv = tv / ((1 + w)**5)
    
    # Calculate Implied Share Price
    ev = sum_pv_explicit + discounted_tv
    equity_value = ev + cash - debt
    share_price = equity_value / (shares_outstanding / 1000) # Adjusting for scale if needed
    
    results.append(share_price)

# 4. Analysis
sim_results = pd.Series(results)
print(f"Mean Implied Price: {sim_results.mean():.2f} JPY")
print(f"5th Percentile (Bearish): {sim_results.quantile(0.05):.2f} JPY")
print(f"95th Percentile (Bullish): {sim_results.quantile(0.95):.2f} JPY")

# Plotting the distribution
plt.hist(sim_results, bins=50, color='skyblue', edgecolor='black')
plt.title('Monte Carlo Simulation: Implied Share Price (JPY)')
plt.xlabel('Price')
plt.show()
