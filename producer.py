from kafka import KafkaProducer
from generator import generate_message
import time

producer = KafkaProducer(
    bootstrap_servers="localhost:9092"
)

topic = "tutoring-platform"

print("Tutoring Platform Producer started. Sending messages every 2 seconds...")
print("-" * 50)

while True:
    message = generate_message()
    print("📤 Produced:", message)
    producer.send(topic, message.encode("utf-8"))
    time.sleep(2)