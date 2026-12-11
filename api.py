from fastapi import FastAPI
import joblib

app = FastAPI()

model = joblib.load("model.pkl")
vectorizer = joblib.load("vectorizer.pkl")


def clean_text(text):
    return text.lower()  


@app.post("/predict")
def predict(email: str):
    cleaned = clean_text(email)

    X = vectorizer.transform([cleaned])
    result = model.predict(X)[0]

    return {
        "prediction": "phishing" if result == 1 else "safe"
    }