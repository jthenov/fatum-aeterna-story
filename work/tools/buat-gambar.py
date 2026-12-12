"""Buat gambar lewat API gambar OpenAI dari prompt di work/prompts/.

Contoh:
  python work/tools/buat-gambar.py ^
      --prompt-file work/prompts/kyou.md --bagian "Langkah 1A" ^
      --acuan kb/characters/character-image-final/kyou.png ^
      --keluar work/gambar/kyou-kostum-awal.png

Kunci API dibaca dari environment variable OPENAI_API_KEY.
Tambahkan --coba untuk melihat apa yang akan dikirim tanpa memanggil API.
Hanya memakai pustaka bawaan Python.
"""

import argparse
import base64
import json
import os
import re
import sys
import urllib.error
import urllib.request
import uuid
import winreg
from pathlib import Path

URL_EDIT = "https://api.openai.com/v1/images/edits"
URL_BARU = "https://api.openai.com/v1/images/generations"
MODEL_BAWAAN = "gpt-image-2.5-sunburst"


def ambil_kunci():
    kunci = os.environ.get("OPENAI_API_KEY")
    if kunci:
        return kunci.strip()
    # Variabel yang baru dipasang di Windows belum terlihat oleh terminal
    # yang sudah terbuka, jadi baca juga langsung dari registry pengguna.
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
            return str(winreg.QueryValueEx(k, "OPENAI_API_KEY")[0]).strip()
    except OSError:
        pass
    # Berkas .env di akar proyek (dua tingkat di atas skrip ini).
    env = Path(__file__).resolve().parents[2] / ".env"
    if env.is_file():
        for baris in env.read_text(encoding="utf-8-sig").splitlines():
            nama, _, nilai = baris.partition("=")
            if nama.strip() == "OPENAI_API_KEY" and nilai.strip():
                return nilai.strip().strip("\"'")
    return None


def ambil_prompt(berkas, bagian):
    """Ambil blok ```text pertama di bawah judul yang memuat `bagian`."""
    teks = Path(berkas).read_text(encoding="utf-8")
    if not bagian:
        return teks.strip()
    baris = teks.splitlines()
    cocok = [
        i for i, b in enumerate(baris)
        if b.startswith("#") and bagian.lower() in b.lower()
    ]
    if not cocok:
        sys.exit(f"Tidak ada judul yang memuat '{bagian}' di {berkas}")
    if len(cocok) > 1:
        judul = "; ".join(baris[i].strip() for i in cocok)
        sys.exit(f"'{bagian}' cocok dengan lebih dari satu judul: {judul}")
    sisa = "\n".join(baris[cocok[0] + 1:])
    berikut = re.search(r"^#{1,6} ", sisa, flags=re.M)
    if berikut:
        sisa = sisa[:berikut.start()]
    blok = re.search(r"```text\r?\n(.*?)```", sisa, flags=re.S)
    if not blok:
        sys.exit(f"Tidak ada blok ```text di bawah judul '{bagian}'")
    return blok.group(1).strip()


def jalur_bebas(jalur):
    """Jangan menimpa gambar lama: tambahkan -2, -3, ... kalau sudah ada."""
    jalur = Path(jalur)
    if not jalur.exists():
        return jalur
    n = 2
    while True:
        calon = jalur.with_name(f"{jalur.stem}-{n}{jalur.suffix}")
        if not calon.exists():
            return calon
        n += 1


