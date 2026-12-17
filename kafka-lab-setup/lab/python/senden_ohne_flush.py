from confluent_kafka import Producer

config = {
    "bootstrap.servers": "localhost:19092",
    "partitioner": "murmur2_random",
}

producer = Producer(config)

clicks = [
    ("carla", "jobs"),
    ("ben", "suche"),
    ("erik", "profil"),
]

for user, page in clicks:
    producer.produce("klicks", key=user, value=page)
    print(f"handed over: {user} {page}")

# No flush: the program ends right here.
print("program ends")
