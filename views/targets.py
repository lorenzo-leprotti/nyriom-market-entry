import altair as alt
import pandas as pd
import pydeck as pdk
import streamlit as st

from lib import DEFAULT_WEIGHTS, FIT_FACTORS, fit_scores, footer, load_sites

df = load_sites()

st.title("Targets")
st.caption("Steps 3 and 4: which sites are big enough, and which ones to call first")
st.divider()

# ── STEP 3 ───────────────────────────────────────────────────────────────────
st.header("Step 3. Is the site big enough?")
st.write(
    "Bigger sites move more scaffolding. No single number fits every industry, so each one uses "
    "the public figure that says most about its size."
)
minimums = pd.DataFrame([
    {"Industry": "Power plants", "Minimum": "1,000 MW", "Why this figure": "Capacity is published for every plant", "Sites that pass": 8},
    {"Industry": "Pulp and paper mills", "Minimum": "500 employees", "Why this figure": "Staff numbers are public for most mills", "Sites that pass": 7},
    {"Industry": "Chemical plants", "Minimum": "25,000 tonnes of CO2e a year", "Why this figure": "Emissions reflect boilers, furnaces and reactors; headcount doesn't. It is also the level at which plants generally must report to the EPA", "Sites that pass": 5},
    {"Industry": "Tier B construction", "Minimum": "$1B, still being built", "Why this figure": "Investment is public for most large builds", "Sites that pass": 8},
]).set_index("Industry")
st.table(minimums)
st.caption(
    "The minimums are my judgment, except the EPA one. Sources: "
    "[EIA, 2024](https://www.eia.gov/electricity/state/georgia/state_tables.php) for power, "
    "[EPA Greenhouse Gas Reporting Program, 2023](https://ghgdata.epa.gov/flight/) for chemicals, "
    "owners and local authorities for mills. One exception: Port Wentworth publishes no staff "
    "number, so it was let in because its emissions are within the range of the other six mills."
)
with st.expander("Sites checked and left out"):
    left = pd.read_csv("docs/research/sites-left-out.csv")
    left = left[["site", "industry", "size_figure", "why_it_is_out", "source"]]
    st.dataframe(
        left, hide_index=True, width="stretch",
        column_config={
            "site": "Site", "industry": "Industry", "size_figure": "Size", "why_it_is_out": "Why it is out",
            "source": st.column_config.LinkColumn("Source", display_text="Open"),
        },
    )

# ── MAP ──────────────────────────────────────────────────────────────────────
st.subheader("The 28 sites")
st.write("Navy sites have repeating maintenance and are the pipeline. Amber sites need scaffolding only while they are being built. Status as of December 2026.")

col_legend, col_map = st.columns([1, 5])
with col_legend:
    st.markdown("<span style='color:#1A365D'>●</span> **Tier A** (navy)", unsafe_allow_html=True)
    st.caption("20 paper mills, power plants and chemical plants. The pipeline.")
    st.markdown("<span style='color:#E68C00'>●</span> **Tier B** (amber)", unsafe_allow_html=True)
    st.caption("8 electric-vehicle and data-center sites. Short-term only.")
    st.caption("Hover a pin for detail.")

with col_map:
    layer = pdk.Layer(
        "ScatterplotLayer",
        data=df,
        get_position=["longitude", "latitude"],
        get_fill_color="color",
        get_radius="radius",
        radius_min_pixels=7,
        stroked=True,
        get_line_color=[255, 255, 255],
        line_width_min_pixels=1,
        radius_max_pixels=22,
        pickable=True,
        auto_highlight=True,
    )
    tooltip = {
        "html": (
            "<div style='font-size:13px;line-height:1.6'>"
            "<b style='font-size:15px'>{site_name}</b><br>"
            "<span style='color:#aaa'>Owner: </span>{owner_company}<br>"
            "<span style='color:#aaa'>Sector: </span>{industry}<br>"
            "<span style='color:#aaa'>Size: </span>{size_basis}<br>"
            "<span style='color:#aaa'>Maintenance cycle: </span>{turnaround_frequency}<br>"
            "<span style='color:#aaa'>Status, Dec 2026: </span>{status_dec_2026}"
            "</div>"
        ),
        "style": {"backgroundColor": "#111111", "color": "#E5E5E5", "padding": "12px",
                  "borderRadius": "6px", "maxWidth": "380px"},
    }
    st.pydeck_chart(
        pdk.Deck(
            layers=[layer],
            initial_view_state=pdk.ViewState(latitude=32.7, longitude=-83.3, zoom=6.1),
            tooltip=tooltip,
            map_style="https://basemaps.cartocdn.com/gl/positron-gl-style/style.json",
        ),
        height=520,
    )

