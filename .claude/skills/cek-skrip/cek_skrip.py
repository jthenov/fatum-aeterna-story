"""Pemeriksa mekanis skrip dua bahasa Fatum Aeterna. Tidak memakai model.

Pakai:
    python cek_skrip.py <file-id.md> <file-en.md>

Memeriksa: baris sudut pandang, nomor dan urutan adegan, jumlah dialog /
arahan adegan / catatan tim game / baris lokasi per adegan, pasangan label
pembicara, dan istilah terlarang di terlarang.txt.

Keluar dengan kode 0 bila bersih, 1 bila ada temuan, 2 bila salah pakai.
"""

import re
import sys
from collections import defaultdict
from pathlib import Path

HEADING = re.compile(r"^(#{2,3})\s+(.*)$")
NUMBER = re.compile(r"\b(\d+\.\d+)\b")
SPEAKER = re.compile(r"^([A-Z0-9][A-Z0-9 '\-.&/]*?):(\s|$)")
LOCATION_LABELS = {"LOKASI", "LOCATION"}
POV_PREFIX = {"id": "Sudut pandang:", "en": "POV:"}


def parse(path):
    """Pecah file menjadi segmen per judul ## atau ###."""
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    segments = []
    current = None
    for number, line in enumerate(lines, start=1):
        text = line.strip()
        heading = HEADING.match(text)
        if heading:
            found = NUMBER.search(heading.group(2))
            current = {
                "title": heading.group(2),
                "key": found.group(1) if found else None,
                "line": number,
                "speakers": [],
                "directions": 0,
                "notes": 0,
                "locations": 0,
            }
            segments.append(current)
            continue
        if current is None or not text:
            continue
        if text.startswith(">>"):
            current["notes"] += 1
        elif text.startswith("["):
            current["directions"] += 1
        else:
            speaker = SPEAKER.match(text)
            if speaker:
                label = speaker.group(1).strip()
                if label in LOCATION_LABELS:
                    current["locations"] += 1
                else:
                    current["speakers"].append((label, number))
    return lines, segments


def check_forbidden(name, lines, terms, findings):
    for number, line in enumerate(lines, start=1):
        lowered = line.lower()
        for term in terms:
            if term.lower() in lowered:
                findings.append(f"{name}:{number}: istilah terlarang \"{term}\"")


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    id_path, en_path = Path(sys.argv[1]), Path(sys.argv[2])
    for path in (id_path, en_path):
        if not path.is_file():
            print(f"File tidak ditemukan: {path}")
            return 2

    id_lines, id_segments = parse(id_path)
    en_lines, en_segments = parse(en_path)
    findings = []

    for lang, path, lines in (("id", id_path, id_lines), ("en", en_path, en_lines)):
        first = lines[0].strip() if lines else ""
        if not first.startswith(POV_PREFIX[lang]):
            findings.append(
                f"{path.name}:1: baris pertama harus diawali \"{POV_PREFIX[lang]}\""
            )

    terms_file = Path(__file__).with_name("terlarang.txt")
    terms = []
    if terms_file.is_file():
        for raw in terms_file.read_text(encoding="utf-8-sig").splitlines():
            raw = raw.strip()
            if raw and not raw.startswith("#"):
                terms.append(raw)
    check_forbidden(id_path.name, id_lines, terms, findings)
    check_forbidden(en_path.name, en_lines, terms, findings)

    id_keys = [s["key"] or s["title"] for s in id_segments]
    en_keys = [s["key"] or s["title"] for s in en_segments]
    if len(id_segments) != len(en_segments):
        findings.append(
            f"Jumlah judul berbeda: ID {len(id_segments)}, EN {len(en_segments)}"
        )
    id_numbers = [s["key"] for s in id_segments if s["key"]]
    en_numbers = [s["key"] for s in en_segments if s["key"]]
    if id_numbers != en_numbers:
        only_id = [k for k in id_numbers if k not in en_numbers]
        only_en = [k for k in en_numbers if k not in id_numbers]
        findings.append(
            "Nomor adegan tidak sama atau urutannya berbeda."
            f" Hanya di ID: {only_id or '-'}. Hanya di EN: {only_en or '-'}."
        )

    label_map = defaultdict(lambda: defaultdict(list))
    for id_seg, en_seg in zip(id_segments, en_segments):
        name = id_seg["key"] or id_seg["title"]
        where = f"adegan {name} (ID baris {id_seg['line']}, EN baris {en_seg['line']})"
        for field, label in (
            ("directions", "arahan adegan"),
            ("notes", "catatan >>"),
            ("locations", "baris lokasi"),
        ):
            if id_seg[field] != en_seg[field]:
                findings.append(
                    f"{where}: jumlah {label} berbeda, ID {id_seg[field]}, EN {en_seg[field]}"
                )
        if len(id_seg["speakers"]) != len(en_seg["speakers"]):
            findings.append(
                f"{where}: jumlah dialog berbeda, ID {len(id_seg['speakers'])},"
                f" EN {len(en_seg['speakers'])}"
            )
            continue
        for (id_label, id_line), (en_label, en_line) in zip(
            id_seg["speakers"], en_seg["speakers"]
        ):
            label_map[id_label][en_label].append((id_line, en_line))

    for id_label, partners in sorted(label_map.items()):
        if len(partners) > 1:
            usual = max(partners, key=lambda k: len(partners[k]))
            for en_label, places in partners.items():
                if en_label == usual:
                    continue
                id_line, en_line = places[0]
                findings.append(
                    f"Pembicara {id_label} biasanya berpasangan dengan {usual},"
                    f" tetapi dengan {en_label} di ID baris {id_line} / EN baris"
                    f" {en_line} ({len(places)} kali). Urutan dialog mungkin bergeser."
                )

    total_id = sum(len(s["speakers"]) for s in id_segments)
    total_en = sum(len(s["speakers"]) for s in en_segments)
    print(f"ID: {id_path}  ({len(id_segments)} judul, {total_id} dialog)")
    print(f"EN: {en_path}  ({len(en_segments)} judul, {total_en} dialog)")
    if not findings:
        print("BERSIH: tidak ada temuan mekanis.")
        return 0
    print(f"{len(findings)} temuan:")
    for finding in findings:
        print(f"- {finding}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
