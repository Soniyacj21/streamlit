import streamlit as st
st.title("PRIME NUMBER")
num=st.text_input("Enter number ")
btn=st.button("Check")
if btn:
   num=int(num)
   if num>1:
    
      for n in range(2,num):
         if num%n==0:
            st.error(f"{num} is not prime")
            break
      else:          
            st.success(f"{num} is prime")


