import streamlit as st

st.set_page_config(
    page_title="My Streamlit App",
    page_icon="🎈",
)

st.title("🎈 My new app")
st.write(
    "Let's start building! For help and inspiration, check out our documentation:"
)
st.link_button(
    "Open Streamlit Docs",
    "https://docs.streamlit.io/",
    type="primary",
    help="Explore the official Streamlit documentation for more tips and tricks.",
)
