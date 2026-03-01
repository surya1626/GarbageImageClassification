import streamlit as st


st.set_page_config(page_title="RecycleVision", page_icon="♻️", layout="wide")


st.sidebar.title("RecycleVision - Garbage Image Classification")


if st.sidebar.button("🔄 Hard Refresh"):
    st.cache_data.clear()
    st.cache_resource.clear()
    st.rerun()

pages = {
    "intro": "🏠 Introduction",
    "prediction": "♻️Prediction",
    "creator": "👨🏻‍💻About Creator"
}

page = st.sidebar.radio(
    "Go to",
    options=list(pages.keys()),
    format_func=lambda x: pages[x]
)

if page == "intro":
    import Paging.Intro as index
    index.app()

elif page == "prediction":
    import Paging.prediction as prediction
    prediction.app()

elif page == "creator":
    import Paging.creator as creator
    creator.app()
