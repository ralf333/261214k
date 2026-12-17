import sys
import time
from datetime import datetime

from confluent_kafka import Producer

# Topic from the command line, for example: python dauersender.py ausfall
topic = sys.argv[1] if len(sys.argv) > 1 else "ausfall"

config = {
    "bootstrap.servers": "localhost:19092",
    # Wait until all in-sync replicas have the message (the default, written out).
    "acks": "all",
    # How long the library keeps trying before it reports a message as failed.
    # Default 300000 (5 minutes). Remove the # to report failures after 10 seconds.
    # "delivery.timeout.ms": 10000,
}

producer = Producer(config)


def now():
    return datetime.now().strftime("%H:%M:%S")


# Called by the library once the cluster has answered for one message.
def delivery_report(error, message):
    number = message.value().decode()
    if error is not None:
        print(f"{now()} FAILED: message {number}: {error}")
    else:
        print(f"{now()} delivered: message {number} -> partition {message.partition()}, offset {message.offset()}")


number = 0
try:
    while True:
        number += 1
        producer.produce(topic, value=str(number), on_delivery=delivery_report)
        # Let the library deliver reports while the loop runs.
        producer.poll(0)
        time.sleep(1)
except KeyboardInterrupt:
    pass
finally:
    print("waiting for the cluster ...")
    producer.flush(10)
    print("program ends")
