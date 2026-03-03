import streamlit as st
import pickle
import pandas as pd
import requests

# ---------------- FETCH POSTER FUNCTION ---------------- #
def fetch_poster(movie_id):
    try:
        url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=6ddc93496e6b67387fd121a418c59ff5&language=en-US"
        response = requests.get(url)
        data = response.json()

        # Check if poster_path exists and is not None
        if 'poster_path' in data and data['poster_path'] is not None:
            return "https://image.tmdb.org/t/p/w500/" + data['poster_path']
        else:
            return "https://via.placeholder.com/500x750?text=No+Image"

    except:
        return "https://via.placeholder.com/500x750?text=Error"


# ---------------- LOAD DATA ---------------- #
movies = pickle.load(open('movies.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

movies_list = movies['title'].values


# ---------------- RECOMMEND FUNCTION ---------------- #
def recommend(movie):
    recommended_movie_names = []
    recommended_movie_posters = []

    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]

    movies_list_sorted = sorted(list(enumerate(distances)),
                                reverse=True,
                                key=lambda x: x[1])[1:6]  # Top 5

    for i in movies_list_sorted:
        movie_id = movies.iloc[i[0]].movie_id

        recommended_movie_names.append(movies.iloc[i[0]].title)
        recommended_movie_posters.append(fetch_poster(movie_id))

    return recommended_movie_names, recommended_movie_posters


# ---------------- STREAMLIT UI ---------------- #
st.title("🎬 Movie Recommender System")

selected_movie_name = st.selectbox(
    "Select a movie",
    movies_list
)

if st.button("Recommend"):
    names, posters = recommend(selected_movie_name)

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.text(names[0])
        st.image(posters[0])

    with col2:
        st.text(names[1])
        st.image(posters[1])

    with col3:
        st.text(names[2])
        st.image(posters[2])

    with col4:
        st.text(names[3])
        st.image(posters[3])

    with col5:
        st.text(names[4])
        st.image(posters[4])

