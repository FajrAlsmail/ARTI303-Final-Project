
"""Student 5: Integration of filtering and AI recommendations."""

import logging

from src.filters import filter_books
from src.explanations import generate_explanation
from src.recommender import recommend_books

logger = logging.getLogger(__name__)


def get_recommendations(
    query,
    books,
    model,
    embeddings,
    things_to_avoid=None,
    top_n=5,
    selected_genres=None
):
    """Generate filtered recommendations with explanations."""

    if len(books) != len(embeddings):
        raise ValueError("Books and embeddings do not match.")

    # Ensure book indices match embedding positions
    books = books.reset_index(drop=True)

    # Apply Things to Avoid
    filtered_books = filter_books(
        books,
        things_to_avoid=things_to_avoid,
        selected_genres=selected_genres,
        exclude_inappropriate=True
    )

    if filtered_books.empty:
        logger.warning("No books remain after filtering.")
        return filtered_books.assign(explanation="", similarity_score=0.0)

    # Keep embeddings aligned with filtered books
    filtered_embeddings = embeddings[
        filtered_books.index.to_numpy()
    ]

    # Generate AI recommendations
    recommendations = recommend_books(
        query=query,
        books=filtered_books,
        model=model,
        embeddings=filtered_embeddings,
        top_n=top_n
    )

    # Add Why This Book explanations
    recommendations["explanation"] = recommendations.apply(
        lambda book: generate_explanation(book, query),
        axis=1
    )

    logger.info(
        "Generated %d recommendations.",
        len(recommendations)
    )

    return recommendations
