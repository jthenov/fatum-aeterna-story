---
name: bab-draf
description: Tulis draf skrip game dua bahasa (Indonesia dan Inggris) untuk satu bab Fatum Aeterna dari outline yang alurnya sudah disetujui penulis. Pakai saat penulis berkata outline setuju, "tulis babnya", atau "lanjut ke skrip".
argument-hint: "[nomor bab]"
---

# Draf bab

Baca dulu `.claude/skills/tim-cerita/SKILL.md`. Skill ini memakai satu agen
penulis, ditambah skrip pemeriksa yang tidak memakai model.

## Syarat

- `work/outline/<NNN>-bab-<N>.md` ada dan baris statusnya menyatakan alur
  disetujui penulis. Bila belum, kembali ke `/bab-outline`.
- `work/context/<NNN>-paket-konteks.md` ada. Bila belum, buat menurut
  tim-cerita.
- File gaya di `kb/styles/`. Bila kosong, jalankan "Persiapan sekali saja" di
  tim-cerita lebih dulu; bila penulis menolak, penulis draf membaca bab final
  terakhir di `story/id/` dan `story/en/` sebagai acuan gaya.

## 1. Tulis

Panggil satu `creative-writing-skills:writer` (opus), mode fresh draft. Satu
penulis untuk seluruh bab dan kedua bahasa: suara tokoh bergeser bila adegan
yang bersebelahan ditulis agen berbeda, dan satu agen membaca konteks sekali
saja.

Beri path:

- outline bab;
- paket konteks;
- file gaya kedua bahasa (atau bab final terakhir);
- `.claude/skills/tim-cerita/standar-mutu.md`;
- `AGENTS.md` bagian Konvensi, dan kepala salah satu draf lama di
  `work/drafts/` sebagai contoh bentuk file.

Minta:

- keluaran `work/drafts/<NNN>-bab-<N>-v1-id.md` dan `...-v1-en.md`, baris
  pertama `Sudut pandang:` dan `POV:`;
- tiap adegan ditulis di kedua bahasa sebelum pindah ke adegan berikutnya,
  masing-masing sebagai naskah asli: fakta, urutan kejadian, jumlah dialog,
  dan istilah sama, tetapi kalimatnya disusun di bahasanya sendiri;
- butir **[penulis]** di outline diikuti persis; butir **[usul]** boleh
  dikembangkan;
- tidak mengunci hal di daftar "Belum diputuskan", tidak menciptakan padanan
  Indonesia untuk istilah yang kolomnya kosong, tidak mengusulkan mekanik
  game;
- laporan akhir: keputusan yang ia ambil sendiri di luar outline, hal yang
  bertentangan dengan paket konteks, dan nama atau istilah baru yang ia pakai.

Untuk bab yang lebih panjang dari kira-kira dua belas adegan, bagi menjadi dua
penugasan berurutan ke agen yang sama (lanjutkan dengan SendMessage, bukan
agen baru), supaya suaranya tetap satu.

## 2. Periksa mekanis

Jalankan `/cek-skrip` atas sepasang draf itu. Betulkan sendiri temuan yang
jelas (label, baris `>>` yang tertinggal); bila temuannya banyak, kirim
daftarnya kembali ke agen penulis yang sama.

## 3. Baca sendiri

Baca draf Indonesia seluruhnya dan draf Inggris pada adegan **[puncak]**.
Periksa terhadap butir **[penulis]** di outline, satu per satu. Yang meleset
dibetulkan sebelum penulis melihatnya.

## 4. Sajikan ke penulis

Tautkan kedua file. Katakan dalam beberapa kalimat: apa yang diikuti persis,
keputusan apa yang diambil penulis draf di luar outline, dan hal yang perlu
penulis putuskan. Tawarkan `/bab-kritik` sebagai langkah berikutnya; jangan
menunggu penulis membaca dulu bila ia sudah bilang ingin langsung dikritik.
