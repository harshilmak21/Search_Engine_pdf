import re 
import nltk

from nltk.corpus import stopwords
nltk.download("stopwords")

STOPWORDS = set(stopwords.words("english"))

class Preprocessor:
    def preprocess_text(self,text):

        text = text.lower()
        text = re.sub(r"[^a-zA-Z0-9\s]", " ", text)
        tokens = text.split()

        clean_tokens = []

        for token in tokens:
            if token not in STOPWORDS and len(token) > 1:
                clean_tokens.append(token)
        return clean_tokens