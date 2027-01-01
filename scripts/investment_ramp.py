# Illustrative investment-ramp arithmetic (NOT an economic or field model).
# Shows annual E&P investment path needed to reach the stabilisation threshold
# (USD 446-636 M/yr, from cited 2014/2025 anchors) with a 4-5 yr lead time.
# Cited: investment 1,229M (2014) -> 393M (2025); 2026 plan 155M;
# production 27.34 MMmcd; decline 13.4%/yr; lead time 4-5 yr [57,58,60,64].

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

years = np.arange(2026, 2036)
plan_2026 = 155.0
thresh_low = 446.0   # stabilise net flat, low anchor
thresh_high = 636.0  # stabilise net flat, high anchor

def ramp(target_year, thresh, lead=4.5):
    """Linear ramp from 2026 plan to threshold, reaching it `lead` yrs before target."""
    reach_year = target_year - lead
    if reach_year <= 2026:
        # already too late: ramp as fast as possible but mark as 'missed'
        return [thresh for _ in years], True
    path = []
    for y in years:
        if y <= reach_year:
            frac = (y - 2026) / (reach_year - 2026)
            path.append(plan_2026 + (thresh - plan_2026) * frac)
        else:
            path.append(thresh)
    return path, False

fig, ax = plt.subplots(figsize=(9.5, 5.5))

# current plan and reference anchors
ax.plot(years, [plan_2026]*len(years), color='red', lw=2.5, label='2026 plan (155 M/yr)')
ax.axhline(1229, color='gray', ls='-.', lw=1, label='2014 peak investment (1,229 M)')
ax.axhline(393, color='gray', ls=':', lw=1, label='2025 actual (393 M)')

# target scenarios (low and high thresholds)
targets = [2032, 2035]
colors = {'low': '#2e75b6', 'high': '#c55a11'}
for ty in targets:
    p_low, late_low = ramp(ty, thresh_low)
    p_high, late_high = ramp(ty, thresh_high)
    ax.plot(years, p_low, '--', color=colors['low'], lw=1.8,
            label=f'Stabilise by {ty} — low ({thresh_low:.0f} M/yr)')
    ax.plot(years, p_high, ':', color=colors['high'], lw=1.8,
            label=f'Stabilise by {ty} — high ({thresh_high:.0f} M/yr)')

# 2029 target: already missed (lead time 4.5 yr from 2026 -> needs to have started 2024/2025)
ax.plot(years, [thresh_low]*len(years), '-.', color='#7030a0', lw=1.5,
        label='Stabilise by 2029 — lead time already missed')
ax.plot(years, [thresh_high]*len(years), '-.', color='#7030a0', lw=1.5)

ax.set_xlim(2026, 2035)
ax.set_ylim(0, 1400)
ax.set_xlabel('Year')
ax.set_ylabel('Annual E&P investment (USD million)')
ax.set_title('Illustrative investment ramp to stabilise gas production (with 4.5-yr lead time)')
ax.grid(alpha=0.3)
ax.legend(fontsize=7, ncol=2, loc='upper left')
plt.tight_layout()
plt.savefig('figures/fig10_investment_ramp.png', dpi=300)
plt.close()

# print the ramp years
for ty in targets:
    p, late = ramp(ty, thresh_low)
    reach = ty - 4.5
    print(f"Target {ty}: reach threshold ({thresh_low:.0f}-{thresh_high:.0f} M/yr) by ~{reach:.1f} "
          f"(start ramp {reach-2:.1f}–{reach:.1f})")
print("Saved figures/fig10_investment_ramp.png")
