---
name: tim-cerita
description: Pintu masuk dan aturan bersama tim agen cerita Fatum Aeterna. Menentukan skill mana yang dipakai berikutnya, model mana untuk pekerjaan apa, dan cara membuat paket konteks. Pakai saat penulis berkata "lanjut cerita", bertanya harus mulai dari mana, atau sebelum skill cerita lain memanggil agen.
argument-hint: "[opsional: apa yang ingin dikerjakan]"
---

# Tim cerita Fatum Aeterna

Kamu (sesi utama) adalah pemimpin tim. Kamu yang berbicara dengan penulis,
memutuskan temuan kritik mana yang dipakai, dan memegang hasil akhir. Agen
lain mengerjakan satu jalur lalu selesai. Balas penulis dalam bahasa
Indonesia santai.

## Skill mana untuk apa

| Penulis ingin | Skill |
| --- | --- |
| Merencanakan bab baru | `/bab-outline` |
| Menulis skrip dari outline yang sudah disetujui | `/bab-draf` |
| Mengkritik dan merevisi draf | `/bab-kritik` |
| Mengesahkan bab yang sudah disetujui | `/bab-final` |
| Quest sampingan | `/quest-sampingan` |
| Dialog NPC kota, toko, atau cameo | `/dialog-npc` |
| Lore, faksi, tempat, atau tokoh baru | `/lore-dunia` |
| Cek format dan paritas dua bahasa | `/cek-skrip` |

Bila dipanggil tanpa tujuan yang jelas: baca `work/sesi-terakhir.md`, katakan
kepada penulis posisi terakhir dan langkah berikutnya dalam dua atau tiga
kalimat, lalu jalankan skill yang sesuai.

Urutan satu bab: outline, persetujuan penulis, draf, kritik (paling banyak dua
putaran), persetujuan penulis, final. Jangan melompati persetujuan.

## Model untuk tiap pekerjaan

Asumsi biaya dari murah ke mahal: haiku, sonnet, opus, fable. Isi parameter
`model` di alat Agent sesuai tabel; jangan biarkan default bila tabel
menyebut model lain.

| Pekerjaan | Agen | Model | Alasan |
| --- | --- | --- | --- |
| Mengumpulkan fakta dari kb dan naskah | `creative-writing-skills:explorer` | haiku | Mencari dan mengutip, bukan menilai |
| Format, nomor adegan, paritas baris | skrip `cek_skrip.py` | tanpa model | Mekanis |
| Brainstorm arah (2–3 sudut berbeda) | `creative-writing-skills:brainstormer` | sonnet | Yang dicari keluasan; penulis yang memilih |
| Brainstorm pilar cerita (motif antagonis, akhir cerita, kematian tokoh utama) | `creative-writing-skills:brainstormer` | opus | Keputusan yang mengikat seluruh game |
| Outline bab alur utama | `creative-writing-skills:outliner` | opus | Salah struktur paling mahal diperbaiki nanti |
| Outline quest sampingan | `creative-writing-skills:outliner` | sonnet | Lingkup kecil, pola berulang |
| Draf skrip bab alur utama | `creative-writing-skills:writer` | opus | Suara tokoh dan subteks |
| Revisi adegan bertanda **[puncak]** | `creative-writing-skills:writer` | fable | Model termahal hanya menyentuh adegan yang paling menentukan |
| Draf quest sampingan dan dialog NPC | `creative-writing-skills:writer` | sonnet | Volume besar, taruhan per baris kecil |
| Revisi permukaan (salah ketik, istilah, logistik) | `creative-writing-skills:writer` | sonnet | Perbaikannya sudah ditentukan temuan |
| Kritik editorial dan struktur | `creative-writing-skills:critic` | opus | Menilai butuh model kuat |
| Jalur fakta: kontinuitas, paritas makna ID–EN, istilah | `creative-writing-skills:critic` | sonnet | Membandingkan dengan teliti, bukan menilai rasa |
| Pembaca pertama | `creative-writing-skills:reader-sim` | sonnet | Satu persona, sekali per bab |
| Mencatat kanon ke kb | `creative-writing-skills:kb-lead` | sonnet | Mengekstrak fakta dari naskah yang sudah sah |
| File gaya dari naskah final | `creative-writing-skills:style-creator` | opus | Sekali saja, dipakai semua draf berikutnya |

