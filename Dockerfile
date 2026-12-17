FROM python:3.13-slim AS test
WORKDIR /srv
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app app
COPY tests tests
COPY scripts scripts
RUN python -m pytest -q

FROM python:3.13-slim
WORKDIR /srv
COPY requirements.txt .
RUN grep -v pytest requirements.txt > run.txt && pip install --no-cache-dir -r run.txt
COPY --from=test /srv/app app
RUN useradd --no-create-home --uid 10001 appuser
USER appuser
ARG APP_VERSION=dev
ENV APP_VERSION=$APP_VERSION
EXPOSE 8080
HEALTHCHECK CMD python -c "import urllib.request as u; u.urlopen('http://127.0.0.1:8080/health')"
CMD ["gunicorn", "--bind", "0.0.0.0:8080", "--workers", "2", "app.main:app"]
