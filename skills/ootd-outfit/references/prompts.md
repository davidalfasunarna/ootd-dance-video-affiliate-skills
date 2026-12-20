# Prompt pratinjau look

Model `gpt_image_2_6`, `aspect_ratio` 9:16, `resolution` 2k, `quality` high,
`use_case` `portrait_fashion`. Satu referensi dengan role `image_references`:
gambar wajah karakter.

## Templat

```
The attached reference image is the single source of truth for this woman's face and hair: the same facial structure, brows, eyes, nose, lips, skin tone and hair colour, a full likeness match. A full-length fashion lookbook photograph in a vertical 9:16 frame of this exact woman, [SIAPA] and a slim figure with natural, unemphasised proportions, standing facing the camera in a relaxed natural pose with her weight on one leg, her whole body from the top of her head to her shoes inside the frame, with clear space above her head and below her feet. Her [RAMBUT] hair, the same as in the reference image, falls loose over her shoulders. She wears [OUTFIT]. Plain seamless neutral light-grey studio backdrop and floor, soft even diffused light from the front, true-to-life colour, natural skin texture, real fabric texture with visible seams and stitching, cinematic live-action realism, subtle photographic grain. A calm, friendly expression with a soft closed-mouth smile, eyes to the camera, arms relaxed at her sides. One woman only, one single photograph, no text, no logos, no watermark.
```

Slot:

| Slot | Isi | Contoh |
| --- | --- | --- |
| SIAPA | usia, asal, warna kulit, sama dengan prompt wajahnya | a 25-year-old Chinese Indonesian woman with fair skin |
| RAMBUT | sama dengan prompt wajahnya | long, softly wavy chestnut brown |
| OUTFIT | satu sampai dua kalimat, lihat aturan di bawah | lihat contoh |

## Aturan menulis OUTFIT

- Urut dari atas ke bawah: atasan, bawahan, alas kaki, lalu aksesori.
- Tiap pakaian punya warna, bahan, potongan, dan panjang ("the hem at mid-thigh",
  "falling to the ankle"). Panjang yang tidak ditulis akan ditebak model.
- Set serasi ditulis sebagai "a matching two-piece ... in [warna]: [atasan], and
  [bawahan] in the same [bahan]".
