from src.matcher import Matcher


def test_score():

    matcher = Matcher()

    features = {
        "title": 1,
        "attendees": 1,
        "time": 1,
        "location": 1,
        "owner": 1
    }

    assert matcher.score(features) == 1.0