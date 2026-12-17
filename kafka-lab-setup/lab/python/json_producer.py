import json

from confluent_kafka import Producer

config = {
    "bootstrap.servers": "localhost:19092",
    "partitioner": "murmur2_random",
}

producer = Producer(config)

# One click with several pieces of information, as a Python dictionary.
clicks = [
    {"nutzer": "anna", "seite": "jobs", "geraet": "mobil", "sekunden": 12},
    {"nutzer": "ben", "seite": "suche", "geraet": "desktop", "sekunden": 3},
    {"nutzer": "anna", "seite": "profil", "geraet": "mobil", "sekunden": 40},
]

for click in clicks:
    # Turn the dictionary into JSON text; that text becomes the value.
    value = json.dumps(click)
    producer.produce("klicks-json", key=click["nutzer"], value=value)
    print(f"handed over: {value}")

producer.flush()
