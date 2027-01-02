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

MMMCD_TO_TWH = 1.50
CF = {'solar': 0.22, 'wind': 0.36, 'hydro': 0.45}
GWH_PER_MW = {k: v * 8.76 for k, v in CF.items()}
mix = {'solar': 0.50, 'wind': 0.35, 'hydro': 0.15}

rows = []
for name, d in paths.items():
    for i, y in enumerate(years):
        if y < 2028: continue
        sf = d[i]
        if sf <= 0: continue
        twh = sf * MMMCD_TO_TWH
        solar_mw = twh * 1000 * mix['solar'] / GWH_PER_MW['solar']
        wind_mw  = twh * 1000 * mix['wind']  / GWH_PER_MW['wind']
        hydro_mw = twh * 1000 * mix['hydro'] / GWH_PER_MW['hydro']
        total_mw = solar_mw + wind_mw + hydro_mw
        rows.append((y, name, sf, twh, solar_mw, wind_mw, hydro_mw, total_mw))

fig, ax = plt.subplots(figsize=(9, 5))
for name in paths:
    ys = [r[0] for r in rows if r[1] == name]
    tots = [r[7] for r in rows if r[1] == name]
    if ys:
        ax.plot(ys, tots, marker='o', label=name)
ax.set_xlabel('Year')
ax.set_ylabel('Required additions (MW/yr, total)')
ax.set_title('Illustrative renewable build rate needed to replace gas shortfall')
ax.grid(alpha=0.3)
ax.legend(fontsize=8)
plt.tight_layout()
plt.savefig('figures/fig8_renewable_build_rate.png', dpi=300)
plt.close()
print("Saved figures/fig8_renewable_build_rate.png")
