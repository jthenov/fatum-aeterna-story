---
name: cek-skrip
description: Periksa secara mekanis sepasang skrip dua bahasa Fatum Aeterna (format, nomor adegan, paritas ID–EN, istilah terlarang) dengan skrip Python, tanpa memakai model. Pakai sebelum kritik, sebelum finalisasi, atau kapan pun penulis minta "cek skrip" atau "cek paritas".
argument-hint: "[nomor bab, atau dua path file ID dan EN]"
---

# Cek skrip

Pemeriksaan ini dikerjakan skrip, bukan agen, jadi tidak memakan token.
Jalankan selalu sebelum mengirim draf ke agen kritik: temuan mekanis tidak
perlu dibayar dengan model.

## Langkah

1. Tentukan sepasang file dari `$ARGUMENTS`.
   - Dua path: pakai apa adanya.
   - Nomor bab (misalnya `003`): ambil draf versi tertinggi di `work/drafts/`
     (`003-*-vN-id.md` dan `003-*-vN-en.md`). Bila tidak ada draf, pakai
     naskah final di `story/id/` dan `story/en/`.
   - Kosong: tanyakan bab mana.
2. Jalankan:

   ```
   python .claude/skills/cek-skrip/cek_skrip.py "<file-id>" "<file-en>"
   ```

   Di PowerShell, set `$env:PYTHONIOENCODING = 'utf-8'` lebih dulu.
3. Laporkan hasilnya kepada penulis dalam bahasa Indonesia: bersih, atau
   daftar temuan dengan nomor baris.

## Yang diperiksa

- Baris pertama: `Sudut pandang:` di file Indonesia, `POV:` di file Inggris.
- Nomor adegan `bab.urutan` sama dan berurutan sama di kedua bahasa.
- Per adegan: jumlah dialog, arahan adegan `[...]`, catatan `>>`, dan baris
  `LOKASI:` / `LOCATION:` sama.
- Pasangan label pembicara: bila `PEMILIK BAR` biasanya berpasangan dengan
  `BARKEEP` tetapi sekali berpasangan dengan label lain, urutan dialog di
  salah satu bahasa mungkin bergeser.
- Istilah di [terlarang.txt](terlarang.txt).

## Yang tidak diperiksa

Skrip ini tidak membaca makna. Beda fakta, beda nuansa, dan istilah yang salah
tetapi tidak ada di daftar terlarang hanya tertangkap oleh jalur fakta di
`/bab-kritik`. Jumlah baris yang sama tidak berarti isinya sama.

## Merawat daftar terlarang

Saat penulis melarang sebuah istilah, atau `kb/vocab.md` mendapat alias baru
yang harus dihindari, tambahkan satu baris ke `terlarang.txt`. Pencocokannya
per potongan teks, jadi jangan masukkan istilah yang merupakan awalan istilah
sah ("Rune of Dark" akan menangkap "Rune of Darkness").
