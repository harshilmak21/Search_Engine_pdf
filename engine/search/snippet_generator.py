class SnippetGenerator:
    def generate_snippet(
            self,
            text,
            query,
            snippet_length = 200
    ):
        text_lower = text.lower()
        query_lower = query.lower()
        index = text_lower.find(query_lower)

        if index == -1: # word not found
            return text[:snippet_length] + "..."
        start = max(0,index-50)
        end = min(len(text),index+snippet_length)
        snippet =text[start:end]
        return "..." + snippet + "..."
    
    """
    if query exits then show nearby context
    """
    """
    otherwise shpw beggining of document"""