# Spotify Büyük Veri Analitiği Projesi

**Ders:** YMH421 — Büyük Veri Analitiği (Ankara Üniversitesi, Dr. Öğr. Üyesi Ümit DEMİRBAĞA)

Spotify müzik verisi (~114.000 şarkı, 125 tür) üzerinde **Apache Spark**'ın 5 temel bileşenini (**Core/RDD, MLlib, Structured Streaming, Spark SQL, GraphFrames**) kullanarak uçtan uca geliştirilen büyük veri analitiği projesi.

---

## Proje Mimarisi

```text
BigData/
├── data/
│   ├── README.md                                  # Veri seti kaynağı ve şema bilgisi
│   └── spotify_tracks.csv                         # Kaggle Spotify Tracks Dataset (114K)
├── notebooks/
│   ├── 01_preprocessing_mapreduce.ipynb           # Aşama 1: Veri Ön İşleme & RDD MapReduce
│   ├── 02_mllib_popularity_prediction.ipynb       # Aşama 2: Spark MLlib Popülerlik Tahmini
│   ├── 03_streaming_consumer.ipynb                # Aşama 3: Spark Structured Streaming Consumer
│   ├── 04_spark_sql_analysis.ipynb                # Aşama 4: Spark SQL Sorgulama ve Analiz
│   └── 05_graphframes_artist_collaboration.ipynb  # Aşama 5: GraphFrames Sanatçı İşbirliği Ağı
├── scripts/
│   ├── docker-compose.yml                         # Apache Kafka + Zookeeper (Docker)
│   ├── kafka_producer.py                          # Sentetik dinleme olayları üreticisi
│   └── download_dataset.py                        # Veri seti indirme yardımcı scripti
├── docs/
│   └── README.md                                  # Proje raporu (proje_raporu.pdf) klasörü
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Takım Üyeleri ve Roller

| Üye | Birincil Rol | Birincil Sorumluluklar | Destek / Ortak |
| :--- | :--- | :--- | :--- |
| **Üye A** | Veri Mühendisi | Ön işleme, LR modeli, SQL 1-2, Vertices oluşturma | Feature eng., duplicate, windowed agg., görselleştirme |
| **Üye B** | ML Mühendisi | Duplicate, feature, RF modeli, SQL 3-4, PageRank | Eksik veri, model değerlendirme, anomali, connected comp. |
| **Üye C** | Streaming & Altyapı | Kafka kurulum, Streaming consumer, SQL JOIN, Degree | Topic yapılandırma, demo, görselleştirme, connected comp. |
| **Üye D** | Analitik & Graf | Producer, SQL TempView + 6-7, Graf verisi, GraphFrame | Kafka yapılandırma, feature importance, canlı demo, dokümantasyon |

---

## Global Kurallar (Constraints)

- Tüm veri işleme ve ML kodları **PySpark** ile yazılır (`scikit-learn`, MLlib yerine kullanılmaz).
- Geliştirme ortamı **Jupyter Notebook (`.ipynb`)** dosyalarıdır.
- Streaming aşamasında **Spark Structured Streaming** zorunludur (eski DStream API kullanılmaz).
- Graf aşamasında **GraphFrames** zorunludur (GraphX'in PySpark desteği yoktur).
- Tüm aşamalar `local[*]` modunda çalıştırılabilir.
- Her notebook'un başında gerekli kurulum komutları ve import'lar yer alır.

---

## Kurulum

### 1. Ön Gereksinimler

- **Python:** 3.10 veya 3.11 (PySpark 3.5.0 ile en kararlı sürümler — Python 3.12+ sürümlerinde uyumluluk sorunları yaşanabilir)
- **Java (JDK):** JDK 11 veya JDK 17 (`JAVA_HOME` tanımlı olmalı)
- **Docker Desktop:** Aşama 3 (Kafka + Zookeeper) için

### 2. Sanal Ortam ve Python Paketleri

```bash
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
# macOS / Linux:
# source .venv/bin/activate

pip install -r requirements.txt
```

### 3. Veri Setini Hazırlama

Ana veri seti: [Kaggle — maharshipandya/spotify-tracks-dataset](https://www.kaggle.com/datasets/maharshipandya/spotify-tracks-dataset)

`data/spotify_tracks.csv` dosyası mevcut değilse yardımcı script ile indirilebilir:

```bash
python scripts/download_dataset.py
```

### 4. Kafka + Zookeeper Başlatma (Aşama 3)

```bash
docker compose -f scripts/docker-compose.yml up -d
```

### 5. Jupyter Notebook Başlatma

```bash
jupyter notebook
```

---

## Kritik Kontrol Noktaları (Review Focus)

1. **GraphFrames JAR Uyumluluğu:** PySpark 3.5 için `graphframes:graphframes:0.8.3-spark3.5-s_2.12` paketi kullanılır.
2. **Kafka Bağlantısı:** `scripts/docker-compose.yml` içindeki `KAFKA_ADVERTISED_LISTENERS: PLAINTEXT://localhost:9092` ayarı doğrulanmalıdır.
3. **`artists` Sütunu Parse İşlemi:** `;` ayracı dışındaki edge case'ler (boşluk, boş değer vb.) kontrol edilmelidir.
4. **MLlib Null Güvenliği:** `VectorAssembler` null değerlerde hata verir; ön işleme sonrası tüm feature sütunlarında null olmadığı doğrulanmalıdır.
5. **Streaming Event Time:** Producer'daki `timestamp` alanının Spark tarafında `timestamp` tipine doğru cast edildiği kontrol edilmelidir.
