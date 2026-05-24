from sklearn.feature_extraction.text import TfidfVectorizer

class TFIDFIndexer:
    def __init__(self):
        self.vectorizer = TfidfVectorizer()
        self.document_vectors = None

    def build_index(self,documents):
        corpus = []
        for doc in documents:
            text = "  ".join(doc.clean_tokens)
            corpus.append(text)
        self.document_vectors = self.vectorizer.fit_transform(corpus)#creating th matrix of text/tokens
        return self.document_vectors