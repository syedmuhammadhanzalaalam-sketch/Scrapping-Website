import spacy
import pandas as pd

# Load the scraped Excel file
df = pd.read_excel('articles.xlsx')

# Clean missing or invalid text
df['text'] = df['text'].fillna('').astype(str)
df['title'] = df['title'].fillna('').astype(str)

# Load the spaCy model
nlp = spacy.load("en_core_web_sm")

def extract_features(text):
    """Processes text with spaCy and extracts linguistic features."""
    # Skip empty text
    if not text.strip():
        return pd.Series({
            'num_tokens': 0,
            'num_sentences': 0,
            'num_entities': 0,
            'num_nouns': 0
        })
    
    doc = nlp(text)
    return pd.Series({
        'num_tokens': len(doc),
        'num_sentences': len(list(doc.sents)),
        'num_entities': len(doc.ents),
        'num_nouns': len([t for t in doc if t.pos_ == 'NOUN'])
    })

if not df.empty:
    # Apply the spaCy feature extraction safely
    features = df['text'].apply(extract_features)
    df = pd.concat([df, features], axis=1)
    df['title_length'] = df['title'].apply(len)

    print("✅ Features extracted successfully.")
    print(df.head(2))

    # Save updated dataset
    df.to_excel('articles_with_features.xlsx', index=False)
    print("\n💾 Saved as 'articles_with_features.xlsx'")
else:
    print("⚠️ No articles found for feature extraction.")
