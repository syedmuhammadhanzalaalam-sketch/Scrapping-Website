import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load your Excel file (must include the columns below)
df = pd.read_excel('articles_with_sentiment.xlsx')

# Define numeric columns properly as a Python list
numeric_cols = [
    'title_length',
    'num_tokens',
    'num_sentences',
    'num_entities',
    'sentiment_polarity'
]

# Check that these columns exist before plotting
missing = [col for col in numeric_cols if col not in df.columns]
if missing:
    print(f"⚠️ Missing columns in DataFrame: {missing}")
else:
    # Plot pair relationships
    sns.pairplot(df[numeric_cols])
    plt.suptitle('Pair Plot of Derived Features', y=1.02)
    plt.show()