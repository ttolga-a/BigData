from kafka import KafkaProducer
from datetime import datetime
import time
import json
print("DOSYA ÇALIŞMAYA BAŞLADI", flush=True)

producer = KafkaProducer(
    bootstrap_servers="kafka:29092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

topic = "spotify-listens"

try:
    print("Anomali testi başlıyor...")

    for i in range(15):
        event = {
            "user_id": "user_anomaly",
            "track_name": f"anomaly_track_{i + 1}",
            "genre": "rock",
            "duration_ms": 180000,
            "energy": 0.9,
            "timestamp": datetime.now().isoformat()
        }

        producer.send(topic, value=event)

    producer.flush()
    print("Aynı kullanıcıya 15 dinleme olayı gönderildi.")

finally:
    producer.close()
