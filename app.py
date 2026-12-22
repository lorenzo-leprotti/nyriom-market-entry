import streamlit as st

st.set_page_config(
    page_title="Nyriom | Georgia Market Entry",
    layout="wide",
    initial_sidebar_state="expanded",
)

pg = st.navigation([
    st.Page("views/case.py", title="1. The case", default=True),
    st.Page("views/targets.py", title="2. Targets", url_path="targets"),
    st.Page("views/gtm.py", title="3. GTM strategy", url_path="go-to-market"),
])
pg.run()
