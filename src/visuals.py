import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns

# Utility function to detect column by keyword
def find_column(df, keywords):
    for col in df.columns:
        for key in keywords:
            if key.lower() in col.lower():
                return col
    return None


def plot_age_distribution(df):
    age_col = find_column(df, ["age", "years", "customer_age"])
    if age_col is None:
        st.error("No column related to 'Age' found in the dataset.")
        st.write("Available columns:", list(df.columns))
        return
    st.subheader(f"Age Distribution ({age_col})")
    plt.figure(figsize=(8, 4))
    sns.histplot(df[age_col], bins=20, kde=True, color='skyblue')
    plt.xlabel(age_col)
    plt.ylabel("Count")
    st.pyplot(plt.gcf())
    plt.clf()


def plot_salary_distribution(df):
    salary_col = find_column(df, ["salary", "income", "wage", "earning", "pay"])
    if salary_col is None:
        st.error("No column related to 'Salary' found in the dataset.")
        st.write("Available columns:", list(df.columns))
        return
    st.subheader(f"Salary Distribution ({salary_col})")
    plt.figure(figsize=(8, 4))
    sns.histplot(df[salary_col], bins=20, kde=True, color='lightgreen')
    plt.xlabel(salary_col)
    plt.ylabel("Count")
    st.pyplot(plt.gcf())
    plt.clf()


def plot_gender_purchase(df):
    gender_col = find_column(df, ["gender", "sex"])
    purchase_col = find_column(df, ["purchase", "spend", "amount", "price", "sales", "total"])
    if gender_col is None or purchase_col is None:
        st.error("No columns related to 'Gender' or 'Purchase' found.")
        st.write("Available columns:", list(df.columns))
        return
    st.subheader(f"{gender_col} vs {purchase_col}")
    plt.figure(figsize=(6, 4))
    sns.barplot(x=gender_col, y=purchase_col, data=df, estimator=sum, ci=None, palette="pastel")
    plt.xlabel(gender_col)
    plt.ylabel(purchase_col)
    st.pyplot(plt.gcf())
    plt.clf()


def plot_age_purchase(df):
    age_col = find_column(df, ["age", "years", "customer_age"])
    purchase_col = find_column(df, ["purchase", "spend", "amount", "price", "sales", "total"])
    if age_col is None or purchase_col is None:
        st.error("No columns related to 'Age' or 'Purchase' found.")
        st.write("Available columns:", list(df.columns))
        return
    st.subheader(f"{age_col} vs {purchase_col}")
    plt.figure(figsize=(8, 4))
    sns.scatterplot(x=age_col, y=purchase_col, data=df, alpha=0.6, color='coral')
    plt.xlabel(age_col)
    plt.ylabel(purchase_col)
    st.pyplot(plt.gcf())
    plt.clf()


def plot_salary_purchase(df):
    salary_col = find_column(df, ["salary", "income", "wage", "earning", "pay"])
    purchase_col = find_column(df, ["purchase", "spend", "amount", "price", "sales", "total"])
    if salary_col is None or purchase_col is None:
        st.error("No columns related to 'Salary' or 'Purchase' found.")
        st.write("Available columns:", list(df.columns))
        return
    st.subheader(f"{salary_col} vs {purchase_col}")
    plt.figure(figsize=(8, 4))
    sns.scatterplot(x=salary_col, y=purchase_col, data=df, alpha=0.6, color='purple')
    plt.xlabel(salary_col)
    plt.ylabel(purchase_col)
    st.pyplot(plt.gcf())
    plt.clf()


def corr_heatmap(df):
    st.subheader("Correlation Heatmap")
    numeric_df = df.select_dtypes(include=['number'])
    if numeric_df.empty:
        st.error("No numeric columns available for correlation heatmap.")
        st.write("Available columns:", list(df.columns))
        return
    plt.figure(figsize=(8, 6))
    sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm', fmt=".2f")
    st.pyplot(plt.gcf())
    plt.clf()
