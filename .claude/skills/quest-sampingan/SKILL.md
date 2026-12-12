---
name: quest-sampingan
description: Rancang dan tulis quest sampingan Fatum Aeterna dari ide sampai skrip dua bahasa, termasuk quest perekrutan tokoh untuk kastil. Pakai saat penulis minta quest sampingan, side quest, quest rekrutmen, atau isi untuk sebuah kota atau tokoh di luar alur utama.
argument-hint: "[tempat, tokoh, atau ide quest] [opsional: jumlah]"
---

# Quest sampingan

Baca dulu `.claude/skills/tim-cerita/SKILL.md`. Quest sampingan banyak
jumlahnya dan kecil taruhannya per baris, jadi hampir semuanya berjalan di
sonnet. Tiga agen per quest; beberapa quest di tempat yang sama dikerjakan
sebagai satu rombongan.

## 1. Tentukan jendela

Dari `$ARGUMENTS` dan `work/sesi-terakhir.md`: quest ini tersedia setelah bab
berapa, di tempat mana, dan sampai kapan. Quest hanya boleh memakai fakta
yang sudah diketahui pemain pada jendela itu. Bila penulis tidak menyebut
jendelanya, usulkan satu dan lanjutkan.

Paket konteks: pakai paket bab dari jendela itu (`work/context/`), ditambah
halaman tempat dan tokohnya. Bila belum ada, buat
`work/context/quest-<slug>-paket-konteks.md` menurut tim-cerita.

## 2. Pilihan (lewati bila penulis sudah memberi idenya)

Satu `creative-writing-skills:brainstormer` (sonnet). Minta lima ide quest
untuk tempat atau tokoh itu, masing-masing tiga atau empat kalimat, dan tiap
ide menjawab:

- siapa yang meminta, dan apa yang tidak ia katakan;
- sisi mana dari dunia yang diperlihatkan dan tidak terlihat di alur utama
  (perbudakan di Solmere dan Zahran, harga Rune, akibat perang bagi orang
  biasa, Sanctara Church);
- apa harganya bagi pemain atau bagi si peminta: quest di game ini tidak
  berakhir bersih;
- apakah ada tokoh yang kelak bisa direkrut ke kastil.

Sajikan kelimanya ke penulis dengan satu rekomendasi. Tunggu pilihannya.

## 3. Outline quest

Satu `creative-writing-skills:outliner` (sonnet). Keluaran
`work/outline/quest-<slug>.md`, butir bertanda **[penulis]** atau **[usul]**:

- jendela, tempat, pemberi quest, pemicu;
- langkah-langkah, dengan adegan bernomor `Q<slug>.1`, `.2`, dan seterusnya;
- bila ada pilihan pemain: tiap cabang dan akibatnya yang terlihat. Paling
  banyak dua cabang kecuali penulis minta lebih;
- akhir quest dan apa yang berubah di dunia atau pada tokoh;
- baris `>>` untuk pertarungan, hadiah, dan syarat. Hadiah ditulis sebagai
  kebutuhan cerita ("sesuatu milik mendiang suaminya"); angka dan item
  ditentukan tim game;
- kaitan dengan alur utama: tidak boleh membayar benang alur utama atau
  mengunci hal yang "Belum diputuskan".

Baca outline itu sendiri terhadap standar mutu dan betulkan. Tidak perlu agen
kritik di tahap ini. Sajikan ke penulis dan tunggu persetujuan alur.

## 4. Skrip

Satu `creative-writing-skills:writer`, mode fresh draft. Model: sonnet.
Pakai opus hanya bila quest memuat tokoh utama secara mendalam (masa lalu
Kyou, Safara, Haruka, atau Asta) atau memperkenalkan tokoh yang akan
direkrut dan sering muncul lagi.

Beri path outline quest, paket konteks, file gaya, dan standar mutu.
Keluaran `work/drafts/quest-<slug>-v1-id.md` dan `-v1-en.md`, format skrip
sama dengan bab. Tokoh sampingan boleh punya latar belakang, tetapi naskah
tidak menceritakannya panjang.

Lalu jalankan `/cek-skrip`.

## 5. Kritik

Satu jalur saja: `creative-writing-skills:critic` (sonnet), tingkat editorial
review, dengan tambahan tugas memeriksa fakta terhadap paket konteks dan
paritas makna kedua bahasa. Paling banyak tujuh temuan. Satu putaran.
Betulkan sendiri yang kecil; kirim ke agen penulis yang sama bila perlu
menulis ulang adegan.

Untuk rombongan lima quest atau lebih, satu critic membaca semuanya sekaligus
dan juga menilai apakah quest-quest itu terasa berbeda satu sama lain.

## 6. Penulis dan pencatatan

Sajikan ke penulis. Setelah ia setuju:

- ringkasan quest ke `kb/quests/<slug>.md` (satu file per quest): jendela,
  pemberi, langkah, cabang, akhir, tokoh yang terlibat, dan path naskahnya;
- tokoh baru yang disetujui ke `kb/characters/`.

Letak naskah final quest sampingan di `story/` belum ditetapkan penulis.
Pada quest pertama yang disetujui, tanyakan kepadanya (misalnya
`story/id/quest/<slug>.md`), lalu catat jawabannya di `AGENTS.md` bagian
Konvensi dan ganti paragraf ini dengan aturan itu. Sampai itu dijawab, naskah
tinggal di `work/drafts/`.
