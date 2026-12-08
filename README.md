# Bollywood Movie Recommender

Pick a Hindi movie and get 1 to 10 similar movies with posters.

## How it works
1. Clean the data and keep Hindi movies
2. Combine genre, director, cast and story into tags
3. Convert tags to numbers using TF-IDF
4. Find similar movies using K-Nearest Neighbors (cosine distance)

## Tools
Python, Pandas, Scikit-learn, Streamlit

## Run
    pip install -r requirements.txt
    python -m streamlit run app.py

## Dataset
[Hollywood and Bollywood Movies Dataset (Kaggle)](https://www.kaggle.com/datasets/darpananand07/hollywood-and-bollywood-movies-dataset)

## Team
- Krish
- Madhu