import pickle
import streamlit as st

# page heading
st.set_page_config(page_title="Bollywood Movie Recommender", page_icon="🎬", layout="wide")
st.title("🎬 Bollywood Movie Recommender")
st.write("Pick a movie you like and get similar movies.")

# load saved files
with open("model/movies.pkl", "rb") as file:
    movies = pickle.load(file)
with open("model/vectors.pkl", "rb") as file:
    vectors = pickle.load(file)
with open("model/knn.pkl", "rb") as file:
    model = pickle.load(file)

# user input
name = st.selectbox("Choose a movie", movies["Title"])
count = st.number_input("How many movies? (1 to 10)", min_value=1, max_value=10, value=5)

if st.button("Recommend"):
    index = movies[movies["Title"] == name].index[0]
    distances, indices = model.kneighbors(vectors[index], n_neighbors=count + 1)

    # 5 movies in one row
    for position, i in enumerate(indices[0][1:]):
        if position % 5 == 0:
            columns = st.columns(5)

        movie = movies.iloc[i]
        with columns[position % 5]:
            if isinstance(movie["poster_path"], str):
                st.image("https://image.tmdb.org/t/p/w500" + movie["poster_path"])
            st.write(movie["Title"])
            st.caption(f"Rating: {movie['vote_average']}")