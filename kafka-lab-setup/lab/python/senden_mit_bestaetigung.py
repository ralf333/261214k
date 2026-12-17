from confluent_kafka import Producer

config = {
    "bootstrap.servers": "localhost:19092",
    "partitioner": "murmur2_random",
}

producer = Producer(config)


# Called by the library once the cluster has answered for one message.
def delivery_report(error, message):
    key = message.key().decode()
    value = message.value().decode()
    if error is not None:
        print(f"FAILED: {key} {value}: {error}")
    else:
        print(f"delivered: {key} {value} -> partition {message.partition()}, offset {message.offset()}")


clicks = [
    ("dora", "jobs"),
    ("anna", "startseite"),
    ("frieda", "suche"),
]

for user, page in clicks:
    producer.produce("klicks", key=user, value=page, on_delivery=delivery_report)
    print(f"handed over: {user} {page}")

print("waiting for the cluster ...")
# flush sends everything and calls delivery_report for each message.
producer.flush()
print("program ends")
