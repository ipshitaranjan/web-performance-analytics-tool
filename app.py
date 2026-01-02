from flask import Flask, render_template
import time
import logging
import sqlite3

app = Flask(__name__)

# ---------------- LOGGING CONFIG ----------------
logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ---------------- DATABASE FUNCTIONS ----------------
def store_metrics(endpoint, response_time):
    conn = sqlite3.connect("database/metrics.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO performance_metrics (endpoint, response_time) VALUES (?, ?)",
        (endpoint, response_time)
    )

    conn.commit()
    conn.close()


def get_analytics():
    conn = sqlite3.connect("database/metrics.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT COUNT(*), AVG(response_time), MAX(response_time) FROM performance_metrics"
    )
    result = cursor.fetchone()

    conn.close()

    return {
        "count": result[0],
        "average": result[1],
        "max": result[2]
    }


# ---------------- ROUTES ----------------
@app.route("/")
def home():
    # raise Exception("Test error handling")
    start_time = time.time()
    time.sleep(0.1)
    end_time = time.time()

    response_time = (end_time - start_time) * 1000  # milliseconds

    logging.info(
        f"Home page accessed | Response time: {response_time:.4f} seconds"
    )

    store_metrics("/", response_time)

    analytics = get_analytics()

    return render_template(
        "dashboard.html",
        response_time=response_time,
        total_requests=analytics["count"],
        avg_response_time=round(analytics["average"], 2) if analytics["average"] else 0,
        max_response_time=round(analytics["max"], 2) if analytics["max"] else 0

    )
@app.errorhandler(Exception)
def handle_exception(e):
    logging.error(f"Unhandled exception occurred: {str(e)}")
    return "An internal error occurred. Please try again later.", 500


# ---------------- APP START ----------------
if __name__ == "__main__":
    app.run(debug=True)
