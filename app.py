"""Streamlit entry point (starter UI only). Student 4 owns integration."""

"""LitMatch - AI-powered semantic book recommendation app."""

import logging
import streamlit as st

from src.recommender import load_recommender
from src.integration import get_recommendations
from src.config import load_config

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)

logger = logging.getLogger(__name__)

config = load_config()
from src.visualizations import (
    plot_genre_distribution,
    plot_rating_distribution,
    plot_description_length,
    plot_average_rating_by_genre,
)


# Page configuration
 
 
st.set_page_config(
    page_title="LitMatch",
    page_icon="📚",
    layout="wide",
)

st.title("📚 LitMatch")
st.subheader("Find your next favorite read.")
st.write(
    "Discover books that match your mood, interests, "
    "and the kind of stories you love."
)



# Load recommendation engine


@st.cache_resource(show_spinner="Loading the AI recommendation engine...")
def get_recommendation_resources():
    return load_recommender()


try:
    books, model, embeddings = get_recommendation_resources()
except Exception as error:
    logger.exception("Failed to load the recommendation engine.")
    st.error(f"Could not load the recommendation engine: {error}")
    st.stop()



# User preferences


st.divider()
st.header("Tell us what you feel like reading")

mood_options = {
    "No preference": "",
    "Happy and uplifting": "A happy, uplifting, and positive story",
    "Relaxed and peaceful": "A calm, peaceful, and relaxing story",
    "Curious and adventurous": "An exciting story full of adventure and discovery",
    "Mysterious and suspenseful": "A mysterious, suspenseful story with unexpected twists",
    "Emotional and thoughtful": "An emotional and thought-provoking story",
    "Dark and intense": "A dark, intense, and atmospheric story",
}

mood = st.selectbox(
    "How are you feeling today?",
    list(mood_options.keys()),
)

# Extract actual genres from the dataset

excluded_themes = {
    "sex",
    "sexual behavior surveys",
    "sex customs",
    "seduction",
    "adultery",
    "gay men",
    "abused wives",
    "courtship",
}

CATEGORY_MAP = {
    "Fantasy & Adventure": [
        "Fantasy", "Fantasy fiction", "Fantasy fiction, American",
        "Fantasy fiction, English", "Adventure fiction",
        "Adventure stories", "Adventure stories, American",
        "Adventure stories, English", "Fairy tales", "Arthurian romances",
    ],
    "Mystery & Crime": [
        "Detective and mystery stories",
        "Detective and mystery stories, American",
        "Detective and mystery stories, English",
        "Crime investigation", "Crime investigations",
        "True Crime", "Organized Crime", "Murder",
    ],
    "Romance & Drama": [
        "Drama", "American drama", "English drama",
        "French drama", "Love", "First loves", "Chick lit",
    ],
    "Horror & Suspense": [
        "Horror", "Horror stories", "Horror stories.",
        "Horror tales", "Horror tales, American",
        "Ghost stories", "Ghost stories, American", "Occult fiction",
    ],
    "Children's Books": [
        "Juvenile Fiction", "Juvenile Nonfiction",
        "Children's stories", "Children's stories, English",
        "Children's poetry, American", "Young Adult Fiction",
    ],
    "Biography & Memoir": [
        "Biography & Autobiography", "BIOGRAPHY & AUTOBIOGRAPHY",
        "Diaries", "Authors", "Essays",
    ],
    "History & Archaeology": [
        "History", "History, Modern", "Archaeological expeditions",
    ],
    "Arts & Literature": [
        "Literature", "Literary Criticism",
        "Literary Criticism & Collections", "Literary Collections",
        "Poetry", "Short stories", "Art", "Artists",
        "Music", "Performing Arts", "Photography", "Humor",
    ],
    "Comics & Graphic Novels": [
        "Comics & Graphic Novels", "Graphic novels",
        "Comic books, strips, etc",
    ],
    "Philosophy & Religion": [
        "Philosophy", "Religion", "Theology, Doctrinal",
        "Bible", "Buddhism", "Christianity",
    ],
    "Psychology & Self-Help": [
        "Psychology", "Self-Help", "Body, Mind & Spirit",
        "Human behavior", "Identity (Psychology)",
        "Emotional problems", "Adjustment (Psychology)",
    ],
    "Business & Social Sciences": [
        "Business & Economics", "Social Science",
        "Political Science", "Political science",
        "Economics", "Law",
    ],
    "Health & Lifestyle": [
        "Health & Fitness", "Medical", "Cooking",
        "Cookbooks", "Travel", "Sports & Recreation",
        "Gardening", "Games",
    ],
    "Science & Technology": [
        "Science", "Technology & Engineering",
        "Computers", "Computer science", "Mathematics",
        "Physics", "Zoology", "Nature",
    ],
    "Education & Language": [
        "Education", "Study Aids", "Reference",
        "Language Arts & Disciplines",
        "Foreign Language Study", "English language",
        "Language and languages",
    ],
}

