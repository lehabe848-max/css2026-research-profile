import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Research Profile: Data Visualization in Bike Sharing")

st.header("Importance of Data Visualization")
st.write("""
Data visualization is essential for analysts and scientists.
It helps interpret data, identify trends, and drive decision-making.
""")

# Example dataset (replace with your own)
df = pd.DataFrame({
    "Date": pd.date_range("2021-01-01", periods=10, freq="D"),
    "RentedBikeCount": [120, 150, 180, 200, 170, 160, 190, 210, 220, 230],
    "Temperature": [2, 3, 5, 7, 6, 5, 8, 9, 10, 11],
    "Season": ["Winter"]*5 + ["Spring"]*5
})

# Line plot
st.subheader("Bike Rentals Over Time")
fig_line = px.line(df, x="Date", y="RentedBikeCount", title="Hourly Rentals")
st.plotly_chart(fig_line)

# Scatter plot
st.subheader("Temperature vs Rentals")
fig_scatter = px.scatter(df, x="Temperature", y="RentedBikeCount", title="Rentals vs Temperature")
st.plotly_chart(fig_scatter)

# Bar plot
st.subheader("Average Rentals by Season")
fig_bar = px.bar(df.groupby("Season")["RentedBikeCount"].mean().reset_index(),
                 x="Season", y="RentedBikeCount", title="Seasonal Rentals")
st.plotly_chart(fig_bar)

