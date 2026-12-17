import json
import os
import sys

from confluent_kafka import Consumer, Producer, TopicPartition

# Exactly once: read, filter and write on, with the position in the same transaction.
#   python filter_transaktion.py 3   crashes at the 3rd message, before its transaction is committed
#   python filter_transaktion.py     runs until Ctrl+C
crash_at = int(sys.argv[1]) if len(sys.argv) > 1 else 0

consumer = Consumer({
    "bootstrap.servers": "localhost:19092",
    "group.id": "filter-tx",
    "auto.offset.reset": "earliest",
    # The position is reported inside the transaction, not by the library.
    "enable.auto.commit": False,
    # Only read messages from committed transactions (the default in this library, written out).
    "isolation.level": "read_committed",
})

producer = Producer({
    "bootstrap.servers": "localhost:19092",
    # The same id after every restart: Kafka knows it is the same program
    # and aborts a transaction the old instance left open.
    "transactional.id": "filter-tx",
    # How long a transaction may stay open before Kafka aborts it.
    # Default 60000 (1 minute); 5 minutes here, so there is time to look at an open one.
    "transaction.timeout.ms": 300000,
})

# Get the producer ID for this transactional.id and close what an old instance left open.
producer.init_transactions()
print("transactions ready")

consumer.subscribe(["klicks-tx"])

count = 0
try:
    while True:
        message = consumer.poll(1.0)
        if message is None:
            continue
        if message.error():
            print(f"error: {message.error()}")
            continue
        count += 1
        click = json.loads(message.value())

        producer.begin_transaction()

        # 1. Keep only clicks from mobile devices and write them on.
        if click["geraet"] == "mobil":
            producer.produce("klicks-mobil-tx", key=message.key(), value=message.value())
            # Wait until the message is at the broker. Only for the demo:
            # so the open transaction is visible in Kafka if we crash now.
            producer.flush()
            print(f"forwarded: {click['nutzer']} {click['seite']}")
        else:
            print(f"not mobile, skipped: {click['nutzer']} {click['seite']}")

        # 2. The new position of the group goes into the same transaction.
        producer.send_offsets_to_transaction(
            [TopicPartition(message.topic(), message.partition(), message.offset() + 1)],
            consumer.consumer_group_metadata(),
        )

        if count == crash_at:
            print("CRASH before the transaction is committed")
            # Ends the program at once, like a crash.
            os._exit(1)

        # 3. Message and position become valid together, or not at all.
        producer.commit_transaction()
        print(f"transaction committed, position {message.offset() + 1}")
except KeyboardInterrupt:
    pass
finally:
    consumer.close()
