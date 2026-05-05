import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import joblib
import requests

def create_embedding(text_list):
    r = requests.post("http://localhost:11434/api/embed", json = {
        "model": "bge-m3",
        "input": text_list
    })
    embedding = r.json()["embeddings"]
    return embedding

def inference(prompt):
    r = requests.post("http://localhost:11434/api/generate", json = {
        "model": "llama3.2",
        "prompt": prompt,
        "stream" : False
    # Placeholder for actual inference logic
    })
    response = r.json()
    print(response)
    
    return response

    

df = joblib.load('embeddings.joblib')


incoming_query = input("Ask a question: ")
question_embedding = create_embedding([incoming_query])[0]


# print(np.vstack(df['embedding'].values))
# print(np.vstack(df['embedding'].shape))# npvstack 2dim mei convert kar deta hai 

#find similarities of question embeddings with other embeddings 
similarities = cosine_similarity(np.vstack(df['embedding']), [question_embedding]).flatten()
#print(similarities)
top_results = 5
max_indx = similarities.argsort()[::-1][0:top_results]
#print(max_indx)
new_df = df.loc[max_indx]
#print(new_df[["title","number","text"]])

prompt = f''' I am teaching dsa array part  here are video subtitle  chunks containing video title ,video number , start time in second , end time in seconds ,the text at that time :

{new_df[["title" , "number", "start" , "end" , "text"]].to_json(orient = "records")}

-----------------------------------------

"{incoming_query}"
user asked the question related to video chunks, you have to answer in a human way(don't mention the above format,it's just for you )where and how much content is taught where(in which video and at what timestamp) and guide the user to go that video . If user asks unrealted questions tell him that you can answers only related to the course 
'''

with open("prompt.txt" , "w") as f:
    f.write(prompt)


response = inference(prompt)["response"]
print(response)

with open("response.txt" , "w") as f:
    f.write(response)
# for index , item in  new_df.iterrows():
#     print(index,item["title"], item["number"], item["text"], item["start"] , item