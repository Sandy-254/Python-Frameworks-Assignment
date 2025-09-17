# Let's create a Streamlit app script for the CORD-19 dataset analysis (cord19_app.py)

streamlit_code = """\
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# App title and description
st.title("CORD-19 Data Explorer")
st.write("A simple interactive exploration of COVID-19 research papers (metadata.csv).")

# Load dataset (user must have metadata.csv in the same folder)
@st.cache_data
def load_data():
    df = pd.read_csv("metadata.csv")
    # Convert publish_time to datetime
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
    df['year'] = df['publish_time'].dt.year
    return df

df = load_data()

# Sidebar filters
st.sidebar.header("Filters")
year_min = int(df['year'].min()) if df['year'].notnull().any() else 2019
year_max = int(df['year'].max()) if df['year'].notnull().any() else 2022
year_range = st.sidebar.slider("Select Year Range", min_value=year_min, max_value=year_max, value=(2020, 2021))

# Filtered data
filtered_df = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

st.subheader("Dataset Overview")
st.write(filtered_df.head())

# Visualization 1: Publications over time
st.subheader("Publications by Year")
year_counts = filtered_df['year'].value_counts().sort_index()
fig, ax = plt.subplots()
ax.bar(year_counts.index, year_counts.values, color="skyblue")
ax.set_title("Publications by Year")
ax.set_xlabel("Year")
ax.set_ylabel("Number of Publications")
st.pyplot(fig)

# Visualization 2: Top Journals
st.subheader("Top Journals")
if "journal" in filtered_df.columns:
    top_journals = filtered_df['journal'].value_counts().head(10)
    fig, ax = plt.subplots()
    sns.barplot(x=top_journals.values, y=top_journals.index, ax=ax, palette="viridis")
    ax.set_title("Top 10 Journals")
    ax.set_xlabel("Number of Publications")
    ax.set_ylabel("Journal")
    st.pyplot(fig)

# Visualization 3: Abstract word count distribution
st.subheader("Abstract Word Count Distribution")
if "abstract" in filtered_df.columns:
    filtered_df["abstract_word_count"] = filtered_df["abstract"].fillna("").apply(lambda x: len(x.split()))
    fig, ax = plt.subplots()
    ax.hist(filtered_df["abstract_word_count"], bins=50, color="orange", edgecolor="black")
    ax.set_title("Distribution of Abstract Word Counts")
    ax.set_xlabel("Word Count")
    ax.set_ylabel("Frequency")
    st.pyplot(fig)

st.success("Exploration Complete! Adjust filters in the sidebar to update the visualizations.")
"""

# Save file
streamlit_file = "/mnt/data/cord19_app.py"
with open(streamlit_file, "w") as f:
    f.write(streamlit_code)

streamlit_file
