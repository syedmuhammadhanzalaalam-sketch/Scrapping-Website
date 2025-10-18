import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load your Excel file that already has title_length and sentiment columns
df = pd.read_excel('articles_with_sentiment.xlsx')

# Optional: check if columns exist before plotting
required_columns = ['title_length', 'sentiment_polarity']
missing = [col for col in required_columns if col not in df.columns]
if missing:
    print(f"⚠️ Missing columns: {missing}")
else:
    plt.style.use('ggplot')

    # 1. Title Length Distribution
    plt.figure(figsize=(10, 5))
    sns.histplot(df['title_length'], kde=True, bins=5, color='skyblue')
    plt.title('Distribution of Article Title Lengths')
    plt.xlabel('Title Length (Characters)')
    plt.ylabel('Frequency')
    plt.show()

    # 2. Sentiment Polarity Distribution
    plt.figure(figsize=(10, 5))
    sns.histplot(df['sentiment_polarity'], kde=True, bins=5, color='lightcoral')
    plt.title('Distribution of Article Sentiment Polarity')
    plt.xlabel('Polarity Score (-1.0 to 1.0)')
    plt.ylabel('Frequency')
    plt.show()