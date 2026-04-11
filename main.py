import subprocess as s
import os
import sys

files=['comment_extractor.py','comment_cleaner.py','sentiment.py','cluster.py','grouping.py']
url=sys.argv[1]
for i in files:
    s.run(['python',i,url])

