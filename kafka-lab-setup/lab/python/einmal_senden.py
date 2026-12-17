import sys

from confluent_kafka import Producer

# Run with "ohne" (without idempotence) or "mit" (with idempotence):
#   python einmal_senden.py ohne
#   python einmal_senden.py mit
mode = sys.argv[1] if len(sys.argv) > 1 else "ohne"
topic = "einmal"

config = {
    "bootstrap.servers": "localhost:19092",
    "acks": "all",
    # The one line this chapter is about. Default in this library: false.
    # With true, the producer gets a producer ID from the cluster and numbers
    # every message per partition, so the broker can drop a message it already has.
    "enable.idempotence": mode == "mit",
}

producer = Producer(config)


# Called by the library once the cluster has answered for one message.
def delivery_report(error, message):
    text = message.value().decode()
    if error is not None:
        print(f"FAILED: {text}: {error}")
    else:
        print(f"delivered: {text} -> partition {message.partition()}, offset {message.offset()}")


for number in range(1, 4):
    producer.produce(topic, value=f"{mode} Idempotenz {number}", on_delivery=delivery_report)

producer.flush(10)
