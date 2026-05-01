from fastapi import FastAPI
from kafka import KafkaProducer
import json

app = FastAPI()

producer = KafkaProducer(
    bootstrap_servers="kafka:9092",
    value_serializer=lambda v: json.dumps(v).encode()
)

@app.post("/pay")
def pay(tx: dict):
    producer.send("payments", {"payload": tx})
    return {"status": "queued"}
