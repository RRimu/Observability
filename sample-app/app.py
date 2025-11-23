from flask import Flask, jsonify
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
import time
import random

app = Flask(__name__)# Initialize Flask app

REQUEST_COUNT = Counter(
    "sample_app_requests_total",
    "Total HTTP requests",
    ["method", "endpoint"]
) # This becomes a Prometheus metric like: sample_app_requests_total{method="GET", endpoint="/order"} 54


REQUEST_LATENCY = Histogram(
    "sample_app_request_latency_seconds",
    "Request latency",
    ["endpoint"]
)#Prometheus collects latency buckets: sample_app_request_latency_seconds_bucket{endpoint="/order",le="0.25"} 42


@app.route("/order") #This creates an API endpoint:
def order():
    start_time = time.time() #capture start time
    time.sleep(random.uniform(0.1, 0.5))  # simulate work

    REQUEST_COUNT.labels("GET", "/order").inc() # Increment request count metric
    REQUEST_LATENCY.labels("/order").observe(time.time() - start_time)# Record request latency

    return jsonify({"message": "Order processed"})# Return JSON response

@app.route("/metrics")# Expose metrics endpoint for Prometheus to scrape
def metrics():
    return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}# Return all collected metrics

app.run(host="0.0.0.0", port=5000)# Run the Flask app
