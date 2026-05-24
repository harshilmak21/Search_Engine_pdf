import os
from PyPDF2 import PdfReader

class MetadataExtractor:
    def extract_metadata(self,pdf_path):
        metadata={}

        try:
            reader = PdfReader(pdf_path)
            metadata['filename'] = os.path.basename(pdf_path)
            metadata['pages'] = len(reader.pages)
            metadata['file_size_kb'] = round(os.path.getsize(pdf_path)/1024,2)

        except Exception as e:
            print(f"Error getting metadata form{pdf_path}")
            print(e)
        return metadata