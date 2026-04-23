import re

def clean_text(text):
    text=text.lower()
    text=text.replace('[^\\w\\s]','')
    return text

