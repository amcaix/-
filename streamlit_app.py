import streamlit as st

st.set_page_config(
    page_title="My Streamlit App",
    page_icon="🎈",
)

st.title("🎈 My new app", help="Welcome to your new Streamlit app!")

st.write(
    "Let's start building! For help and inspiration, head over to our documentation:"
)

st.link_button(
    "Go to Streamlit Docs",
    "https://docs.streamlit.io/",
    help="Open Streamlit documentation in a new tab",
)
