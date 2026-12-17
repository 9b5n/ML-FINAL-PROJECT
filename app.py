import pickle
import pandas as pd
import streamlit as st
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS


# HEADING: 1. LOAD MODEL
# Load the saved TF-IDF vectorizer and NMF model from model.pkl
@st.cache_resource
def load_model(filepath="model.pkl"):
    with open(filepath, "rb") as f:
        model_bundle = pickle.load(f)
    return model_bundle["vectorizer"], model_bundle["nmf"]


# HEADING: 2. HUMAN GIVEN TOPIC NAMES
# Topic names written by a human after inspecting the top 10 words of each NMF topic
topic_names = {
    0: "Battery Issue",
    1: "Screen Issue",
    2: "Sound Issue",
    3: "Heating Issue",
    4: "Delivery Issue",
    5: "Service Issue"
}


# Clean user complaint text in the same way as training
def clean_text(text):
    words = str(text).lower().split()
    cleaned = [w.strip(".,!?:;\"'()") for w in words]
    cleaned = [w for w in cleaned if w and w not in ENGLISH_STOP_WORDS]
    return " ".join(cleaned)


# Get top 10 words for a given NMF topic index
def get_top_words(nmf_model, vectorizer, topic_index, n_words=10):
    feature_names = vectorizer.get_feature_names_out()
    topic_weights = nmf_model.components_[topic_index]
    top_indices = topic_weights.argsort()[-n_words:][::-1]
    return [feature_names[i] for i in top_indices]


def main():
    st.title("Complaint Topic Discovery")
    st.write("Paste a customer complaint below to discover its closest topic using TF-IDF + NMF.")

    vectorizer, nmf_model = load_model("model.pkl")

    # HEADING: 3. USER INPUT
    # Text area for the support agent to paste a new complaint
    complaint_input = st.text_area("Enter Customer Complaint:", height=120)

    # HEADING: 4. PREDICT TOPIC
    # Convert input with vectorizer.transform and nmf.transform on button click
    if st.button("Find Topic"):
        if not complaint_input.strip():
            st.warning("Please enter a complaint first.")
            return

        cleaned = clean_text(complaint_input)
        text_vector = vectorizer.transform([cleaned])
        weights = nmf_model.transform(text_vector)[0]

        # Find the topic with the highest weight
        closest_topic_id = int(weights.argmax())
        closest_topic_name = topic_names[closest_topic_id]
        top_words = get_top_words(nmf_model, vectorizer, closest_topic_id, n_words=10)

        st.subheader(f"Closest Topic: {closest_topic_name}")
        st.write("**Top 10 Keywords for this Topic:**", ", ".join(top_words))

        # Show bar chart of topic weights
        weights_df = pd.DataFrame({
            "Topic": [topic_names[i] for i in range(len(weights))],
            "Weight": weights
        }).set_index("Topic")

        st.write("**Topic Weights:**")
        st.bar_chart(weights_df)


if __name__ == "__main__":
    main()
