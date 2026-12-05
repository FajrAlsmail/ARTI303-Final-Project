
"""Student 5: Unit tests for Things to Avoid."""

import pandas as pd
import pytest

from src.filters import filter_books


@pytest.fixture
def sample_books():
    return pd.DataFrame({
        "title": ["Book A", "Book B", "Book C", "Book D"],
        "genres": ["Horror", "Adventure", "Romance", None],
        "description": [
            "A scary story",
            "An exciting adventure with violence",
            "A love story",
            None
        ]
    })


def test_genre_filter(sample_books):
    results = filter_books(sample_books, ["Horror"])
    assert "Book A" not in results["title"].tolist()
    assert len(results) == 3


def test_description_filter(sample_books):
    results = filter_books(sample_books, ["violence"])
    assert "Book B" not in results["title"].tolist()


def test_multiple_exclusions(sample_books):
    results = filter_books(sample_books, "horror, violence")
    assert results["title"].tolist() == ["Book C", "Book D"]


def test_case_insensitive(sample_books):
    results = filter_books(sample_books, ["HORROR"])
    assert "Book A" not in results["title"].tolist()


def test_no_exclusions(sample_books):
    results = filter_books(sample_books, [])
    pd.testing.assert_frame_equal(results, sample_books)


def test_missing_metadata(sample_books):
    results = filter_books(sample_books, ["horror"])
    assert "Book D" in results["title"].tolist()


def test_original_data_not_modified(sample_books):
    original = sample_books.copy()
    filter_books(sample_books, ["horror"])
    pd.testing.assert_frame_equal(sample_books, original)


def test_invalid_input():
    with pytest.raises(TypeError):
        filter_books("invalid data", ["horror"])


def test_title_filter():
    books = pd.DataFrame({
        "title": ["Horror Nights", "Secret Island"],
        "genres": ["Fiction", "Adventure"],
        "description": ["A mysterious story", "An exciting journey"]
    })

    results = filter_books(books, ["horror"])

    assert results["title"].tolist() == ["Secret Island"]


def test_automatic_content_filter():
    books = pd.DataFrame({
        "title": ["Book A", "Book B"],
        "genres": ["Fiction", "Fiction"],
        "description": ["Contains erotic content", "A magical adventure"]
    })

    results = filter_books(books)

    assert results["title"].tolist() == ["Book B"]


def test_strict_genre_filter():
    books = pd.DataFrame({
        "title": ["Book A", "Book B", "Book C"],
        "genres": ["Fantasy", "Romance", "Science"],
        "description": ["A magical story", "A love story", "A discovery"]
    })

    results = filter_books(
        books, selected_genres=["Fantasy"]
    )

    assert results["title"].tolist() == ["Book A"]


def test_combined_filters():
    books = pd.DataFrame({
        "title": ["Book A", "Book B", "Book C"],
        "genres": ["Fantasy", "Fantasy", "Romance"],
        "description": [
            "Contains explicit sexual content",
            "A magical adventure",
            "A love story"
        ]
    })

    results = filter_books(
        books, selected_genres=["Fantasy"]
    )

    assert results["title"].tolist() == ["Book B"]


def test_no_matching_genres():
    books = pd.DataFrame({
        "title": ["Book A"],
        "genres": ["Romance"],
        "description": ["A love story"]
    })

    results = filter_books(
        books, selected_genres=["Fantasy"]
    )

    assert results.empty
