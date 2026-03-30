import streamlit as st

st.set_page_config(page_title="My Streamlit App", page_icon="🚀")

st.title("Hello, Streamlit! 🚀")
st.write("Welcome to my deployed Streamlit app.")

name = st.text_input("Enter your name:")
if name:
    st.success(f"Hello, {name}!")

if st.button("Click Me"):
    st.balloons()