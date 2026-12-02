
"""Student 5: Metadata-supported book exclusions."""

import logging
import re
import pandas as pd

logger = logging.getLogger(__name__)


def filter_books(books, things_to_avoid=None):
    """Exclude books with matching metadata."""

    if not isinstance(books, pd.DataFrame):
        raise TypeError("Books must be a pandas DataFrame.")

    if not things_to_avoid:
        return books.copy()

    if isinstance(things_to_avoid, str):
        things_to_avoid = things_to_avoid.split(",")

    terms = [
        term.strip().lower()
        for term in things_to_avoid
        if term.strip()
    ]

    filtered = books.copy()

    for term in terms:
        pattern = r"\b" + re.escape(term) + r"\b"

        mask = pd.Series(False, index=filtered.index)

        for column in ["title", "genres", "description"]:
            if column in filtered.columns:
                mask |= filtered[column].fillna("").astype(str).str.contains(
                    pattern, case=False, regex=True
                )

        filtered = filtered.loc[~mask]

    logger.info(
        "Excluded %d books based on metadata.",
        len(books) - len(filtered)
    )

    return filtered.copy()

