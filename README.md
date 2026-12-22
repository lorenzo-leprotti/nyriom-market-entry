# Nyriom Market Entry: Georgia

Where should a scaffolding-robot maker sell first in Georgia, to whom, and in what order? A
market-entry case built only from public data and shipped as an interactive app instead of a
slide deck.

**Live app:** https://nyriom-market-entry.streamlit.app/

![The 28 sites on the Targets page](docs/screenshots/targets.png)

## The problem

Paper mills, power plants and chemical plants shut down on a schedule for maintenance. Hundreds
of contract workers put up scaffolding around boilers and turbines, and most of the material is
still carried by hand. Scaffolding installation alone can take about 20 percent of a project's
direct field labour, according to the contractor
[AMECO](https://www.ameco.com/news-insights/impact-of-scaffolding-efficiency-on-overall-project-cost-and-schedule-is-far-from-boring/).
Nyriom, a fictional maker of a robot that carries that material up the structure, needs a target
list and a plan to reach the people who buy.

## The answer, in four steps

1. **Who buys scaffolding?** A [1998 SEC filing](https://www.sec.gov/Archives/edgar/data/0001062742/000095013698001324/0000950136-98-001324.txt)
   by a predecessor of BrandSafway shows refineries, chemicals, power and paper bought 89% of
   industrial scaffolding. Georgia has three of the four.
2. **Does the work repeat?** Mills, power plants and chemical plants service their equipment in
   planned shutdowns (Tier A). Electric-vehicle and data-center builds need scaffolding only
   while they are built (Tier B).
3. **Is the site big enough?** A public size minimum per industry leaves 28 sites.
4. **Where does the robot win?** The 20 Tier A sites are scored on size, height, congestion and
   wind, with weights you can move in the app.

The plant owner approves and the scaffolding contractor already on site deploys, so the plan starts
with Georgia-Pacific's Brunswick mill (a top fit score) and Clearwater Paper's Augusta mill (equipment
failures and outages lined up for 2027).

## What's in the app

| Page | What it shows |
| --- | --- |
| 1. The case | The product, where it wins, and steps 1 and 2 |
| 2. Targets | Size minimums, a map of the 28 sites, what was left out and why, and the live fit score |
| 3. GTM strategy | Who decides, the first move, the path from target to pilot, and 2027 conferences |

![The case page](docs/screenshots/case.png)

## Data and sources

`data/sites.csv` holds one row per site with its owner, size figure, December 2026 status, source
URL and date. No source, no row. Height, congestion and wind are judgment scores from asset type
and location, and the app labels them as such. [`docs/research/`](docs/research/README.md) explains
how the sites were found and lists what was checked and left out.

## How it was built

Spec first, then research with Perplexity and Claude checked against each other, a fact check on
every claim, and the app built in Claude Code. Stack: Streamlit (multi-page via `st.navigation`),
pydeck with a CARTO basemap (no API token), Altair, pandas.

## Run locally

```
pip install -r requirements.txt
streamlit run app.py
```

---

*Nyriom is a fictional company. This is independent work, built only from public sources cited
throughout. It uses no confidential information from any current or past employer and is not
affiliated with any robot maker. Sites, owners and contractors are real and referenced for realism;
no relationship with any of them is implied. Lorenzo Leprotti, December 2026.*
