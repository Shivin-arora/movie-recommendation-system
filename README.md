
# 🎬 Movie Recommendation System

A content-based movie recommendation system built using **Machine Learning, Natural Language Processing (NLP), TF-IDF Vectorization, and Cosine Similarity**.

[🚀 Live Demo](https://movie-recommendation-system-shivin.streamlit.app/) · [📂 GitHub Repository](https://github.com/Shivin-arora/movie-recommendation-system)

---

## 🎥 About

This project recommends movies similar to a user's selected movie by analyzing movie metadata and identifying content similarities.

It uses NLP to process movie information, TF-IDF to convert text into numerical vectors, and Cosine Similarity to find the most similar movies.

## ⚡ How It Works

```text
Movie Dataset
      |
      v
Data Preprocessing
      |
      v
TF-IDF Vectorization
      |
      v
Cosine Similarity
      |
      v
Top Movie Recommendations
```

## 🧠 Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| NLP | Text processing |
| Pandas & NumPy | Data manipulation |
| Scikit-learn | Machine Learning |
| TF-IDF | Feature extraction |
| Cosine Similarity | Similarity calculation |
| FastAPI | Backend |
| Streamlit | Frontend |
| Hugging Face | Model hosting |

## 🏗️ Architecture

- **User:** Selects a movie.
- **Streamlit Frontend:** Provides the user interface.
- **FastAPI Backend:** Handles recommendation requests.
- **Recommendation Engine:** Processes movie data and calculates similarity.
- **TF-IDF:** Converts movie text into numerical vectors.
- **Cosine Similarity:** Finds movies similar to the selected movie.
- **Output:** Displays recommended movies to the user.

## 📸 Screenshots

### Application Homepage

![Homepage](screenshots/homepage.png)

### Movie Recommendations

![Recommendations](screenshots/recommendations.png)

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/Shivin-arora">Shivin Arora</a>
</p>
