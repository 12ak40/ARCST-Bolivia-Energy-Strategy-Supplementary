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
p_s4 = [production(y, 0.134) for y in years]
for i, y in enumerate(years):
    if y >= 2032:
        p_s4[i] += 3.0

def deficit_path(p):
    return [max(0, demand(y) - p[i]) for i, y in enumerate(years)]

paths = {name: deficit_path([production(y, rate) for y in years])
         for name, rate in scenarios.items()}
paths['S4 delay (+3 from 2032)'] = deficit_path(p_s4)

MMMCD_TO_BCM = 0.365
BCM_TO_TCF = 0.0353
BCM_TO_MMBTU = 36.3e6
P_LOW, P_HIGH = 5.0, 15.0

print("Scenario cumulative deficit and indicative import cost (2029-2035):")
print(f"{'Scenario':32s} {'MMmcd-yr':>10s} {'bcm':>8s} {'TCF':>7s} {'USD low (bn)':>13s} {'USD high (bn)':>14s}")
for name, d in paths.items():
    cum = sum(d[i] for i, y in enumerate(years) if y >= 2029)
    bcm = cum * MMMCD_TO_BCM
    tcf = bcm * BCM_TO_TCF
    usd_low = bcm * BCM_TO_MMBTU * P_LOW / 1e9
    usd_high = bcm * BCM_TO_MMBTU * P_HIGH / 1e9
    print(f"{name:32s} {cum:10.1f} {bcm:8.1f} {tcf:7.3f} {usd_low:13.1f} {usd_high:14.1f}")

d_s2 = paths['S2 base (-13.4%/yr)']
annual_bcm = [d_s2[i] * MMMCD_TO_BCM for i, y in enumerate(years)]
annual_low = [b * BCM_TO_MMBTU * P_LOW / 1e9 for b in annual_bcm]
annual_high = [b * BCM_TO_MMBTU * P_HIGH / 1e9 for b in annual_bcm]

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9, 7), sharex=True)

for name, d in paths.items():
    bcm_path = [x * MMMCD_TO_BCM for x in d]
    ax1.plot(years, bcm_path, label=name, lw=1.8)
ax1.set_ylabel('Annual shortfall (bcm/yr)')
ax1.set_title('Illustrative gas import exposure under delay scenarios (2025–2035)')
ax1.grid(alpha=0.3); ax1.legend(fontsize=8)

ax2.fill_between(years, annual_low, annual_high, alpha=0.3, color='#c55a11',
                 label='S2 base cost range (USD 5–15/MMBtu)')
ax2.plot(years, annual_low, '--', color='#c55a11', lw=1)
ax2.plot(years, annual_high, '--', color='#c55a11', lw=1)
ax2.set_xlabel('Year'); ax2.set_ylabel('Indicative import cost (USD bn/yr)')
ax2.grid(alpha=0.3); ax2.legend(fontsize=8)

plt.tight_layout(); plt.savefig('figures/fig7_import_exposure.png', dpi=300); plt.close()
print("\nSaved figures/fig7_import_exposure.png")
