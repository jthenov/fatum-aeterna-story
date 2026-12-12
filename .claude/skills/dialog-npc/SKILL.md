---
name: dialog-npc
description: Tulis dialog NPC untuk satu tempat di Fatum Aeterna dalam dua bahasa, yaitu penduduk, penjaga, pemilik toko, dan cameo, dengan variasi menurut kemajuan cerita. Pakai saat penulis minta dialog NPC, obrolan penduduk kota, baris toko atau penginapan, atau cameo Uru.
argument-hint: "[tempat] [opsional: bab atau jendela cerita, jumlah NPC]"
---

# Dialog NPC

Baca dulu `.claude/skills/tim-cerita/SKILL.md`. Ini pekerjaan bervolume
besar: dua agen per tempat (sonnet dan haiku). Beberapa tempat dikerjakan
bersamaan, satu penulis per tempat, dipanggil dalam satu pesan.

## 1. Lingkup

Dari `$ARGUMENTS`: tempatnya, dan keadaan cerita apa saja yang dicakup
(misalnya "sebelum Kyou ditangkap" dan "setelah kabur"). Keadaan diambil dari
naskah final atau outline yang sudah disetujui untuk tempat itu; jangan
mengarang kejadian baru. Bila penulis tidak menyebut jumlah, usulkan delapan
sampai dua belas NPC untuk kota, empat sampai enam untuk desa.

Paket konteks: paket bab yang berlatar di tempat itu, ditambah halaman
tempatnya di `kb/world/locations/`. Bila halaman tempat belum ada, katakan
kepada penulis dan tawarkan `/lore-dunia` lebih dulu; NPC yang ditulis tanpa
gambaran tempat akan terasa bisa berada di kota mana saja.

## 2. Tulis

Satu `creative-writing-skills:writer` (sonnet) per tempat. Beri path paket
konteks, halaman tempat, adegan naskah final yang berlatar di sana, file
gaya, dan `.claude/skills/tim-cerita/standar-mutu.md`. Keluaran
`work/drafts/npc-<tempat>-v1-id.md` dan `-v1-en.md`.

Minta bentuk ini, sama di kedua bahasa:

```
## <KEADAAN CERITA>

### NPC 3 — <peran, misalnya PENJUAL IKAN>
>> Tempat berdiri: <di mana>. <Catatan untuk tim game bila perlu.>
PENJUAL IKAN: <baris pertama>
PENJUAL IKAN: <baris bila diajak bicara lagi>
```

Dan aturan isinya:

- Tiap NPC punya satu urusan sendiri yang bukan tentang pemain: harga, anak,
  tetangga, cuaca, utang. Dunia ini berjalan tanpa Kyou.
- Paling banyak satu dari tiga NPC menyinggung kejadian alur utama, dan dari
  sudut orang yang hanya mendengar kabar: kabarnya boleh keliru.
- Baris pendek: satu atau dua kalimat. Baris kedua bukan pengulangan baris
  pertama.
- Suara tempat itu terasa: Solmere feodal, Zahran kesultanan, dan seterusnya
  menurut halaman tempat dan faksinya. Sikap orang terhadap perbudakan dan
  Rune terlihat dari hal kecil, bukan dari pidato.
- Saat keadaan cerita berubah, beberapa NPC berubah baris, pindah tempat,
  atau hilang. Sebut yang hilang di baris `>>`.
- NPC tidak tahu apa yang tidak mungkin ia tahu, dan tidak menyebut hal di
  daftar larangan penulis.
- Nama diri hanya untuk NPC yang perlu; sisanya memakai peran. Nama baru
  mudah diucapkan dan dilaporkan di akhir sebagai usul.

Cameo Uru (mulai Bab 3) ikut ditulis di sini bila tempat itu punya: ia
berdiri di tepi sebuah rumah, sibuk sendiri, bisa diajak bicara, dan
dialognya tidak berhubungan dengan cerita maupun pemain. Tidak ada petunjuk
tentang asal-usul atau Rune-nya.

## 3. Periksa

Jalankan skrip pemeriksa:

```
python .claude/skills/cek-skrip/cek_skrip.py "<file-id>" "<file-en>"
```

Temuan "baris pertama harus diawali Sudut pandang" boleh diabaikan untuk file
NPC. Sisanya dibetulkan.

Lalu satu agen `claude` (haiku) per tempat dengan kedua file, paket konteks,
dan `kb/vocab.md`. Minta ia mendaftar, dengan kutipan: NPC yang tahu lebih
dari yang mungkin ia tahu pada keadaan cerita itu; baris yang menyebut hal di
daftar larangan; istilah yang tidak sesuai `kb/vocab.md`; pasangan baris
Indonesia–Inggris yang faktanya berbeda; dan dua NPC yang barisnya nyaris
sama. Ia tidak menilai mutu tulisan.

Baca sendiri kira-kira sepertiga NPC, dipilih acak, untuk menilai mutu. Bila
terasa datar atau seragam, kembalikan ke agen penulis yang sama dengan contoh
baris yang kamu maksud; jangan memanggil agen kritik opus untuk dialog NPC.

## 4. Penulis

Sajikan ke penulis: path kedua file, tiga atau empat NPC yang menurutmu
terbaik sebagai cuplikan, dan nama baru yang menunggu persetujuannya. Dialog
NPC yang disetujui tetap di `work/drafts/` sampai penulis menetapkan
letaknya di `story/`; tanyakan pada kali pertama, lalu catat jawabannya di
`AGENTS.md` bagian Konvensi dan ganti kalimat ini dengan aturan itu.
