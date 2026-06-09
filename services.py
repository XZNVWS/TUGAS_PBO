import pandas as pd

from models import (
    DatasetReport,
    MentalHealthReport,
    RiskReport,
    PredictionReport
)


def load_dataset(path):
    return pd.read_csv(path)


class DatasetService:

    def __init__(self, df):
        self._df = df

    def analyze(self):

        return DatasetReport(
            len(self._df),
            len(self._df.columns),
            self._df["age"].mean(),
            self._df["daily_social_media_hours"].mean(),
            self._df["sleep_hours"].mean()
        )


class MentalHealthService:

    def __init__(self, df):
        self._df = df

    def analyze(self):

        return MentalHealthReport(
            self._df["stress_level"].mean(),
            self._df["anxiety_level"].mean(),
            self._df["addiction_level"].mean()
        )


class RiskAnalysisService:

    def __init__(self, df):
        self._df = df

    def analyze(self):

        target = self._df["depression_label"]

        risks = {
            "Stress Level":
                self._df["stress_level"].corr(target),

            "Anxiety Level":
                self._df["anxiety_level"].corr(target),

            "Addiction Level":
                self._df["addiction_level"].corr(target),

            "Sleep Hours":
                self._df["sleep_hours"].corr(target),

            "Social Media":
                self._df["daily_social_media_hours"].corr(target)
        }

        return RiskReport(risks)


class PredictionService:

    def predict(
        self,
        sleep,
        stress,
        anxiety,
        addiction
    ):

        score = (
            stress +
            anxiety +
            addiction
        ) / 3

        reasons = []

        if sleep < 6:
            reasons.append("Tidur kurang dari 6 jam")

        if stress >= 7:
            reasons.append("Stress tinggi")

        if anxiety >= 7:
            reasons.append("Anxiety tinggi")

        if addiction >= 7:
            reasons.append("Addiction tinggi")

        result = (
            "DEPRESSION RISK DETECTED"
            if score >= 7 and sleep < 6
            else "LOW RISK"
        )

        return PredictionReport(
            score,
            result,
            reasons
        )