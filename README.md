# Retail Customer Analytics — Who Comes Back, and Who's Worth Keeping

**An analysis of 1M+ e-commerce transactions to find what drives customer retention and revenue concentration — and where a rewards budget would actually pay off.**

> **Headline:** Across two years and £17.4M in sales, the **top 20% of customers generate 77% of revenue** — yet **~79% of new customers never buy again within a month**. The data points to one high-ROI play: a seasonally-timed re-engagement reward aimed at proven, lapsing customers.

![Customer retention by cohort](charts/cohort_retention_heatmap.png)

---

## The dataset

[Online Retail II (UCI Machine Learning Repository)](https://archive.ics.uci.edu/dataset/502/online+retail+ii) — real transactions from a UK-based online gift-ware retailer, December 2009 to December 2011.

| | |
|---|---|
| Raw transaction lines | 1,067,371 |
| Clean sales lines (after processing) | 779,425 |
| Customers | 5,878 |
| Countries | 41 |
| Total revenue (GMV) | £17.4M |

---

## Key findings

1. **Revenue is highly seasonal** — roughly **2.5× higher in November (~£1.16M) than February (~£446k)**, and the pattern repeats across both years, so it's reliable rather than a one-off.
2. **Revenue is dangerously concentrated** — the **top 20% of customers drive 77% of revenue** (top 10% drive 64%). "Champions" are 35% of customers but **77% of GMV**, spending ~£6,500 each versus a ~£2,950 average.
3. **Retention falls off a cliff** — on average only **~21% of customers return the month after their first purchase**; about 79% are one-and-done within a month.
4. **…but lapsed customers reactivate seasonally** — cohort retention ticks back up around the 11–12 month mark, as customers return for the *next* Christmas. The seasonality in finding #1 reappears as a predictable reactivation window.

![Average retention curve](charts/retention_curve.png)
![Revenue share by segment](charts/segment_revenue.png)

---

## Recommendations (the "so what")

**1. Time re-engagement *before* the autumn ramp, not during it.**
~79% of new customers don't return within a month, yet the cohort data shows lapsed customers naturally come back around the holiday season. Recommend a re-engagement reward triggered in **early autumn (September)** — just ahead of the natural seasonal pull — to convert one-time buyers into repeat customers when they're most primed to buy.

**2. Protect the Champions before chasing new customers.**
With the top 20% of customers responsible for 77% of revenue, churn among a small group is disproportionately expensive. Concentrate retention spend (perks, priority rewards) on the **Champions** segment, where each lost customer costs ~2× an average one.

**3. Win back the "At Risk" segment — the highest-ROI play.**
A distinct group of **888 customers (15% of the base) still represents £2.2M (~13%) of historical revenue** but has gone quiet. These are *proven* spenders, cheaper to reactivate than new customers are to acquire. A targeted win-back reward to this segment, timed before autumn, is the single best use of a retention budget.

---

## Methodology

- **Cleaning:** removed 34,335 duplicate rows, returns/cancellations (Quantity ≤ 0), and invalid prices (Price ≤ 0). Dropped transactions with no Customer ID (~23% of lines) — the analysis is intentionally scoped to customer-attributed sales, since retention, repeat-purchase, and value all require a known customer.
- **GMV analysis:** monthly revenue trend, top products, geographic concentration.
- **Cohort retention:** customers grouped by first-purchase month; retention tracked across subsequent months as a heatmap and average curve.
- **RFM segmentation:** customers scored 1–4 on Recency, Frequency, and Monetary value, then grouped into Champions / At Risk / New / Hibernating segments.
- **SQL:** clean data loaded into SQLite; business questions (GMV trend, top customers, repeat rate, revenue by country) answered in SQL (see `sql/queries.sql`).

---

## How to run

```bash
git clone https://github.com/aniiketaryan/retail-transaction-analysis.git
cd retail-transaction-analysis
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python data/download_data.py        # downloads the dataset (~44 MB)
jupyter lab                         # then open notebooks/analysis.ipynb
```

## Project structure

```
├── notebooks/analysis.ipynb   # full analysis, end to end
├── sql/queries.sql            # business questions answered in SQL
├── data/download_data.py      # reproducible data download
├── charts/                    # exported visualizations
└── requirements.txt
```

## Limitations

- ~23% of transaction lines are anonymous (no Customer ID) and are excluded from customer-level analysis.
- A few `StockCode`s are non-products (postage, manual adjustments, bank charges) and slightly inflate product-level revenue; flagged but not removed.
- The first cohort (Dec 2009) over-retains because it captures the retailer's already-established customer base at the dataset's start, so conclusions are weighted toward later cohorts.

## Tech

Python (pandas, numpy, matplotlib, seaborn) · SQL (SQLite) · Jupyter
