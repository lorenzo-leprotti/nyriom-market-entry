"""Shared data loading and scoring for the market-entry app."""

import pandas as pd
import streamlit as st

TIER_COLORS = {
    "A": [26, 54, 93, 220],     # deep navy
    "B": [230, 140, 0, 235],    # amber
}
TIER_RADIUS = {"A": 9000, "B": 9000}

FIT_FACTORS = {
    "fit_size": "Size",
    "fit_height": "Working height",
    "fit_congestion": "Site congestion",
    "fit_wind": "Wind exposure",
}
DEFAULT_WEIGHTS = {"fit_size": 40, "fit_height": 20, "fit_congestion": 25, "fit_wind": 15}

DISCLAIMER = (
    "Portfolio demonstration. Nyriom is a fictional company. This is independent work, built "
    "only from public sources cited throughout; it uses no confidential information from any "
    "current or past employer and is not affiliated with any robot maker. Sites, owners and "
    "contractors are real and referenced for realism; no relationship with any of them is implied."
)


@st.cache_data
def load_sites() -> pd.DataFrame:
    df = pd.read_csv("data/sites.csv")
    df["color"] = df["tier"].map(TIER_COLORS)
    df["radius"] = df["tier"].map(TIER_RADIUS)
    return df


def fit_scores(df: pd.DataFrame, weights: dict) -> pd.DataFrame:
    """Weighted fit score (0-100) for Tier A sites. Each factor is scored 1-3."""
    tier_a = df[df["tier"] == "A"].copy()
    total = sum(weights.values()) or 1
    score = sum(weights[c] * (tier_a[c] - 1) / 2 for c in FIT_FACTORS)
    tier_a["fit_score"] = (score / total * 100).round(0).astype(int)
    # Size is a sourced proxy (capacity for power plants, workforce for mills,
    # emissions for chemical plants), scored 1-3, so "rank by size" ranks on that score and ties share a rank.
    tier_a["size_rank"] = tier_a["fit_size"].rank(ascending=False, method="min").astype(int)
    tier_a = tier_a.sort_values(["fit_score", "fit_size", "site_name"], ascending=[False, False, True])
    tier_a["fit_rank"] = tier_a["fit_score"].rank(ascending=False, method="min").astype(int)
    return tier_a


def footer() -> None:
    st.divider()
    st.caption(DISCLAIMER)
    st.caption("Lorenzo Leprotti · Built with Streamlit, pandas and pydeck")


def _domain(url: str) -> str:
    from urllib.parse import urlparse

    netloc = urlparse(url).netloc
    return netloc[4:] if netloc.startswith("www.") else netloc


def appendix() -> None:
    """Collapsed appendix: how it was built, checks, limitations, sources."""
    st.divider()
    with st.expander("Appendix: how this was built and sourced"):
        st.markdown("**How it was built**")
        st.markdown(
            "1. A written spec first: purpose, audience, what was out of scope.\n"
            "2. Research with Perplexity deep research and Claude, each checked against the other.\n"
            "3. Sites scored and ranked, then a verification pass on every fact.\n"
            "4. Built as a Streamlit app in Claude Code, with the data in a plain CSV."
        )
        st.markdown("**How facts were checked**")
        st.markdown(
            "- No source, no row: every site carries a public source, with its date or the month it was read.\n"
            "- Closed or inactive sites removed.\n"
            "- Map coordinates corrected against authoritative records."
        )
        st.markdown("**Limitations**")
        st.markdown(
            "- The buyer model comes from a scaffolding company's public filing, not from any vendor's sales data.\n"
            "- Size comes from public figures (capacity for power plants, "
            "workforce for mills, reported emissions for chemical plants). "
            "Height, congestion and wind are estimated from asset type and location, not site visits.\n"
            "- Site status is a snapshot and will drift."
        )
        st.markdown("**Sources**")
        df = load_sites()
        rows = ["| Site | Source | Date | Size source | Confidence |", "| --- | --- | --- | --- | --- |"]
        for _, r in df.iterrows():
            size_url = r["size_source_url"]
            size = f"[{_domain(size_url)}]({size_url})" if isinstance(size_url, str) else "—"
            rows.append(
                f"| {r['site_name']} | [{_domain(r['source_url'])}]({r['source_url']}) "
                f"| {r['source_date']} | {size} | {r['confidence']} |"
            )
        st.markdown("\n".join(rows))
