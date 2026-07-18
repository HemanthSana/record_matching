# TODO
from features import FeatureBuilder


class Matcher:

    def __init__(self):

        self.feature_builder = FeatureBuilder()

        self.weights = {
            "title": 0.35,
            "attendees": 0.25,
            "time": 0.20,
            "location": 0.10,
            "owner": 0.10,
        }

        self.threshold = 0.75

    def score(self, features):

        total = 0

        for feature, value in features.items():

            total += value * self.weights[feature]

        return round(total, 3)

    def predict(self, crm, cal):

        features = self.feature_builder.build(crm, cal)

        score = self.score(features)

        return {
            "crm_id": crm["crm_id"],
            "calendar_id": cal["event_id"],
            "score": score,
            "match": score >= self.threshold,
            "features": features,
        }

    def predict_all(self, candidates):

        predictions = []

        for crm, cal in candidates:

            predictions.append(
                self.predict(crm, cal)
            )

        return predictions