
"""Student 5: Unit tests for Why This Book."""

import pytest

from src.explanations import generate_explanation


@pytest.fixture
def sample_book():
    return {
        "title": "The Secret Island",
        "genres": "Mystery, Adventure",
        "description": "A mystery adventure on a hidden island.",
        "average_rating": 4.5,
        "similarity_score": 0.85
    }


def test_similarity_score(sample_book):
    result = generate_explanation(sample_book, "adventure")
    assert "0.850" in result


def test_genres(sample_book):
    result = generate_explanation(sample_book)
    assert "Mystery, Adventure" in result


def test_matching_keywords(sample_book):
    result = generate_explanation(
        sample_book, "mystery adventure"
    )
    assert "Matching description keywords: adventure, mystery" in result


def test_average_rating(sample_book):
    result = generate_explanation(sample_book)
    assert "4.5/5" in result


def test_missing_metadata():
    result = generate_explanation({})
    assert result == (
        "Insufficient information to explain this recommendation."
    )


def test_partial_metadata():
    book = {"similarity_score": 0.75}
    result = generate_explanation(book)
    assert "0.750" in result
    assert "Book genres:" not in result
    assert "Average rating:" not in result


def test_no_matching_keywords(sample_book):
    result = generate_explanation(sample_book, "science")
    assert "Matching description keywords:" not in result
