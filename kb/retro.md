# Retro: feedback penulis untuk agen

Setiap revisi yang penulis berikan adalah feedback atas cara agen bekerja.
File ini mengumpulkan semuanya, supaya kesalahan yang sama tidak terulang.
Dibaca setiap agen yang menulis outline, menulis skrip, mengkritik, atau
membuat gambar, sebelum ia mulai bekerja.

Yang dicatat di sini adalah **apa yang agen buat keliru dan apa yang harus
ia lakukan lain kali**, bukan fakta cerita. Bila penulis hanya mengganti
sebuah fakta (misalnya menukar Rune dua tokoh), itu masuk halaman kb-nya dan
tidak perlu dicatat di sini, kecuali ada pelajaran cara kerja di baliknya.

## Cara mencatat

Setiap kali penulis merevisi, menolak, atau mengoreksi hasil kerja agen,
tambahkan satu butir pada hari itu juga, sebelum mengerjakan revisinya:

- di bagian "Pelajaran yang berlaku" bila berlaku untuk pekerjaan berikutnya;
  di "Log revisi" selalu;
- tulis apa yang semula dibuat, apa yang penulis minta sebagai gantinya
  (dengan kata-katanya bila ada), dan pelajarannya;
- bila pelajarannya tafsiran agen, bukan ucapan penulis, tandai
  "(tafsiran)";
- bila penulis kemudian mengubah keputusannya lagi, jangan menghapus butir
  lama: coret dengan `~~...~~` dan tulis butir baru. Jawaban terbaru yang
  berlaku.

## Pelajaran yang berlaku

Daftar pendek untuk dibaca cepat. Tiap butir punya asalnya di log.

### Cerita dan skrip

1. Jangan mengusulkan mekanik game (status, efek pertarungan, sistem).
   Kekalahan atau kemenangan diceritakan lewat adegan saja.
2. Nama tokoh dan tempat harus mudah diucapkan. "Thistlewick" ditolak,
   "Linden" diterima.
3. Latar belakang tokoh sampingan boleh dikarang, tetapi tidak diceritakan
   rinci di skrip.
4. Watak tokoh mengikuti arahan penulis persis; jangan menggantinya dengan
   tipe yang lebih umum. Lancelot flamboyan, cerewet, dan usil, bukan pendiam.
5. Kejutan dijaga: tokoh tidak mengenali atau mengetahui sesuatu lebih awal
   dari yang penulis tetapkan (Asta tidak mengenali Kyou maupun Safara; Kyou
   dan Safara tidak tahu Haruka anak General Norberg). (tafsiran)
6. Pihak yang seharusnya tersembunyi tetap tersembunyi: di adegan kabur
   Bab 2 rombongan Albrynn tidak menampakkan diri. Jangan menaikkan
   konfrontasi lebih cepat dari arahan. (tafsiran)
7. Benang yang penulis tutup tidak dilanjutkan: Rune of Flame milik Gorran
   Maw bukan trofi dan tidak dibawa ke bab berikutnya.
8. Naskah Fatum Aeterna tidak menyebut Chrono Rune, Cosmo Rune, atau
   asal-usul Uru. Dialog cameo Uru tidak berhubungan dengan cerita maupun
   pemain.
9. Rincian yang sudah punya sheet acuan (alat musik, perawakan, senjata)
   mengikuti sheet itu; periksa sebelum menulis adegannya.

### Desain tokoh dan gambar

10. Dari sheet acuan penulis hanya desain yang dipakai. Nama, biodata, lore,
    dan lambang di sheet tidak berlaku kecuali penulis mengizinkannya.
11. Dua tokoh tidak boleh mirip satu sama lain: rambut Mordred diubah supaya
    tidak mirip Kyou.
12. Gambar adegan: warna kalem, latar mengikuti naskah, dan detail diperiksa
    di ukuran penuh sebelum disimpan.
16. Saat menguraikan wajah dari foto acuan penulis, uraikan kesan yang
    penulis sebut (misalnya ceria, manis, lembut), bukan hanya bentuknya.
    Mata Uru sempat diuraikan "tajam seperti rubah" dan keluar terlalu tajam;
    penulis meminta mata yang "cheerful, sweet dan gentle". (tafsiran)
