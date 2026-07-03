import streamlit as st
import pandas as pd
def load_css():
    with open("style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

st.set_page_config(page_title="Movie Recommendation System")

st.title("🎬 Movie Recommendation System")

# Load dataset
movies = pd.read_csv("movies.csv")

# Split genres
movies["genres"] = movies["genres"].fillna("Unknown")

# Create genre list
genre_list = set()

for g in movies["genres"]:
    for genre in g.split("|"):
        genre_list.add(genre)

genre_list = ["All"] + sorted(list(genre_list))

# Sidebar
st.sidebar.header("Movie Filter")

selected_genre = st.sidebar.selectbox(
    "Select Genre",
    genre_list
)

# Filter movies
if selected_genre == "All":
    filtered = movies
else:
    filtered = movies[
        movies["genres"].str.contains(selected_genre, case=False)
    ]

# Search
search = st.text_input("Search Movie")

if search:
    filtered = filtered[
        filtered["title"].str.contains(search, case=False)
    ]

st.subheader("Movies")

st.dataframe(
    filtered[["title", "genres"]],
    use_container_width=True
)

# Select movie
movie = st.selectbox(
    "Choose a Movie",
    movies["title"]
)

selected = movies[movies["title"] == movie].iloc[0]

# Movie Details
st.markdown(f"""
<div class="movie-card">
<h2>{selected['title']}</h2>
<p><b>🎭 Genres:</b> {selected['genres']}</p>
</div>
""", unsafe_allow_html=True)

# Recommendation
st.subheader("Recommended Movies")

movie_genres = selected["genres"].split("|")

recommend = movies[
    movies["genres"].apply(
        lambda x: any(g in x for g in movie_genres)
    )
]

recommend = recommend[
    recommend["title"] != selected["title"]
]

if len(recommend) > 0:
    st.dataframe(
        recommend[["title", "genres"]].head(10),
        use_container_width=True
    )
else:
    st.info("No similar movies found.")