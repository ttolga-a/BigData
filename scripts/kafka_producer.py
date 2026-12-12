
"""
Sentetik Spotify Dinleme Olayları Kafka Producer (Aşama 3)

Üretilen olay şeması:
{
    "user_id": "user_42",
    "track_name": "track_1234",
    "genre": "pop",
    "duration_ms": 210000,
    "energy": 0.785,
    "timestamp": "2026-12-12T13:00:00.000000"
}
"""

import json
import random
import time
import os
from datetime import datetime

from kafka import KafkaProducer

# Docker Dev Container içerisinden bağlantı
# Mac/Windows ana makineden çalıştırırken localhost:9092 kullanılabilir.
KAFKA_BOOTSTRAP_SERVERS = os.getenv(
    "KAFKA_BOOTSTRAP_SERVERS", "kafka:29092"
)

KAFKA_TOPIC = "spotify-listens"

GENRES = [
    "pop", "rock", "hip-hop", "electronic",
    "r-n-b", "latin", "jazz", "classical"
]

USERS = [f"user_{i}" for i in range(1, 101)]


def generate_event() -> dict:
    """Rastgele bir Spotify dinleme olayı üretir."""
    return {
        "user_id": random.choice(USERS),
        "track_name": f"track_{random.randint(1, 10000)}",
        "genre": random.choice(GENRES),
        "duration_ms": random.randint(60000, 360000),
        "energy": round(random.uniform(0, 1), 3),
        "timestamp": datetime.now().isoformat(),
    }


def main() -> None:
    producer = KafkaProducer(
        bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
        value_serializer=lambda v: json.dumps(v).encode("utf-8"),
    )

    print(f"Kafka bağlantısı: {KAFKA_BOOTSTRAP_SERVERS}")
    print(f"Topic: {KAFKA_TOPIC}")
    print("Spotify dinleme olayları gönderiliyor...")

    event_count = 0

    try:
        while True:
            event = generate_event()

            producer.send(KAFKA_TOPIC, value=event)
            producer.flush()

            event_count += 1

            if event_count % 10 == 0:
                print(f"{event_count} olay gönderildi.")

            time.sleep(random.uniform(0.1, 0.5))

    except KeyboardInterrupt:
        print("\nProducer durduruluyor...")

    finally:
        producer.close()
        print("Kafka Producer kapatıldı.")


if __name__ == "__main__":
    main()
