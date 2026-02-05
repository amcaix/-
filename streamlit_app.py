import streamlit as st

st.set_page_config(
    page_title="My New App",
    page_icon="🎈",
)

st.title(
    "🎈 My new app",
    help="Welcome to your new Streamlit app! This is the starting point for your project.",
)
st.write("Let's start building! For help and inspiration, check out our documentation.")

st.link_button(
    "Open Streamlit Docs",
    "https://docs.streamlit.io/",
    help="Navigate to the official Streamlit documentation for tutorials and references.",
    type="primary",
)
