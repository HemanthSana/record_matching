# TODO
import json
import pandas as pd


class DataLoader:

    def __init__(self,
                 crm_path,
                 calendar_path,
                 labels_path):

        self.crm_path = crm_path
        self.calendar_path = calendar_path
        self.labels_path = labels_path

    def load_json(self, path):

        with open(path, "r", encoding="utf8") as f:
            return json.load(f)

    def load(self):

        crm = pd.DataFrame(self.load_json(self.crm_path))

        calendar = pd.DataFrame(
            self.load_json(self.calendar_path)
        )

        labels = self.load_json(self.labels_path)
