# Veri Setleri

Bu klasör projenin ana ve türetilmiş veri setlerini barındırır.

## 1. Ana Veri Seti: `spotify_tracks.csv`
- **Kaynak:** Kaggle — `maharshipandya/spotify-tracks-dataset`
- **Boyut:** ~114.000 şarkı, 21 sütun
- **Kullanım:** Aşama 1, Aşama 2, Aşama 4 ve Aşama 5 (türetilmiş graf)
- **Sütunlar:** `track_id`, `artists`, `album_name`, `track_name`, `popularity`, `duration_ms`, `explicit`, `danceability`, `energy`, `key`, `loudness`, `mode`, `speechiness`, `acousticness`, `instrumentalness`, `liveness`, `valence`, `tempo`, `time_signature`, `track_genre`

## 2. Temizlenmiş Veri (Aşama 1 Çıktısı)
Aşama 1 (`01_preprocessing_mapreduce.ipynb`) çalıştırıldığında temizlenmiş DataFrame, sonraki aşamaların (Aşama 2, 4, 5) doğrudan okuyabilmesi için `data/processed/tracks.parquet` konumuna kaydedilir. Ortak tabloların şeması için `data/SCHEMA.md` dosyasına bakın.

## İndirme
`spotify_tracks.csv` mevcut değilse proje kök dizininden şu komutu çalıştırın:

```bash
python scripts/download_dataset.py
```
