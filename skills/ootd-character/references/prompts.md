# Prompt karakter

Prompt ditulis dalam bahasa Inggris karena model gambar mengikutinya lebih patuh.
Ganti hanya bagian dalam kurung siku. Susunan kalimatnya sudah teruji; mengubah
urutannya biasanya menurunkan kepatuhan.

Semua templat ditulis dan diuji untuk karakter perempuan. Untuk karakter laki-laki,
sesuaikan kata ganti, kalimat rambut, dan pakaian, dan anggap hasilnya belum
teruji: periksa lebih teliti dan katakan itu ke pengguna.

## 1. Kandidat wajah

Model `soul_2`, `aspect_ratio` 3:4, `quality` 2k, tanpa referensi.

```
front-view shot, face close up of a stunningly beautiful [USIA] years old [ASAL], with model facial features, [KULIT] skin, [MATA] eyes, natural skin texture, and [RAMBUT] hair worn loose and swept back from the face. She has [EKSPRESI], wearing a plain white crew-neck t-shirt. Head-and-shoulders, whole head and hair visible, seamless bright white studio backdrop, soft even light on both sides of her face, neutral colour, true-to-life realism, gaze locked on the lens.
```

Isi slot:

| Slot | Contoh |
| --- | --- |
| USIA | 22 sampai 27 (selalu 21 ke atas) |
| ASAL | Chinese Indonesian; Indonesian of Sundanese descent; Indonesian of Javanese descent; Southeast Asian woman, Indonesian of Balinese descent |
| KULIT | fair; light brown; lightly tanned; tan |
| MATA | dark brown; brown |
| RAMBUT | long, straight black; long, softly wavy black; long, softly wavy chestnut brown; shoulder-length, softly wavy black |

Dua baris EKSPRESI yang saling melengkapi:

```
a glamorous appearance and a natural, self-assured expression
```

```
a sweet, wholesome, radiant beauty and a tender, open-hearted, serene expression with lips gently closed
```

Catatan:

- Kalimat pakaian sengaja eksplisit. Versi awalnya, "wearing a simple neckline
  outfit", menghasilkan atasan bertali dengan bahu terbuka, dan satu dari tiga
  kandidat ditandai sistem keamanan (`nsfw`). Dengan kaus putih, empat dari empat
  lolos.
- "[suku] Indonesian" kadang meleset ke wajah non-Indonesia. Kalau itu terjadi,
  ganti ke "Indonesian of [suku] descent" dan perbaiki kata warna kulit.
- Untuk asal yang jarang dikenali model, tambahkan jangkar kawasan di depan:
  "Southeast Asian woman, Indonesian of [suku] descent".
- Jangan memakai "olive skin".
- Panjang rambut bisa bergeser (kandidat "shoulder-length" pernah keluar berambut
  panjang). Kalau panjang rambut penting bagi pengguna, itu alasan untuk membuat
  ulang.
- Untuk tiga kandidat per tipe, ubah sedikitnya dua slot antar kandidat.

## 2. Outfit dasar (flat-lay)

Model `seedream_5_5`, `aspect_ratio` 3:4, `resolution` 2k.

```
A top-down flat-lay photograph of one complete women's outfit for a slim woman, laid out as a single dressed figure on a plain light stone-grey linen background, in a vertical 3:4 frame, like a wardrobe department continuity photograph. The outfit is three pieces: a t-shirt, jeans and one pair of sneakers, each appearing once. The garments are laid flat and empty, layered into one standing silhouette in the centre of the frame from collar to footwear, the whole outfit inside the frame at full length with even empty space around it. Contemporary, simple and clean. At the top, a white cotton jersey crew-neck t-shirt, laid flat with its sleeves slightly spread: a regular fit, short sleeves, a narrow ribbed neckband and a straight hem. Below the t-shirt, straight-leg dark indigo denim jeans with a mid rise, five pockets and tonal stitching at full length, laid flat with soft natural folds, both legs reaching down to their hems. At the bottom, directly below the trouser hems, one pair of white smooth leather low-top sneakers with flat white soles and white laces, the two shoes side by side and touching, toes pointing down. A soft palette of white and dark indigo. Soft, even, neutral daylight from directly above, neutral white balance, gentle natural shadows under each item, true-to-life colour and texture: the smooth knit of the cotton jersey, the twill of the denim, the smooth grain of the leather, with plain inner collars, linings and insoles. Clean, crisp, high-resolution photograph.
```

