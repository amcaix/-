## 2025-05-14 - Streamlit Page Configuration
**Learning:** In Streamlit applications, the browser tab title and favicon are set via `st.set_page_config`. This function MUST be the first Streamlit command called in the script to avoid errors.
**Action:** Always place `st.set_page_config` at the very top of the main Streamlit script, immediately after imports.
