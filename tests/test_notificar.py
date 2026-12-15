from notificar import is_email_relevant


def test_email_relevance_includes_high_and_medium():
    assert is_email_relevant({"relevance": "alta"})
    assert is_email_relevant({"relevance": "média"})


def test_email_relevance_excludes_low_and_missing_matches():
    assert not is_email_relevant({"relevance": "baixa"})
    assert not is_email_relevant(None)
