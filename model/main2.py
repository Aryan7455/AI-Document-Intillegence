import json
import os

def create_chunks(text, chunk_size=10, overlap=2):
    text=text[0]
    print(type(text))
    words = text.split()
    chunks = []

    step = chunk_size - overlap

    if step <= 0:
        raise ValueError("overlap must be smaller than chunk_size")

    for i in range(0, len(words), step):
        chunk = " ".join(words[i:i + chunk_size])
        chunks.append(chunk)


    print(chunks)

    return chunks


# text = """
# Python is a programming language used for machine learning.
# Machine learning helps computers learn patterns from data.
# Deep learning uses neural networks to solve complex problems.
# """

# chunks = create_chunks(text, chunk_size=10, overlap=2)

def create_json(chunks, text,name):
    os.makedirs("jsons", exist_ok=True)

    chun=[]

    for i, chunk in enumerate(chunks):
        # print(f"Chunk {i + 1}: {chunk}\n")
        chun.append({"text":chunk})
        chun_with_metadata={"chunks":chun,"text":text}
    # print(chun)
    with open(f"jsons/{name}.json","w") as f:
        json.dump(chun_with_metadata,f)
    # print(text)
    return chun_with_metadata