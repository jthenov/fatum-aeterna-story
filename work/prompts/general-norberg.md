# Prompt gambar — General Norberg

Cara pakai dan prompt sprite ada di [000-cara-pakai.md](000-cara-pakai.md).
Sumber deskripsi: [kb/characters/general-norberg.md](../../kb/characters/general-norberg.md).

**Lampirkan:** gambar final,
`kb/characters/character-image-final/general-norberg.png`, disetujui penulis
pada 2 Desember 2026. Concept sheet-nya sudah jadi, jadi langsung ke Langkah 2
di file cara pakai. Langkah 1 di bawah hanya dipakai kalau concept sheet-nya
perlu dibuat ulang; saat itu lampirkan gambar final General Norberg sebagai
acuan desain dan `kyou-kostum-awal.png` sebagai acuan gaya saja.

Senjatanya tampak seperti satu pedang besar, dengan lima pedang tersembunyi
di dalamnya, dan dibuka dengan Rune of Gale (keputusan penulis). Acuan
penulis untuk mekanismenya adalah pedang gabungan Cloud di Final Fantasy VII;
prompt ini sengaja tidak menyebut nama itu dan memakai bentuk sendiri, supaya
hasilnya bukan tiruan. Susunannya, satu pedang inti dan empat bilah yang
menempel padanya (lima pedang seluruhnya), sudah disetujui penulis.

## Langkah 1 — concept sheet

```text
Create a character concept sheet for an original dark fantasy RPG.

Two images are attached. Use the first image as the design reference: keep
this character's face, hair, costume, armor, colors and greatsword as shown
there. Use the second image ONLY as a reference for rendering style and
sheet layout; take nothing of its character or costume. The new image
contains only the character, with no text, panels or pixel sprites.

Character: a general of a medieval kingdom and lord of a windswept border
province, a man in his early fifties. He commands troops who fight at range
with flying swords moved by wind magic and wear only cloth and leather; he
alone wears a general's steel armor. Calm, composed and hard to read, but a warm father
underneath: his eyes are kind even when his face gives nothing away.

Build and face: tall and broad-shouldered. Brown hair greying at the
temples, combed back. A short, neat beard. Brown eyes. Fair, weathered skin.

Costume, dark olive green and ivory white with brass details, medieval and
feudal in cut, with no epaulettes and no double-breasted military coat:
- a long dark olive green surcoat reaching the shins, with ivory white
  borders embroidered in brass thread, belted at the waist
- on the front panel of the surcoat, a heraldic emblem in brass on olive
  green: one upright sword with three curved wind lines behind it
- under the surcoat, a thick quilted high-collared gambeson
- a general's armor in dark burnished steel with brass edging and fine brass
  engraving, worn together with the cloth: a gorget under the fur collar, a
  breastplate with the same sword-and-wind emblem engraved in brass, layered
  pauldrons on both shoulders, vambraces on both forearms, and greaves with
  knee guards over the boots; no helmet
- a long, heavy olive green mantle with a grey fur collar, fastened at the
  chest with a large round brass brooch bearing the same sword-and-wind
  emblem
- leather gloves; the right glove has an opening on the back of the hand
  showing a small pale green mark on the skin
- dark trousers and tall brown leather boots

Weapon: ONE very large straight greatsword carried on his back. Closed, it
looks like a single plain, wide-bladed medieval greatsword of steel, with a
long two-handed grip, a wide brass crossguard and a red tassel at the
pommel. It is an original design in a medieval western style.

The greatsword secretly holds FIVE swords. It is one central longsword, the
core, with four more blades fitted tightly around it: one slim blade along
each edge and one flat blade on each face. Each fitted blade has its own
short grip folded flat against the crossguard. Closed, the only signs are
hairline seams down the blade and narrow slots like wind channels near the
guard. There are no visible latches or levers: wind magic releases the
blades.

Layout: landscape 1536x1024, plain off-white background. Full-body turnaround
in a neutral standing pose: front view, side view, back view showing the
closed greatsword. Add one close-up of the face, one close-up of the brooch
and chest emblem, and one weapon study with two drawings: the greatsword
closed, and the same weapon opened into its five separate swords, the core
longsword in the middle and the four other blades fanned out around it with
faint pale green wind between them.

Style: semi-realistic anime, painterly digital rendering like a JRPG artbook
illustration. Thin, selective lineart, soft painted shadows with visible
brushwork, realistic cloth, leather and metal textures, mature facial
anatomy. Restrained natural lighting: low contrast, no glow, no rim light.
Plain image only: leave out all text, labels, logos, stat boxes and
decorative frames.
```

## Isian untuk prompt sprite

- **Cahaya Rune (animasi sihir):** `pale green wind rising around him, the
  mark on the back of his right hand glowing, the greatsword splitting into
  five slim swords that lift into the air`. Tangan Rune-nya belum ditentukan
  penulis.
- **Serang:** ia punya dua cara bertarung, jadi buat dua animasi. Pedang
  tertutup: `a heavy two-handed swing of the closed greatsword`. Pedang
  terbuka: `He raises his hand, wind bursts from the seams of the
  greatsword, and it opens into five swords that fly forward on their own.`
- **Catatan sprite:** buat kelima pedang sebagai sprite terpisah, seperti
  pedang ketiga Haruka: `Draw each flying sword as a separate object in its
  own cell.`
- **Sifat (pose menang):** `the five swords return and sheathe themselves;
  he does not change expression`. Ia boss battle di Bab 4, jadi sprite
  pertarungannya dipakai sebagai musuh.
