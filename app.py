import streamlit as st

st.set_page_config(
    page_title="The Retail Stock Shop",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded"
)

store_page = st.Page(
    "pages/0_The_Store.py",
    title="The Store",
    icon="🛍️",
    default=True
)

fitting_room_page = st.Page(
    "pages/1_The_Fitting_Room.py",
    title="The Fitting Room",
    icon="🪞"
)

navigation = st.navigation([store_page, fitting_room_page])
navigation.run()
