import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Title of project
st.title("Mini project on employee")

# READING DATA
df = pd.read_csv("clean_data.csv")

# SHOWDATA
st.subheader("Employee Data")
st.dataframe(df)

# average salary
avg_salary = df["Salary"].mean()
st.write("Average Salary:", avg_salary)

# sSalary bar chart
st.subheader("Salary by Employee")

plt.bar(df["Name"], df ["Salary"])
plt.xlabel("Name")
plt.ylabel("Salary")
st.pyplot(plt)
