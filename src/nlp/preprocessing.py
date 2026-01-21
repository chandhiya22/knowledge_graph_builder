import spacy
import re

nlp = spacy.load("en_core_web_sm")

def preprocess_text(text):
    """
    Clean and preprocess extracted text.
    """
    # Remove extra spaces and newlines
    text = re.sub(r"\s+", " ", text)

    doc = nlp(text)

    sentences = []
    for sent in doc.sents:
        cleaned = sent.text.strip()
        if len(cleaned) > 5:
            sentences.append(cleaned)

    return sentences
