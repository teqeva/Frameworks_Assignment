import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.title("CORD-19 Metadata Explorer")

@st.cache_data
def load_data():
    return pd.read_csv("data/metadata.csv")

df = load_data()

st.subheader("Dataset Preview")
st.write(df.head())

# Clean
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year

# Visualization 1
st.subheader("Publications Per Year")
fig1, ax1 = plt.subplots()
sns.countplot(df['year'], ax=ax1)
st.pyplot(fig1)

# Visualization 2
st.subheader("Top Journals")
top_journals = df['journal'].value_counts().head(10)
fig2, ax2 = plt.subplots()
sns.barplot(x=top_journals.values, y=top_journals.index, ax=ax2)
st.pyplot(fig2)
