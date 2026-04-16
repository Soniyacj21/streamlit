import streamlit as st
st.title("Leap Year")
year=st.text_input("Enter year")
btn=st.button("check")
if btn:
    year=int(year)
    if (year%100==0 and year%400==0) or( year%100!=0 and year%4==0):
        st.success(f"{year} is leap year")
    else:
        st.error(f"{year} not leap year")