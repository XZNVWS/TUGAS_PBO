import os
import services


def header(title):

    print("\n" + "=" * 55)
    print(f"{title:^55}")
    print("=" * 55)


def main():

    path = "teen_mental_health.csv"

    if not os.path.exists(path):
        print("Dataset tidak ditemukan!")
        return

    df = services.load_dataset(path)

    while True:

        header("TEEN MENTAL HEALTH PREDICTION SYSTEM")

        print("[1] Ringkasan Dataset")
        print("[2] Statistik Mental Health")
        print("[3] Analisis Faktor Risiko")
        print("[4] Simulasi Prediksi Depresi")
        print("[0] Keluar")

        choice = input("\nPilih menu > ")

        if choice == "0":
            print("\nTerima kasih.")
            break

        elif choice == "1":

            report = services.DatasetService(df).analyze()

            header("RINGKASAN DATASET")

            report.display()

            print("\nSummary:")
            print(report.summary())

        elif choice == "2":

            report = services.MentalHealthService(df).analyze()

            header("STATISTIK MENTAL HEALTH")

            report.display()

            print("\nSummary:")
            print(report.summary())

        elif choice == "3":

            report = services.RiskAnalysisService(df).analyze()

            header("ANALISIS FAKTOR RISIKO")

            report.display()

            print("\nSummary:")
            print(report.summary())

        elif choice == "4":

            header("SIMULASI PREDIKSI DEPRESI")

            sleep = float(
                input("Sleep Hours      : ")
            )

            stress = float(
                input("Stress Level     : ")
            )

            anxiety = float(
                input("Anxiety Level    : ")
            )

            addiction = float(
                input("Addiction Level  : ")
            )

            report = services.PredictionService().predict(
                sleep,
                stress,
                anxiety,
                addiction
            )

            header("HASIL PREDIKSI")

            report.display()

            print("\nSummary:")
            print(report.summary())

        else:
            print("\nMenu tidak valid!")

        input("\nTekan Enter untuk kembali...")


if __name__ == "__main__":
    main()