Periksa hasilnya: tepat satu kaus, satu celana, satu pasang sepatu.

## 3. Lembar karakter tiga panel

Model `gpt_image_2_6`, `aspect_ratio` 16:9, `resolution` 2k, `quality` high.
Media berurutan dengan role `image_references`: wajah terpilih, lalu outfit dasar.

```
the first attached reference image is the single source of truth for this woman's face: the same facial structure, brows, eyes, nose, lips and skin tone, a full likeness match to the first attached reference image. the second attached reference image is the single source of truth for her clothes: the same garments, footwear and accessories as in the second attached reference image, with their cut, construction, materials and hardware, now worn on her body. With this exact woman in this exact outfit, create a horizontal three-panel photographic character appearance sheet on a plain neutral light-grey studio backdrop with thin white vertical separators, lit from the front by soft, even, diffused studio light, the same in all three panels and equal on both sides of the face and body: a wardrobe fitting of a real actress in real clothes, cinematic live-action realism, natural skin texture with visible pores, subtle photographic grain. She is [SIAPA], and a slim figure with natural, unemphasised proportions. Her [RAMBUT] hair, the same as in the first attached reference image, [RAMBUT JATUH]. She wears a regular-fit WHITE cotton jersey crew-neck t-shirt with short sleeves, a narrow ribbed neckband and a straight hem, tucked at the front into straight-leg DARK INDIGO denim jeans with a mid rise, five pockets and tonal stitching, full length to the ankle, and WHITE smooth leather low-top sneakers with flat white soles and white laces. Every material reads as real cotton jersey, denim and leather with visible stitching and a clean, lightly worn finish. The outfit sits in deep, clean tones of white and dark indigo. She stands straight in a relaxed, neutral pose with natural adult proportions, the waist at the middle of the figure, arms loose at the sides, both hands empty and relaxed. Left panel: a front view of the outfit on the body, framed from the base of the neck down to the footwear, the top edge of the panel sitting just above the ribbed neckband of the white t-shirt, natural proportions, showing the regular fit of the white t-shirt with its ribbed neckband, tucked at the front into the dark indigo jeans with their five-pocket front and tonal stitching, and the white leather sneakers. Centre panel: a full-length rear view from head to footwear, showing the back of her [RAMBUT BELAKANG], the plain back of the white t-shirt, the back pockets of the dark indigo jeans and the heels of the white leather sneakers. Right panel: one large head-and-shoulders portrait with the whole head inside the frame and clear space above it, the same face as the first attached reference image, her [RAMBUT] hair worn loose, the ribbed neckband of the white t-shirt at the neck and shoulders, calm and neutral, eyes to the camera. Exactly one visible face across the sheet, in the right panel only. The garments, materials, colours, hardware and footwear stay identical across all three views.
```

Slot:

| Slot | Rambut panjang | Rambut sebahu |
| --- | --- | --- |
| SIAPA | `a 25-year-old Chinese Indonesian woman with fair skin` | `a 24-year-old Indonesian woman of Balinese descent with lightly tanned skin` |
| RAMBUT | `long, softly wavy chestnut brown` | `shoulder-length, softly wavy black` |
| RAMBUT JATUH | `falls loose over her shoulders and down her back` | `is worn loose and ends at her shoulders` |
| RAMBUT BELAKANG | `long chestnut brown hair falling down her back` | `shoulder-length black hair` |

SIAPA dipakai lagi, persis sama, di prompt look dan frame pembuka. Simpan di
catatan proyek.

Panel kiri hampir selalu tetap menampilkan wajah kecil walau prompt memintanya
dipotong di leher. Kalau wajah kecil itu cocok dengan wajah utama, lembarnya layak
pakai.

Kalau outfit dasarnya bukan kaus putih, jeans, dan sneakers, jangan menambal
prompt ini: ikuti workflow `/character-sheet` Higgsfield untuk menulis prompt
outfit dan lembarnya. Huruf besar pada warna (WHITE, DARK INDIGO) membantu model
menjaga warna.
