import pdfplumber

class TextExtractor:
    def extract_text(self,pdf_path):
        full_text=""

        try:
            with pdfplumber.open(pdf_path) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        full_text+=page_text+"\n"
        except Exception as e:
            print(f"error extracting text form {pdf_path}")
        
        return full_text