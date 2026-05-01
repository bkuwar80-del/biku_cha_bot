version: "3.9"

services:

  kafka:
    image: bitnami/kafka:latest
    ports:
      - "9092:9092"
    environment:
      - KAFKA_CFG_NODE_ID=0
      - KAFKA_CFG_PROCESS_ROLES=broker,controller
      - KAFKA_CFG_LISTENERS=PLAINTEXT://:9092
      - KAFKA_CFG_ADVERTISED_LISTENERS=PLAINTEXT://kafka:9092

  gateway:
    image: python:3.10
    working_dir: /app
    volumes:
      - .:/app
    command: bash -c "pip install fastapi uvicorn kafka-python && uvicorn gateway:app --host 0.0.0.0 --port 8000"
    ports:
      - "8000:8000"
    depends_on:
      - kafka

  payments:
    image: python:3.10
    working_dir: /app
    volumes:
      - .:/app
    command: bash -c "pip install kafka-python && python payments.py"
    depends_on:
      - kafka

  ledger:
    image: python:3.10
    working_dir: /app
    volumes:
      - .:/app
    command: bash -c "pip install kafka-python && python ledger.py"
    depends_on:
      - kafka
