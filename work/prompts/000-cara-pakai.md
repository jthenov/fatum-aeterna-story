# Prompt gambar tokoh untuk ChatGPT — cara pakai

Folder ini berisi prompt siap tempel untuk membuat gambar tokoh Fatum Aeterna
di ChatGPT, dari concept art sampai sprite pixel untuk game bergaya HD-2D.
Teks prompt berbahasa Inggris karena ChatGPT paling patuh pada bahasa itu.

Sumber semua deskripsi adalah bagian "Tampilan" di `kb/characters/`. Kalau
desain di kb berubah, prompt di sini harus ikut diubah.

## Gaya concept sheet

Penulis menetapkan gaya painterly untuk semua concept sheet pada 1 Desember
2026: anime semi-realistis, rendering terlukis seperti ilustrasi artbook JRPG,
lineart tipis, lighting rendah tanpa glow. Acuan gayanya
`kb/characters/character-image-final/kyou-kostum-awal.png`. Pada hari yang
sama gambar final Safara, Haruka, Asta, Arthur, Philia, dan Kyou kostum Bab 4
(`kyou.png`) sudah dibuat ulang dengan gaya ini dan menggantikan versi lama;
atas permintaan penulis, kulit Haruka, Philia, Asta, dan Arthur dibuat lebih
cerah. Semua gambar di folder final kini bergaya painterly. Saat membuat sheet
baru, lampirkan gambar final tokohnya sebagai acuan desain dan sheet Kyou itu
sebagai acuan gaya saja.

## Urutan kerja

Pakai **satu percakapan ChatGPT per tokoh** dan jangan pindah percakapan di
tengah jalan. ChatGPT menjaga tokoh tetap sama dengan melihat gambar
sebelumnya di percakapan itu.

1. **Concept sheet.** Gambar final ada di
   `kb/characters/character-image-final/`; tabel "File tokoh" di bawah
   mencatat tokoh mana yang sudah punya. Untuk tokoh yang sudah punya,
   langkah ini selesai. Prompt "Langkah 1" di tiap file tokoh hanya dipakai
   kalau concept sheet-nya perlu dibuat ulang, atau untuk tokoh dan kostum
   yang belum punya gambar final. Kyou punya tiga gambar final:
   kostum awal, kostum awal tanpa jubah untuk Bab 3, dan kostum Bab 4.
2. **Sprite dasar.** Lampirkan gambar final tokohnya dan tempel prompt
   "Langkah 2" di bawah ini dalam pesan yang sama. Hasilnya tokoh itu dalam
   pixel art, berdiri menghadap empat arah.
3. **Animasi.** Tempel prompt "Langkah 3" satu per satu, satu animasi per
   gambar.
4. **Sprite pertarungan.** Tempel prompt "Langkah 4" kalau game memakai sprite
   pertarungan yang lebih besar daripada sprite jelajah.
5. **Rapikan di luar ChatGPT.** Lihat bagian "Yang tidak bisa dilakukan
   ChatGPT".

Kalau percakapan sudah panjang dan tokohnya mulai berubah, buka percakapan
baru, lampirkan concept sheet dan sprite dasar yang sudah jadi, lalu lanjut
dari langkah yang tertunda.

## Langkah 2 — sprite dasar

```text
Turn the character in the attached concept sheet into a pixel art sprite for an HD-2D RPG (2D pixel
characters placed in a 3D world).

Layout: one image, 1024x1024, a single row of 4 equal cells, each 256x256.
From left to right: facing down (front), facing left, facing right, facing up
(back). Idle standing pose, weapon sheathed or held at rest.

Style: 16-bit era pixel art, drawn as large clean square pixels on a strict
grid so the image can be downscaled 4x to 64x64 per cell. Chibi proportions,
about 3 heads tall. Dark 1-pixel outline, limited palette of about 24 colors,
flat cel shading with light from the upper left, crisp edges.

The character is centered in each cell with feet on the same baseline and the
same size in all 4 cells. Keep every costume detail and color from the concept
sheet readable at small size: simplify small ornaments into 1 or 2 pixels.

Background: fully transparent. Only the 4 sprites in the image.
```

