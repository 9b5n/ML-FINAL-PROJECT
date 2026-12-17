import pickle
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer, ENGLISH_STOP_WORDS
from sklearn.decomposition import NMF


# Clean complaint text: lowercase, remove stopwords, and keep only words
def clean_text(text):
    words = str(text).lower().split()
    cleaned_words = [w.strip(".,!?:;\"'()") for w in words]
    cleaned_words = [w for w in cleaned_words if w and w not in ENGLISH_STOP_WORDS]
    return " ".join(cleaned_words)


# HEADING: 1. TRAIN FINAL MODEL
# Load complaints.csv, clean text, and fit TF-IDF + NMF with k=6.
def train_topic_model(csv_path="complaints.csv", n_topics=6, seed=42):
    df = pd.read_csv(csv_path)
    df["clean_text"] = df["complaint_text"].apply(clean_text)

    # Drop very short messages (less than 3 words)
    df = df[df["clean_text"].str.split().str.len() >= 3].reset_index(drop=True)

    # Convert text to TF-IDF numbers (unsupervised: no labels used)
    vectorizer = TfidfVectorizer(max_features=500, stop_words="english")
    tfidf_matrix = vectorizer.fit_transform(df["clean_text"])

    # Fit NMF model with fixed random_state=42
    nmf_model = NMF(n_components=n_topics, random_state=seed)
    nmf_model.fit(tfidf_matrix)

    return vectorizer, nmf_model


# HEADING: 2. SAVE MODEL
# Save both vectorizer and NMF model together in model.pkl using pickle.
def save_model(vectorizer, nmf_model, filename="model.pkl"):
    model_bundle = {
        "vectorizer": vectorizer,
        "nmf": nmf_model
    }
    with open(filename, "wb") as f:
        pickle.dump(model_bundle, f)


def main():
    vectorizer, nmf_model = train_topic_model("complaints.csv", n_topics=6, seed=42)
    save_model(vectorizer, nmf_model, "model.pkl")
    print("Training Done")


if __name__ == "__main__":
    main()
