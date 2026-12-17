import json

from confluent_kafka import Consumer

config = {
    "bootstrap.servers": "localhost:19092",
    "group.id": "buchhaltung",
    # A new group starts at the oldest message instead of only new ones.
    "auto.offset.reset": "earliest",
}

consumer = Consumer(config)


def on_assign(consumer, partitions):
    print("assigned, waiting for messages ...")


consumer.subscribe(["bestellungen"], on_assign=on_assign)

total = 0.0

try:
    while True:
        message = consumer.poll(1.0)
        if message is None:
            continue
        if message.error():
            print(f"error: {message.error()}")
            continue
        order = json.loads(message.value())
        # A cancellation takes back the amount of its order.
        if order["ereignis"] == "storniert":
            total -= order["betrag"]
        else:
            total += order["betrag"]
        print(
            f"partition {message.partition()} offset {message.offset()} "
            f"{message.key().decode()} {order['ereignis']} {order['betrag']:.2f}, total {total:.2f}"
        )
except KeyboardInterrupt:
    pass
finally:
    consumer.close()
    print("consumer closed")
