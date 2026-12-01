
import json
from confluent_kafka import Consumer

consumer = Consumer({
    "bootstrap.servers": "localhost:9092",
    "group.id": "notification-service",
    "auto.offset.reset": "earliest"
})

consumer.subscribe(["orders"])

print("Notification Service Started")
print("Waiting for orders...\n")

try:
    while True:

        message = consumer.poll(1.0)

        if message is None:
            continue

        if message.error():
            print("Kafka error:", message.error())
            continue

        order = json.loads(
            message.value().decode("utf-8")
        )

        print("----- New Order Received -----")
        print("Order ID:", order["order_id"])
        print("Customer:", order["customer"])
        print("Product:", order["product"])
        print("Quantity:", order["quantity"])
        print("Notification: Order confirmed!")
        print("------------------------------\n")

except KeyboardInterrupt:
    print("Notification Service Stopped")

finally:
    consumer.close()
