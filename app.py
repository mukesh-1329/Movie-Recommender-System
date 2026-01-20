import pickle
import streamlit as st
import requests

# -------------------- Page Config --------------------
st.set_page_config(
    page_title="Movie Recommender",
    page_icon="🎬",
    layout="wide"
)

# -------------------- Custom CSS --------------------
st.markdown("""
<style>
body {
    background-color: #0e1117;
    color: black;
}
.movie-title {
    text-align: center;
    font-weight: bold;
    margin-top: 10px;
}
.poster {
    border-radius: 10px;
}
.sidebar-title {
    font-size: 22px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# -------------------- Functions --------------------
def fetch_poster(movie_title):
    api_key = "b2be0336"  # replace with your real key
    try:
        url = f"https://www.omdbapi.com/?t={movie_title}&apikey={api_key}"
        data = requests.get(url, timeout=5).json()
        return data.get('Poster') if data.get('Poster') != "N/A" else \
               "https://via.placeholder.com/300x450?text=No+Image"
    except:
        return "https://via.placeholder.com/300x450?text=No+Image"


def recommend(movie):
    index = movies[movies['title'] == movie].index[0]
    distances = sorted(
        list(enumerate(similarity[index])),
        reverse=True,
        key=lambda x: x[1]
    )

    movie_names, movie_posters = [], []
    for idx in distances[1:6]:
        title = movies.iloc[idx[0]].title
        movie_names.append(title)
        movie_posters.append(fetch_poster(title))

    return movie_names, movie_posters

# -------------------- Load Data --------------------
movies = pickle.load(open('movie_list.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

# -------------------- Main UI --------------------
st.markdown("<h1 style='text-align:center;'>🎬 Movie Recommender System</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>Find movies similar to your favorites</p>", unsafe_allow_html=True)
st.divider()

# -------------------- Sidebar --------------------
st.sidebar.markdown("<div class='sidebar-title'>🎥 Select a Movie</div>", unsafe_allow_html=True)
selected_movie = st.sidebar.selectbox(
    "Choose a movie",
    movies['title'].values
)

if st.sidebar.button("🎯 Recommend Movies"):
    with st.spinner("Finding recommendations..."):
        names, posters = recommend(selected_movie)

    st.subheader("✨ Recommended For You")
    cols = st.columns(5)

    for i in range(5):
        with cols[i]:
            st.image(posters[i], use_container_width=True)
            st.markdown(
                f"<div class='movie-title'>{names[i]}</div>",
                unsafe_allow_html=True
            )
