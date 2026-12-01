
import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from confluent_kafka import Producer

app = FastAPI(title="Kafka Order Service")

producer = Producer({
    "bootstrap.servers": "localhost:9092",
    "message.timeout.ms": 10000
})


class Order(BaseModel):
    order_id: int
    customer: str
    product: str
    quantity: int


@app.get("/")
def home():
    return {"message": "Kafka Order Service is running"}


@app.post("/orders")
def create_order(order: Order):

    data = order.model_dump()
    errors = []

    def delivery_report(error, message):
        if error is not None:
            errors.append(str(error))

    producer.produce(
        "orders",
        value=json.dumps(data).encode("utf-8"),
        callback=delivery_report
    )

    remaining = producer.flush(10)

    if remaining or errors:
        raise HTTPException(
            status_code=503,
            detail="Kafka message delivery failed"
        )

    print("Order published:", data)

    return {
        "message": "Order published to Kafka successfully",
        "order": data
    }
