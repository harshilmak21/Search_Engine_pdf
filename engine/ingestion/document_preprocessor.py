from engine.ingestion.document import Document
from engine.ingestion.text_extractor import TextExtractor
from engine.ingestion.metadata_extractor import MetadataExtractor
from engine.preprocessing.preprocess import Preprocessor


class DocumentProcessor:

    def __init__(self):
        self.text_extractor = TextExtractor()
        self.metadata_extracotr = MetadataExtractor()
        self.preprocessor = Preprocessor()

    def process_document(self,pdf_path,doc_id):
        raw_text = self.text_extractor.extract_text(pdf_path)
        metadata = self.metadata_extracotr.extract_metadata(pdf_path)
        clean_tokens = self.preprocessor.preprocess_text(raw_text)

        document = Document(
            doc_id = doc_id,
            filename = metadata['filename'],
            raw_text = raw_text,
            clean_tokens = clean_tokens,
            metadata = metadata
        )
        return document