import pytest
from chunk_doc import (
    chunk_document,
    chunk_by_sentence,
    chunk_by_paragraph,
    chunk_by_token,
)

def test_invalid_overlap():
    with pytest.raises(ValueError):
        chunk_document("Hey how are you", 4, 4)

def test_empty_text():
    assert chunk_document("", 4, 1) == []

def test_small_document():
    assert chunk_document("Hey how are", 10, 2) == [
        "Hey how are"
    ]

def test_no_overlap():
    assert chunk_document("Hey how are you doing", 4, 0) == [
        "Hey how are you", "doing"
    ]

def test_overlap():
    assert chunk_document("Hey how are you doing", 4, 1) == [
        "Hey how are you", "you doing"
    ]

def test_no_redundant_chunks():
    assert chunk_document("Hey how are you", 4, 1) == [
        "Hey how are you"
    ]

def test_invalid_chunk_size():
    with pytest.raises(ValueError):
        chunk_document("Hey", 0, 0)

def test_sentence_chunking():
    text = "First sentence. Second sentence. Third sentence."
    assert chunk_by_sentence(text, 2) == [
        "First sentence. Second sentence.",
        "Third sentence.",
    ]


def test_paragraph_chunking():
    text = "First paragraph.\n\nSecond paragraph."
    assert chunk_by_paragraph(text) == [
        "First paragraph.",
        "Second paragraph.",
    ]


def test_token_chunking():
    assert chunk_by_token("Hello world", 1) == [
        "Hello",
        " world",
    ]


def test_token_overlap():
    assert chunk_by_token("One two three", 2, 1) == [
        "One two",
        " two three",
    ]


def test_empty_text():
    assert chunk_by_sentence("", 2) == []
    assert chunk_by_paragraph("") == []
    assert chunk_by_token("", 2) == []