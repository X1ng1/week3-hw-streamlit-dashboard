import streamlit as st
import pandas as pd
import altair as alt

st.set_page_config(
    page_title="Movie Ratings Dashboard",
    layout="wide",
    initial_sidebar_state="expanded")

alt.themes.enable("dark")

df_movies = pd.read_csv('data/movie_ratings.csv')

def genre_breakdown(input_df):
    genre_counts = input_df['genres'].value_counts().reset_index()
    genre_counts.columns = ['Genre', 'Count']
    pie_chart = alt.Chart(genre_counts).mark_arc().encode(
        theta=alt.Theta(field="Count", type="quantitative"),
        color=alt.Color(field="Genre", type="nominal"),
        tooltip=[alt.Tooltip(field="Genre", type="nominal"),
                 alt.Tooltip(field="Count", type="quantitative")]
    ).properties(
        width=400,
        height=350
    )
    return pie_chart

def highest_ratings(input_df):
    avg_rating = input_df.groupby('genres')['rating'].mean()
    top_genres = avg_rating.sort_values(ascending=False).head(10).reset_index()
    top_genres.columns = ['Genre', 'Average Rating']
    bar_chart = alt.Chart(top_genres).mark_bar(color="#6DC8E4").encode(
        x = alt.X('Genre:N', sort=None),
        y = alt.Y('Average Rating:Q')
    ).properties(
        width=400,
        height=350
    )
    return bar_chart

def rating_across_years(input_df):
    ratings_by_year = input_df.groupby('year')['rating'].mean().reset_index()
    line_chart = alt.Chart(ratings_by_year).mark_line(point=True, color="#6DC8E4").encode(
        x=alt.X('year:O', title='Year'),
        y=alt.Y('rating:Q', title='Average Rating'),
        tooltip=[alt.Tooltip(field="year", type="ordinal"),
                 alt.Tooltip(field="rating", type="quantitative")]
    ).properties(
        width=800,
        height=400
    )
    return line_chart

def highest_rated_movies(input_df):
    movie_stats = input_df.groupby('title').agg(
        avg_rating=('rating', 'mean'),
        num_ratings=('rating', 'count')
    ).reset_index()
    filtered = movie_stats[movie_stats['num_ratings'] >= 150]
    top5_movies = filtered.sort_values(by='avg_rating', ascending=False).head(5)
    return top5_movies
    


col = st.columns((3.5, 4.5, ), gap="medium")
with col[0]:
    st.markdown("#### Genre Breakdown")
    pie_chart = genre_breakdown(df_movies)
    st.altair_chart(pie_chart, use_container_width=True)

    st.markdown("#### Top 10 Movie Genres by Average Rating")
    bar_chart = highest_ratings(df_movies)
    st.altair_chart(bar_chart, use_container_width=True)

with col[1]:
    st.markdown("#### Movie Ratings Over the Years")
    line_chart = rating_across_years(df_movies)
    st.altair_chart(line_chart, use_container_width=True)

    st.markdown("#### Top 5 Highest Rated Movies")
    top5_movies_df = highest_rated_movies(df_movies)
    top5_movies_df.columns = ['Movie Title', 'Average Rating', 'Number of Ratings']
    st.dataframe(top5_movies_df, use_container_width=True)
