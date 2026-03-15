import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

# CSV file load
df = pd.read_csv("articles.csv")

# Article column select
articles = df["Article"]

# TF-IDF apply
vectorizer = TfidfVectorizer(stop_words="english")

tfidf_matrix = vectorizer.fit_transform(articles)

print("TF-IDF shape:", tfidf_matrix.shape)

print("Words:", vectorizer.get_feature_names_out())