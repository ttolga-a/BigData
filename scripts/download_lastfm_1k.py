"""
Last.fm 1K (Parquet) veri seti indirme scripti.
Kaynak: Hugging Face — matthewfranglen/lastfm-1k
Hedef: data/lastfm-1k/
"""

from pathlib import Path
import json
import sys
import urllib.request

PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_DIR = PROJECT_ROOT / "data" / "lastfm-1k"
HF_API_URL = "https://huggingface.co/api/datasets/matthewfranglen/lastfm-1k"
HF_BASE_URL = "https://huggingface.co/datasets/matthewfranglen/lastfm-1k/resolve/main/"


def get_parquet_files() -> list[str]:
    with urllib.request.urlopen(HF_API_URL) as resp:
        info = json.loads(resp.read().decode("utf-8"))
    files = [
        item["rfilename"]
        for item in info.get("siblings", [])
        if item.get("rfilename", "").endswith(".parquet")
    ]
    return sorted(files)


def download_file(rfilename: str) -> None:
    target = OUTPUT_DIR / Path(rfilename).name
    url = HF_BASE_URL + rfilename
    if target.exists() and target.stat().st_size > 1_000_000:
        size_mb = target.stat().st_size / (1024 * 1024)
        print(f"[MEVCUT] {target.name} ({size_mb:.1f} MB)")
        return

    print(f"[İNDİRİLİYOR] {rfilename} -> {target}")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req) as resp, open(target, "wb") as out:
        total = int(resp.headers.get("Content-Length", 0))
        downloaded = 0
        chunk_size = 1024 * 1024  # 1 MB
        while True:
            chunk = resp.read(chunk_size)
            if not chunk:
                break
            out.write(chunk)
            downloaded += len(chunk)
            if total > 0:
                pct = downloaded * 100.0 / total
                print(
                    f"\r  {target.name}: {downloaded / 1048576:.1f} / {total / 1048576:.1f} MB ({pct:5.1f}%)",
                    end="",
                    flush=True,
                )
    print(f"\n[TAMAMLANDI] {target.name}")


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    parquet_files = get_parquet_files()
    if not parquet_files:
        print("Parquet dosyası bulunamadı!", file=sys.stderr)
        sys.exit(1)

    print(f"Bulunan Parquet dosyaları ({len(parquet_files)}): {parquet_files}")
    for rf in parquet_files:
        download_file(rf)
    print(f"\nTüm Last.fm 1K dosyaları hazır: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
