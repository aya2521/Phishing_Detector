import pandas as pd 
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from preprocess import clean_text


def train_model():
    df=pd.read_excel("C:\\Phishing_detector\\phishing_dataset.xlsx")
    df['text']=df['subject'].apply(clean_text)+' '+df['email_text'].apply(clean_text)

    vectorizer= TfidfVectorizer(stop_words='english')
    X= vectorizer.fit_transform(df['text'])
    Y= df['label']

    model=LogisticRegression()
    model.fit(X,Y)

    return model, vectorizer


def predict( text, model, vectorizer):
    text=clean_text(text)
    X=vectorizer.transform([text])
    prediction=model.predict(X)
    proba=model.predict_proba(X)
    return prediction[0],max(proba[0])

model, vectorizer = train_model()

import joblib

joblib.dump(model, "model.pkl")
joblib.dump(vectorizer, "vectorizer.pkl")