"""Формирование строки состояния публикации."""


def format_status(version: str, deployed: bool) -> str:
    """Возвращает версию и состояние публикации."""
    state = "deployed" if deployed else "draft"
    details = version
    return f"{version}: {state}"
