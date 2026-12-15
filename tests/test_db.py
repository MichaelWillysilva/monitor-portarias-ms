from db import Database


def test_seen_match_and_pending_notification_lifecycle(tmp_path):
    database = Database(tmp_path / "test.db")
    match = {
        "number": "123",
        "url": "https://example.org/123",
        "relevance": "alta",
    }

    database.save_document(
        key="key-1",
        source="DOU",
        number="123",
        published="2026-11-24",
        title="Portaria",
        ementa="Habilita Contagem",
        url=match["url"],
        text_hash="sha256",
        match=match,
        email_pending=True,
    )

    assert database.has_seen("key-1")
    assert database.all_matches() == [match]
    assert database.pending_notifications() == [("key-1", match)]

    low_relevance_match = {
        "number": "456",
        "url": "https://example.org/456",
        "relevance": "baixa",
    }
    database.save_document(
        key="key-2",
        source="Anvisa",
        number="456",
        published="2026-11-24",
        title="Ato temático",
        ementa="Publicação sem relação local direta",
        url=low_relevance_match["url"],
        text_hash="sha256-low",
        match=low_relevance_match,
        email_pending=True,
    )
    assert database.pending_notifications() == [("key-1", match)]

    database.mark_notifications_sent(["key-1"])
    assert database.pending_notifications() == []
    database.close()
