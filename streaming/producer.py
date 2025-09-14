from kafka import KafkaProducer
import json, time, random

producer = KafkaProducer(bootstrap_servers="localhost:9092",
                         value_serializer=lambda v: json.dumps(v).encode("utf-8"))

orders = ["order1", "order2", "order3"]
while True:
    order_event = {"order_id": random.choice(orders), "status": "delivered"}
    producer.send("orders", order_event)
    print(f"Produced: {order_event}")
    time.sleep(2)
