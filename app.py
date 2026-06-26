import streamlit as st
import pickle
import pandas as pd


def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
    recommended_movie = []
    for i in movies_list:
        movie_id = i[0]
        # fatch poster from API
        recommended_movie.append(movies.iloc[i[0]].title)
    return recommended_movie

movies_dict = pickle.load(open('movies_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)
similarity = pickle.load(open('similarity.pkl', 'rb'))
st.title('Movie Recommender System')

selected_movie_name = st.selectbox('Select Movie Recommendation', movies['title'].values)

if st.button('recommend'):
    recommendtioons  = recommend(selected_movie_name)
    for i in recommendtioons:
        st.write(i)