# Collect the original genres available in the dataset
available_genres = set()

if "genres" in books.columns:
    for value in books["genres"].dropna():
        available_genres.update(
            genre.strip()
            for genre in str(value).split(";")
            if genre.strip()
        )

# Match the proposed categories to actual dataset values
genres_lookup = {
    genre.casefold(): genre
    for genre in available_genres
    if genre.casefold() not in excluded_themes
}

available_categories = {}

for category, source_genres in CATEGORY_MAP.items():
    matched_genres = list(dict.fromkeys(
        genres_lookup[genre.casefold()]
        for genre in source_genres
        if genre.casefold() in genres_lookup
    ))

    if matched_genres:
        available_categories[category] = matched_genres

themes = st.multiselect(
    "Which book categories interest you?",
    options=list(available_categories.keys()),
    placeholder="Choose one or more categories...",
)


description = st.text_area(
    "Describe the book you want to read (optional)",
    placeholder=(
        "For example: I want a fantasy novel with "
        "complex characters and beautiful worldbuilding."
    ),
    height=120,
)


things_to_avoid = st.text_input(
    "Things to Avoid (optional)",
    placeholder="For example: horror, violence, crime",
    help="Separate unwanted topics with commas."
)

st.caption(
    "Filtering is based on available book metadata "
    "and cannot guarantee the absence of unwanted content."
)

# Generate recommendations


if st.button("Find My Books ✨", type="primary", use_container_width=True):

    query_parts = []
    selected_genres = []

    # Add mood if selected
    if mood_options[mood]:
        query_parts.append(mood_options[mood])

    # Add selected categories
    if themes:
        selected_genres = list(dict.fromkeys(
            genre
            for category in themes
            for genre in available_categories[category]
        ))

        query_parts.append(
            "Book categories: " + ", ".join(selected_genres)
        )

    # Add description if provided
    if description.strip():
        query_parts.append(description.strip())

    # Check if the user entered any preferences
    if not query_parts:
        st.warning(
            "Please select a mood, choose themes, or describe your preferences."
        )

    else:
        query = ". ".join(query_parts)
        try:
            with st.spinner("Finding books that match your preferences..."):
                recommendations = get_recommendations(
                    query=query,
                    books=books,
                    model=model,
                    embeddings=embeddings,
                    things_to_avoid=things_to_avoid,
                    selected_genres=selected_genres,
                    top_n=config["recommendation_count"],
                )
            st.divider()
            st.header("Your Book Recommendations")
            st.caption(f"Based on your preferences: {query}")

            for rank, (_, book) in enumerate(
                recommendations.iterrows(), start=1
            ):
                with st.container(border=True):
                    st.subheader(f"{rank}. {book['title']}")

                    author = book.get("authors")
                    if author and str(author) != "nan":
                        st.write(f"**Author:** {author}")

                    rating = book.get("average_rating")
                    if rating is not None and rating == rating:
                        st.write(f"⭐ **Average rating:** {rating:.2f}/5")

                    score = float(book["similarity_score"])
                    st.metric(
                        "Semantic similarity score",
                        f"{score:.3f}",
                    )

                    genres = book.get("genres")
                    if genres and str(genres) != "nan":
                        st.write(f"**Genres:** {genres}")
                    with st.expander("Why This Book?"):
                        st.write(book["explanation"])
                    book_description = book.get("description")
                    if book_description and str(book_description) != "nan":
                        with st.expander("Read book description"):
                            st.write(book_description)

            if recommendations.empty:
                st.warning("No books match your preferences after filtering.")
            else:
                st.success("Your recommendations are ready!")

        except Exception as error:
            logger.exception("Recommendation generation failed.")
            st.error(f"Something went wrong: {error}")



# Dataset visualizations


st.divider()
st.header("Explore the Book Collection")
st.write("Discover more about the books in our dataset.")

with st.expander("View dataset visualizations"):

    chart_tabs = st.tabs([
        "Genres",
        "Ratings",
        "Descriptions",
        "Genre Ratings",
    ])

    with chart_tabs[0]:
        st.pyplot(plot_genre_distribution(books))

    with chart_tabs[1]:
        st.pyplot(plot_rating_distribution(books))

    with chart_tabs[2]:
        st.pyplot(plot_description_length(books))

    with chart_tabs[3]:
        st.pyplot(plot_average_rating_by_genre(books))


st.divider()
st.caption("LitMatch | Discover stories that match you. 📚")
