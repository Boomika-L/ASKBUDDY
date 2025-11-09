# train_model.py
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
import joblib

# ===== Step 1: Load dataset =====
# Create or use an existing CSV with two columns: 'question', 'answer'
data = pd.read_csv("college_faq_dataset.csv")

# ===== Step 2: Create ML model pipeline =====
model = make_pipeline(
    TfidfVectorizer(stop_words="english"),
    LogisticRegression(max_iter=300)
)

# ===== Step 3: Train model =====
X = data["question"]
y = data["answer"]
model.fit(X, y)

# ===== Step 4: Save model =====
joblib.dump(model, "college_chatbot_model.pkl")
print("✅ Model training complete! File saved as college_chatbot_model.pkl")
