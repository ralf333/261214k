from confluent_kafka import Producer

config = {
    "bootstrap.servers": "localhost:19092",
    "partitioner": "murmur2_random",
}

producer = Producer(config)

# The users are chosen so that every partition of klicks gets clicks:
# nina -> partition 0, anna and ben -> partition 1, carla and frieda -> partition 2.
clicks = [
    ("anna", "startseite"),
    ("nina", "suche"),
    ("carla", "jobs"),
    ("ben", "profil"),
    ("nina", "jobs"),
    ("frieda", "startseite"),
]

for user, page in clicks:
    producer.produce("klicks", key=user, value=page)
    print(f"handed over: {user} {page}")

producer.flush()
