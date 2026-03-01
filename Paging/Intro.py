import streamlit as st

def app():

    st.markdown("""
    ### ♻️ Welcome to **Garbage Image Classification System**

    This application is an intelligent  tool designed to 
    **automatically classify waste materials** using deep learning.

    By analyzing uploaded images of garbage items, the system can identify 
    categories such as **plastic, paper, metal, glass, cardboard, and organic waste**.

    The goal is to support:

    - 🌍 **Smart waste segregation**
    - ♻️ **Efficient recycling management**
    - 🏭 **Environmental sustainability initiatives**

    The model is built using **Convolutional Neural Networks (CNNs)** 
    and trained on labeled waste image datasets to accurately recognize 
    material types based on visual patterns.

    Upload an image to see AI in action! 🚀
    """)