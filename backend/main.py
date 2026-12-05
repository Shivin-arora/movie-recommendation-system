from fastapi import FastAPI,HTTPException,Body
import pandas as pd
import pickle
from sklearn.metrics.pairwise import cosine_similarity
from huggingface_hub import hf_hub_download
import pandas as pd
import pickle

repo_id = "shivinarora/movie-recommendation-model"

df_path = hf_hub_download(repo_id=repo_id, filename="df.pkl")
indices_path = hf_hub_download(repo_id=repo_id, filename="indices.pkl")
tfidf_path = hf_hub_download(repo_id=repo_id, filename="tfidf_matrix.pkl")

app=FastAPI()

#reading the model files 
df = pd.read_pickle(df_path)

with open(indices_path, "rb") as f:
    indices = pickle.load(f)

with open(tfidf_path, "rb") as f:
    tfidf_matrix = pickle.load(f)



#function to get the recommendations based on the movie title
def recommend(title,n=10):

    if title not in indices:
        return None

    idx=indices[title]
  
    sim_score=cosine_similarity(tfidf_matrix[idx],tfidf_matrix).flatten()

    similar_idx=sim_score.argsort()[::-1][1:n+1]

    return df["title"].iloc[similar_idx].tolist()


#routes for the API
@app.get("/")
def home():
    return {"message":"Movie Recommendation API"}

@app.get("/movies")
def get_movies():
    return df["title"].dropna().tolist()

@app.post("/recommend")
def get_recommendations(title:str=Body(...)):

    result=recommend(title)

    if result is None:
        raise HTTPException(404,"Movie not found")

    return {
        "movie":title,
        "recommendations":result
    }

