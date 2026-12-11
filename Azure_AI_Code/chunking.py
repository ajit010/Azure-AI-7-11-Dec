## How to Create a Chunking Model in Python

def chunk_text(text, chunk_size=40, overlap=10):
    """
    Splits the input text into chunks of specified size.

    Args:
        text (str): The input text to be chunked.
        chunk_size (int): The maximum size of each chunk.

    Returns:
        list: A list of text chunks.
    """

    if not 0 <= overlap < chunk_size:
        raise ValueError("Overlap must be non-negative and less than chunk size.")  

    words = text.split()
    chunks = []
    start = 0

    while start < len(words):
        end = start + chunk_size
        chunks.append(' '.join(words[start:end]))

        if end >= len(words):
            break

        start += chunk_size - overlap

    return chunks