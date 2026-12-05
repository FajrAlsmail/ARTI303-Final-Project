
"""Student 5: Integration tests for the recommendation pipeline."""

import numpy as np
import pandas as pd
import pytest

from src.integration import get_recommendations


class FakeModel:
    def encode(self, texts):
        return np.array([[1.0, 0.0] for _ in texts])


@pytest.fixture
def sample_data():
    books = pd.DataFrame({
        "title": ["Book A", "Book B", "Book C"],
        "genres": ["Horror", "Adventure", "Romance"],
        "description": [
            "A horror story",
            "An exciting adventure",
            "A romantic story"
        ],
        "average_rating": [4.2, 4.5, 4.0]
    })

    embeddings = np.array([
        [1.0, 0.0],
        [0.9, 0.1],
        [0.0, 1.0]
    ])

    return books, FakeModel(), embeddings


def test_filtered_recommendations(sample_data):
    books, model, embeddings = sample_data

    results = get_recommendations(
        "adventure", books, model, embeddings,
        things_to_avoid=["horror"], top_n=2
    )

    assert results["title"].tolist() == ["Book B", "Book C"]


def test_embedding_alignment(sample_data):
    books, model, embeddings = sample_data

    results = get_recommendations(
        "adventure", books, model, embeddings,
        things_to_avoid=["horror"]
    )

    assert results.iloc[0]["similarity_score"] == pytest.approx(
        0.993884, abs=0.000001
    )


def test_explanations_in_results(sample_data):
    books, model, embeddings = sample_data

    results = get_recommendations(
        "adventure", books, model, embeddings
    )

    assert "explanation" in results.columns
    assert results["explanation"].str.len().gt(0).all()


def test_all_books_excluded(sample_data):
    books, model, embeddings = sample_data

    results = get_recommendations(
        "adventure", books, model, embeddings,
        things_to_avoid=["horror", "adventure", "romance"]
    )

    assert results.empty


def test_embedding_mismatch(sample_data):
    books, model, embeddings = sample_data

    with pytest.raises(ValueError):
        get_recommendations(
            "adventure", books, model, embeddings[:2]
        )


def test_no_exclusions(sample_data):
    books, model, embeddings = sample_data

    results = get_recommendations(
        "adventure", books, model, embeddings,
        top_n=3
    )

    assert len(results) == 3


def test_original_data_not_modified(sample_data):
    books, model, embeddings = sample_data
    original = books.copy()

    get_recommendations(
        "adventure", books, model, embeddings
    )

    pd.testing.assert_frame_equal(books, original)


def test_strict_genre_integration(sample_data):
    books, model, embeddings = sample_data

    results = get_recommendations(
        "adventure", books, model, embeddings,
        selected_genres=["Adventure"]
    )

    assert results["title"].tolist() == ["Book B"]


def test_automatic_content_integration(sample_data):
    books, model, embeddings = sample_data

    books.loc[0, "description"] = "Contains erotic content"

    results = get_recommendations(
        "adventure", books, model, embeddings
    )

    assert "Book A" not in results["title"].tolist()


def test_no_matching_genre_integration(sample_data):
    books, model, embeddings = sample_data

    results = get_recommendations(
        "adventure", books, model, embeddings,
        selected_genres=["Science"]
    )

    assert results.empty

