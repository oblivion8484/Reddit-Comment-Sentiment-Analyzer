import praw
import pandas as pd
import sys
reddit=praw.Reddit(client_id='VE2LI0jlKCMZwmoy3RrF_w',client_secret='dEYGdOk5icw4o1uxn0h9wPUGJw-QBA',user_agent='Sentiment Analyzer by u/offoblivion')
url=sys.argv[1]
submission=reddit.submission(url=url)
submission.comments.replace_more(limit=1)

comments=[]
for comment in submission.comments:
    comments.append(comment.body)

df=pd.DataFrame(comments,columns=["comment"])
df.to_csv('comments.csv',index=False) 

print(f"Saved {len(df)} comments")