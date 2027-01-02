import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

years = np.arange(2025, 2036)
decline_rates = {
    'S1 accelerated (-17%/yr)': 0.17,
    'S2 base (-13.4%/yr)': 0.134,
    'S3 slow (-10%/yr)': 0.10,
}

demand_2025 = 1325.0
surplus_2025 = 130.0
prod_2025 = demand_2025 + surplus_2025
demand_growth = 0.01

def demand(y):
    return demand_2025 * ((1 + demand_growth) ** (y - 2025))

def production(y, rate):
    return prod_2025 * ((1 - rate) ** (y - 2025))

fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(years, [demand(y) for y in years], 'k-', lw=2.5, label='LPG demand (1%/yr growth)')

results = {}
for name, rate in decline_rates.items():
    p = [production(y, rate) for y in years]
    ax.plot(years, p, '--', label=name)
    first_def = None
    for i, y in enumerate(years):
        if p[i] < demand(y):
            first_def = y
            break
    cum = sum(max(0, demand(y) - p[i]) for i, y in enumerate(years) if first_def and y >= first_def)
    cum_kt = cum * 365 / 1000
    results[name] = (first_def, cum_kt, p)

print("LPG import exposure:")
for name, (fd, ckt, _) in results.items():
    print(f"  {name:28s} first deficit year: {fd}  cumulative shortfall to 2035: {ckt:,.0f} kt")

ax.set_xlabel('Year')
ax.set_ylabel('LPG (tonnes/day)')
ax.set_title('Illustrative LPG production vs demand under gas-decline scenarios')
ax.grid(alpha=0.3)
ax.legend(fontsize=8)
plt.tight_layout()
plt.savefig('figures/fig9_lpg_exposure.png', dpi=300)
plt.close()
print("Saved figures/fig9_lpg_exposure.png")
