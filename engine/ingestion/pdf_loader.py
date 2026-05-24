import os

class PDFLoader:
    def __init__(self,pdf_folder):
        self.pdf_folder = pdf_folder
    def get_pdf_files(self):
        pdf_files=[]

        for file_name in os.listdir(self.pdf_folder):
            if file_name.endswith(".pdf"):
                full_path = os.path.join(self.pdf_folder , file_name)
                pdf_files.append(full_path)
        return pdf_files