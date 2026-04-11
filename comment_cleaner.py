import pandas as pd
import re
from nltk.corpus import stopwords
import nltk

df = pd.read_csv("comments.csv")

def clean_text(text):
    text = str(text).lower()
    text = re.sub(r'http\S+|www\S+', '', text) 
    text = re.sub(r'[^a-z\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip() 
    stop = set(stopwords.words('english'))
    text = ' '.join([word for word in text.split() if word not in stop])
    return text

df['clean_comment'] = df['comment'].apply(clean_text)

df.to_csv("comments.csv", index=False)
print("Cleaned the comments ")