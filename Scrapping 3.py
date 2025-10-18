import pandas as pd
from textblob import TextBlob

# Load your existing DataFrame (e.g., from Excel)
df = pd.read_excel('articles_with_features.xlsx')

def get_sentiment(text):
    """Calculates sentiment polarity and subjectivity using TextBlob."""
    if not isinstance(text, str) or not text.strip():
        return pd.Series({
            'sentiment_polarity': 0.0,
            'sentiment_subjectivity': 0.0
        })
    
    blob = TextBlob(text)
    return pd.Series({
        'sentiment_polarity': blob.sentiment.polarity,
        'sentiment_subjectivity': blob.sentiment.subjectivity
    })

if not df.empty:
    # Apply TextBlob sentiment analysis
    sentiment_features = df['text'].apply(get_sentiment)
    df = pd.concat([df, sentiment_features], axis=1)

    print("✅ Sentiment features extracted successfully.")
    print(df[['title', 'sentiment_polarity', 'sentiment_subjectivity']].head())

    # Save results
    df.to_excel('articles_with_sentiment.xlsx', index=False)
    print("\n💾 Saved as 'articles_with_sentiment.xlsx'")
else:
    print("⚠️ No articles found for sentiment analysis.")