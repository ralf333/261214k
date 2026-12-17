from confluent_kafka import Producer

# Settings use the same names as in the Kafka documentation.
config = {
    "bootstrap.servers": "localhost:19092",
}

producer = Producer(config)

# Ask the cluster which brokers and topics exist, wait at most 10 seconds.
metadata = producer.list_topics(timeout=10)

print("Brokers:")
for broker_id in sorted(metadata.brokers):
    broker = metadata.brokers[broker_id]
    print(f"  {broker.id}  {broker.host}:{broker.port}")

print("Topics:")
for name in sorted(metadata.topics):
    print(f"  {name}")
