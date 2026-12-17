import sys
from datetime import datetime

from confluent_kafka import Consumer

# Topic and group from the command line, for example: python dauerleser.py ausfall leser
topic = sys.argv[1] if len(sys.argv) > 1 else "ausfall"
group = sys.argv[2] if len(sys.argv) > 2 else "leser"

config = {
    "bootstrap.servers": "localhost:19092",
    "group.id": group,
    "auto.offset.reset": "earliest",
    # Report the read position every 30 seconds instead of every 5 (the default).
    # After a crash the next consumer then visibly reads some messages again.
    "auto.commit.interval.ms": 30000,
}

consumer = Consumer(config)


def now():
    return datetime.now().strftime("%H:%M:%S")


# Called by the library when Kafka has assigned partitions to this consumer.
def on_assign(consumer, partitions):
    numbers = [p.partition for p in partitions]
    print(f"{now()} assigned partitions: {numbers}")


consumer.subscribe([topic], on_assign=on_assign)

try:
    while True:
        message = consumer.poll(1.0)
        if message is None:
            continue
        if message.error():
            print(f"{now()} error: {message.error()}")
            continue
        print(f"{now()} partition {message.partition()}, offset {message.offset()}: message {message.value().decode()}")
except KeyboardInterrupt:
    pass
finally:
    # Leave the group cleanly, so Kafka can hand the partitions to others at once.
    consumer.close()
    print("consumer closed")