17. ~~Sprite pertarungan berdiri tegap: punggung lurus, kaki lurus, dada
    terbuka, bukan kuda-kuda membungkuk.~~ Setelah melihat versi tegap,
    penulis kembali memilih versi pertama yang berkuda-kuda. Jadi jangan
    langsung mengganti postur sprite yang sudah ada; tunjukkan kedua versi
    dan biarkan penulis memilih. (tafsiran) Acuan dari game lain diuraikan
    dengan kata-kata, tidak dilampirkan ke ChatGPT.
18. Sprite tokoh baru harus sama gaya dengan sprite yang sudah disetujui
    (acuannya sprite diam Kyou): sebutkan angka proporsi (sekitar 3,5
    kepala), ukuran pixel yang sama besar, dan garis luar gelap yang tebal.
    Melampirkan sprite acuan saja tidak cukup. Periksa juga warna rambut.
19. Sprite diam (jelajah) digambar tanpa senjata di tangan, seperti Kyou
    yang senjatanya tersembunyi. Senjata baru muncul di animasi serang dan
    sprite pertarungan. (tafsiran)
20. Sprite semua tokoh digambar tanpa mulut: wajah hanya mata (dan alis
    bila ada). Tulis di setiap prompt sprite: `NO mouth: the face has only
    eyes, no mouth and no nose drawn.`
    Periksa keempat arah dari dekat, bukan hanya tampak depan: titik mulut
    sering tersisa di tampak samping.
21. Ukur setiap sprite baru terhadap sprite diam Kyou sebelum menunjukkannya:
    tinggi badan dari dagu sampai kaki harus sama (sekitar 440 px pada sel
    543x724), dan kaki berdiri di garis yang sama di dalam sel. Laporkan
    angkanya, jangan hanya "sedikit lebih tinggi".
22. Warna diambil dari gambar final, bukan dari kata sifat di kb. Sebelum
    meminta perubahan warna, lihat dulu concept art-nya dan minta ChatGPT
    mencocokkan warna itu; jangan menambah kata seperti "almost cream".

### Cara bekerja dengan penulis

13. Usul selalu dipisah jelas dari keputusan penulis, dan tidak dicatat
    sebagai fakta sebelum disetujui.
14. Penulis sering menjawab sebagian pertanyaan saja dan mengubah keputusan
    lama. Tanyakan ulang yang belum terjawab; jawaban terbaru yang berlaku.
15. Revisi naskah final ditulis dulu sebagai usul di `work/drafts/` dan baru
    diterapkan ke `story/` setelah penulis setuju.

## Log revisi

Urut waktu, yang terbaru di bawah. Butir sebelum 2 Desember 2026 malam
disusun ulang dari catatan sesi, outline Bab 2, dan laporan kritik, jadi
mungkin tidak lengkap.

### 30 November 2026 — Bab 1

- Usul efek status pertarungan untuk menggambarkan kekalahan: ditolak.
  Penulis minta kekalahan diceritakan lewat adegan saja. → pelajaran 1.
- Nama desa "Thistlewick": ditolak karena sulit diucapkan; "Linden"
  diterima. → pelajaran 2.
- Latar belakang tokoh sampingan: boleh dikarang, jangan diceritakan rinci
  di skrip. → pelajaran 3.
- Nama protagonis, senjatanya, dan siapa yang berteriak di sebuah adegan
  diubah penulis setelah sempat ditetapkan. → pelajaran 14.

### Bab 2 (draf v1 sampai v4)

- Lancelot ditulis pendiam di draf v1; arahan penulis flamboyan, cerewet,
  dan mengusili Asta. → pelajaran 4.
- Safara memegang gitar; penulis menetapkan hanya Boremir yang membawa
  gitar. → pelajaran 9.
- Setelah draf v3: pihak Albrynn tidak menampakkan diri di 2.6 dan 2.7, yang
  kacau hanya tentara Solmere. → pelajaran 6.
