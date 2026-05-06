import streamlit as st

# streamlit ui
st.title("Power Calculator")
st.write("Enter a number to cal its swuare, cube, fifth power.")

# user input
n=st.number_input("Enter an Integer", value=1, step=1)

# cal the results
square= n**2
cube= n**3
fifth_power= n**5

# display the results

st.write(f"Square of {n} is: {square}")
st.write(f"Cube of {n} is: {cube}")
st.write(f"5th power of {n} is: {fifth_power}")