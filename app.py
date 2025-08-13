from pathlib import Path
import streamlit as st
import pandas as pd
import pickle
import gzip

BASE_DIR = Path(__file__).resolve().parent

# Load movie list (unchanged)
with open(BASE_DIR / "movie_list.pkl", "rb") as f:
    movies_dict = pickle.load(f)

# Load compressed similarity matrix
with gzip.open(BASE_DIR / "similarity.pkl.gz", "rb") as f:
    similarity = pickle.load(f)

movies = pd.DataFrame(movies_dict)
movie_titles = movies['title'].values

def recommend(movie):
    idx = movies[movies['title'] == movie].index[0]
    distances = list(enumerate(similarity[idx]))
    distances.sort(key=lambda x: x[1], reverse=True)
    return [movies.iloc[i[0]].title for i in distances[1:6]]

st.title("🎬 Movie Recommendation System")
selected_movie = st.selectbox("Select a movie", movie_titles)
if st.button("Show Recommendations"):
    st.subheader("Recommended Movies:")
    for i, m in enumerate(recommend(selected_movie), 1):
        st.write(f"{i}. {m}")
