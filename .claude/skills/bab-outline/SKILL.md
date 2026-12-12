---
name: bab-outline
description: Kembangkan arahan atau outline kasar penulis menjadi outline bab alur utama Fatum Aeterna yang siap ditulis, dengan tiap butir ditandai milik penulis atau usul. Pakai saat penulis mau mulai bab baru, memberi outline kasar, atau minta diusulkan arah bab.
argument-hint: "[nomor bab] [arahan atau outline kasar penulis]"
---

# Outline bab

Baca dulu `.claude/skills/tim-cerita/SKILL.md` untuk peta model, paket
konteks, dan aturan memberi tugas. Paling banyak empat agen untuk satu
outline; biasanya dua.

Masukan: `$ARGUMENTS`. Bila nomor bab tidak disebut, pakai bab berikutnya
menurut `work/sesi-terakhir.md`.

## 1. Baca maksud penulis

Pisahkan apa yang penulis tetapkan dari apa yang ia serahkan kepadamu.
Bagian "Yang sudah diketahui tentang Bab ..." dan "Menunggu jawaban penulis"
di `work/sesi-terakhir.md` adalah titik mulai. Bila ada pertanyaan lama yang
menentukan bentuk bab dan belum dijawab, tanyakan sekarang, singkat, dan
lanjutkan langkah 2 sambil menunggu.

## 2. Paket konteks

Buat `work/context/<NNN>-paket-konteks.md` menurut tim-cerita (satu explorer,
haiku). Bila file itu sudah ada, pakai dan perbarui saja.

## 3. Arah (lewati bila penulis sudah memberi alur)

Hanya bila penulis minta diusulkan arah, atau arahannya menyisakan lubang
besar: panggil dua atau tiga `creative-writing-skills:brainstormer` (sonnet)
dalam satu pesan, masing-masing dengan sudut berbeda, misalnya:

- tekanan dari luar: siapa mengejar siapa, dan apa yang memaksa tokoh
  bergerak;
- hubungan: apa yang berubah di antara dua tokoh utama di bab ini;
- harga: apa yang diambil bab ini dari seorang tokoh.

Tiap brainstormer mendapat paket konteks, arahan penulis, dan daftar hal yang
sudah ditolak penulis. Sajikan pilihannya kepada penulis dengan untung-rugi
dan satu rekomendasi. Tunggu pilihannya sebelum langkah 4.

## 4. Outline

Panggil satu `creative-writing-skills:outliner` (opus). Beri path: paket
konteks, arahan penulis (kutip kata-katanya), outline bab sebelumnya di
`work/outline/` sebagai contoh bentuk, dan
`.claude/skills/tim-cerita/standar-mutu.md`. Keluaran:
`work/outline/<NNN>-bab-<N>.md`.

Minta outline berisi:

- baris status di atas, dan tiap butir bertanda **[penulis]** atau **[usul]**;
- per adegan `bab.urutan`: tempat dan waktu, tokoh sudut pandang, siapa yang
  dikendalikan pemain atau "adegan sela", apa yang diinginkan tiap tokoh, apa
  yang berubah di akhir adegan, dan catatan `>>` yang dibutuhkan tim game;
- satu atau dua adegan bertanda **[puncak]**: adegan yang paling menentukan
  bab. Tanda ini dipakai `/bab-kritik` untuk memilih model revisi;
- benang lama yang dibayar dan benang baru yang dibuka;
- tempat untuk cameo Uru (mulai Bab 3: berdiri di tepi sebuah rumah, sibuk
  sendiri, dialognya tidak berhubungan dengan cerita);
- tabel nama dan istilah baru yang diusulkan, menunggu penulis;
- daftar pertanyaan untuk penulis.

## 5. Uji struktur

Panggil satu `creative-writing-skills:critic` (opus), jalur fokus struktur,
atas outline itu dengan paket konteks dan standar mutu. Outline pendek, jadi
kritik ini murah, dan memperbaiki struktur di sini jauh lebih murah daripada
setelah skrip ditulis. Minta paling banyak tujuh temuan.

Putuskan sendiri temuan mana yang dipakai, lalu betulkan outline-nya langsung.
Temuan yang menyentuh butir **[penulis]** tidak diterapkan; bawa ke penulis
sebagai pertanyaan.

## 6. Sajikan ke penulis

Dalam bahasa Indonesia santai: alur bab dalam satu paragraf, lalu per adegan
satu atau dua kalimat, mana yang usulmu, dan pertanyaan yang perlu ia jawab
(paling banyak lima, yang terpenting dulu, tiap pertanyaan dengan jawaban
yang kamu rekomendasikan). Tautkan file outline.

Berhenti di sini sampai penulis menyetujui alurnya. Penulis sering menjawab
sebagian saja atau mengubah keputusan lama: tanyakan ulang yang belum
terjawab, dan jawaban terbaru yang berlaku. Tiap keputusannya langsung
dicatat di outline (ubah **[usul]** menjadi **[penulis]**), di paket konteks,
dan di kb bila itu fakta dunia atau tokoh.

Setelah alur disetujui, ubah baris status outline dan lanjut ke `/bab-draf`.
