"""Проверка HTTP-контракта учебного сервиса."""

import pytest

from app import create_app


@pytest.fixture(name="client")
def make_client():
    """Создаёт изолированный тестовый клиент."""
    with create_app().test_client() as test_client:
        yield test_client


def test_health(client):
    """Проверяет статус HTTP и точный формат /health."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_index(client):
    """Проверяет имя, состояние и версию приложения."""
    response = client.get("/")
    assert response.status_code == 200
    assert response.get_json() == {
        "service": "devops-ci-app",
        "status": "running",
        "version": "1.1.0-krutov",
    }
