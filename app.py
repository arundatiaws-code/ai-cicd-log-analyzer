from flask import Flask
import logging

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)

@app.route("/")
def home():
    app.logger.info("INFO: Homepage loaded successfully.")
    return "App is running fine!"

@app.route("/crash")
def crash():
    app.logger.error("CRITICAL ERROR: Database connection timeout on port 5432! OutOfMemoryError.")
    return "Simulated crash logged!", 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)