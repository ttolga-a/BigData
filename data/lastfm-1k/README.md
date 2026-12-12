# Last.fm Dataset 1K (Parquet — Hugging Face)

- **Kaynak:** Hugging Face — `matthewfranglen/lastfm-1k` (Òscar Celma / MTG UPF Last.fm 1K veri setinin temizlenmiş Parquet sürümü)
- **İndirme komutu (ekip üyeleri için):**
  ```bash
  python scripts/download_lastfm_1k.py
  ```
- **Dosyalar (~447 MB toplam):**
  - `train.gz.parquet` (~348 MB)
  - `test.gz.parquet` (~57 MB)
  - `valid.gz.parquet` (~42 MB)
- **Sütunlar:** `user_index`, `artist_index`, `track_index`, `user_id`, `timestamp`, `musicbrainz_artist_id`, `artist_name`, `musicbrainz_track_id`, `track_name`
- **PySpark ile okuma:** `spark.read.parquet("data/lastfm-1k/*.parquet")`
- **Not:** Büyük dosya boyutu nedeniyle `.parquet` dosyaları `.gitignore` ile GitHub dışında tutulur.
