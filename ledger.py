from kafka import KafkaConsumer, KafkaProducer
import json

consumer = KafkaConsumer(
    "payments",
    bootstrap_servers="kafka:9092",
    value_deserializer=lambda x: json.loads(x.decode())
)

producer = KafkaProducer(
    bootstrap_servers="kafka:9092",
    value_serializer=lambda v: json.dumps(v).encode()
)

for msg in consumer:
    event = msg.value
    event["type"] = "ledger.event"
    producer.send("ledger", event)
    print("payments:", event)
