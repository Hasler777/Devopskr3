FROM python:3.12-slim

LABEL org.opencontainers.image.source="https://github.com/Hasler777/Devopskr3"
LABEL org.opencontainers.image.description="DevOps practices 10–12"

RUN useradd --system --no-create-home app
WORKDIR /app

COPY app/requirements.txt ./requirements.txt
RUN python -m pip install --no-cache-dir -r requirements.txt
COPY app/ ./app/

USER app
EXPOSE 5000
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--access-logfile", "-", "app.app:app"]
