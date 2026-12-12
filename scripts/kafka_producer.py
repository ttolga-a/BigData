"""
Sentetik Spotify Dinleme Olayları Kafka Producer (Aşama 3)
Sorumlu: Üye D | Destek: Üye C

Üretilecek örnek olay şeması:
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
from datetime import datetime

# from kafka import KafkaProducer

KAFKA_BOOTSTRAP_SERVERS = "localhost:9092"
KAFKA_TOPIC = "spotify-listens"

GENRES = ["pop", "rock", "hip-hop", "electronic", "r-n-b", "latin", "jazz", "classical"]
USERS = [f"user_{i}" for i in range(1, 101)]


def generate_event() -> dict:
    """Rastgele bir dinleme olayı üretir."""
    return {
        "user_id": random.choice(USERS),
        "track_name": f"track_{random.randint(1, 10000)}",
        "genre": random.choice(GENRES),
        "duration_ms": random.randint(60000, 360000),
        "energy": round(random.uniform(0, 1), 3),
        "timestamp": datetime.now().isoformat(),
    }


def main() -> None:
    # TODO (Üye D + C): KafkaProducer bağlantısını kurup sürekli olay gönderimini başlatın.
    # producer = KafkaProducer(
    #     bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
    #     value_serializer=lambda v: json.dumps(v).encode("utf-8"),
    # )
    # while True:
    #     event = generate_event()
    #     producer.send(KAFKA_TOPIC, value=event)
    #     time.sleep(random.uniform(0.1, 0.5))
    raise NotImplementedError("Kafka producer henüz Üye D & C tarafından tamamlanmadı.")


if __name__ == "__main__":
    main()
