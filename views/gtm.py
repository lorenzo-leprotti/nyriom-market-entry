import pandas as pd
import streamlit as st

from lib import appendix, footer

ARROW = "<div style='text-align:center;font-size:1.6rem;color:#8A94A6;line-height:1'>→</div>"

st.title("GTM strategy")
st.caption("Who buys, where to start, and how a target becomes a pilot")
st.divider()

# ── BUYERS ───────────────────────────────────────────────────────────────────
SEC_1998 = "https://www.sec.gov/Archives/edgar/data/0001062742/000095013698001324/0000950136-98-001324.txt"

st.header("Who decides")
st.write(
    "The same scaffolding filing used on The case page also shows how the work is bought. "
    "Two parties are involved: the plant owner, who pays for the outage, and the scaffolding "
    "contractor, who does the work."
)

c1, a1, c2 = st.columns([3, 0.4, 3])
with c1:
    with st.container(border=True, height="stretch"):
        st.caption("PLANT OWNER · APPROVES")
        st.markdown("**Cares about speed and safety**")
        st.write(
            "A full shutdown can cost a plant up to \\$1 million in revenue a day, and contractor "
            "accidents count against the plant's own safety record."
        )
        st.caption("Georgia Power / Southern Company · Georgia-Pacific · Clearwater Paper")
with a1:
    with st.container(height="stretch", vertical_alignment="center"):
        st.markdown(ARROW, unsafe_allow_html=True)
with c2:
    with st.container(border=True, height="stretch"):
        st.caption("CONTRACTOR · DEPLOYS")
        st.markdown("**Holds the site**")
        st.write(
            "Maintenance runs on one- to five-year contracts, and the contractor that holds one "
            "usually wins the shutdown work too. The business is mostly labour, and labour is "
            "hard to find."
        )
        st.caption("BrandSafway · Apache Industrial Services")

st.markdown(
    "**What follows, in my reading.** Start with the owner, because speed and safety are its "
    "problems and it chooses the contractor. Bring in the contractor that already holds the "
    "site, because it will run the robot. The catch: a contractor that earns on labour may see "
    "a labour-saving tool as lost hours. The labour shortage works the other way."
)
st.caption(
    f"Facts: Brand Scaffold Services' [1998 filing]({SEC_1998}), a predecessor of BrandSafway. "
    "The order of approach and the catch are my judgment."
)

st.divider()

# ── FIRST MOVE ───────────────────────────────────────────────────────────────
st.header("The first move")
c1, c2 = st.columns(2)
with c1:
    with st.container(border=True, height="stretch"):
        st.caption("FLAGSHIP")
        st.markdown("**Georgia-Pacific's Brunswick cellulose mill**")
        st.write(
            "A regular maintenance outage with 1,200+ contract workers in April 2026, and a top fit "
            "score: tall equipment, a dense site, on the coast. Its owner is in Atlanta, so a win "
            "can carry to its other Georgia mill. Any 2027 outage is likely already planned (no "
            "date announced yet), so the real window is late 2027 or 2028."
        )
with c2:
    with st.container(border=True, height="stretch"):
        st.caption("FASTEST PATH")
        st.markdown("**Clearwater Paper's Augusta mill**")
        st.write(
            "Equipment failures in autumn 2026, a maintenance outage in January 2027 and more "
            "downtime likely in mid-2027. A new owner under pressure to get output back up "
            "is a live need, and the mid-2027 downtime is the window to aim for."
        )

st.divider()

# ── PIPELINE ─────────────────────────────────────────────────────────────────
st.header("From target to pilot")
st.write(
    "Three phases, each built on what this case already shows: the targets come from the "
    "screen, the timing from public outage news, and the gates from what owners care about."
)

phases = [
    ("FIND", "Who, when and whom to call", [
        ("Target accounts", "The 20 ranked sites, starting with the two in The first move."),
        ("Timing signals", "Public news that opens a window: outages, failures, new "
         "investment. Augusta's came from quarterly results."),
        ("The people", "The outage lead who uses it, the operations head who pays, and "
         "safety and procurement, who can stop it."),
    ]),
    ("ENGAGE", "Earn a site walk", [
        ("Two ways in", "Introductions at the conferences below, and direct outreach timed "
         "to a signal."),
        ("One record", "Accounts, people, signals and every touch kept in one CRM."),
        ("Site walk", "Find the real need (a planned outage, a repair, a permanent "
         "setup) before proposing."),
    ]),
    ("CLOSE", "Pass the gates, then grow", [
        ("Demo", "On a scope that matches the need, timed to an outage."),
        ("Safety and procurement", "Every new tool on site needs both to say yes."),
        ("Pilot, then expand", "Measure one job, then add crews, the owner's sister sites "
         "and the contractor's other customers."),
    ]),
]
cols = st.columns([3, 0.3, 3, 0.3, 3])
for i, (label, goal, items) in enumerate(phases):
    with cols[i * 2]:
        with st.container(border=True, height="stretch"):
            st.caption(label)
            st.markdown(f"**{goal}**")
            for n, (title, text) in enumerate(items, start=i * 3 + 1):
                st.markdown(f"{n}. **{title}**  \n<small>{text}</small>", unsafe_allow_html=True)
    if i < 2:
        with cols[i * 2 + 1]:
            with st.container(height="stretch", vertical_alignment="center"):
                st.markdown(ARROW, unsafe_allow_html=True)

st.subheader("Where the relationships start")
st.write("Conferences in 2027 where the people on the target list gather.")
events = pd.DataFrame([
    {"Event": "POWERGEN International", "When": "Jan 18-21", "Where": "Salt Lake City", "Who": "Power plant operations and maintenance"},
    {"Event": "TAPPICon", "When": "Apr 24-28", "Where": "Indianapolis", "Who": "Pulp and paper mill maintenance and engineering"},
    {"Event": "ANS Annual Conference", "When": "Jun 13-16", "Where": "Lake Buena Vista, FL", "Who": "Nuclear"},
    {"Event": "GFA Annual Conference", "When": "Jul 23-25", "Where": "Jekyll Island, GA", "Who": "Georgia forestry and mill managers"},
    {"Event": "SAIA Convention & Exposition", "When": "Aug 9-12", "Where": "Tampa, FL", "Who": "Scaffolding contractors"},
    {"Event": "NECX (Nuclear Energy Conference & Expo)", "When": "Aug 30-Sep 2", "Where": "New Orleans", "Who": "Nuclear plant operations and outages"},
]).set_index("Event")
st.table(events)

appendix()
footer()
