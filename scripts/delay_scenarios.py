# Illustrative scenario arithmetic — NOT a dispatch/least-cost model.
# Based on cited figures in main.docx §5 (production 27.34 MMmcd 2025;
# demand 12.79 mid-2025, 14.8 in 2030, 15.1-17.0 in 2035;
# decline 13.4%/yr base, 17% accel, 10% slow; field lead time 4-5 yr).

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

years = np.arange(2025, 2036)
prod_2025 = 27.34
dem_2025 = 12.79
dem_2030 = 14.8

def demand(y):
    if y <= 2030:
        return dem_2025 + (dem_2030 - dem_2025) * (y - 2025) / 5
    return dem_2030 + (16.05 - dem_2030) * (y - 2030) / 5

def production(y, rate):
    return prod_2025 * ((1 - rate) ** (y - 2025))

scenarios = {
    'S1 accelerated (-17%/yr)': 0.17,
    'S2 base (-13.4%/yr)': 0.134,
    'S3 slow (-10%/yr)': 0.10,
}

fig, ax = plt.subplots(figsize=(9, 5))
dem = [demand(y) for y in years]
ax.plot(years, dem, 'k-', lw=2.5, label='Domestic demand (projected)')

results = {}
for name, rate in scenarios.items():
    p = [production(y, rate) for y in years]
    ax.plot(years, p, '--', label=name)
    cross = None
    for i in range(len(years)-1):
        if p[i] >= dem[i] and p[i+1] < dem[i+1]:
            cross = years[i] + (p[i]-dem[i])/((p[i]-dem[i])+(dem[i+1]-p[i+1]))
            break
    results[name] = (cross, p)

p_s4 = [production(y, 0.134) for y in years]
for i, y in enumerate(years):
    if y >= 2032:
        p_s4[i] += 3.0
ax.plot(years, p_s4, ':', color='red', lw=2, label='S4 delay: no new field before 2032 (+3 MMmcd from 2032)')

ax.axhline(0, color='gray', lw=0.5)
ax.set_xlabel('Year'); ax.set_ylabel('Natural gas (MMmcd)')
ax.set_title('Illustrative gas production vs demand under delay scenarios (2025–2035)')
ax.legend(fontsize=8); ax.grid(alpha=0.3)
plt.tight_layout(); plt.savefig('figures/fig6_delay_scenarios.png', dpi=300)
plt.close()

def cumulative_deficit(p):
    return sum(max(0, demand(y) - p[i]) for i, y in enumerate(years) if y >= 2029)

print("Crossover years:")
for k, (c, _) in results.items():
    print(f"  {k}: {c:.1f}" if c else f"  {k}: no crossover by 2035")
print(f"S4 delay: cumulative deficit 2029-2035 ~ {cumulative_deficit(p_s4):.1f} MMmcd-yr")
print(f"S2 base cumulative deficit 2029-2035 ~ {cumulative_deficit(results['S2 base (-13.4%/yr)'][1]):.1f} MMmcd-yr")
