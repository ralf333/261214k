import os
import sys

from confluent_kafka import Consumer

# At most once: report the position first, then process.
#   python klick_anzeige.py 3   crashes right after reporting the 3rd message, before showing it
#   python klick_anzeige.py     runs until Ctrl+C
crash_at = int(sys.argv[1]) if len(sys.argv) > 1 else 0

config = {
    "bootstrap.servers": "localhost:19092",
    "group.id": "anzeige",
    "auto.offset.reset": "earliest",
    # We report the position ourselves, so the library must not do it in the background.
    "enable.auto.commit": False,
}

consumer = Consumer(config)
consumer.subscribe(["anzeige"])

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
        text = message.value().decode()

        # 1. Report the position first: the offset after this message.
        #    asynchronous=False waits until the group coordinator has stored it.
        consumer.commit(message=message, asynchronous=False)
        print(f"position reported: {message.offset() + 1}")

        if count == crash_at:
            print(f"CRASH before showing: {text}")
            # Ends the program at once, like a crash: no close, nothing else reported.
            os._exit(1)

        # 2. Then process: here we only show it.
        print(f"shown: {text} (offset {message.offset()})")
except KeyboardInterrupt:
    pass
finally:
    consumer.close()