Keputusan penulis pada 6 Desember 2026 untuk semua sprite: **tanpa mulut**
(tambahkan `NO mouth: the face has only eyes, no mouth drawn.` ke setiap
prompt sprite), dan sprite diam **tanpa senjata di tangan**. Sprite yang
sudah jadi dihapus mulutnya dengan skrip; versi bermulut disimpan di
`work/gambar/sprite-bermulut/`.

Keenam sprite diam (Kyou, Asta, Safara, dua kostum Haruka, Uru) sudah
digeser dengan skrip supaya kakinya berdiri di garis yang sama, y=716 pada
sel 543x724. Versi sebelum digeser ada di
`work/gambar/sprite-sebelum-samakan-ukuran/`. Sheet jalan, serang, dan
pertarungan Kyou belum disamakan. Permintaan mengecilkan sprite lewat
ChatGPT tidak bisa diandalkan (Safara jadi terlalu kecil dan mulutnya
muncul lagi); kecilkan sprite yang sudah disetujui dengan skrip, memakai
NEAREST.

Kedua sprite diam Haruka lebih tinggi dari yang lain (699 sampai 711 px;
Kyou 626 px). Penulis sudah diberi tahu pada 6 Desember 2026 dan memilih
membiarkannya dulu; ukurannya belum diputuskan final.

## Langkah 3 — animasi

Tempel salah satu blok di bawah, satu per gambar. Semua memakai kalimat
pembuka yang sama supaya gaya pixelnya tidak bergeser.

**Jalan**

```text
Using the exact same character, pixel style, palette, proportions and cell
size as the idle sprite above, make a walk cycle sprite sheet.

Layout: 1024x1024, a grid of 4 columns and 4 rows, each cell 256x256.
Row 1: walking down. Row 2: walking left. Row 3: walking right. Row 4:
walking up. Each row is a 4-frame loop: contact, passing, contact with the
other leg, passing.

Feet on the same baseline in every cell, character the same size in every
cell, transparent background.
```

**Serang**

```text
Using the exact same character, pixel style, palette, proportions and cell
size as the idle sprite above, make an attack animation sprite sheet.

Layout: 1024x1024, one row of 4 cells, each 256x256, side view facing left.
Frames: ready stance, wind-up, strike at full extension, recovery.
The character attacks with their own weapon as shown in the concept sheet.

Same baseline and size in every cell, transparent background.
```

**Sihir / Rune**

```text
Using the exact same character, pixel style, palette, proportions and cell
size as the idle sprite above, make a spell-casting animation sprite sheet.

Layout: 1024x1024, one row of 4 cells, each 256x256, side view facing left.
Frames: gather, raise hand, release, recovery. The magic glow is
[WARNA DAN LETAK CAHAYA RUNE, lihat file tokoh].

Same baseline and size in every cell, transparent background.
```

**Terluka, tumbang, menang**

```text
Using the exact same character, pixel style, palette, proportions and cell
size as the idle sprite above, make a sprite sheet with 4 single poses.

Layout: 1024x1024, one row of 4 cells, each 256x256, side view facing left.
Cell 1: taking a hit, flinching back. Cell 2: kneeling, badly wounded.
Cell 3: collapsed on the ground. Cell 4: victory pose that fits the
character's personality: [SIFAT TOKOH, lihat file tokoh].

Same baseline and size in every cell, transparent background.
```

## Langkah 4 — sprite pertarungan

