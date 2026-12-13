import os

from flask import Flask, jsonify

app = Flask(__name__)

APP_TITLE = os.environ.get("APP_TITLE", "Каталог облачных сервисов")
APP_VERSION = os.environ.get("APP_VERSION", "1.0")

SERVICES = {
    "IaaS": ["Amazon EC2", "Google Compute Engine", "Azure Virtual Machines"],
    "PaaS": ["Google App Engine", "Azure App Service", "AWS Elastic Beanstalk"],
    "SaaS": ["Google Workspace", "Microsoft 365", "Zoom"],
}


@app.route("/")
def index():
    return f"{APP_TITLE}: приложение работает! Версия {APP_VERSION}\n"


@app.route("/services")
def services():
    return jsonify(SERVICES)


@app.route("/services/<model>")
def services_by_model(model):
    for key, items in SERVICES.items():
        if key.lower() == model.lower():
            return jsonify({key: items})
    return jsonify(error=f"Неизвестная модель: {model}"), 404


@app.get("/health")
def health():
    return jsonify(status="error")


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port)
