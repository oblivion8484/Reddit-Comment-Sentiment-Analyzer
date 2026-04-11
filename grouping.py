import pandas as pd
import os

df=pd.read_csv('comments.csv')

cluster_sentiment = df.groupby("cluster")["compound"].mean()
def label_cluster(score):
    if score < -0.2:
        return "Negative"
    elif score > 0.2:
        return "Positive"
    else:
        return "Mixed"

labels = {cluster: label_cluster(score) for cluster, score in cluster_sentiment.items()}
df["sentiment_label"] = df["cluster"].map(labels)

sentiment_counts = df.groupby("sentiment_label").size()
for sentiment, count in sentiment_counts.items():
    print(f"{sentiment} -> {(count/len(df)*100):.2f}%")
print(df)
df.to_csv('comments.csv',index=False)
