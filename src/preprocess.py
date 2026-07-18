# TODO
from utils import *

class Preprocessor:

    def clean_crm(self, df):

        df = df.copy()

        df["subject"] = df["subject"].apply(normalize_text)

        df["client_name"] = df["client_name"].apply(normalize_text)

        df["client_company"] = df["client_company"].apply(normalize_text)

        df["relationship_owner"] = (
            df["relationship_owner"]
            .apply(normalize_text)
        )

        df["location"] = (
            df["location"]
            .apply(normalize_location)
        )

        df["meeting_datetime"] = df.apply(
            lambda row:
            parse_datetime(
                row["meeting_date"],
                row["meeting_time"]
            ),
            axis=1
        )

        return df

    def clean_calendar(self, df):

        df = df.copy()

        df["title"] = df["title"].apply(normalize_text)

        df["location"] = (
            df["location"]
            .apply(normalize_location)
        )

        df["organizer"] = (
            df["organizer"]
            .apply(normalize_email)
        )

        df["start_datetime"] = (
            df["start_time"]
            .apply(parse_datetime)
        )

        df["end_datetime"] = (
            df["end_time"]
            .apply(parse_datetime)
        )

        return df