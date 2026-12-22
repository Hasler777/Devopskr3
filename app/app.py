"""HTTP-интерфейс учебного сервиса."""

from flask import Flask, jsonify


def create_app():
    """Создаёт Flask-приложение с двумя диагностическими маршрутами."""
    application = Flask(__name__)

    @application.get("/health")
    def health():
        """Возвращает состояние приложения."""
        return jsonify(status="ok")

    @application.get("/")
    def index():
        """Возвращает имя, версию и состояние сервиса."""
        return jsonify(service="devops-ci-app", version="1.1.0-krutov", status="running")

    return application


app = create_app()
