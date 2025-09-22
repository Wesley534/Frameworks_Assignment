# COVID-19 Research Dataset Analysis 

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# Data Loading & Preparation

df = pd.read_csv("metadata.csv")

# Convert publication date
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
# Extract year
df['year'] = df['publish_time'].dt.year
# Handle missing values
df['journal'] = df['journal'].fillna("Unknown Journal")
df['abstract'] = df['abstract'].fillna("")
# Word count for abstracts
df['abstract_word_count'] = df['abstract'].apply(lambda x: len(x.split()))

# Analysis & Visualization

# 1. Publications by year
year_counts = df['year'].value_counts().sort_index()
plt.figure(figsize=(8,5))
sns.barplot(x=year_counts.index, y=year_counts.values)
plt.title("Publications by Year")
plt.xlabel("Year")
plt.ylabel("Number of Papers")
plt.show()

# 2. Top journals
top_journals = df['journal'].value_counts().head(10)
plt.figure(figsize=(8,5))
sns.barplot(y=top_journals.index, x=top_journals.values)
plt.title("Top Journals Publishing COVID-19 Research")
plt.xlabel("Paper Count")
plt.ylabel("Journal")
plt.show()

# 3. Word cloud of titles
titles = " ".join(df['title'].dropna().tolist())
wordcloud = WordCloud(width=800, height=400, background_color="white").generate(titles)
plt.figure(figsize=(10,5))
plt.imshow(wordcloud, interpolation="bilinear")
plt.axis("off")
plt.title("Word Cloud of Paper Titles")
plt.show()

# 4. Distribution by source
source_counts = df['source_x'].value_counts().head(10)
plt.figure(figsize=(8,5))
sns.barplot(y=source_counts.index, x=source_counts.values)
plt.title("Top Sources of Papers")
plt.xlabel("Paper Count")
plt.ylabel("Source")
plt.show()
