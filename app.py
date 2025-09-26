import streamlit as st
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.datasets import imdb
import tensorflow as tf

word_index = imdb.get_word_index()
reverse_word_index = {value: key for key,value in word_index.items()}
model = load_model('simple_rnn_imdb.h5')
max_features = 10000  # Add this line to match your model's vocab size


def decode_review(encoded_review):
    return ' '.join([reverse_word_index.get(i - 3, '?') for i in encoded_review])

def preprocess_text(text):
    words = text.lower().split()
    encoded_review = []
    for word in words:
        idx = word_index.get(word, 2) + 3
        # Only allow indices in [0, max_features)
        if idx < max_features:
            encoded_review.append(idx)
        else:
            encoded_review.append(2 + 3)  # unknown token
    pad_sequenced = pad_sequences([encoded_review], maxlen=500)
    return pad_sequenced

def predict_sentiment(text):
    processed_text = preprocess_text(text)
    prediction = model.predict(processed_text)
    return "Positive" if prediction >= 0.5 else "Negative", prediction[0][0]


st.title("IMDB Movie Review Sentiment Analysis")
st.write("Enter a movie review to predict its sentiment (Positive/Negative)")
user_input = st.text_area("Movie Review", "Type your review here...")
if st.button("Predict Sentiment"):
    if user_input.strip() == "":
        st.write("Please enter a valid review.")
    else:
        sentiment, confidence = predict_sentiment(user_input)
        st.write(f"Predicted Sentiment: {sentiment} (Confidence: {confidence:.2f})")