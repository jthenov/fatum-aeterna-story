---
name: bab-final
description: Sahkan bab Fatum Aeterna yang sudah disetujui penulis, yaitu salin draf ke story/, catat kanonnya di kb, dan perbarui catatan sesi. Pakai hanya setelah penulis berkata setuju atas draf terakhir, atau untuk menerapkan revisi naskah final yang sudah ia setujui.
argument-hint: "[nomor bab]"
---

# Finalisasi bab

Baca dulu `.claude/skills/tim-cerita/SKILL.md`. Skill ini memakai satu agen
(sonnet); sisanya kamu kerjakan sendiri.

## Syarat

Penulis sudah berkata setuju atas versi draf tertentu, dengan kata-katanya
sendiri di percakapan ini. Persetujuan atas outline, atau atas versi
sebelumnya, tidak berlaku. Bila ragu versi mana yang ia maksud, tanyakan.

`story/` adalah ruang penulis. Skill ini satu-satunya yang menulis ke sana.

## 1. Periksa terakhir

Jalankan `/cek-skrip` atas versi yang disetujui. Harus bersih. Bila ada
temuan, betulkan di draf, katakan kepada penulis apa yang diubah, dan
lanjutkan hanya bila perubahannya tidak menyentuh isi.

## 2. Salin ke story/

- `story/id/<NNN>-<judul>.md` dan `story/en/<NNN>-<title>.md`, nomor sama.
- Ganti kepala draf dengan kepala naskah final seperti di
  `story/id/002-bab-2.md` dan `story/en/002-chapter-2.md`: baris sudut
  pandang, judul, tautan ke versi bahasa lain, dan keterangan format.
- Isi adegan disalin apa adanya. Jangan memoles saat menyalin.
- Bila file tujuan sudah ada (revisi naskah final), baca dulu file itu dan
  tunjukkan kepada penulis adegan mana yang berubah sebelum menimpanya.

## 3. Catat kanon

Panggil satu `creative-writing-skills:kb-lead` (sonnet), minta ia memuat
`/creative-writing-skills:story-memory`. Beri path naskah final kedua bahasa,
outline bab, laporan kritik, dan `kb/canon/002-bab-2.md` sebagai contoh
bentuk. Minta:

- `kb/canon/<NNN>-<judul>.md`: fakta yang kini terkunci, per adegan;
- pembaruan halaman `kb/characters/`, `kb/world/`, dan `kb/timeline/` yang
  disentuh bab ini, hanya dengan fakta yang ada di naskah final atau yang
  diputuskan penulis; butir **[usul]** yang tidak sampai ke naskah tidak
  dicatat;
- istilah baru ke `kb/vocab.md`, kolom Indonesia dibiarkan kosong bila
  penulis belum memutuskannya;
- spoiler alur utama di bagian "Spoiler" tiap halaman;
- laporan: file yang diubah, kontradiksi dengan kb yang ia temukan, dan hal
  yang ia tidak yakin.

kb juga disunting sesi lain. Minta ia membaca ulang tiap file sebelum
mengubahnya. Kontradiksi yang ia laporkan dibawa ke penulis, bukan
diputuskan sendiri.

## 4. Rawat daftar terlarang

Bila bab ini melahirkan larangan atau alias baru, tambahkan ke
`.claude/skills/cek-skrip/terlarang.txt`.

## 5. Perbarui catatan sesi

Di `work/sesi-terakhir.md`:

- Posisi: bab ini final, dengan path naskah dan kanonnya.
- Benang terbuka: hapus yang dibayar bab ini, tambahkan yang baru dibuka.
- Menunggu jawaban penulis: hapus yang sudah dijawab.
- Yang sudah diketahui tentang bab berikutnya.

Perbarui juga file memori `fatum-aeterna-resume-point.md` bila posisinya
berubah.

## 6. Laporkan

Kepada penulis, singkat: path naskah final, halaman kb yang berubah,
kontradiksi atau pertanyaan yang muncul, dan apa bab berikutnya.
