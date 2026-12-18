import re
import tiktoken


def chunk_document(
    text: str, chunk_size: int, overlap: int = 0
) -> list[str]:
    """Split text into fixed-size word chunks with optional overlap."""

    if chunk_size <= 0 or not (0 <= overlap < chunk_size):
        raise ValueError("Invalid chunk size or overlap")

    words = text.split()
    step = chunk_size - overlap
    chunks = []

    for i in range(0, len(words), step):
        chunk = words[i:i + chunk_size]
        chunks.append(" ".join(chunk))

        if i + chunk_size >= len(words):
            break

    return chunks


def chunk_by_sentence(text: str, chunk_size: int) -> list[str]:
    """Split text into chunks containing complete sentences."""

    if chunk_size <= 0:
        raise ValueError("Invalid chunk size")

    if not text.strip():
        return []

    sentences = re.split(r"(?<=[.!?])\s+", text.strip())
    chunks = []

    for i in range(0, len(sentences), chunk_size):
        chunk = sentences[i:i + chunk_size]
        chunks.append(" ".join(chunk))

    return chunks


def chunk_by_paragraph(text: str) -> list[str]:
    """Split text into chunks based on paragraph boundaries."""

    paragraphs = re.split(r"\n\s*\n", text.strip())
    # This splits text at whitespace following a period, exclamation mark or question mark, while retaining punctuation.

    return [p.strip() for p in paragraphs if p.strip()]


def chunk_by_token(
    text: str, chunk_size: int, overlap: int = 0
) -> list[str]:
    """Split text into token-based chunks with optional overlap."""

    if chunk_size <= 0 or not (0 <= overlap < chunk_size):
        raise ValueError("Invalid chunk size or overlap")

    encoding = tiktoken.get_encoding("cl100k_base")
    tokens = encoding.encode(text)

    chunks = []
    step = chunk_size - overlap

    for i in range(0, len(tokens), step):
        chunk = tokens[i:i + chunk_size]
        chunks.append(encoding.decode(chunk))

        if i + chunk_size >= len(tokens):
            break

    return chunks

if __name__ == "__main__":
    text = """Authentication verifies user identity. Authorization controls resource access. Encryption protects sensitive information.
Monitoring identifies suspicious activities."""

    print("\n1. Fixed-size word chunking:")
    print(chunk_document(text, chunk_size=6, overlap=0))

    print("\n2. Overlapping word chunking:")
    print(chunk_document(text, chunk_size=6, overlap=2))

    print("\n3. Sentence-based chunking:")
    print(chunk_by_sentence(text, chunk_size=2))

    print("\n4. Paragraph-based chunking:")
    print(chunk_by_paragraph(text))

    print("\n5. Token-based chunking without overlap:")
    print(chunk_by_token(text, chunk_size=6, overlap=0))

    print("\n6. Token-based chunking with overlap:")
    print(chunk_by_token(text, chunk_size=6, overlap=2))