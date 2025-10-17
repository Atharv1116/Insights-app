# src/visuals.py

import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Plotting Age Distribution
def plot_age_distribution(df):
    plt.figure(figsize=(8, 5))
    sns.histplot(df['Age'], bins=20, kde=True, color='skyblue')
    plt.title('Age Distribution')
    plt.xlabel('Age')
    plt.ylabel('Count')
    st.pyplot(plt)

# 2. Plotting Salary Distribution
def plot_salary_distribution(df):
    plt.figure(figsize=(8, 5))
    sns.histplot(df['EstimatedSalary'], bins=20, kde=True, color='pink')
    plt.title('Salary Distribution')
    plt.xlabel('Estimated Salary')
    plt.ylabel('Count')
    st.pyplot(plt)
    plt.close()


# 3. Gender vs Purchase Count
def plot_gender_purchase(df):
    gender_purchase = df.groupby('Gender')['Purchased'].sum().reset_index()
    plt.figure(figsize=(6, 4))
    sns.barplot(x='Gender', y='Purchased', data=gender_purchase, palette='Set2')
    plt.title('Gender vs Purchased')
    st.pyplot(plt)
    plt.close()


# 4. Correlation Heatmap
def corr_heatmap(df):
    numeric_df = df.select_dtypes(include=['int64', 'float64']) 

    plt.figure(figsize=(8, 6))
    sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm', linewidths=0.5)
    plt.title('Correlation Heatmap')
    st.pyplot(plt)
    plt.close()


# 5. Plot Age vs Purchase
def plot_age_purchase(df):
    plt.figure(figsize=(8, 5))
    sns.boxplot(x='Purchased', y='Age', data=df, palette='pastel')
    plt.title('Age vs Purchase')
    st.pyplot(plt)
    plt.close()


# 6. Plot Salary vs Purchase
def plot_salary_purchase(df):
    plt.figure(figsize=(8, 5))
    sns.boxplot(x='Purchased', y='EstimatedSalary', data=df, palette='muted')
    plt.title('Salary vs Purchase')
    st.pyplot(plt)
    plt.close()
