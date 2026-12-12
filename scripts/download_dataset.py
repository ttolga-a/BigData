"""
Spotify Tracks Dataset (114K) indirme yardımcı scripti.
Kaynak: maharshipandya/spotify-tracks-dataset (Kaggle / HuggingFace mirror)
Hedef: data/spotify_tracks.csv
"""

from pathlib import Path
import urllib.request
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
OUTPUT_PATH = DATA_DIR / "spotify_tracks.csv"

HF_CSV_URL = (
    "https://huggingface.co/datasets/maharshipandya/spotify-tracks-dataset/"
    "resolve/main/dataset.csv"
)


def download_dataset() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if OUTPUT_PATH.exists() and OUTPUT_PATH.stat().st_size > 1_000_000:
        print(f"Veri seti zaten mevcut: {OUTPUT_PATH} ({OUTPUT_PATH.stat().st_size / (1024 * 1024):.2f} MB)")
        return

    print(f"İndiriliyor: {HF_CSV_URL}")
    print(f"Hedef: {OUTPUT_PATH}")

    def report_progress(block_num: int, block_size: int, total_size: int) -> None:
        if total_size > 0:
            pct = min(100.0, block_num * block_size * 100.0 / total_size)
            print(f"\rİlerleme: {pct:5.1f}%", end="", flush=True)

    try:
        urllib.request.urlretrieve(HF_CSV_URL, OUTPUT_PATH, reporthook=report_progress)
        print()
        size_mb = OUTPUT_PATH.stat().st_size / (1024 * 1024)
        print(f"İndirme tamamlandı: {OUTPUT_PATH} ({size_mb:.2f} MB)")
    except Exception as exc:
        print(f"\nİndirme başarısız oldu: {exc}", file=sys.stderr)
        print(
            "Alternatif olarak Kaggle'dan manuel indirip 'data/spotify_tracks.csv' olarak kaydedebilirsiniz:\n"
            "https://www.kaggle.com/datasets/maharshipandya/spotify-tracks-dataset",
            file=sys.stderr,
        )
        sys.exit(1)


if __name__ == "__main__":
    download_dataset()
