import pytest
from chunk_doc import chunk_document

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