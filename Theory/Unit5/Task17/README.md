# Task 17 – Kafka Microservices

## Objective

To implement event-driven communication between microservices using Apache Kafka.

## Technologies Used

- Python
- FastAPI
- Apache Kafka
- Docker
- Docker Compose
- Confluent Kafka Python Client

## Implementation

Two independent services were developed: an Order Service and a Notification Service. The Order Service acts as a producer and publishes order details to a Kafka topic. The Notification Service acts as a consumer and retrieves the messages to display order confirmations.

Apache Kafka was executed using Docker Compose.

## Architecture

Order Service → Kafka Broker → Notification Service

## How to Run

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Start Kafka

```bash
docker compose up -d
```

### Create Kafka Topic

```bash
docker exec task17-kafka /opt/kafka/bin/kafka-topics.sh --create --if-not-exists --topic orders --bootstrap-server localhost:9092 --partitions 1 --replication-factor 1
```

### Start Consumer

```bash
python consumer.py
```

### Start Producer in a Separate Terminal

```bash
uvicorn producer:app --reload --port 8001
```

Swagger UI: http://127.0.0.1:8001/docs

## Screenshots

### Kafka Container

![Kafka Container](Screenshots/01_kafka_container.png)

### Kafka Topic

![Kafka Topic](Screenshots/02_kafka_topic.png)

### Swagger UI

![Swagger UI](Screenshots/03_swagger_ui.png)

### Order Published

![Order Published](Screenshots/04_order_published.png)

### Consumer Notification

![Consumer Notification](Screenshots/05_consumer_notification.png)

### Multiple Orders

![Multiple Orders](Screenshots/06_multiple_orders.png)

## Result

Successfully implemented event-driven communication between two independent services using Apache Kafka. Order messages were published by the producer and received by the consumer.