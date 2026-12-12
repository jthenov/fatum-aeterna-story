# Prompt gambar — Uru

Cara pakai dan prompt sprite ada di [000-cara-pakai.md](000-cara-pakai.md).
Sumber deskripsi: [kb/characters/uru.md](../../kb/characters/uru.md).

**Lampirkan:** gambar final,
`kb/characters/character-image-final/uru.png`, disetujui penulis pada
2 Desember 2026. Concept sheet-nya sudah jadi, jadi langsung ke Langkah 2 di
file cara pakai. Langkah 1 di bawah hanya dipakai kalau concept sheet-nya
perlu dibuat ulang; saat itu lampirkan gambar final Uru sebagai acuan desain
dan wajah (bukan sheet acuan dan potret lama, yang kulitnya kecokelatan dan
wajahnya berbeda) dan `kyou-kostum-awal.png` sebagai acuan gaya saja.

Penulis mengganti kulit dan wajahnya: kulit cerah natural, wajah kecil
berdagu runcing, dan mata besar yang ceria, manis, dan lembut (versi pertama
bermata tajam dan diganti; yang lama ada di `work/gambar/uru-mata-lama.png`).
Wajahnya
orisinal: foto acuan penulis hanya dipakai untuk kesan umum dan tidak
diunggah ke ChatGPT.

Dari sheet acuan hanya desainnya yang dipakai; teks, panel, dan sprite di
sheet itu dibuang.

Uru tidak bertarung dan tidak masuk party; ia Storyteller dan mekanik fast
travel. Di naskah game ini kekuatannya hanya disebut teleportasi.

Tanda di punggung tangannya sudah disetujui penulis: emas di tangan KIRI dan
biru keunguan berbintang di tangan KANAN. Periksa kiri dan kanannya lebih
dulu di hasil gambar: ChatGPT sering menukar.

## Langkah 1 — concept sheet

```text
Create a character concept sheet for an original dark fantasy RPG.

Three images are attached. Use the first image as the design reference: keep
this character's hair, costume, colors and staff as shown there. Use the
second image as the reference for her face and expression. Use the third
image ONLY as a reference for rendering style and sheet layout; take nothing
of its character or costume. The new image contains only the character, with
all text, panels, banners and pixel sprites removed.

Character: a young woman, a cheerful, curious and free-spirited wanderer and
storyteller who turns up wherever the road leads. She is not a fighter.

Face and hair: very long, thick, pale silver hair tied in a high ponytail,
held by a braided brown and gold headband, with a string of gold ornaments
hanging at the side of the head. Amber-gold eyes. Fair, natural skin with
soft warm peach undertones, not tanned and not chalky. A small heart-shaped
face with a small pointed chin and full lips. Large, round-almond eyes with
gently curved upper lids and softly rounded, level outer corners, a soft
fold under each eye that lifts when she smiles, and a warm, gentle gaze:
cheerful, sweet and gentle, not sharp. Soft, nearly straight eyebrows. A
bright, open smile. Large gold earrings.

Costume, ivory white, brown leather, gold and deep blue:
- a sleeveless ivory white top with a high collar
- brown leather straps crossing the chest, a gold pendant with a blue stone,
  and a gold chest ornament shaped like a ship's wheel or compass
- brown leather bands with gold buckles on the upper arms
- leather forearm guards and dark fingerless gloves
- layered leather belts with pouches and small vials
- a layered skirt with an uneven hem: pleated ivory white layers inside, and
  an outer cloth of deep blue patterned with gold stars and circles; dark
  shorts beneath
- knee-high laced brown leather boots with thick heels

Marks: on the back of her LEFT hand, a small gold mark like a clock
dial. On the back of her RIGHT hand, a small blue-violet mark like a starry
sky. Both show above the fingerless gloves. They are marks on the skin, not
glowing.

Staff: a long gold staff with a deep blue engraved shaft; its head is a set
of gold rings around a deep blue orb filled with stars.

Layout: landscape 1536x1024, plain off-white background. Full-body turnaround
in a neutral standing pose: front view, side view, back view. Add one
close-up of the face, one close-up of the head of the staff, and one
close-up of both hands held out side by side, backs up, showing the two
marks.

Style: semi-realistic anime, painterly digital rendering like a JRPG artbook
illustration. Thin, selective lineart, soft painted shadows with visible
brushwork, realistic cloth, leather and metal textures. Her face stays
youthful. Restrained natural lighting: low contrast, no glow, no rim light.
Plain image only: leave out all text, labels, logos, stat boxes and
decorative frames.
```

## Isian untuk prompt sprite

- Uru tidak bertarung dan tidak masuk party. Yang dibutuhkan hanya sprite
  dasar, animasi jalan, dan animasi teleportasi. Lewati serang, terluka, dan
  sprite pertarungan.
- **Teleportasi (fast travel):** pakai tata letak prompt "Sihir / Rune":
  `She raises the staff, a ring of gold light and a ring of blue starlight
  open around her, and she steps through and vanishes.`
- **Pose cameo:** mulai Bab 3 ia berdiri di tepi sebuah rumah, sibuk dengan
  urusannya sendiri: `standing idle, leaning on her staff and looking at
  something in her hand, paying no attention to anyone`. Tambahan: `a wide
  grin and a cheerful wave` untuk saat pemain mengajaknya bicara.
- **Catatan sprite:** seperti Haruka, sederhanakan rambutnya: `simplify her
  long ponytail into one large readable shape behind her`.
- **Gaya sprite (6 Desember 2026):** lampirkan juga
  `kb/characters/sprites/kyou/kyou-kostum-awal-idle.png` sebagai acuan gaya
  saja, dan sebut angkanya di prompt: `chibi, about 3.5 heads tall, head
  about one third of the total height, the same large chunky pixels and
  thick dark outline as the boy's sprite`. Tanpa angka itu percobaan pertama
  keluar terlalu tinggi dan halus. Rambut: `pale SILVER, almost white with
  cool light-grey shadows; NOT blonde, NOT beige, NOT pink`.