# ── FIT SCORE ────────────────────────────────────────────────────────────────
st.header("Step 4. Where does the robot win?")

st.write(
    "Size decides whether a site is worth it, so it weighs most. Height, tight space and wind are "
    "where the robot beats a crane, so they decide which big site comes first. The weights are "
    "my judgment: move them and see if the ranking holds."
)

wcols = st.columns(4)
weights = {}
for col, (key, label) in zip(wcols, FIT_FACTORS.items()):
    weights[key] = col.slider(label, 0, 50, DEFAULT_WEIGHTS[key], step=5, help="Weight in the score")

scored = fit_scores(df, weights)

chart = (
    alt.Chart(scored)
    .mark_bar(color="#1A365D")
    .encode(
        x=alt.X("fit_score:Q", title="Fit score (0-100)", scale=alt.Scale(domain=[0, 100])),
        y=alt.Y("site_name:N", sort="-x", title=None, axis=alt.Axis(labelLimit=320)),
        tooltip=[
            alt.Tooltip("site_name:N", title="Site"),
            alt.Tooltip("fit_score:Q", title="Fit score"),
            alt.Tooltip("size_basis:N", title="Size basis"),
            alt.Tooltip("fit_rationale:N", title="Why"),
        ],
    )
    .properties(height=560)
)
st.altair_chart(chart, width="stretch")

table = scored[["fit_rank", "size_rank", "site_name", "fit_size", "fit_height",
                "fit_congestion", "fit_wind", "fit_score"]].copy()
table.columns = ["Fit rank", "Rank by size", "Site", "Size", "Height", "Congestion",
                 "Wind", "Score"]
st.dataframe(table, hide_index=True, width="stretch")

moved = scored[scored["fit_rank"] < scored["size_rank"]]
if not moved.empty:
    names = ", ".join(moved["site_name"].str.split("(").str[0].str.strip().tolist())
    st.info(f"Ranked higher by fit than by size alone with these weights: {names}.")

with st.expander("How each factor is scored"):
    st.markdown(
        "Each factor is scored 1 to 3 and the weighted average is scaled to 0-100. **Size** "
        "comes from a public figure: net summer capacity from the EIA (2024) for power plants, "
        "the workforce published by owners, local authorities or local news for mills, and "
        "emissions reported to the EPA (2023) for chemical plants. Rank by size uses that score, so sites with the same score share a rank. "
        "**Height, congestion and wind are estimates from asset type and location**, not "
        "measurements. The rule for each is below; the size figure and the reasoning show on "
        "hover in the chart."
    )
    rules = pd.DataFrame([
        {"Factor": "Size", "3": "Power: ≥ 3,000 MW. Mills: ≥ 900 employees. Chemicals: ≥ 500,000 t CO2e", "2": "Power: 1,500-3,000 MW. Mills: 500-900 employees. Chemicals: 100,000-500,000 t", "1": "Power: < 1,500 MW. Mills: < 500 employees. Chemicals: < 100,000 t"},
        {"Factor": "Working height", "3": "Utility boilers, nuclear buildings, kraft recovery boilers, fertilizer towers", "2": "Tissue machine halls, heat-recovery steam generators, mid-size chemical units", "1": "Low-rise process units"},
        {"Factor": "Site congestion", "3": "Dense brownfield mill or restricted nuclear zones", "2": "Spacious site, congested boiler houses or process units", "1": "Open site, easy crane access"},
        {"Factor": "Wind exposure", "3": "On the coast", "2": "Near the coast", "1": "Inland"},
    ])
    st.table(rules.set_index("Factor"))
    st.caption(
        "Size sources: [EIA Georgia electricity profile, table 2A](https://www.eia.gov/electricity/state/georgia/state_tables.php) "
        "for the power plants; [Georgia-Pacific](https://www.gp.com/mill-sites/savannah-river-mill-rincon-georgia/savannah-river-mill-about), "
        "[Clearwater Paper](https://s24.q4cdn.com/913789668/files/doc_downloads/our-locations/2024/Augusta-Fact-Sheet_December-2024.pdf) "
        "and the [Golden Isles Development Authority](https://goldenislesdev.com/georgia-pacific-brunswick-cellulose-2024-international-business-of-the-year-wtc-savannah/) "
        "for three of the mills. Every site's size source is in the "
        "appendix on the GTM strategy page."
    )
    st.caption(
        "Why wind matters: mobile cranes must stop lifting above the manufacturer's wind "
        "limit, typically around 20 to 30 mph, so exposed sites lose crane hours a hoist "
        "inside the scaffold does not."
    )

with st.expander("Status of each site"):
    notes = df[["site_name", "status_dec_2026", "status_note"]].copy()
    notes.columns = ["Site", "Status", "Note"]
    st.table(notes.set_index("Site"))

footer()
