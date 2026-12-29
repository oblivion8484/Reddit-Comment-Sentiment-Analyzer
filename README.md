# Reddit Sentiment Analyzer

A Streamlit web app that takes a Reddit post URL, pulls its comments, cleans the text, scores each comment's sentiment, groups similar comments together, and shows the overall breakdown in a dashboard.

Built by Mehar Malhotra (SRM University Sonepat) as part of Live Project 2.

## What it does

- **Fetches comments:** Pulls comments from any public Reddit post URL using PRAW.
- **Cleans the text:** Lowercases everything, strips out links and punctuation, and removes common English stopwords with NLTK.
- **Scores sentiment:** Uses NLTK's VADER (`SentimentIntensityAnalyzer`) to assign a compound sentiment score to each comment.
- **Groups comments:** Converts cleaned comments into TF-IDF vectors (`max_features=1000`) and clusters them into 3 groups using K-Means.
- **Labels clusters:** Marks each cluster as Positive, Negative, or Mixed based on its average compound score (`> 0.2`, `< -0.2`, or in between).
- **Shows results in the browser:** Displays sentiment counts, an interactive Plotly pie chart, the full comments table, and a button to download the labeled CSV.

## Project structure

```text
LIVE PROJECT 2/
├── ui.py                 # Streamlit frontend
├── main.py               # Runs the pipeline scripts in order
├── comment_extractor.py  # Pulls Reddit comments into comments.csv
├── comment_cleaner.py    # Cleans comments and removes stopwords
├── sentiment.py          # Adds VADER compound sentiment scores
├── cluster.py            # TF-IDF vectorization and K-Means clustering (k=3)
├── grouping.py           # Labels clusters and prints a summary
├── comments.csv          # Generated during a run
├── requirements.txt      # Pinned Python dependencies
└── README.md             # Documentation
```

## Requirements

- Python 3.10 or newer (using a virtual environment is strongly recommended so packages do not clash with global installs like TensorFlow or MediaPipe)
- Reddit API credentials (currently in `comment_extractor.py`—see the note on credentials below)

## Setup

### 1. Create and activate a virtual environment

On Windows (CMD or PowerShell):

```cmd
python -m venv .venv
.venv\Scripts\activate
```

On macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```cmd
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 3. Download NLTK data

Run this once so the cleaner and sentiment scripts have the data they need:

```cmd
python -c "import nltk; nltk.download('stopwords'); nltk.download('vader_lexicon')"
```

## How to run it

### Web app

```cmd
streamlit run ui.py
```

Paste a public Reddit post URL into the text box and click **Run Analysis**. Once it finishes, you can check the sentiment counts, explore the pie chart, inspect the raw table, or download `comments_labeled.csv`.

### Command line

If you want to run the pipeline without the UI:

```cmd
python main.py "https://www.reddit.com/r/example/comments/xxxxxx/post_title/"
```

The output will be saved to `comments.csv`.

## How sentiment labels work

After K-Means splits the comments into 3 clusters (`0`, `1`, `2`), each cluster gets labeled using its average VADER compound score:

| Average compound score | Label |
| --- | --- |
| Below -0.2 | Negative |
| Between -0.2 and 0.2 | Mixed |
| Above 0.2 | Positive |

## A quick note on credentials

`comment_extractor.py` currently has Reddit API keys hardcoded directly in the file. If you plan to push this project to GitHub or share it publicly, regenerate those keys in your [Reddit App Preferences](https://www.reddit.com/prefs/apps) and load them from environment variables or a `.env` file instead.

## Troubleshooting

- **`ImportError: cannot import name 'builder' from 'google.protobuf.internal'`**: This usually means an older global version of `protobuf` is installed. Using the virtual environment above with `requirements.txt` installs compatible versions (`streamlit==1.47.0` and `protobuf==3.20.1`).
- **`LookupError: Resource stopwords / vader_lexicon not found`**: Re-run step 3 of the setup instructions to download the missing NLTK data.
