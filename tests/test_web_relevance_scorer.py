from datetime import datetime, timedelta

from app.web.web_relevance_scorer import WebRelevanceScorer


def _days_ago(days):
    """ISO date `days` before today, so the test never goes stale."""
    return (datetime.now() - timedelta(days=days)).strftime("%Y-%m-%d")


def test_authoritative_source_can_outscore_secondary_source():
    scorer = WebRelevanceScorer()

    results = [
        {
            "title": "Python 3.14.7",
            "snippet": "Latest stable Python release",
            "source_authority": 1.0,
        },
        {
            "title": "Latest Python Version",
            "snippet": "Python 3.14 is the latest version",
            "source_authority": 0.0,
        },
    ]

    ranked = scorer.rank(
        "What is the latest Python version?",
        results,
    )

    assert ranked[0]["source_authority"] == 1.0


def test_fresh_result_can_outscore_old_result_for_current_query():
    scorer = WebRelevanceScorer()

    results = [
        {
            "title": "AI News",
            "snippet": "AI developments",
            "source_authority": 0.0,
            "published": _days_ago(40),
        },
        {
            "title": "AI News",
            "snippet": "AI developments",
            "source_authority": 0.0,
            "published": _days_ago(2),
        },
    ]

    ranked = scorer.rank(
        "What happened today in AI?",
        results,
    )

    assert ranked[0]["published"] == _days_ago(2)