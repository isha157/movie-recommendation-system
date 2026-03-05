import pandas as pd

# load datasets
movies = pd.read_csv("movies.csv")
ratings = pd.read_csv("ratings.csv")

# merge datasets
data = pd.merge(ratings, movies, on="movieId")

# create user-movie rating matrix
movie_matrix = data.pivot_table(index="userId", columns="title", values="rating")

# get user input
movie_input = input("Enter a movie name: ").lower()

# find matching movie
matches = [title for title in movie_matrix.columns if movie_input in title.lower()]

if len(matches) == 0:
    print("Movie not found in dataset.")
else:
    movie_name = matches[0]
    print("\nSelected movie:", movie_name)

    # get ratings of the selected movie
    movie_ratings = movie_matrix[movie_name]

    # calculate similarity
    similar_movies = movie_matrix.corrwith(movie_ratings)

    corr_movies = pd.DataFrame(similar_movies, columns=["Similarity"])
    corr_movies.dropna(inplace=True)

    # add rating count
    rating_count = data.groupby("title")["rating"].count()
    corr_movies["Rating_Count"] = rating_count

    # add average rating
    avg_rating = data.groupby("title")["rating"].mean()
    corr_movies["Average_Rating"] = avg_rating

    # filter movies with many ratings
    recommendations = corr_movies[
        (corr_movies["Rating_Count"] > 50) &
        (corr_movies["Average_Rating"] > 3.0)
    ]

    # sort recommendations
    recommendations = recommendations.sort_values(
        by=["Similarity", "Average_Rating"],
        ascending=False
    )

    print("\nTop Recommended Movies:\n")

    top_movies = recommendations.iloc[1:11]

    for movie, row in top_movies.iterrows():
        print(
            f"{movie} | ⭐ {row['Average_Rating']:.2f} | "
            f"👥 {int(row['Rating_Count'])} ratings | "
            f"Similarity: {row['Similarity']:.2f}"
        )