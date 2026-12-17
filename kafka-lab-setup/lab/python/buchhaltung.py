import os
import sys
from decimal import Decimal

from confluent_kafka import Consumer

# At least once: process first, then report the position.
# Duplicates are recognised by the order number, which is the key of each message.
#   python buchhaltung.py 3   crashes after booking the 3rd message, before reporting the position
#   python buchhaltung.py     runs until Ctrl+C
crash_at = int(sys.argv[1]) if len(sys.argv) > 1 else 0

# Stands in for the accounting database: one line per booked order, "B-1001 39.80".
BOOKED_FILE = "gebucht.txt"

booked = {}
if os.path.exists(BOOKED_FILE):
    with open(BOOKED_FILE) as f:
        for line in f:
            number, amount = line.split()
            booked[number] = Decimal(amount)


def total():
    return sum(booked.values(), Decimal("0"))


print(f"already booked: {len(booked)} orders, total {total():.2f}")

config = {
    "bootstrap.servers": "localhost:19092",
    "group.id": "buchungen",
    "auto.offset.reset": "earliest",
    # We report the position ourselves, after processing.
    "enable.auto.commit": False,
}

consumer = Consumer(config)
consumer.subscribe(["buchungen"])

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
        number = message.key().decode()
        amount = Decimal(message.value().decode())

        # 1. Process first. An order number that is already booked is skipped.
        if number in booked:
            print(f"already booked, skipped: {number}")
        else:
            with open(BOOKED_FILE, "a") as f:
                f.write(f"{number} {amount}\n")
                f.flush()
                os.fsync(f.fileno())
            booked[number] = amount
            print(f"booked: {number} {amount}, total {total():.2f}")

        if count == crash_at:
            print("CRASH before reporting the position")
            # Ends the program at once, like a crash: no close, nothing reported.
            os._exit(1)

        # 2. Then report the position: the offset after this message.
        consumer.commit(message=message, asynchronous=False)
        print(f"position reported: {message.offset() + 1}")
except KeyboardInterrupt:
    pass
finally:
    consumer.close()
