import streamlit as st

if "count" not in st.session_state:
    st.session_state.count = 0

if st.button("+"):
    st.session_state.count += 1

st.session_state.count
