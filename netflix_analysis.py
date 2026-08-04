import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the Netflix dataset
df = pd.read_csv("Netflix_shows_movies.csv")

# Display the first few rows of the dataset
print("First few rows of the dataset:")
print(df.head())    

# Display dataset information
print("\nDataset Information:")
print(df.info())

# Check for missing values
print("\nMissing Values in Each Column:")
print(df.isnull().sum())

# Replace all missing values with 'Unknown'
df.fillna("Unknown", inplace=True)

# Verify missing values are gone
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# Statistical summary of the dataset
print("\nStatistical Summary of the Dataset:")
print(df.describe(include='all'))

# Information about all columns in the dataset
print("\nComplete Data Summary:")
print(df.describe(include='all').transpose())

# Most common genres in the dataset
genre_counts = df["listed_in"].value_counts().head(10)

plt.figure(figsize=(12, 6))
genre_counts.plot(kind='bar', color='skyblue')
plt.title("Top 10 Most Common Genres on Netflix")
plt.xlabel("Genres")
plt.ylabel("Number of Titles")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Netflix Ratings Distribution
plt.figure(figsize=(10, 6))

sns.countplot(data=df, x='rating', order=df['rating'].value_counts().index, palette='viridis')

plt.title("Distribution of Netflix Ratings")
plt.xlabel("Ratings") 
plt.ylabel("Number of Titles")

plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

plt.savefig("netflix_ratings.png")

plt.savefig("ratings_distribution.png")


