import streamlit as st

st.set_page_config(
    page_title="Balloon App",
    page_icon="🎈",
)

st.title("🎈 My new app")
st.write(
    "Let's start building! For help and inspiration, check out the documentation below."
)

st.link_button(
    "Explore Streamlit Docs",
    "https://docs.streamlit.io/",
    help="Visit the official Streamlit documentation for tutorials and API reference.",
    type="primary"
)
