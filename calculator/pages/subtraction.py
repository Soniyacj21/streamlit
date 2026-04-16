import streamlit as st
st.title("Subtraction")
num1= st.text_input("Enter number 1")
num2= st.text_input("Enter number 2")
btn=st.button("Subtract")
if btn:
    result=int(num1)-int(num2)
    st.write(f"Difference   {num1} -{num2} = {result} ")