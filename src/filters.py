
"""Student 5: Metadata-supported book and category filtering."""

import logging
import re
import pandas as pd

logger = logging.getLogger(__name__)


DEFAULT_EXCLUSIONS = (
    "sex",
    "sexual",
    "sexually explicit",
    "erotic",
    "erotica",
    "pornography",
    "pornographic",
    "explicit sexual content",
    "nudity",
    "incest",
    "rape",
)


def filter_books(
    books,
    things_to_avoid=None,
    selected_genres=None,
    exclude_inappropriate=True
):
    """Filter books by unwanted keywords and selected genres."""

    if not isinstance(books, pd.DataFrame):
        raise TypeError("Books must be a pandas DataFrame.")

    if isinstance(things_to_avoid, str):
        things_to_avoid = things_to_avoid.split(",")

    terms = [
        term.strip().lower()
        for term in (things_to_avoid or [])
        if term.strip()
    ]

    # Automatic inappropriate-content exclusions
    if exclude_inappropriate:
        terms.extend(DEFAULT_EXCLUSIONS)

    terms = list(dict.fromkeys(terms))

    filtered = books.copy()

    # Filter unwanted keywords
    for term in terms:
        pattern = r"\b" + re.escape(term) + r"\b"

        mask = pd.Series(False, index=filtered.index)

        for column in ["title", "genres", "description"]:
            if column in filtered.columns:
                mask |= (
                    filtered[column]
                    .fillna("")
                    .astype(str)
                    .str.contains(
                        pattern,
                        case=False,
                        regex=True
                    )
                )

        filtered = filtered.loc[~mask]

    # Strict filtering by selected genres
    if selected_genres:
        if isinstance(selected_genres, str):
            selected_genres = [selected_genres]

        allowed_genres = {
            genre.strip().casefold()
            for genre in selected_genres
            if genre.strip()
        }

        if "genres" not in filtered.columns:
            return filtered.iloc[0:0].copy()

        def matches_genre(value):
            if pd.isna(value):
                return False

            book_genres = {
                genre.strip().casefold()
                for genre in str(value).split(";")
                if genre.strip()
            }

            return bool(book_genres & allowed_genres)

        filtered = filtered.loc[
            filtered["genres"].apply(matches_genre)
        ]

    logger.info(
        "Excluded %d books based on content and genre filters.",
        len(books) - len(filtered)
    )

    return filtered.copy()
