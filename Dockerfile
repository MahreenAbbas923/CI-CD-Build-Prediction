
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY model.pkl .
COPY inference.py .

ENV INPUT_PATH=/input/data/cicd_build_test_data.csv
ENV OUTPUT_PATH=/output/predictions.csv

RUN mkdir -p /input/data /output

CMD ["python", "inference.py"]
