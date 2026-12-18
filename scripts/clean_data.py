"""
Movie Rating Analysis (MovieLens 100K) — Data Cleaning & Preparation Script
Author: Aman Singh

Transforms raw MovieLens 100K files (u.data and u.item) into three clean,
star-schema-ready CSV tables for Power BI modeling:
  1. Ratings.csv     (Fact table)
  2. Movies.csv      (Dimension table)
  3. MovieGenres.csv (Bridge table for many-to-many genre filtering)
"""

import os
import pandas as pd

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------
RAW_DIR = "data/raw"
OUT_DIR = "data"
os.makedirs(OUT_DIR, exist_ok=True)

GENRE_COLUMNS = [
    "Unknown", "Action", "Adventure", "Animation", "Children's", "Comedy",
    "Crime", "Documentary", "Drama", "Fantasy", "Film-Noir", "Horror",
    "Musical", "Mystery", "Romance", "Sci-Fi", "Thriller", "War", "Western"
]


def clean_ratings(raw_path: str) -> pd.DataFrame:
    """Load u.data, convert Unix timestamps, validate ratings, and deduplicate."""
    cols = ["user_id", "movie_id", "rating", "unix_timestamp"]
    df = pd.read_csv(raw_path, sep="\t", names=cols, encoding="latin-1")

    # Convert Unix timestamp to full datetime and date-only columns
    df["timestamp"] = pd.to_datetime(df["unix_timestamp"], unit="s")
    df["rated_date"] = df["timestamp"].dt.date

    # Keep only valid ratings (1-5) and drop missing/duplicate rows
    df = df.dropna(subset=["user_id", "movie_id", "rating", "timestamp"])
    df = df[df["rating"].between(1, 5)]
    df = df.drop_duplicates(subset=["user_id", "movie_id", "unix_timestamp"])

    df = df[["user_id", "movie_id", "rating", "timestamp", "rated_date"]]
    return df


def clean_movies_and_genres(raw_path: str) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Load u.item, extract release year, and build normalized Movies & MovieGenres tables."""
    cols = [
        "movie_id", "title", "release_date", "video_release_date", "imdb_url"
    ] + GENRE_COLUMNS
    df = pd.read_csv(raw_path, sep="|", names=cols, encoding="latin-1")

    # Parse release date and extract integer release year
    df["release_date"] = pd.to_datetime(df["release_date"], errors="coerce")
    df = df.dropna(subset=["title", "release_date"])
    df["release_year"] = df["release_date"].dt.year.astype(int)
    df["release_date"] = df["release_date"].dt.strftime("%Y-%m-%d")
    df["title"] = df["title"].str.strip()

    # Build pipe-separated genres summary column for Movies.csv
    def join_genres(row) -> str:
        active = [g for g in GENRE_COLUMNS if row[g] == 1]
        return " | ".join(active) if active else "Unknown"

    df["genres"] = df.apply(join_genres, axis=1)

    movies_df = (
        df[["movie_id", "title", "release_date", "release_year", "genres"]]
        .drop_duplicates(subset=["movie_id"])
        .reset_index(drop=True)
    )

    # Unpivot binary genre flags into a normalized MovieGenres bridge table
    movie_genres_df = df.melt(
        id_vars=["movie_id"],
        value_vars=GENRE_COLUMNS,
        var_name="genre",
        value_name="is_present",
    )
    movie_genres_df = (
        movie_genres_df[movie_genres_df["is_present"] == 1][["movie_id", "genre"]]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    return movies_df, movie_genres_df


def main() -> None:
    ratings_path = os.path.join(RAW_DIR, "u.data")
    movies_path = os.path.join(RAW_DIR, "u.item")

    ratings_df = clean_ratings(ratings_path)
    movies_df, movie_genres_df = clean_movies_and_genres(movies_path)

    # Keep only ratings that match valid cleaned movies
    ratings_df = ratings_df[ratings_df["movie_id"].isin(movies_df["movie_id"])]

    # Save cleaned outputs
    ratings_df.to_csv(os.path.join(OUT_DIR, "Ratings.csv"), index=False)
    movies_df.to_csv(os.path.join(OUT_DIR, "Movies.csv"), index=False)
    movie_genres_df.to_csv(os.path.join(OUT_DIR, "MovieGenres.csv"), index=False)

    print("Data cleaning complete!")
    print(f"  Ratings.csv     : {len(ratings_df):,} rows x {ratings_df.shape[1]} cols")
    print(f"  Movies.csv      : {len(movies_df):,} rows x {movies_df.shape[1]} cols")
    print(f"  MovieGenres.csv : {len(movie_genres_df):,} rows x {movie_genres_df.shape[1]} cols")


if __name__ == "__main__":
    main()
