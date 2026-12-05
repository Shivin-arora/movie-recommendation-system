
import streamlit as st
import requests
import pandas as pd

st.title("🎬 Movie Recommendation System")

# Get all movies from FastAPI
response = requests.get("http://127.0.0.1:8000/movies")

movies = response.json()

st.subheader("All Movies")

# Display movies in a clickable table
selected = st.dataframe(
    pd.DataFrame(movies, columns=["Movie Title"]),
    hide_index=True,
    on_select="rerun",
    selection_mode="single-row"
)

# Get selected movie
if selected.selection.rows:

    index = selected.selection.rows[0]
    movie = movies[index]

    st.subheader(f"Movies similar to {movie}")

    # Get recommendations from FastAPI
    response = requests.post(
        "http://127.0.0.1:8000/recommend",
        json=movie
    )

    if response.status_code == 200:

        recommendations = response.json()["recommendations"]

        for name in recommendations:
            st.write("~", name)

    else:
        st.error("Couldn't find recommendations for the selected movie.")

