import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Function to load the dataset in chunks
def load_large_csv(file_path, chunksize=10000):
    chunk_list = []
    for chunk in pd.read_csv(file_path, chunksize=chunksize):
        chunk_list.append(chunk)
    df_clean = pd.concat(chunk_list, axis=0)
    return df_clean

# App title and description
st.title("CORD-19 Data Explorer")
st.write("Explore COVID-19 research papers from the CORD-19 dataset. Use the filters to view data by year, source, or title.")

# Load the dataset
file_path = 'https://drive.google.com/file/d/1CWGfWoJrD-AA8xwB5frYCcaMORLtL_5v/view?usp=drive_link'  # Update this with the correct file path
df_clean = load_large_csv(file_path)

# Display first 5 rows of the dataset
st.write("First 5 rows of the dataset:")
st.write(df_clean.head())

# Confirmation message
st.write("Dataset loaded successfully!")

# Filter by Year if 'year' column exists
if 'year' in df_clean.columns:
    years = df_clean['year'].unique()
    selected_year = st.selectbox('Select Year', sorted(years))
    df_filtered_year = df_clean[df_clean['year'] == selected_year]
    st.write(f"Filtered dataset for the year {selected_year}:")
    st.write(df_filtered_year.head())
else:
    st.write("No 'year' column found in the dataset.")

# Filter by Source if 'source_x' column exists
if 'source_x' in df_clean.columns:
    sources = df_clean['source_x'].unique()
    selected_source = st.selectbox('Select Source', sorted(sources))
    df_filtered_source = df_clean[df_clean['source_x'] == selected_source]
    st.write(f"Filtered dataset for source '{selected_source}':")
    st.write(df_filtered_source.head())
else:
    st.write("No 'source_x' column found in the dataset.")

# Filter by Title if 'title' column exists
if 'title' in df_clean.columns:
    search_title = st.text_input("Search for papers by title keyword:")
    if search_title:
        df_filtered_title = df_clean[df_clean['title'].str.contains(search_title, case=False, na=False)]
        st.write(f"Filtered dataset for papers containing '{search_title}' in the title:")
        st.write(df_filtered_title.head())
else:
    st.write("No 'title' column found in the dataset.")

# Bar chart for papers by year
if 'year' in df_clean.columns:
    year_counts = df_clean['year'].value_counts().sort_index()
    st.write("Number of research papers per year:")
    st.bar_chart(year_counts)

# Bar chart for papers by source
if 'source_x' in df_clean.columns:
    source_counts = df_clean['source_x'].value_counts()
    st.write("Number of research papers per source:")
    st.bar_chart(source_counts)

# Download filtered dataset as CSV
st.write("Download the filtered dataset:")
csv = df_filtered_source.to_csv(index=False) if 'source_x' in df_clean.columns else df_clean.to_csv(index=False)
st.download_button(
    label="Download CSV",
    data=csv,
    file_name="filtered_data.csv",
    mime="text/csv"
)
