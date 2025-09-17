import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset (make sure metadata.csv is in the same folder)
df = pd.read_csv('metadata.csv')

# Display basic information
print("Shape of dataset:", df.shape)
print(df.info())

# Check missing values
print("Missing values per column:")
print(df.isnull().sum())

# Convert publish_time to datetime
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year

# Publications by year
year_counts = df['year'].value_counts().sort_index()
plt.figure(figsize=(8,5))
plt.bar(year_counts.index, year_counts.values)
plt.title('Publications by Year')
plt.xlabel('Year')
plt.ylabel('Number of Publications')
plt.show()

# Top journals
top_journals = df['journal'].value_counts().head(10)
plt.figure(figsize=(10,6))
sns.barplot(x=top_journals.values, y=top_journals.index, palette='viridis')
plt.title('Top 10 Journals Publishing COVID-19 Research')
plt.xlabel('Number of Publications')
plt.ylabel('Journal')
plt.show()

# Save cleaned dataset
df.to_csv('metadata_cleaned.csv', index=False)
print("Cleaned dataset saved as metadata_cleaned.csv")
