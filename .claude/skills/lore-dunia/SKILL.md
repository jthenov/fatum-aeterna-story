---
name: lore-dunia
description: Kembangkan lore Fatum Aeterna, yaitu faksi, tempat, sistem, sejarah, atau tokoh baru, dari keputusan penulis menjadi halaman kb, dengan usul yang dipisah jelas dari fakta. Pakai saat penulis mau membangun atau memperdalam bagian dunia, menambah tokoh, atau bertanya "gimana kalau" tentang dunia.
argument-hint: "[topik: faksi, tempat, sistem, sejarah, atau tokoh]"
---

# Lore dunia

Baca dulu `.claude/skills/tim-cerita/SKILL.md`. Sebagian besar pekerjaan lore
adalah percakapan dengan penulis, dan itu kamu kerjakan sendiri. Agen dipakai
hanya untuk mencari apa yang sudah ada dan untuk memperluas pilihan. Nol
sampai tiga agen per topik.

## 1. Apa yang sudah ada

Sebelum mengusulkan apa pun, panggil satu
`creative-writing-skills:explorer` (haiku): semua yang kb dan naskah final
katakan tentang topik `$ARGUMENTS`, dengan path dan kutipan, dan semua tempat
topik itu baru disebut namanya saja. Untuk topik kecil yang halamannya kamu
tahu, baca sendiri halaman itu dan lewati explorer.

Katakan kepada penulis apa yang sudah terkunci dan di mana lubangnya.

## 2. Tanya dulu, usul kemudian

Tanyakan kepada penulis apa yang sudah ia bayangkan, paling banyak empat
pertanyaan, yang paling menentukan dulu. Penulis sering sudah punya jawaban
yang belum ia tulis; usulmu tidak boleh mendahuluinya.

## 3. Pilihan untuk lubang yang ia serahkan

Hanya untuk hal yang penulis minta diusulkan:

- Lubang kecil (nama, warna, lambang, rincian satu tokoh): usulkan sendiri
  tiga pilihan. Tanpa agen.
- Lubang sedang (budaya sebuah negeri, susunan sebuah faksi, sejarah sebuah
  tempat): dua `creative-writing-skills:brainstormer` (sonnet) dalam satu
  pesan dengan sudut berbeda, misalnya "bagaimana hal ini terasa bagi orang
  biasa" dan "konflik apa yang dihasilkannya untuk cerita".
- Pilar (motif antagonis, kebenaran di balik sebuah misteri utama, cara kerja
  Eternal Rune, akhir cerita): dua `creative-writing-skills:brainstormer`
  (opus). Keputusan ini mengikat seluruh game.
- Bila topiknya bersandar pada dunia nyata (taktik perang, pemerintahan
  feodal, tambang, alat musik): satu
  `creative-writing-skills:creative-researcher` (sonnet) di samping
  brainstormer.

Tiap agen mendapat temuan langkah 1, jawaban penulis di langkah 2, hal yang
pernah ia tolak, dan `.claude/skills/tim-cerita/standar-mutu.md`. Keluaran ke
`work/brainstorm/<topik>.md`.

Uji tiap pilihan sebelum menyajikannya: apakah ia menghasilkan adegan atau
konflik, atau hanya hiasan? Lore yang tidak pernah menekan seorang tokoh
tidak perlu dikembangkan sekarang. Sajikan dengan untung-rugi dan satu
rekomendasi.

## 4. Catat keputusan

Setiap keputusan penulis dicatat begitu ia mengucapkannya:

- halaman di `kb/world/factions/`, `locations/`, `systems/`, `history/`, atau
  `kb/characters/`, satu file per hal, nama file huruf kecil bertanda hubung;
- ditulis dalam bahasa Indonesia; spoiler alur utama di bagian "Spoiler";
- istilah baru ke `kb/vocab.md` dengan bentuk Inggrisnya; kolom Indonesia
  hanya diisi bila penulis yang menentukannya;
- larangan atau alias baru ke `.claude/skills/cek-skrip/terlarang.txt`;
- yang belum diputuskan ditulis sebagai belum diputuskan, bukan diisi usul.

Usul yang tidak dipilih tinggal di `work/brainstorm/` dan tidak masuk kb.
kb disunting juga oleh sesi lain: baca ulang file sebelum mengubahnya.

Perubahan yang menyentuh satu atau dua halaman kamu tulis sendiri. Untuk
keputusan yang menyentuh banyak halaman (misalnya mengganti nama keluarga
seorang tokoh, atau mengubah tingkatan Rune), panggil satu
`creative-writing-skills:kb-lead` (sonnet) dengan daftar keputusan dan minta
ia melaporkan tiap file yang diubah dan tiap kontradiksi dengan naskah final.
Kontradiksi dengan naskah final dibawa ke penulis; naskah final tidak diubah
di sini.

## 5. Tutup

Katakan kepada penulis halaman mana yang berubah, dan pertanyaan mana yang
masih terbuka. Tambahkan pertanyaan terbuka itu ke "Menunggu jawaban penulis"
di `work/sesi-terakhir.md`. Bila tokoh baru perlu concept art, sebutkan saja;
alur gambar punya caranya sendiri di `work/prompts/000-cara-pakai.md`.
