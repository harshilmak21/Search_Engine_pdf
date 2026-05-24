class Document:
    def __init__(
            self,
            doc_id,
            filename,
            raw_text,
            clean_tokens,
            metadata
    ):
        self.doc_id = doc_id
        self.filename = filename
        self.raw_text = raw_text
        self.clean_tokens = clean_tokens
        self.metadata = metadata
    
    def __repr__(self):                                                      
        return f"Document({self.doc_id},{self.filename})"
    
    """
     #__repr__ is a special built-in method used to define a string representation of an object.
    """