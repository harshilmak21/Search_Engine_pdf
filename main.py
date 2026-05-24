from engine.ingestion.pdf_loader import PDFLoader
from engine.ingestion.document_preprocessor import DocumentProcessor
from engine.indexing.tfidf_indexer import TFIDFIndexer
from engine.search.search_engine import SearchEngine

pdf_folder = "data/raw/pdfs"
loader = PDFLoader(pdf_folder)
preprocessor = DocumentProcessor()
indexer = TFIDFIndexer()
pdf_files = loader.get_pdf_files()

documents = []

for index,pdf_path in enumerate(pdf_files):
    document = preprocessor.process_document(pdf_path,doc_id = index)
    documents.append(document)

document_vectors = indexer.build_index(documents)

search_engine = SearchEngine(
    vectorizer = indexer.vectorizer,
    document_vectors = document_vectors,
    documents = documents
)

from engine.search.snippet_generator import SnippetGenerator
snippet_generator = SnippetGenerator()
while True:
    query = input("\nEnter Search Query(exit to quit):")
    if query.lower() == "exit":
        print("\nGood Bye")
        break

    results = search_engine.search(query)
    print(f"\n foundd {len(results)} RESULTS\n")
    for rank,(document,score) in enumerate(results,start=1):
        snippet = snippet_generator.generate_snippet(
            document.raw_text,
            query
        )

        print(f"Rank # {rank}")
        print(f"file: {document.filename}")
        print(f"Score: {round(score,4)}")
        print("\nSnippet:")
        print(snippet)


from engine.indexing.index_saver import IndexSaver

saver = IndexSaver()
saver.save_pickle("indexes/tfid_vectors.pkl",
            indexer.vectorizer                  
)

saver.save_pickle(
    "indexes/documents.pkl",
    documents

)

saver.save_pickle(
    "indexes/document_vectors.pkl",
    document_vectors
)
print("\nindexes saved successfully")

