import pandas as pd
import streamlit as st

from lib import footer

st.title("Where does a scaffolding robot fit in Georgia?")
st.caption("A market-entry case study built from public data")
st.divider()

st.markdown(
    "**The product.** Nyriom makes a robot that carries scaffolding material up the structure "
    "during industrial maintenance, so crews don't carry it by hand or wait for a crane."
)
st.markdown(
    "**Why Georgia.** I lived and worked there, and wanted to test whether the state is a "
    "good fit for a product like this."
)

st.divider()

# ── WHERE IT WINS ────────────────────────────────────────────────────────────
st.header("Where the product wins")
st.write(
    "The robot competes with two alternatives: a crane, or people carrying material up by hand. "
    "It wins where both of those struggle."
)
wins = [
    ("Size", "Hundreds of workers and tonnes of material. The more material moves, the more the robot saves."),
    ("Height", "Boilers, reactors and towers. The higher the climb, the slower and riskier manual carrying gets."),
    ("Congestion", "Dense plants where a crane cannot swing or reach. Often the robot is the only way up."),
    ("Wind", "Cranes must stop lifting in high wind. A robot inside the scaffold keeps going."),
]
cols = st.columns(4)
for col, (title, text) in zip(cols, wins):
    with col:
        with st.container(border=True, height="stretch"):
            st.markdown(f"**{title}**")
            st.caption(text)

st.markdown(
    "**So the ideal customer is** a site with scaffolding-heavy maintenance that **repeats** "
    "(so one sale becomes recurring use), run by a **corporate owner** who can approve a new "
    "tool across sites, and ideally tall, tight or exposed."
)

st.divider()

# ── HOW THE TARGETS WERE CHOSEN ──────────────────────────────────────────────
SEC_1998 = "https://www.sec.gov/Archives/edgar/data/0001062742/000095013698001324/0000950136-98-001324.txt"
SEC_2004 = "https://www.sec.gov/Archives/edgar/data/0001219872/000095013404000202/c81908p3posam.txt"
KHL = "https://khl.com/news/Brand-and-Safway-finalize-merger/1128613.article"
BLS = "https://data.bls.gov/cew/data/api/2025/a/area/13000.csv"

st.header("How the targets were chosen")
st.write("Four steps, each with one rule. Steps 1 and 2 are below; 3 and 4 are on the Targets page.")
steps = [
    ("1. Who buys scaffolding?", "Start from the industries that already buy the most of it.", "Focus on 4 industries"),
    ("2. Does the work repeat?", "Keep the ones in Georgia, and split repeat work from one-off construction.", "3 in Tier A, 2 in Tier B"),
    ("3. Is the site big enough?", "Set a minimum size, using the public figure that suits each industry.", "28 sites"),
    ("4. Where does the robot win?", "Score the repeat sites on size, height, congestion and wind.", "20 ranked"),
]
for col, (title, rule, result) in zip(st.columns(4), steps):
    with col:
        with st.container(border=True, height="stretch"):
            st.markdown(f"**{title}**")
            st.caption(rule)
            st.markdown(f"→ {result}")

st.subheader("Step 1. Who buys scaffolding?")
st.write(
    "The best evidence is a scaffolding company describing its own market. Brand Scaffold "
    "Services, a predecessor of BrandSafway, had to do that in a filing to US regulators."
)
buyers = pd.DataFrame([
    {"Industry": "Refineries", "Share of industrial scaffolding": "31%", "In Georgia": "Almost none: 6 refinery jobs", "Result": "Nothing to target"},
    {"Industry": "Chemicals and petrochemicals", "Share of industrial scaffolding": "30%", "In Georgia": "23,374 jobs", "Result": "Tier A"},
    {"Industry": "Power and utilities", "Share of industrial scaffolding": "17%", "In Georgia": "17,476 jobs", "Result": "Tier A"},
    {"Industry": "Pulp and paper mills", "Share of industrial scaffolding": "11%", "In Georgia": "8,012 jobs", "Result": "Tier A"},
    {"Industry": "All others, incl. aerospace and shipbuilding", "Share of industrial scaffolding": "11%", "In Georgia": "Not counted", "Result": "Not a starting point"},
]).set_index("Industry")
st.table(buyers)
st.markdown(
    "**Four industries bought 89% of industrial scaffolding, and Georgia has three of them.**"
)
st.caption(
    f"Shares: North America, 1996, from the [1998 filing]({SEC_1998}). They are old, but the company's "
    f"[2004 filing]({SEC_2004}) names the same main industries. Brand merged with Safway "
    f"[in 2017]({KHL}). Jobs: [US Bureau of Labor Statistics, 2025]({BLS}); power means electric power."
)
with st.expander("Why not simply take Georgia's biggest industries?"):
    st.markdown(
        "Because jobs don't show who needs scaffolding. Food is Georgia's largest manufacturing "
        "employer (74,165 jobs), but the filing does not name it as a main buyer. A single food "
        "plant can still need scaffolding; it is just not where to start."
    )

st.subheader("Step 2. Does the work repeat?")
st.write(
    "One sale should lead to repeat use. The same filing puts about 85% of industrial scaffolding "
    "in maintenance and planned shutdowns, with major shutdowns typically every one to four years."
)
tiers = pd.DataFrame([
    {"Tier": "A: repeats", "Industry": "Pulp and paper, power, chemicals", "Why": "Boilers, reactors and towers that are serviced in planned shutdowns", "What we do": "Rank and call"},
    {"Tier": "B: construction only", "Industry": "Electric vehicles and batteries, data centers", "Why": "Georgia's building boom needs scaffolding, but the need ends when the site opens", "What we do": "Watch, don't rank"},
    {"Tier": "C: out", "Industry": "Solar manufacturing, car assembly, aerospace", "Why": "Assembly lines or specialised docks: little scaffolding between builds", "What we do": "Leave out"},
]).set_index("Tier")
st.table(tiers)
st.caption(
    "Tier A comes from the filing. Tiers B and C are my judgment about industries that are large or "
    "growing in Georgia. The data-center boom also helps Tier A: coal plants are "
    "[staying open longer](https://www.atlantanewsfirst.com/2026/10/08/coal-plant-that-was-set-close-now-powers-georgias-data-center-growth/?outputType=amp) "
    "to supply it."
)

st.write("Steps 3 and 4, the sites themselves, are on the next page.")

st.info(
    "**Independent work.** Nyriom is fictional, and every fact comes from a cited public source. This work did not use any confidential information from any current or past employer, and is not tied to any robot maker.",
    icon=":material/verified:",
)

footer()
