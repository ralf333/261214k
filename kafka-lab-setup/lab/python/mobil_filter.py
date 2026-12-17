import json

from confluent_kafka import Consumer, Producer

consumer = Consumer({
    "bootstrap.servers": "localhost:19092",
    "group.id": "mobil-filter",
    # A new group starts at the oldest message: also process the clicks already there.
    "auto.offset.reset": "earliest",
})

producer = Producer({
    "bootstrap.servers": "localhost:19092",
    "partitioner": "murmur2_random",
})

consumer.subscribe(["klicks-json"])
print("reading klicks-json ...")

try:
    while True:
        message = consumer.poll(1.0)
        if message is None:
            continue
        if message.error():
            print(f"error: {message.error()}")
            continue

        # 1. Read: turn the JSON text into a dictionary and take the device.
        try:
            click = json.loads(message.value())
            device = click["geraet"]
        except (ValueError, TypeError, KeyError):
            print(f"unusable, skipped: {message.value()}")
            continue

        # 2. Process: keep only clicks from mobile devices.
        if device != "mobil":
            print(f"not mobile, skipped: {click}")
            continue

        # 3. Write on: same key and value, into the topic klicks-mobil.
        producer.produce("klicks-mobil", key=message.key(), value=message.value())
        # Let the library handle delivery reports while the loop runs.
        producer.poll(0)
        print(f"forwarded: {click}")
except KeyboardInterrupt:
    pass
finally:
    # Send what is still waiting, then leave the group.
    producer.flush()
    consumer.close()
    print("filter closed")