Penulis menetapkan pada 6 Desember 2026 bahwa layar pertarungan memakai
sudut kamera tetap seperti JRPG klasik bergaya Suikoden: rombongan pemain di
kanan bawah menghadap musuh di kiri atas, dilihat tiga perempat dari
belakang. Prompt di bawah (tampak samping) belum disesuaikan; contoh prompt
yang dipakai untuk Kyou ada di [kyou.md](kyou.md). Jangan melampirkan
screenshot game lain ke ChatGPT; uraikan sudutnya dengan kata-kata.

```text
Using the exact same character and the same pixel art style, make a larger
battle sprite for a turn-based RPG battle screen.

Layout: 1024x1024, one row of 2 cells, each 512x512. Cell 1: battle idle
stance, side view facing left, weapon drawn. Cell 2: the same stance from a
three-quarter back view.

Proportions slightly taller than the field sprite, about 4 heads tall, with
more costume detail. Large clean square pixels on a strict grid so the image
can be downscaled 4x to 128x128 per cell. Transparent background.
```

## Yang tidak bisa dilakukan ChatGPT

Supaya tidak salah harap, ini batasnya dan cara menutupnya:

- **Pixelnya tidak benar-benar pada grid.** Hasilnya gambar besar yang tampak
  seperti pixel art, bukan sprite berukuran asli. Perkecil 4x dengan metode
  *nearest neighbor* (di Aseprite, Photoshop, atau GIMP), lalu rapikan pixel
  yang kabur dengan tangan.
- **Antar-frame tidak sepenuhnya konsisten.** Warna, tinggi badan, atau detail
  kecil bisa bergeser dari satu sel ke sel lain. Samakan palet dan garis dasar
  kaki di Aseprite. Untuk animasi yang halus, anggap hasil ChatGPT sebagai
  sketsa pose yang kemudian digambar ulang.
- **Transparansi kadang gagal.** Kalau latarnya tidak transparan, minta ulang
  dengan "solid flat magenta background (#FF00FF)" lalu hapus magentanya.
  Permintaan edit ("fix only these things") paling sering kehilangan
  transparansi: ChatGPT melukis pola papan catur ke dalam gambar. Selalu cek
  apakah file unduhan punya kanal alpha; papan catur abu-putih bisa dihapus
  dengan flood fill dari tepi gambar (begitu animasi jalan Kyou dibereskan
  pada 6 Desember 2026).
- **Jumlah sel bisa salah.** Kalau gridnya tidak sesuai, minta ulang dengan
  jumlah frame yang lebih sedikit per gambar.

Ukuran 64x64 per sel untuk sprite jelajah dan 128x128 untuk sprite pertarungan
di atas adalah usul awal, bukan keputusan. Sesuaikan dengan ukuran yang
dipakai tim game sebelum membuat banyak sprite.

Efek HD-2D sendiri (kedalaman, cahaya, blur latar) datang dari engine game,
bukan dari gambar tokoh. Yang dibutuhkan dari sisi tokoh hanya sprite pixel
berlatar transparan.

## Lewat API, tanpa membuka ChatGPT

Skrip `work/tools/buat-gambar.py` mengirim prompt dari folder ini ke API gambar
OpenAI dan menyimpan hasilnya ke `work/gambar/`. Kunci API dibaca dari
environment variable `OPENAI_API_KEY`; tagihannya terpisah dari langganan
ChatGPT.

```text
python work/tools/buat-gambar.py --prompt-file work/prompts/kyou.md --bagian "Langkah 1A" --acuan kb/characters/character-image-final/kyou.png --keluar work/gambar/kyou-kostum-awal.png
```

- `--bagian` memilih blok prompt lewat potongan judulnya.
- `--acuan` menggantikan "lampirkan gambar". API tidak punya ingatan
  percakapan, jadi setiap permintaan harus melampirkan sendiri concept sheet
  (dan sprite dasar, untuk Langkah 3 dan 4).
- `--latar transparent` untuk sprite; `--ukuran 1024x1024` untuk sprite sheet.
- `--coba` menampilkan apa yang akan dikirim tanpa memanggil API.
- Gambar lama tidak ditimpa; hasil baru diberi akhiran `-2`, `-3`.

