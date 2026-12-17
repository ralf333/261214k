import json

from confluent_kafka import Consumer

config = {
    "bootstrap.servers": "localhost:19092",
    "group.id": "klick-auswertung",
}

consumer = Consumer(config)


def on_assign(consumer, partitions):
    print("assigned, waiting for messages ...")


consumer.subscribe(["klicks-json"], on_assign=on_assign)

try:
    while True:
        message = consumer.poll(1.0)
        if message is None:
            continue
        if message.error():
            print(f"error: {message.error()}")
            continue
        try:
            # Turn the JSON text back into a dictionary.
            click = json.loads(message.value())
        except json.JSONDecodeError:
            print(f"not JSON, skipped: {message.value()}")
            continue
        # Now each piece of information can be used on its own.
        print(f"{click['nutzer']} was {click['sekunden']} s on {click['seite']} ({click['geraet']})")
except KeyboardInterrupt:
    pass
finally:
    consumer.close()
    print("consumer closed")
