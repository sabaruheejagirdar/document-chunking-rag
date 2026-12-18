def chunk_document(text, chunk_size, overlap):
    # 1. Validate inputs
    if chunk_size <= 0 or not(0<= overlap < chunk_size):
        raise ValueError("Invalid chunk size or overlap")
        
    # 2. Split text into words
    words = text.split()

    # 3. Initialize chunks and calculate step
    step = chunk_size - overlap
    chunks = []

    # 4. Loop, slice, join and append
    for i in range(0, len(words), step):
        chunk = words[i:i+chunk_size]
        chunks.append(" ".join(chunk))

        if i+chunk_size >= len(words):
            break

    # 5. Return chunks

    return chunks

text = "Hey how are you doing did you eat your food accha"
chunk_size = 4
overlap = 1
print(chunk_document(text, chunk_size, overlap))

""

if __name__ == "__main__":
    text = "Hey how are you doing did you eat your food accha"
    chunk_size = 4
    overlap = 1
    print(chunk_document(text, chunk_size, overlap))