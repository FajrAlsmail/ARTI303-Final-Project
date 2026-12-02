
"""Student 5: Evidence-based book recommendation explanations."""

import logging
import re
import pandas as pd

logger = logging.getLogger(__name__)


def generate_explanation(book, query=""):
    """Explain a recommendation using available book metadata."""

    reasons = []

    # Semantic similarity
    score = book.get("similarity_score")

    if score is not None and pd.notna(score):
        reasons.append(
            f"Semantic similarity to your request: {float(score):.3f}."
        )

    # Available genres
    genres = book.get("genres")

    if genres is not None and pd.notna(genres):
        reasons.append(f"Book genres: {genres}.")

    # Matching keywords
    description = book.get("description")

    if description is not None and pd.notna(description):
        query_words = set(re.findall(r"\b\w{4,}\b", query.lower()))
        description_words = set(
            re.findall(r"\b\w{4,}\b", str(description).lower())
        )

        stop_words = {
            "want", "with", "book", "about",
            "that", "this", "have", "from"
        }

        matching_words = sorted(
            (query_words & description_words) - stop_words
        )

        if matching_words:
            reasons.append(
                "Matching description keywords: "
                + ", ".join(matching_words) + "."
            )

    # Available rating
    rating = book.get("average_rating")

    if rating is not None and pd.notna(rating):
        reasons.append(f"Average rating: {float(rating):.1f}/5.")

    if not reasons:
        logger.warning("Insufficient metadata for explanation.")
        return "Insufficient information to explain this recommendation."

    return " ".join(reasons)
