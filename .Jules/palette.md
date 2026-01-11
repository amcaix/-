## 2024-08-05 - `st.set_page_config` for Better Browser Context
**Learning:** A simple `st.set_page_config()` call to set a `page_title` and `page_icon` provides immediate professional polish. It gives the app a clear identity in browser tabs and history, which is a small but significant UX win. It's also an accessibility improvement, as it provides a descriptive title for screen readers, helping users orient themselves.
**Action:** For any new Streamlit app, my first step will be to check for and add `st.set_page_config()` if it's missing.
