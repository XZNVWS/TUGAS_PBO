from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class BaseReport(ABC):

    @abstractmethod
    def display(self):
        pass

    @abstractmethod
    def summary(self):
        pass

    def bar(self, value, max_value=10, width=20):
        filled = int((value / max_value) * width)
        return "[" + "#" * filled + "." * (width - filled) + "]"


@dataclass
class DatasetReport(BaseReport):
    total_rows: int
    total_columns: int
    avg_age: float
    avg_social_media: float
    avg_sleep: float

    def display(self):
        print(f"Jumlah Responden     : {self.total_rows}")
        print(f"Jumlah Fitur         : {self.total_columns}")
        print(f"Usia Rata-rata       : {self.avg_age:.2f} tahun")
        print(f"Social Media         : {self.avg_social_media:.2f} jam/hari")
        print(f"Jam Tidur            : {self.avg_sleep:.2f} jam/hari")

    def summary(self):
        return f"{self.total_rows} records loaded successfully"


@dataclass
class MentalHealthReport(BaseReport):
    stress: float
    anxiety: float
    addiction: float

    def display(self):

        print(f"Stress Level")
        print(f"{self.bar(self.stress)} {self.stress:.2f}/10\n")

        print(f"Anxiety Level")
        print(f"{self.bar(self.anxiety)} {self.anxiety:.2f}/10\n")

        print(f"Addiction Level")
        print(f"{self.bar(self.addiction)} {self.addiction:.2f}/10")

    def summary(self):
        return "Mental Health Overview"


@dataclass
class RiskReport(BaseReport):
    risks: dict

    def display(self):

        print("Korelasi dengan Depression Label\n")

        sorted_risks = sorted(
            self.risks.items(),
            key=lambda x: abs(x[1]),
            reverse=True
        )

        for feature, corr in sorted_risks:
            print(f"{feature:<20}: {corr:.3f}")

    def summary(self):
        return "Risk Factor Analysis"


@dataclass
class PredictionReport(BaseReport):
    score: float
    result: str
    reasons: list

    def display(self):

        print(f"Risk Score : {self.score:.2f}\n")
        print(f"Status     : {self.result}\n")

        if self.reasons:
            print("Faktor Pemicu:")
            for reason in self.reasons:
                print(f"✓ {reason}")

    def summary(self):
        return self.result