Hasil di `work/gambar/` adalah draf. Gambar baru masuk ke
`kb/characters/character-image-final/` setelah disetujui penulis.

## File tokoh

| File | Isi |
| --- | --- |
| [kyou.md](kyou.md) | Kostum awal Bab 1 sampai 3 (dengan dan tanpa jubah) dan kostum Bab 4; semuanya sudah punya gambar final |
| [safara-zahran.md](safara-zahran.md) | Pakaian sehari-hari |
| [haruka-horiuchi-norberg.md](haruka-horiuchi-norberg.md) | Busana timur dan busana komandan Norberg untuk Bab 3 (Langkah 1B); keduanya sudah punya gambar final |
| [asta-pendragon.md](asta-pendragon.md) | Pakaian sehari-hari dan zirah dinas Albrynn tanpa jubah (Langkah 1B); keduanya sudah punya gambar final |
| [arthur-evermont.md](arthur-evermont.md) | Zirah dan jubah |
| [philia.md](philia.md) | Jubah cleric |
| [lancelot-veyrane.md](lancelot-veyrane.md) | Zirah biru-perak dengan tombak dan versi menyamar Bab 2 (zirah tertutup jubah, tombak disamarkan); keduanya sudah punya gambar final |
| [boremir.md](boremir.md) | Pemain lute rombongan Safara; sudah punya gambar final |
| [aldric-thorne.md](aldric-thorne.md) | Castellan Thorne dan prajurit garnisun Solmere (helm tertutup penuh); keduanya sudah punya gambar final |
| [general-norberg.md](general-norberg.md) | General Norberg, ayah Haruka, dengan zirah khusus jenderal; sudah punya gambar final |
| [bos-the-pit-dogs.md](bos-the-pit-dogs.md) | Si Mandor: versi bos bandit (Bab 1) dan versi mandor tambang (Prolog); keduanya sudah punya gambar final |
| [pemilik-bar.md](pemilik-bar.md) | Pemilik Bar di Brackenford; tidak bertarung, sudah punya gambar final |
| [prajurit-norberg.md](prajurit-norberg.md) | Prajurit biasa pasukan Norberg, satu pedang terbang, helm kulit berpelindung mata; sudah punya gambar final |
| [prajurit-albrynn.md](prajurit-albrynn.md) | Prajurit dan perwira Albrynn, seragam dan tanpa wajah; keduanya sudah punya gambar final |
| [lilia.md](lilia.md) | Penyanyi dan pemain lira rombongan Safara; sudah punya gambar final |
| [bors.md](bors.md), [elaine.md](elaine.md), [galahad.md](galahad.md), [guinevere.md](guinevere.md), [isolde.md](isolde.md), [mordred.md](mordred.md), [morgan.md](morgan.md), [nimue.md](nimue.md), [ywain.md](ywain.md), [gawain.md](gawain.md), [kay.md](kay.md), [percival.md](percival.md) | Dua belas Knights of Round selain Lancelot; tiap file melampirkan sheet acuannya dari `kb/characters/images/`. Kedua belasnya sudah punya gambar final. Prompt Gawain, Kay, dan Percival memuat perubahan dari sheet supaya ketiganya tidak mirip |
| [zaydan-zahran.md](zaydan-zahran.md), [nadiya-zahran.md](nadiya-zahran.md), [malika-zahran.md](malika-zahran.md) | Keluarga penguasa Zahran: Sultan Zaydan, Queen Nadiya, dan Malika, saudari kembar Safara; ketiganya sudah punya gambar final |
| [uru.md](uru.md) | Uru, pengelana waktu pemegang Chrono Rune (kiri) dan Cosmo Rune (kanan); Storyteller dan fast travel. Sudah punya gambar final |
| [kyle.md](kyle.md) | Tentara bayaran, rekan Kyou di Bab 1; sudah punya gambar final |
