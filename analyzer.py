import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

nltk.download('vader_lexicon', quiet=True)

def analyze_sentiment(text):
    sia = SentimentIntensityAnalyzer()
    score = sia.polarity_scores(text)['compound']
    
    if score >= 0.05:
        return "Positive"
    elif score <= -0.05:
        return "Negative"
    else:
        return "Neutral"

if __name__ == "__main__":
    sample_texts = [
        "I absolutely love this new feature!",
        "It is okay, I guess.",
        "This is the worst update ever, completely broken."
    ]
    
    for text in sample_texts:
        print(f"Text: '{text}' | Sentiment: {analyze_sentiment(text)}")
