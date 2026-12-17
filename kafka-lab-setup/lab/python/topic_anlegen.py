from confluent_kafka import KafkaException
from confluent_kafka.admin import (
    AdminClient,
    AlterConfigOpType,
    ConfigEntry,
    ConfigResource,
    ConfigSource,
    NewTopic,
)

config = {
    "bootstrap.servers": "localhost:19092",
}

admin = AdminClient(config)

TOPIC = "klicks-mobil"

# 1. Create the topic: 3 partitions, 3 copies of each.
futures = admin.create_topics([NewTopic(TOPIC, num_partitions=3, replication_factor=3)])
try:
    # The admin API answers later; result() waits for the answer.
    futures[TOPIC].result()
    print(f"created topic {TOPIC}")
except KafkaException as error:
    print(f"topic {TOPIC} not created: {error.args[0].str()}")

# 2. Keep messages in this topic for 1 day instead of the default 7 days.
change = ConfigResource(
    "topic",
    TOPIC,
    incremental_configs=[
        ConfigEntry("retention.ms", "86400000", incremental_operation=AlterConfigOpType.SET)
    ],
)
admin.incremental_alter_configs([change])[change].result()
print("set retention.ms = 86400000 (1 day)")

# 3. Read back some settings of the topic, and where each value comes from.
resource = ConfigResource("topic", TOPIC)
settings = admin.describe_configs([resource])[resource].result()
for name in ["retention.ms", "cleanup.policy", "min.insync.replicas"]:
    entry = settings[name]
    print(f"{name} = {entry.value}  (source: {ConfigSource(entry.source).name})")
