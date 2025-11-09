import random
import json
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load intents
with open("intents.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# Prepare training data
corpus = []
tags = []
responses_dict = {}

for intent in data["intents"]:
    for pattern in intent["patterns"]:
        corpus.append(pattern.lower())
        tags.append(intent["tag"])
    responses_dict[intent["tag"]] = intent["responses"]

# TF-IDF vectorization
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(corpus)

def get_response(user_input):
    user_input = user_input.lower()
    user_vec = vectorizer.transform([user_input])
    similarity = cosine_similarity(user_vec, X)
    idx = similarity.argmax()

    if similarity[0][idx] < 0.3:  # threshold for understanding
        return "I'm not sure about that. Can you rephrase?"
    else:
        tag = tags[idx]
        return random.choice(responses_dict[tag])