def badan_multipart(isian, gambar):
    batas = "----fatum" + uuid.uuid4().hex
    bagian = []
    for nama, nilai in isian.items():
        bagian.append(
            f'--{batas}\r\nContent-Disposition: form-data; name="{nama}"'
            f"\r\n\r\n{nilai}\r\n".encode("utf-8")
        )
    for jalur in gambar:
        jalur = Path(jalur)
        jenis = "image/jpeg" if jalur.suffix.lower() in (".jpg", ".jpeg") \
            else "image/webp" if jalur.suffix.lower() == ".webp" \
            else "image/png"
        bagian.append(
            f'--{batas}\r\nContent-Disposition: form-data; name="image[]"; '
            f'filename="{jalur.name}"\r\nContent-Type: {jenis}\r\n\r\n'
            .encode("utf-8") + jalur.read_bytes() + b"\r\n"
        )
    bagian.append(f"--{batas}--\r\n".encode("utf-8"))
    return b"".join(bagian), f"multipart/form-data; boundary={batas}"


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sumber = p.add_mutually_exclusive_group(required=True)
    sumber.add_argument("--prompt-file", help="berkas .md atau .txt")
    sumber.add_argument("--prompt", help="teks prompt langsung")
    p.add_argument("--bagian", help="potongan judul di berkas .md, "
                   "mis. 'Langkah 1A'; blok ```text di bawahnya yang dipakai")
    p.add_argument("--tambahan", help="kalimat yang ditambahkan di akhir "
                   "prompt")
    p.add_argument("--acuan", nargs="*", default=[],
                   help="gambar acuan (paling banyak 16)")
    p.add_argument("--keluar", required=True, help="jalur berkas hasil (.png)")
    p.add_argument("--ukuran", default="1536x1024")
    p.add_argument("--kualitas", default="high",
                   choices=["low", "medium", "high", "auto"])
    p.add_argument("--latar", default="opaque",
                   choices=["opaque", "transparent", "auto"])
    p.add_argument("--model", default=MODEL_BAWAAN)
    p.add_argument("--jumlah", type=int, default=1,
                   help="jumlah varian (1 sampai 10)")
    p.add_argument("--coba", action="store_true",
                   help="tampilkan yang akan dikirim, tanpa memanggil API")
    a = p.parse_args()

    prompt = a.prompt if a.prompt else ambil_prompt(a.prompt_file, a.bagian)
    if a.tambahan:
        prompt = prompt + "\n\n" + a.tambahan.strip()
    for g in a.acuan:
        if not Path(g).is_file():
            sys.exit(f"Gambar acuan tidak ditemukan: {g}")

    isian = {
        "model": a.model,
        "prompt": prompt,
        "size": a.ukuran,
        "quality": a.kualitas,
        "background": a.latar,
        "output_format": "png",
        "n": a.jumlah,
    }

    if a.coba:
        print(f"model   : {a.model}")
        print(f"ukuran  : {a.ukuran}  kualitas: {a.kualitas}  "
              f"latar: {a.latar}  jumlah: {a.jumlah}")
        print(f"acuan   : {', '.join(a.acuan) if a.acuan else '(tidak ada)'}")
        print(f"keluar  : {jalur_bebas(a.keluar)}")
        print(f"kunci   : {'ada' if ambil_kunci() else 'BELUM DIPASANG'}")
        print("--- prompt ---")
        print(prompt)
        return

    kunci = ambil_kunci()
    if not kunci:
        sys.exit("OPENAI_API_KEY belum dipasang.")

    kepala = {"Authorization": f"Bearer {kunci}"}
    if a.acuan:
        badan, jenis = badan_multipart(isian, a.acuan)
        url = URL_EDIT
    else:
        badan, jenis = json.dumps(isian).encode("utf-8"), "application/json"
        url = URL_BARU
    kepala["Content-Type"] = jenis

    print(f"Mengirim ke {a.model} ... (bisa beberapa menit)", flush=True)
    permintaan = urllib.request.Request(url, data=badan, headers=kepala)
    try:
        with urllib.request.urlopen(permintaan, timeout=900) as jawab:
            hasil = json.loads(jawab.read())
    except urllib.error.HTTPError as e:
        isi = e.read().decode("utf-8", errors="replace")
        try:
            isi = json.loads(isi)["error"]["message"]
        except (ValueError, KeyError, TypeError):
            pass
        sys.exit(f"API menolak (HTTP {e.code}): {isi}")
    except urllib.error.URLError as e:
        sys.exit(f"Gagal terhubung: {e.reason}")

    Path(a.keluar).parent.mkdir(parents=True, exist_ok=True)
    for butir in hasil.get("data", []):
        jalur = jalur_bebas(a.keluar)
        jalur.write_bytes(base64.b64decode(butir["b64_json"]))
        print(f"Tersimpan: {jalur}")
    pakai = hasil.get("usage")
    if pakai:
        print(f"Token: masuk {pakai.get('input_tokens')}, "
              f"keluar {pakai.get('output_tokens')}")


if __name__ == "__main__":
    main()
