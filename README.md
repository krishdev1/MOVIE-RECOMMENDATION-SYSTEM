 Bollywood Movie Recommendation System

A college project made by Krish and Madhu to learn Machine Learning.
Select a Hindi movie and the app suggests 1 to 10 similar movies with posters.

## How it works
1. We loaded the movie data using Pandas
2. We cleaned it and kept only Hindi movies (852 movies)
3. We joined genre, director, cast and story into one "tags" column
4. We converted the tags into numbers using TF-IDF
5. We used K-Nearest Neighbors with cosine distance to find similar movies
6. We made the web app using Streamlit

## Tools used
Python, Pandas, Scikit-learn, Streamlit, VS Code, Jupyter Notebook

## How to run
    pip install -r requirements.txt
    python -m streamlit run app.py

## Dataset
[Hollywood and Bollywood Movies Dataset from Kaggle](https://www.kaggle.com/datasets/darpananand07/hollywood-and-bollywood-movies-dataset)

## Limitations
- Only has Hindi movies from 2012 to 2022
- Suggestions depend on movie details, not on user ratings
- Some suggestions may not feel very similar

## Team
Krish and Madhu worked on this project together, including the data cleaning and the ML model.