- Setelah draf v3: Kyou tidak meneriakkan nama Asta.
- Setelah draf v3: Asta melihat bayangan hitam pembunuh keluarganya saat
  melihat Kyou, dan sama sekali tidak mengenali Kyou maupun Safara; Safara
  mengenali Asta. → pelajaran 5.
- Setelah draf v3: Kyou dan Safara tahu Haruka dari Northern Gale tetapi
  tidak tahu ia anak General Norberg. → pelajaran 5.

### 1 dan 2 Desember 2026 — revisi naskah final dan desain tokoh

- Bab 1: bos the Pit Dogs memegang Rune of Flame (adegan 1.7, 1.9, 1.11),
  dan poster buronan menyebut namanya, Gorran Maw. Rune itu kemudian ditutup
  penulis: bukan trofi, tidak dilanjutkan. → pelajaran 7.
- Bab 2: alat musik dan perawakan Boremir dan Lilia disesuaikan dengan sheet
  acuan mereka. → pelajaran 9.
- Rambut Mordred diubah supaya tidak mirip Kyou. → pelajaran 11.
- Uru: larangan menyebut
  Chrono Rune, Cosmo Rune, dan asal-usulnya di naskah. → pelajaran 8.
- Gambar adegan 2.4 versi kedua meleset di tiga hal (Kyou tidak berpaling
  dari Safara, tangan kirinya tidak mengatup di lutut, sisi sarung tangan
  belum dipastikan). → pelajaran 12.
- Gambar final Uru: saat penulis memberi foto acuan wajah, agen menguraikan
  matanya sebagai "tajam, sedikit naik di ujung luar, seperti rubah". Penulis
  menyetujui gambarnya, lalu meminta matanya diubah supaya "lebih terlihat
  cheerful, sweet dan gentle" seperti foto acuan kedua. → pelajaran 16.

### 6 Desember 2026 — sprite Kyou

- Sprite pertarungan Kyou (sudut tiga perempat belakang ala Suikoden) dibuat
  dengan "knees bent" dan badan condong. Penulis bertanya apakah "posturenya
  bisa lebih tegap" dan memberi sprite acuan dari game lain yang berdiri
  lurus. → pelajaran 17.
- Versi tegap dibuat: punggung dan kaki lurus, proporsi jadi sekitar
  5 kepala, sudut bergeser lebih ke belakang. Penulis lalu memilih versi
  pertama ("pakai yang ini aja dehh"). → pelajaran 17 dicoret sebagian.
- Sprite diam Uru percobaan pertama: proporsinya sekitar 5 sampai 6 kepala,
  pixelnya lebih halus, dan rambutnya krem kemerahan, padahal sprite Kyou
  dilampirkan sebagai acuan gaya. Penulis: "hasilnya keliatan beda dari
  kyou". → pelajaran 18.
- Sprite diam Safara dibuat memegang sepasang belati di kedua tangan
  (mengikuti prompt cara pakai: "weapon sheathed or held at rest"). Penulis:
  "hilangkan senjatanya". → pelajaran 19.
- Sprite diam Kyou, Uru, Safara, dan Haruka digambar dengan mulut kecil atau
  senyum. Penulis: "untuk semua character, hilangkan mulutnya". → pelajaran 20.
- Penulis meminta ukuran dan gaya Asta dan Safara dibandingkan dengan Kyou.
  Hasil ukur: badan Safara 7,5% lebih tinggi, rambut Asta pirang pasir
  (kb: pirang pucat), dan garis kaki tiap file berbeda. Penulis menyetujui
  ketiga perbaikan: Safara diperkecil sekitar 7%, rambut Asta dipucatkan,
  garis kaki disamakan. → pelajaran 21.
- Rambut Asta: agen meminta "PALE blond, almost cream" berdasarkan kata
  "pirang pucat" di kb, dan hasilnya krem keputihan. Penulis: "rambut asta
  salah woy, dia harusnya rambutnya blonde". → pelajaran 22.
- Sprite diam Safara yang sudah disetujui masih punya titik mulut di
  tampak samping kiri dan kanan; pemeriksaan mulut sebelumnya hanya melihat
  tampak depan. Penulis: "hilangin mulutnya safara". → pelajaran 20
  (tambahan: periksa keempat arah).
