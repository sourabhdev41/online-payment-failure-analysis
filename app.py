from flask import Flask, render_template, request
import pandas as pd
import matplotlib
matplotlib.use("Agg")  # NON-GUI backend
import matplotlib.pyplot as plt
import matplotlib.pyplot as plt
import os

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
PLOT_FOLDER = "static/plots"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(PLOT_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files["csv_file"]
        path = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(path)

        df = pd.read_csv(path)
        df["timestamp"] = pd.to_datetime(df["timestamp"])
        df["hour"] = df["timestamp"].dt.hour

        total = len(df)
        failures = df[df["status"] == "Failure"]
        failure_rate = len(failures) / total * 100

        hourly_failures = failures.groupby("hour").size()

        # Plot 1: Failure rate
        plt.figure()
        plt.bar(["Success", "Failure"], [
            total - len(failures), len(failures)
        ])
        plt.title("Payment Outcome Distribution")
        plt.savefig(f"{PLOT_FOLDER}/failure_rate.png")
        plt.close()

        # Plot 2: Peak failure hours
        plt.figure()
        hourly_failures.plot(kind="bar")
        plt.title("Peak Payment Failure Hours")
        plt.xlabel("Hour")
        plt.ylabel("Failures")
        plt.savefig(f"{PLOT_FOLDER}/peak_hours.png")
        plt.close()

        # Stats report
        with open("report/stats_report.txt", "w") as f:
            f.write(f"Total Transactions: {total}\n")
            f.write(f"Total Failures: {len(failures)}\n")
            f.write(f"Failure Rate: {failure_rate:.2f}%\n")
            f.write(f"Peak Failure Hour: {hourly_failures.idxmax()}")

        return render_template(
            "result.html",
            rate=f"{failure_rate:.2f}",
            peak=hourly_failures.idxmax()
        )

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)