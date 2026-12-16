FROM python:3.12.3-slim
WORKDIR /app
COPY calculator.py .
COPY batch_calculator.py .
COPY batch_runner.py .
ENTRYPOINT ["python", "batch_runner.py"]
