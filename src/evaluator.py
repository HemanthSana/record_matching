# TODO
from sklearn.metrics import precision_score, recall_score, f1_score, confusion_matrix
import pandas as pd


class Evaluator:

    def evaluate(self, predictions, labels):

        label_df = pd.DataFrame(labels["cross_source_pairs"])

        pred_df = pd.DataFrame(predictions)

        merged = label_df.merge(
            pred_df,
            left_on=["crm_id", "calendar_id"],
            right_on=["crm_id", "calendar_id"],
            how="left"
        )

        merged["match_y"] = merged["match_y"].fillna(False)

        y_true = merged["match_x"].astype(bool)
        y_pred = merged["match_y"].astype(bool)

        precision = precision_score(y_true, y_pred)
        recall = recall_score(y_true, y_pred)
        f1 = f1_score(y_true, y_pred)

        cm = confusion_matrix(y_true, y_pred)

        return {
            "precision": round(precision, 3),
            "recall": round(recall, 3),
            "f1": round(f1, 3),
            "confusion_matrix": cm.tolist(),
            "details": merged
        }