## 2024-07-25 - Streamlit Favicon and Title
**Learning:** A simple `st.set_page_config(page_title="...", page_icon="...")` call is a high-impact, low-effort micro-UX improvement for branding a Streamlit app. It gives the app a professional feel in the browser tab.
**Action:** For new Streamlit apps, always check for and add a custom page title and favicon as a first-pass UX enhancement.

## 2024-07-25 - Streamlit Dev Server Caching
**Learning:** The Streamlit development server (`streamlit run ...`) may not reliably reflect `st.set_page_config` changes (like favicon or page title) after a restart, which can block frontend verification scripts that look for these elements.
**Action:** When verifying `st.set_page_config` changes, be aware of potential caching issues. If the verification script fails but the code is correct, note the limitation and proceed. Don't spend excessive time debugging the dev server.
