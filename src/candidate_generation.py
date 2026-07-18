# TODO
import pandas as pd

TIME_WINDOW_MINUTES = 180   # 3 hours


class CandidateGenerator:

    def generate(self, crm_df, cal_df):

        candidates = []

        for _, crm in crm_df.iterrows():

            crm_dt = crm["meeting_datetime"]

            for _, cal in cal_df.iterrows():

                cal_dt = cal["start_datetime"]

                # If either datetime missing,
                # keep as candidate (don't lose recall)

                if crm_dt is None or pd.isna(crm_dt):
                    candidates.append((crm, cal))
                    continue

                if cal_dt is None or pd.isna(cal_dt):
                    candidates.append((crm, cal))
                    continue

                diff = abs((crm_dt - cal_dt).total_seconds()) / 60

                if diff <= TIME_WINDOW_MINUTES:
                    candidates.append((crm, cal))

                elif crm_dt.date() == cal_dt.date():
                    candidates.append((crm, cal))

        return candidates