import streamlit as st
st.title("Addition")
num1= st.text_input("Enter Numer 1 ")
num2= st.text_input("Enter Numer 2 ")
btn=st.button("Add")
if btn:
    result=int(num1)+int(num2)
    st.write(f"Addition result {num1} + {num2} = {result}")