- Motif tradisional disebut namanya dan bentuknya ("a traditional parang diagonal
  motif", "a traditional kawung circle motif").
- Tas boleh ada di pratinjau, tetapi akan dibuang di frame video karena mengganggu
  gerakan.
- Tulis produk di kelas harga yang diriset. Jangan menulis bahan mewah untuk produk
  puluhan ribu rupiah.

## Dua belas contoh kalimat OUTFIT

Gaya kota, netral:

```
a matching two-piece knit set in warm cream: a short-sleeved ribbed-knit cropped top with a round neckline ending at the natural waist, and a high-waisted ribbed-knit A-line mini skirt in the same cream yarn with the hem at mid-thigh. White leather flat slide sandals, a small structured black shoulder bag on a short strap over her right shoulder, and a thin gold necklace
```

```
a fitted black fine-knit short-sleeved top with a square neckline, tucked into high-waisted white tailored shorts with pressed front pleats and the hem at mid-thigh, with a slim black leather belt with a small gold buckle. White flat strappy sandals and a small black structured shoulder bag over her left shoulder
```

```
a white cotton baby tee with short sleeves and a crew neck, cropped at the natural waist, with high-waisted light khaki wide-leg culotte trousers falling to the ankle. White low-top leather sneakers and a small tan shoulder bag with a gold chain strap over her right shoulder
```

```
a black long-sleeved mini dress in soft matte jersey with a square neckline, a gently gathered waist and an A-line skirt with the hem at mid-thigh. Black leather ballet flats, a small ivory shoulder bag over her left shoulder, and small gold hoop earrings
```

Kasual rajut dan atasan:

```
a soft sage-green cropped knit cardigan with small round buttons, worn open over a plain white fitted crew-neck tee tucked into high-waisted medium-blue denim flare jeans that widen from the knee and fall to the ankle. White low-top sneakers and a small cream woven shoulder bag over her right shoulder
```

```
a light-blue and white vertical-striped oversized cotton shirt with a pointed collar and long sleeves rolled to the elbow, the front hem half-tucked into high-waisted cream wide-leg culotte trousers falling to the ankle. Tan flat leather sandals and a natural canvas tote bag over her left shoulder
```

```
a matching two-piece knit set in dusty rose pink: a short-sleeved knit polo top with a small collar and a three-button placket, and relaxed wide-leg knit trousers in the same dusty rose yarn falling to the ankle. White flat slide sandals and a small white shoulder bag over her right shoulder
```

```
a pastel lilac blouse in light cotton with short puff sleeves, a square neckline and small covered buttons down the front, tucked into an ivory pleated midi skirt that falls to mid-calf. White flat Mary Jane shoes and a small beige shoulder bag over her left shoulder
```

Batik dan kebaya modern:

```
a matching two-piece batik set in warm sogan brown and cream with a traditional parang diagonal motif: a short-sleeved relaxed-fit blouse with a notched collar and front buttons, and straight wide-leg trousers in the same batik cotton falling to the ankle. Tan leather flat sandals and a small woven rattan shoulder bag over her right shoulder
```

```
a cropped batik blouse in indigo blue and white with a traditional kawung circle motif, with short puff sleeves, a square neckline and the hem at the natural waist, worn with high-waisted dark-blue straight-leg jeans falling to the ankle. White low-top sneakers and a small brown leather shoulder bag over her left shoulder
```

```
a modern kutubaru-style kebaya blouse in soft sage-green cotton with three-quarter sleeves, a V-shaped front panel and a neatly fitted waist, worn with an ankle-length batik wrap skirt in dark brown and cream with a traditional parang motif. Nude low block-heel sandals and small gold stud earrings
```

```
a knee-length open-front batik outer robe in terracotta and cream with a traditional floral motif and three-quarter sleeves, worn open over a plain white fitted crew-neck tee tucked into high-waisted black flare trousers falling to the ankle. Tan leather flat sandals and a small black shoulder bag over her right shoulder
```

## Dari pratinjau ke produk nyata

Untuk look dari produk nyata, foto produk menjadi referensi kedua. Parameter
sama; media berurutan dengan role `image_references`: gambar wajah, lalu foto
produk.

```
The first attached reference image is the single source of truth for this woman's face and hair: the same facial structure, brows, eyes, nose, lips, skin tone and hair colour, a full likeness match. The second attached reference image is a product photograph and the single source of truth for her [JENIS PAKAIAN]: the same garment, with its cut, colour, print, length and details, now worn on her body. A full-length fashion lookbook photograph in a vertical 9:16 frame of this exact woman, [SIAPA] and a slim figure with natural, unemphasised proportions, standing facing the camera in a relaxed natural pose with her weight on one leg, her whole body from the top of her head to her shoes inside the frame, with clear space above her head and below her feet. Her [RAMBUT] hair, the same as in the first reference image, falls loose over her shoulders. She wears exactly the [JENIS PAKAIAN] of the second reference image: [OUTFIT]. Plain seamless neutral light-grey studio backdrop and floor, soft even diffused light from the front, true-to-life colour, natural skin texture, real fabric texture with visible seams and stitching, cinematic live-action realism, subtle photographic grain. A calm, friendly expression with a soft closed-mouth smile, eyes to the camera, arms relaxed at her sides. One woman only, one single photograph, no text, no logos, no watermark.
```

JENIS PAKAIAN adalah satu kata benda untuk barang di foto (`dress`, `blouse`,
`cardigan`, `two-piece set`). OUTFIT ditulis dari apa yang terlihat di foto produk:
warna dasar, motif, potongan, lengan, panjang. Jangan menambah detail yang tidak
ada di foto. Pakaian lain yang bukan produk (bawahan polos, alas kaki) ditulis
setelahnya seperti biasa.

Sudah diuji satu kali, dengan foto flat-lay sebuah dress rayon bermotif: warna,
motif, lengan, garis leher, pinggang, dan panjangnya terbawa dengan tepat. Tetap
bandingkan hasilnya dengan foto produk dari dekat, terutama kancing, panjang
lengan, dan kerapatan motif. Yang teruji adalah foto produk berlatar polos dengan
barang terlihat utuh. Foto produk yang dikenakan model lain belum diuji; kalau
hanya itu yang ada, periksa bahwa wajah dan pose model itu tidak ikut terbawa.