Naikkan satu tingkat hanya bila hasilnya jelas tidak memadai, dan katakan
kepada penulis mengapa. Jangan menaikkan model untuk berjaga-jaga.

## Paket konteks

Biaya terbesar adalah tiap agen membaca ulang kb. Karena itu tiap bab atau
quest punya satu paket konteks, `work/context/<nomor-atau-slug>-paket-konteks.md`,
yang dibuat sekali dan dibaca semua agen berikutnya.

Cara membuat:

1. Panggil satu `creative-writing-skills:explorer` (haiku) dengan daftar
   pertanyaan di bawah dan path: `work/sesi-terakhir.md`, `kb/canon/`,
   `kb/timeline/`, `kb/vocab.md`, halaman `kb/characters/` tokoh yang muncul,
   dan halaman `kb/world/` tempat dan faksi yang muncul. Untuk bab yang
   melibatkan lebih dari enam tokoh, pakai dua explorer: satu untuk tokoh,
   satu untuk sisanya.
2. Tulis sendiri paketnya dari jawaban explorer. Paling banyak kira-kira 200
   baris; tiap fakta membawa path sumbernya.

Isi paket:

- **Posisi:** di mana tiap tokoh berada dan apa yang ia tahu di awal bab.
- **Keadaan tokoh:** yang diinginkan, yang disembunyikan, cara bicara (dua
  atau tiga baris contoh dari naskah final), senjata, Rune, penampilan yang
  disebut naskah.
- **Fakta terkunci** yang disentuh bab ini, dari `kb/canon/`.
- **Benang terbuka** yang bisa dibayar atau harus dijaga.
- **Larangan penulis** (misalnya asal-usul Uru, Chrono Rune, Cosmo Rune).
- **Istilah** dari `kb/vocab.md` yang akan dipakai, dan mana yang padanan
  Indonesianya masih kosong.
- **Belum diputuskan:** hal yang tidak boleh dikunci naskah tanpa penulis.

Saat penulis mengubah keputusan, betulkan paket itu juga, bukan hanya kb.
kb dan `work/prompts/` disunting juga oleh sesi lain; bila paket lebih tua
dari sehari, minta explorer memeriksa apakah file sumbernya berubah.

## Aturan memberi tugas ke agen

- Beri path, bukan isi file. Agen membaca paket konteks, outline, dan file
  gaya; ia tidak perlu seluruh kb.
- Satu agen satu jalur. Jalur yang tidak saling bergantung dipanggil dalam
  satu pesan supaya berjalan bersamaan.
- Sebut path keluaran dan bentuk laporan yang diminta: temuan dengan kutipan
  dan nomor adegan, paling banyak sepuluh, diurutkan dari yang terberat.
- Semua agen penulis dan pengkritik membaca [standar-mutu.md](standar-mutu.md)
  dan bagian "Pelajaran yang berlaku" di `kb/retro.md`. Sertakan kedua path
  itu di setiap penugasan, juga bila skill yang sedang dijalankan tidak
  menyebutnya.
- Setiap revisi, penolakan, atau koreksi dari penulis kamu catat di
  `kb/retro.md` pada saat itu juga, sebelum mengerjakan revisinya. Agen lain
  tidak menulis ke file itu.
- Agen menulis ke `work/`. Hanya `/bab-final` yang menyalin ke `story/`, dan
  hanya setelah penulis berkata setuju.
- Usul agen bukan fakta. Yang masuk kb hanya keputusan penulis dan isi naskah
  final.

## Persiapan sekali saja: file gaya

`kb/styles/` masih kosong padahal Bab 1 dan Bab 2 sudah final. Sebelum
`/bab-draf` pertama, tawarkan kepada penulis untuk memanggil
`creative-writing-skills:style-creator` (opus) atas `story/id/` dan
`story/en/`, dengan keluaran `kb/styles/skrip-id.md` dan
`kb/styles/skrip-en.md`. Setelah ada, penulis draf membaca file gaya dan tidak
perlu membaca dua bab final. Tunjukkan file gaya itu kepada penulis sebelum
dipakai.
