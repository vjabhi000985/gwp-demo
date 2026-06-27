# Install the streamlit package -> pip install streamlit

# To execute streamlit files, we have to use, the following command:
# `streamlit run frontend.py` 

import streamlit as st 

# We want these features

# Title
st.title("🫠 Intern's Hub 🫠")

# Text 
st.write("Welcome to my streamlit app!")

# Name input
name = st.text_input("Enter your name: ")

# Age Slider
age = st.slider("Select your age:",18,80,20)

# Checkbox
if st.checkbox("Show message"):
  st.info("You checked the box!")

# Dropdown
languages = st.selectbox("Choose a language", ["English", "Hindi", "Maithali", "Punjabi"])

# Submit Button
if st.button("Submit"):
  st.success(f"Hello, {name.title()}! 👋")
  st.warning(f"{name.title()} are {age} years old.")
  st.error(f"You know {languages}.")

# files -> requirements.txt -> (all the packages, or modules we used, we have to write it down)