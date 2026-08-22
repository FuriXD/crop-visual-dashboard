# Dashboard — Crop Production Analysis

Four-chart dashboard built on the same cleaned dataset from the SQL analysis (`crop_cleaned.csv`, 242k rows). Built in Python (matplotlib) rather than Power BI/Tableau, since the goal was fast iteration on a dataset I already knew well — same analytical thinking, different tool.

## Charts

1. **National Production Trend (1997–2015)** — line chart, total production by year
2. **Top 10 States by Total Production** — bar chart, excluding coconut (see note below)
3. **Top 10 Crops by Total Production** — bar chart, excluding coconut
4. **Production Share by Season** — pie chart, all crops

## Data-quality decision: excluding coconut from rankings

The first version of this dashboard included coconut in the crop and state rankings. It dominated both charts so completely that every other crop and state became visually meaningless — because coconut is measured in **nut-count**, not tonnage, unlike every other crop in the dataset (a data-quality issue first identified during the Day 1 SQL analysis and Day 2 ML modeling on this same dataset).

Rather than present a misleading "Top 10" ranking, I excluded coconut from the crop and state charts and added an explicit footnote explaining why. This changed the results meaningfully:

- **Without exclusion:** Kerala ranks #1 by state (largely because it's India's biggest coconut producer)
- **With exclusion:** **Uttar Pradesh** ranks #1 by state (3.23B units) — a genuinely different and more trustworthy picture

## Key insights

- **National trend:** Production climbs steadily from 1997 to ~2006, dips in the mid-2000s, then shows a sharp, volatile spike-and-crash pattern from 2011–2015 — peaking in **2011 at ~14.3B units** before falling off sharply. This pattern is unusual enough that I'd flag it to a stakeholder as a possible reporting change or data artifact rather than presenting it as a genuine production trend without caveat.
- **Top state (excl. coconut):** **Uttar Pradesh** leads at ~3.23B units.
- **Top crop (excl. coconut):** **Sugarcane** leads by a wide margin (~5.5B units) — a legitimate, weight-comparable result since sugarcane doesn't share coconut's unit-mismatch problem.
- **Seasonality:** **95.2%** of all production is labeled "Whole Year" rather than split across Kharif/Rabi seasonal cycles. This is itself a data-quality note worth flagging — it likely means "Whole Year" is being used as a default/catch-all label rather than a precise seasonal category, and would be worth clarifying with a data owner before relying on seasonal breakdowns for planning decisions.

## Stack

Python, pandas, matplotlib

## Files

- `dashboard.py` — chart generation script
- `dashboard.png` — exported 4-chart dashboard image# crop-visual-dashboard
