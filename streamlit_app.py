import streamlit as st

st.title("🎈 My new app")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)

if st.button("Celebrate your new app! 🎊", help="Click this button to see a celebration!"):
    st.balloons()
    st.toast("Yay! You're ready to build something awesome!", icon="🚀")
