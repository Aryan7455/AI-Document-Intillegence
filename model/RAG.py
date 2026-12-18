import requests
import os
import json
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import joblib
from openai import OpenAI


def create_embeddings2(text_lst):
    r = requests.post(
        "http://localhost:11434/api/embed", json={"model": "bge-m3", "input": text_lst}
    )
    embeddings = r.json()["embeddings"]
    return embeddings


def inference(prompt, question, new_df):

    context = "\n".join(new_df["text"].tolist())

    final_prompt = f"""
    {prompt}

    Relevant Data:
    {context}

    User Question:
    {question}
    user asked a question based on the above context, please provide a detailed and accurate response to the user's question from the context.
      If the answer is not present in the context, please respond with "I don't know" or "The answer is not available in the provided context."



    """

    r = requests.post(
        "http://localhost:11434/api/generate",
        json={"model": "llama3.2", "prompt": final_prompt, "stream": False},
        timeout=300,
    )

    response = r.json()

    print(response)

    return response.get("response", "")


# def inference_openai(prompt):
#     response=client.responses.create(
#         model="gpt-5",
#         input=prompt
#     )
#     return response.output_text


def response(prompt, query_embedding, question):

    df = joblib.load("embeddings/embeddings.joblib")
    # print("Stored embeddings:", np.vstack(df['embedding']).shape)

    # print("Query embedding:", np.array(query_embedding).shape)
    # query_embedding = np.array(query_embedding).reshape(1, -1)

    # incoming_query=input("Enter your query: ")
    # query_embedding=create_embeddings2([incoming_query])[0]

    similarites = cosine_similarity(
        np.vstack(df["embedding"]), query_embedding
    ).flatten()

    top_result = 3
    max_index = similarites.argsort()[::-1][0:top_result]

    new_df = df.iloc[max_index]

    with open("prompt.txt", "w") as f:
        f.write(prompt)

    response = inference(prompt, question, new_df)
    print(response)

    # with open("response.txt","w") as f:
    #     f.write(response)

    return response
