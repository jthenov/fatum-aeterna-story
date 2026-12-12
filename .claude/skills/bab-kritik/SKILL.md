---
name: bab-kritik
description: Jalankan satu putaran kritik atas draf skrip bab Fatum Aeterna lalu revisi berdasarkan temuannya, dengan jumlah agen dan model disesuaikan dengan taruhan bab. Pakai saat ada draf di work/drafts/ dan penulis minta dikritik, direview, atau direvisi.
argument-hint: "[nomor bab] [opsional: catatan penulis tentang draf]"
---

# Kritik dan revisi bab

Baca dulu `.claude/skills/tim-cerita/SKILL.md`. Paling banyak dua putaran
kritik per bab. Lihat `work/critique-reports/` untuk tahu ini putaran ke
berapa; bila dua putaran sudah lewat, jangan mengkritik lagi: sajikan draf
dan temuan yang tersisa kepada penulis.

Draf yang dikritik: versi tertinggi di `work/drafts/` untuk bab itu.

## 1. Catatan penulis lebih dulu

Bila penulis memberi catatan atas draf, itu keputusan, bukan temuan: terapkan
semuanya di langkah 4 dan catat di `kb/retro.md`, outline, dan paket
konteks. Jalur Fakta juga memeriksa draf terhadap "Pelajaran yang berlaku" di
`kb/retro.md`: pelajaran lama yang dilanggar lagi adalah temuan terberat. Beri tahu agen
kritik soal catatan itu supaya mereka tidak membantahnya.

## 2. Periksa mekanis

Jalankan `/cek-skrip`. Betulkan temuannya sebelum memanggil agen mana pun.

## 3. Jalur kritik

Panggil semuanya dalam satu pesan. Tiap jalur mendapat path draf kedua
bahasa, outline, paket konteks,
`.claude/skills/tim-cerita/standar-mutu.md`, dan laporan putaran sebelumnya
bila ada. Minta temuan dengan kutipan dan nomor adegan, paling banyak sepuluh
per jalur, diurutkan dari yang terberat, dan untuk tiap temuan satu arah
perbaikan.

Selalu, dua agen:

| Jalur | Agen | Model | Yang dinilai |
| --- | --- | --- | --- |
| Editorial | `creative-writing-skills:critic`, tingkat editorial review | opus | Struktur, suara tokoh, subteks, tempo, harga yang dibayar, terhadap standar mutu. Membaca versi Indonesia penuh dan versi Inggris pada adegan **[puncak]** |
| Fakta | `creative-writing-skills:critic`, fokus kontinuitas | sonnet | Bertentangan dengan paket konteks atau `kb/canon/`; beda fakta atau nuansa antara versi Indonesia dan Inggris, adegan demi adegan; istilah terhadap `kb/vocab.md`; butir **[penulis]** di outline yang tidak diikuti; hal "Belum diputuskan" yang terkunci |

Tambahan menurut taruhan, paling banyak dua:

- Bab yang memuat pertemuan kembali, kematian, pengkhianatan, atau akhir arc:
  satu `creative-writing-skills:critic` (opus), fokus karakter, hanya atas
  adegan **[puncak]**, di kedua bahasa.
- Bab yang membayar benang dari tiga bab lalu atau lebih, atau akhir arc: satu
  `creative-writing-skills:continuity-checker` (sonnet) dengan `kb/canon/` dan
  `kb/timeline/` penuh, sebagai pengganti jalur Fakta, bukan tambahan di
  sampingnya.

Jangan menambah jalur di luar ini tanpa alasan yang bisa kamu sebut kepada
penulis.

## 4. Putuskan dan revisi

Kamu yang memutuskan, bukan agen kritik. Untuk tiap temuan: pakai, tolak
dengan alasan, atau bawa ke penulis (bila menyentuh keputusan atau selera
penulis). Dua agen yang menemukan hal yang sama menaikkan bobotnya.

Lalu revisi menjadi versi berikutnya (`-v2-id.md`, `-v2-en.md`), dengan
model menurut jenis perbaikannya:

| Perbaikan | Siapa | Model |
| --- | --- | --- |
| Beberapa baris: istilah, logistik, salah nama, beda nuansa ID–EN | kamu sendiri, langsung di file | — |
| Banyak perbaikan permukaan di banyak adegan | `creative-writing-skills:writer`, mode revision | sonnet |
| Menulis ulang adegan biasa (struktur, suara, subteks) | `creative-writing-skills:writer`, mode revision | opus |
| Menulis ulang adegan **[puncak]** | `creative-writing-skills:writer`, mode revision | fable |

Agen revisi mendapat draf, daftar temuan yang kamu pakai (bukan laporan
mentah), outline, paket konteks, file gaya, dan standar mutu. Ia merevisi
kedua bahasa bersama dan tidak menyentuh adegan yang tidak ada di daftar.
Sesudahnya jalankan `/cek-skrip` lagi.

## 5. Pembaca pertama

Sekali per bab, setelah revisi terakhir dan sebelum disajikan ke penulis:
satu `creative-writing-skills:reader-sim` (sonnet). Persona: pemain JRPG yang
baru pertama kali memainkan game ini, menyukai cerita perang dan intrik
dengan banyak tokoh, dan hanya tahu isi bab-bab sebelumnya. Beri ia naskah
final bab sebelumnya di `story/` dan draf baru dalam satu bahasa (bergantian
tiap bab: Indonesia untuk bab ganjil, Inggris untuk bab genap); jangan beri
kb, outline, atau paket konteks. Minta ia melaporkan di mana ia bingung,
bosan, terkejut, dan apa yang ia kira akan terjadi berikutnya.

Yang ia bingungkan padahal seharusnya jelas diperbaiki. Yang ia tebak dengan
benar padahal seharusnya kejutan dibawa ke penulis.

## 6. Laporan dan penyajian

Tulis `work/critique-reports/<NNN>-bab-<N>-round-<R>.md` mengikuti bentuk
laporan yang sudah ada di folder itu: versi yang dibaca, diagnosis
keseluruhan, tabel temuan dan tindakan, dan bagian "Menunggu penulis".

Sajikan ke penulis: apa yang berubah dari versi sebelumnya dalam beberapa
kalimat, apa yang kamu tolak dan mengapa, dan pertanyaan untuknya. Bila
penulis berkata setuju, lanjut ke `/bab-final`.
