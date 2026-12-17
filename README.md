# harbourpay-limits

A very small transfer-limit API used to show the delivery practices in the report.
Harbour Pay is a fictional company.

    pip install -r requirements.txt
    python -m pytest -q
    docker build -t harbourpay-limits .
    docker run --rm -p 8080:8080 harbourpay-limits
