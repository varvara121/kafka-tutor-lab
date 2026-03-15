from kafka import KafkaConsumer
from validator import validate

consumer = KafkaConsumer(
    "tutoring-platform",
    bootstrap_servers="localhost:9092",
    auto_offset_reset="earliest",
    group_id="tutoring-group"
)

print("🎓 Tutoring Platform Consumer started. Waiting for messages...")
print("=" * 60)

stats = {"valid": 0, "invalid": 0}

for msg in consumer:
    message = msg.value.decode("utf-8")

    if validate(message):
        stats["valid"] += 1
        print("✅ VALID:", message[:100] + "..." if len(message) > 100 else message)
    else:
        stats["invalid"] += 1
        print("❌ NOT VALID:", message[:100] + "..." if len(message) > 100 else message)

    print(f"📊 Stats - Valid: {stats['valid']}, Invalid: {stats['invalid']}")
    print("=" * 60)