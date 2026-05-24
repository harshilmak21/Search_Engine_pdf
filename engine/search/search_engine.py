from  sklearn.metrics.pairwise import cosine_similarity
from engine.preprocessing.preprocess import Preprocessor

class SearchEngine:

    def __init__(self,
                 vectorizer,
                 document_vectors,
                 documents
                 ):
        self.vectorizer = vectorizer
        self.document_vectors = document_vectors
        self.documents = documents
        self.preprocessor = Preprocessor()

    def search(self,query,top_k=5):
        clean_tokens = self.preprocessor.preprocess_text(query)
        clean_query = " ".join(clean_tokens)
        query_vector = self.vectorizer.transform([clean_query])
        similarities = cosine_similarity(query_vector,self.document_vectors).flatten()

        ranked_indices = similarities.argsort()[::-1]
        results=[]

        for index in ranked_indices[:top_k]:
            score = similarities[index]
            if score<=0:
                continue
            document = self.documents[index]
            results.append((document,score))
        return results