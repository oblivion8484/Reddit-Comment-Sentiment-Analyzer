from sklearn.feature_extraction.text import TfidfVectorizer
import pandas as pd
from sklearn.cluster import KMeans
df = pd.read_csv("comments.csv")

vectorizer = TfidfVectorizer(max_features=1000, stop_words='english')
X = vectorizer.fit_transform(df['comment'])

print("Shape of TF-IDF matrix:", X.shape)

k = 3
kmeans = KMeans(n_clusters=k, random_state=42)
kmeans.fit(X)
df['cluster'] = kmeans.labels_
df.to_csv("comments.csv", index=False)
print("Clustering done! Saved to comments.csv")
