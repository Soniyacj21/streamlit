import streamlit as st
st.title("Subtraction")
num1= st.text_input("Enter number 1")
num2= st.text_input("Enter number 2")
btn=st.button("Product")
if btn:
    result=int(num1)*int(num2)
    st.write(f"Difference   {num1} * a{num2} = {result} ")