import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from src.visuals import (
    plot_age_distribution, 
    plot_salary_distribution, 
    plot_gender_purchase,
    corr_heatmap, 
    plot_age_purchase, 
    plot_salary_purchase
)



# Set the page config
st.set_page_config(page_title="Insights Application", layout="wide")

# Load CSV function
def load_data(file):
    return pd.read_csv(file)

# Handle missing values (drop NaN values)
def clean_data(df):
    return df.dropna()

# Sidebar to upload CSV file
csv_file = st.sidebar.file_uploader("Upload CSV", type="csv")
if csv_file is not None:
    df = load_data(csv_file)
    df_cleaned = clean_data(df)  # Clean the data

    # Show Data Preview
    st.subheader("Data Preview")
    st.dataframe(df.head())  # Display the first 5 rows of the data

    # EDA - Summary Statistics
    st.subheader("Summary Statistics")
    st.write(df.describe())  # Display basic statistics

    # Select which visualization to display
    st.sidebar.subheader("Select a Visualization")
    chart_type = st.sidebar.selectbox("Choose an Insight", 
                                      ["Age Distribution", "Salary Distribution", "Gender vs Purchase","Age vs Purchase",
                                        "Salary vs Purchase", "Correlation Heatmap" ])

    # Display selected visualization
    if chart_type == "Age Distribution":
        plot_age_distribution(df_cleaned)
    elif chart_type == "Salary Distribution":
        plot_salary_distribution(df_cleaned)
    elif chart_type == "Gender vs Purchase":
        plot_gender_purchase(df_cleaned)
    elif chart_type == "Age vs Purchase":
        plot_age_purchase(df_cleaned)
    elif chart_type == "Salary vs Purchase":
        plot_salary_purchase(df_cleaned)
    elif chart_type == "Correlation Heatmap":
        corr_heatmap(df_cleaned)
