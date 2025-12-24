import pandas as pd
import numpy as np

from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel

from textblob import TextBlob


movies = pd.read_csv("data/movies.csv")
ratings = pd.read_csv("data/ratings.csv")

data = pd.merge(ratings, movies, on="movieId")


user_movie_matrix = data.pivot_table(
    index="userId",
    columns="movieId",
    values="rating"
).fillna(0)

user_similarity = cosine_similarity(user_movie_matrix)


def user_based_recommend(user_id, top_n=5):
    similar_users = user_similarity[user_id - 1].argsort()[::-1][1:6]
    recommended_movies = []

    for user in similar_users:
        liked_movies = user_movie_matrix.iloc[user][user_movie_matrix.iloc[user] >= 4].index
        recommended_movies.extend(liked_movies)

    recommended_movies = list(set(recommended_movies))
    return movies[movies["movieId"].isin(recommended_movies)]["title"].head(top_n).tolist()


movies["genres"] = movies["genres"].str.replace("|", " ", regex=False)

tfidf = TfidfVectorizer(stop_words="english")
tfidf_matrix = tfidf.fit_transform(movies["genres"])

content_similarity = linear_kernel(tfidf_matrix, tfidf_matrix)


def content_based_recommend(movie_title, top_n=5):
    index = movies[movies["title"] == movie_title].index[0]
    scores = list(enumerate(content_similarity[index]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)[1:top_n+1]
    movie_indices = [i[0] for i in scores]
    return movies.iloc[movie_indices]["title"].tolist()


def sentiment_score(text):
    return TextBlob(text).sentiment.polarity


def hybrid_recommend(user_id, movie_title, top_n=5):
    user_recs = user_based_recommend(user_id, top_n)
    content_recs = content_based_recommend(movie_title, top_n)
    final_recs = list(set(user_recs).union(set(content_recs)))
    return final_recs[:top_n]


if __name__ == "__main__":
    print("User-Based Recommendation:")
    print(user_based_recommend(1))

    print("\nContent-Based Recommendation:")
    print(content_based_recommend("Toy Story (1995)"))

    print("\nHybrid Recommendation:")
    print(hybrid_recommend(1, "Toy Story (1995)"))

    print("\nMovie Recommendation System is working successfully!")
