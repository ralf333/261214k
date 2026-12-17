from datetime import datetime

from confluent_kafka import Consumer

config = {
    "bootstrap.servers": "localhost:19092",
    # All running copies with the same group.id form one consumer group.
    "group.id": "klick-archiv",
    # Where to start if the group has no position yet: at the oldest message.
    "auto.offset.reset": "earliest",
}

consumer = Consumer(config)


# Called by the library when Kafka has assigned partitions to this consumer.
def on_assign(consumer, partitions):
    numbers = [p.partition for p in partitions]
    print(f"assigned partitions: {numbers}, waiting for messages ...")


consumer.subscribe(["klicks"], on_assign=on_assign)


def text(raw):
    # Keys and values arrive as bytes; a missing key arrives as None.
    return raw.decode() if raw is not None else "-"


try:
    while True:
        # Ask for the next message, wait at most 1 second.
        message = consumer.poll(1.0)
        if message is None:
            continue
        if message.error():
            print(f"error: {message.error()}")
            continue
        _, milliseconds = message.timestamp()
        time = datetime.fromtimestamp(milliseconds / 1000).strftime("%H:%M:%S")
        print(
            f"partition {message.partition()}, offset {message.offset()}, {time}, "
            f"key {text(message.key())}, value {text(message.value())}, "
            f"headers {message.headers()}"
        )
except KeyboardInterrupt:
    pass
finally:
    # Leave the group cleanly, so Kafka can hand the partitions to others at once.
    consumer.close()
    print("consumer closed")
