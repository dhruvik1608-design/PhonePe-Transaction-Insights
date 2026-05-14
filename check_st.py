import streamlit as st
if hasattr(st, "html"):
    print("st.html is available")
else:
    print("st.html is NOT available")
