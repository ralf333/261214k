from confluent_kafka import Producer

config = {
    "bootstrap.servers": "localhost:19092",
    # Same rule for key -> partition as the Kafka tools from chapter 1.
    "partitioner": "murmur2_random",
}

producer = Producer(config)

clicks = [
    ("anna", "suche"),
    ("erik", "startseite"),
    ("anna", "jobs"),
    ("frieda", "profil"),
]

for user, page in clicks:
    # Topic, key and value of one message.
    producer.produce("klicks", key=user, value=page)
    print(f"handed over: {user} {page}")

# Wait until all messages have been sent (section 3 explains why).
producer.flush()
