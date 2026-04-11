from nltk.sentiment import SentimentIntensityAnalyzer
import pandas as pd
import os
df=pd.read_csv("comments.csv")

sia=SentimentIntensityAnalyzer()

df['compound']=df['clean_comment'].apply(lambda x : sia.polarity_scores(str(x))['compound'])
df.to_csv('comments.csv',index=False)
print("sentiments assigned")
