import requests
import os
import json
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import joblib
def create_embeddings(text_lst):
    r = requests.post("http://localhost:11434/api/embed", json={
        "model": "bge-m3",
        "input": text_lst
    })
    embeddings = r.json()["embeddings"]
    return embeddings


def send_chunks():
    jsons=os.listdir("jsons")
    # print(jsons)
    my_dict=[]
    chunk_id=0
    for json_file in jsons:
        with open(f"jsons/{json_file}") as f:
            content=json.load(f)
            # print(type(content))
            # print(content['chunks'][:2])
        print(f"create embeddings for {json_file}")
        embeddings=create_embeddings([c['text'] for c in content['chunks']])
            # print(content)
        for i,chunk in enumerate(content['chunks']):
            # print(chunk)
            chunk['chunk_id']=chunk_id
                        
            chunk['embedding']=embeddings[i]
            chunk_id+=1
            my_dict.append(chunk)
            
        
    # print(my_dict)  
    df=pd.DataFrame.from_records(my_dict)
    os.makedirs("embeddings",exist_ok=True)
    #save this dataframe 
    joblib.dump(df, "embeddings/embeddings.joblib")
    # return df
