import streamlit as st

st.title("Career Counselling Flow (Test)")

choice1 = st.selectbox("Choose your interest:",
                       ["--Select--", "Science", "Arts", "Commerce"])

if choice1 == "Science":
    choice2 = st.selectbox("Options for Science:",
                           ["--Select--", "Engineer", "Medical", "Other"])

elif choice1 == "Arts":
    choice2 = st.selectbox("Options for Arts:",
                           ["--Select--", "Geography", "History", "Other"])

elif choice1 == "Commerce":
    choice2 = st.selectbox("Options for Commerce:",
                           ["--Select--", "CA", "ICWA", "BCom"])