# TODO
from rapidfuzz import fuzz


class FeatureBuilder:

    def similarity(self, a, b):

        if not a or not b:
            return 0

        return fuzz.token_sort_ratio(str(a), str(b)) / 100

    def attendee_similarity(self, crm, cal):

        crm_tokens = set()

        if crm["client_name"]:
            crm_tokens.update(crm["client_name"].split())

        if crm["client_company"]:
            crm_tokens.update(crm["client_company"].split())

        attendees = set()

        for email in cal["attendees"]:

            email = email.lower()

            name = email.split("@")[0]

            name = name.replace(".", " ")

            attendees.update(name.split())

        if len(crm_tokens) == 0 or len(attendees) == 0:
            return 0

        intersection = crm_tokens.intersection(attendees)

        union = crm_tokens.union(attendees)

        return len(intersection) / len(union)

    def location_similarity(self, crm, cal):

        return self.similarity(
            crm["location"],
            cal["location"]
        )

    def title_similarity(self, crm, cal):

        crm_title = (
            str(crm["subject"])
            + " "
            + str(crm["client_company"])
        )

        return self.similarity(
            crm_title,
            cal["title"]
        )

    def owner_similarity(self, crm, cal):

        owner = crm["relationship_owner"]

        organizer = (
            cal["organizer"]
            .split("@")[0]
            .replace(".", " ")
        )

        return self.similarity(
            owner,
            organizer
        )

    def time_similarity(self, crm, cal):

        crm_dt = crm["meeting_datetime"]
        cal_dt = cal["start_datetime"]

        if crm_dt is None or cal_dt is None:
            return 0.5

        diff = abs(
            (crm_dt - cal_dt).total_seconds()
        ) / 60

        if diff <= 15:
            return 1

        if diff <= 60:
            return 0.8

        if diff <= 180:
            return 0.5

        return 0

    def build(self, crm, cal):

        return {
            "title": self.title_similarity(crm, cal),
            "attendees": self.attendee_similarity(crm, cal),
            "location": self.location_similarity(crm, cal),
            "owner": self.owner_similarity(crm, cal),
            "time": self.time_similarity(crm, cal),
        }