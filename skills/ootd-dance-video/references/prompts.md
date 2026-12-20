# Prompt video joget

Isi:

1. Frame pembuka
2. Susunan prompt video
3. Kerangka dengan slot
4. Tiga prompt teruji
5. Kosakata gerak
6. Tempo dan kepadatan gerak

Prompt ditulis dalam bahasa Inggris. Ganti bagian dalam kurung siku; biarkan
kalimat lainnya, karena tiap kalimat ada di sana untuk mencegah satu cacat.

## 1. Frame pembuka

Model `gpt_image_2_6`, `aspect_ratio` 9:16, `resolution` 2k, `quality` high.
Referensi berurutan (role `image_references`): gambar look, gambar wajah.

```
The first attached reference image is the single source of truth for this woman and her outfit: the same face, hair, body, garments, colours and lengths. The second attached reference image is the single source of truth for her face: a full likeness match. A vertical 9:16 still frame from a casual TikTok dance video she is filming of herself, shot by a smartphone on a tripod at chest height about one and a half metres away, wide phone lens, deep focus, natural available light, true-to-life colour, authentic phone-camera look with fine sensor noise, no cinematic blur. This exact woman, [SIAPA], [RAMBUT] hair worn loose, and a slim figure with natural, unemphasised proportions, is framed from mid-thigh up and fills most of the frame, with her head in the upper part of the frame and a little space above it. The bottom edge of the frame cuts across her thighs: her knees, lower legs and feet are outside the frame. She is caught mid-groove at the very start of a dance: weight on her left leg, shoulders slightly tilted, her right hand raised beside her shoulder in a small relaxed wave and her left hand resting on her waist, with a playful open smile and her eyes on the lens. She wears exactly the outfit of the first reference image: [OUTFIT], with no bag. She is [LOKASI]. One woman only, no mirrors, no text, no logos, no watermark.
```

Kalau sudah ada frame di lokasi yang sama (misalnya dari video sebelumnya),
tambahkan sebagai referensi ketiga dan sisipkan kalimat ini setelah kalimat
referensi kedua:

```
The third attached reference image shows the location: keep the same place, light and background, now seen from closer.
```

Slot:

| Slot | Isi |
| --- | --- |
| SIAPA | usia, asal, warna kulit, sama dengan prompt wajah. Contoh: `a 25-year-old Chinese Indonesian woman with fair skin` |
| RAMBUT | sama dengan prompt wajah. Contoh: `long, softly wavy chestnut brown` |
| OUTFIT | kalimat outfit dari look terpilih, **tanpa tas** dan tanpa aksesori yang menggantung, dan hanya sampai bagian yang masuk bingkai (lihat catatan pakaian panjang) |
| LOKASI | satu kalimat: tempat, tiga atau empat benda, arah dan warna cahaya |

Pakaian panjang (dress, rok midi atau maxi, celana panjang lebar): jangan
menulis panjangnya sampai betis atau mata kaki di kalimat OUTFIT. Model gambar
akan melebarkan bingkai supaya seluruh pakaian terlihat, dan hasilnya kembali
menjadi foto seluruh badan. Tulis bagian bawahnya sebagai sesuatu yang keluar
bingkai, misalnya `a gathered elastic waist and a skirt that continues below the
bottom edge of the frame`. Pada uji dengan dress midi, frame pertama memperlihatkan
gaun sampai ujungnya; dengan kalimat ini dan kalimat potong di templat, bingkainya
merapat sampai sekitar lutut.

Contoh LOKASI yang sudah dipakai:

```
in a bright modern minimalist apartment living room: white walls, a pale oak floor, a low beige fabric sofa and a tall green potted plant behind her to one side, and a large window with sheer white curtains on the left letting in soft daylight
```

```
on a small covered home terrace with a white-painted wall, a light grey stone floor, many green potted plants and hanging ferns, and a rattan armchair to one side, in soft cool overcast morning daylight
```

```
on the front veranda of a traditional Javanese wooden house: carved dark teak double doors behind her, old patterned cement floor tiles, and two potted palms at the sides, in warm late-afternoon daylight
```

```
on the open terrace of a Balinese villa: a carved pale-stone wall and a dark wooden door behind her, a terracotta tile floor, and frangipani trees and potted tropical plants at the sides, in soft warm morning daylight
```

Dua atau tiga lokasi rumahan yang dipakai berulang per karakter sudah cukup, dan
membuat akunnya terasa seperti satu orang di rumahnya sendiri.

## 2. Susunan prompt video

Lima bagian berlabel, dalam urutan ini:

| Bagian | Isi | Kenapa |
| --- | --- | --- |
| `Style & Mood:` | Video joget yang direkam sendiri dengan ponsel, cahaya lokasi, kamera diam di tripod setinggi dada, satu take tanpa potongan, format vertikal | Mengunci kamera dan gaya "direkam sendiri" |
| `Narrative Summary:` | Satu kalimat: siapa, joget seperti apa, di mana, "never posing or modelling" | Memberi niat: menikmati lagu, bukan memperagakan |
| `Dynamic Description:` | Kalimat pengunci, lalu ketukan waktu, lalu kalimat "Throughout" | Urutan gerak yang bisa diperiksa per detik |
| `Audio:` | Lagu acuan adalah soundtrack sepanjang klip, tempo dalam BPM, tiap gerak jatuh di ketukan, tanpa voiceover | Menyelaraskan gerak ke lagu |
| `Avoid:` | Larangan memamerkan baju, berjalan, berputar, pose; lalu larangan teknis | Mencegah kembali ke gaya katalog |

Kalimat yang harus ada di `Dynamic Description`:

- "The clip opens exactly on the start image and keeps the same woman, outfit,
  framing and place throughout": menjaga konsistensi dengan frame pembuka.
- "she stays on her spot, framed from mid-thigh up about one and a half metres
  from the phone": mencegah berjalan dan perubahan bingkai.
- "She is already dancing in the first frame and never stops moving to the beat":
  mencegah detik pertama yang diam.
- "0-2s: she finishes her little wave, ...": menyambung dari pose frame pembuka.
- "14-15s: ... reaches ... toward the phone as if to stop the recording, and the
  clip ends mid-reach": penutup khas video yang direkam sendiri.
- "She has exactly two arms and two hands at all times": mengurangi tangan
  berlebih pada gerak cepat.

Untuk motif yang harus tetap (batik, garis, kotak), tambahkan satu kalimat seperti
"The batik motif stays sharp and unchanged."

## 3. Kerangka dengan slot

```
Style & Mood: Authentic TikTok dance video she films of herself on a phone, [CAHAYA], locked-off static phone camera on a tripod at chest height, completely static frame, one continuous take with no cuts, vertical social media format, [SUASANA].

Narrative Summary: A [SIFAT] young woman dances [JENIS JOGET] to the soundtrack [TEMPAT SINGKAT], simply enjoying the song, performed by a natural, charismatic creator who loves dancing, [GAYA GERAK], never posing or modelling.

Dynamic Description: The clip opens exactly on the start image and keeps the same woman, outfit, framing and place throughout: she stays on her spot, framed from mid-thigh up about one and a half metres from the phone, in [OUTFIT SINGKAT], [TEMPAT SINGKAT]. She is already dancing in the first frame and never stops moving to the beat. 0-2s: she finishes her little wave, [GERAK]. 2-5s: [GERAK]. 5-8s: [GERAK]. 8-11s: [GERAK]. 11-14s: [GERAK]. 14-15s: [GERAK PENUTUP] and reaches for the phone as if to stop the recording, and the clip ends mid-reach. Throughout, her hips and shoulders keep a steady bounce on the beat, her head tilts with the rhythm, and her eyes stay on the lens with a bright, changing expression: big smiles, a playful pout, a wink, softly mouthing along to a few words of the song. Her hair moves naturally. She has exactly two arms and two hands at all times.

Audio: The supplied audio reference is the soundtrack of the entire clip, starting from its first second and playing continuously, clear and upfront, at about [BPM] beats per minute. Every gesture lands on its beat. No voiceover, no added sound effects.

Avoid: showing, touching or adjusting the clothes, fashion-model posing, catwalk walking, turning around to display the outfit, holding a still pose, walking toward or away from the camera, cuts, camera movement, zoom, on-screen text, captions, logos, watermark, extra people, mirrors, outfit changes, a bag, extra limbs, distorted hands, distorted face.
```

OUTFIT SINGKAT cukup tiga sampai lima kata per pakaian ("the sage-green cropped
knit cardigan over a white tee and blue flare jeans"). Rinciannya sudah ada di
frame pembuka; mengulang semuanya di sini hanya memperpanjang prompt.

Untuk durasi lain, bagi waktunya menjadi ketukan dua sampai tiga detik dan
pertahankan ketukan pembuka dan penutup.

## 4. Tiga prompt teruji

Ketiganya menghasilkan video yang lolos pemeriksaan frame pada percobaan pertama.
Gunakan sebagai contoh nada dan kepadatan, bukan untuk disalin: tiap karakter dan
lagu layak mendapat rangkaian gerak sendiri. Rangkaian keempat, yang disusun baru
dari kosakata di bagian 5 untuk karakter, dress, dan lokasi lain pada sekitar 138
BPM, juga lolos pada render pertama.

### Sekitar 97 BPM, memantul dan ceria

```
Style & Mood: Authentic TikTok dance video she films of herself on a phone, soft cool overcast daylight, locked-off static phone camera on a tripod at chest height, completely static frame, one continuous take with no cuts, vertical social media format, playful and spontaneous.

Narrative Summary: A cheerful young woman dances a fun, catchy TikTok hand choreography to the soundtrack on her terrace, simply enjoying the song, performed by a natural, charismatic creator who loves dancing, bouncy and expressive, never posing or modelling.

Dynamic Description: The clip opens exactly on the start image and keeps the same woman, outfit, framing and place throughout: she stays on her spot, framed from mid-thigh up about one and a half metres from the phone, in the sage-green cropped knit cardigan over a white tee and blue flare jeans, on the plant-filled terrace. She is already dancing in the first frame and never stops moving to the beat. 0-2s: she finishes her little wave, bounces her shoulders twice and sweeps her right forearm across her chest and back out while her left hand stays on her waist, her head tilting right then left. 2-5s: both hands come up beside her shoulders with two-finger V signs, she sways her upper body left and right on each beat, then points at the camera with both index fingers twice. 5-8s: she crosses her forearms in front of her chest and opens them wide, rolls her wrists, then frames her face with both hands under her chin for one beat with a cute head tilt. 8-11s: her right hand waves side to side above her shoulder while her left hand rests on her waist, a quick shoulder shimmy, then she flicks her hair back over her shoulder with her left hand. 11-14s: she makes a small finger heart toward the lens with her right hand, then bounces side to side with both fists pumping lightly at chest height, laughing. 14-15s: she leans in and reaches her right hand toward the phone as if to stop the recording, and the clip ends mid-reach. Throughout, her hips and shoulders keep a steady bounce on the beat, her head tilts with the rhythm, and her eyes stay on the lens with a bright, changing expression: big smiles, a playful pout, a wink, softly mouthing along to a few words of the song. Her hair moves naturally. She has exactly two arms and two hands at all times.

Audio: The supplied audio reference is the soundtrack of the entire clip, starting from its first second and playing continuously, clear and upfront, at about 97 beats per minute. Every gesture lands on its beat. No voiceover, no added sound effects.

Avoid: showing, touching or adjusting the clothes, fashion-model posing, catwalk walking, turning around to display the outfit, holding a still pose, walking toward or away from the camera, cuts, camera movement, zoom, on-screen text, captions, logos, watermark, extra people, mirrors, outfit changes, a bag, extra limbs, distorted hands, distorted face.
```

### Sekitar 138 BPM, cepat dan imut

```
Style & Mood: Authentic TikTok dance video she films of herself on a phone, bright soft daylight from a side window, locked-off static phone camera on a tripod at chest height, completely static frame, one continuous take with no cuts, vertical social media format, playful and spontaneous.

Narrative Summary: A bubbly young woman dances a cute, quick TikTok hand choreography to the soundtrack in her living room, simply enjoying the song, performed by a natural, charismatic creator who loves dancing, bouncy and expressive, never posing or modelling.

Dynamic Description: The clip opens exactly on the start image and keeps the same woman, outfit, framing and place throughout: she stays on her spot, framed from mid-thigh up about one and a half metres from the phone, in the cream ribbed-knit cropped top and matching mini skirt, in the bright minimalist living room. She is already dancing in the first frame and never stops moving to the beat. 0-2s: she finishes her little wave, bounces on the beat and taps both index fingers together in front of her chest twice, her head tilting left then right. 2-5s: she makes finger hearts with both hands beside her cheeks and sways her shoulders left and right, then points at the camera with her right hand while her left hand rests on her waist. 5-8s: both hands draw a quick heart shape in the air and open outward, she rolls her shoulders, then pokes her cheek with her right index finger with a cute head tilt. 8-11s: she claps twice at shoulder height on the beat, waves both hands beside her head with fingers spread, and adds a quick shoulder shimmy. 11-14s: a two-finger V sign beside her right eye, then both fists roll around each other at chest height while she bounces, laughing. 14-15s: she blows a small kiss toward the lens with her right hand and reaches for the phone as if to stop the recording, and the clip ends mid-reach. Throughout, her hips and shoulders keep a steady bounce on the beat, her head tilts with the rhythm, and her eyes stay on the lens with a bright, changing expression: big smiles, a playful pout, a wink, softly mouthing along to a few words of the song. Her hair moves naturally. She has exactly two arms and two hands at all times.

Audio: The supplied audio reference is the soundtrack of the entire clip, starting from its first second and playing continuously, clear and upfront, at about 138 beats per minute. Every gesture lands on its beat. No voiceover, no added sound effects.

Avoid: showing, touching or adjusting the clothes, fashion-model posing, catwalk walking, turning around to display the outfit, holding a still pose, walking toward or away from the camera, cuts, camera movement, zoom, on-screen text, captions, logos, watermark, extra people, mirrors, outfit changes, a bag, extra limbs, distorted hands, distorted face.
```

### Sekitar 82 BPM, mengalun dan santai

```
Style & Mood: Authentic TikTok dance video she films of herself on a phone, warm late-afternoon daylight, locked-off static phone camera on a tripod at chest height, completely static frame, one continuous take with no cuts, vertical social media format, relaxed and joyful.

Narrative Summary: A warm, confident young woman dances an easy, groovy sway with playful hand moves to the soundtrack on the veranda of a Javanese wooden house, simply enjoying the song, performed by a natural, charismatic creator who loves dancing, smooth and expressive, never posing or modelling.

Dynamic Description: The clip opens exactly on the start image and keeps the same woman, outfit, framing and place throughout: she stays on her spot, framed from mid-thigh up about one and a half metres from the phone, in the cropped indigo and white kawung batik blouse and dark-blue jeans, on the veranda with the carved teak doors. The batik motif stays sharp and unchanged. She is already dancing in the first frame and never stops moving to the beat. 0-2s: she finishes her little wave, then swings both thumbs-up fists side to side at chest height on the beat, her shoulders rocking. 2-5s: she sways her upper body smoothly left and right, her right hand gliding out to the side palm up and back to her chest, then her left hand does the same. 5-8s: both hands circle at the wrists beside her shoulders, she dips her shoulders one after the other, then points at the camera with her right index finger and winks. 8-11s: the thumbs-up fists swing side to side again, a little bigger, her head nodding with the beat, then she brushes her hair back over her left shoulder with her left hand. 11-14s: she raises her right hand and waves it slowly above her shoulder while her left hand rests on her waist, then pushes both palms toward the lens twice, laughing. 14-15s: she leans in and reaches her right hand toward the phone as if to stop the recording, and the clip ends mid-reach. Throughout, her hips and shoulders keep a steady bounce on the beat, her head tilts with the rhythm, and her eyes stay on the lens with a bright, changing expression: big smiles, a playful pout, a wink, softly mouthing along to a few words of the song. Her hair moves naturally. She has exactly two arms and two hands at all times.

Audio: The supplied audio reference is the soundtrack of the entire clip, starting from its first second and playing continuously, clear and upfront, at about 82 beats per minute. Every gesture lands on its beat. No voiceover, no added sound effects.

Avoid: showing, touching or adjusting the clothes, fashion-model posing, catwalk walking, turning around to display the outfit, holding a still pose, walking toward or away from the camera, cuts, camera movement, zoom, on-screen text, captions, logos, watermark, extra people, mirrors, outfit changes, a bag, extra limbs, distorted hands, distorted face.
```

## 5. Kosakata gerak

Susun enam ketukan dari daftar ini; dua atau tiga gerak per ketukan, dan sebut
tangan mana (kanan atau kiri) supaya model tidak menebak.

| Kelompok | Gerak |
| --- | --- |
| Lengan | lengan bawah menyapu di depan dada lalu keluar; menyilang lengan lalu membuka lebar; tangan mengalun ke samping dengan telapak menghadap atas; kedua telapak mendorong ke arah lensa |
| Jari dan isyarat | tanda V di samping bahu atau di samping mata; menunjuk kamera dengan satu atau dua telunjuk; finger heart; menggambar hati di udara; mengetukkan dua telunjuk; jempol terangkat berayun kiri kanan |
| Wajah dan kepala | kedua tangan membingkai wajah di bawah dagu; mencolek pipi; cium jauh; kedipan; kepala miring bergantian |
| Tangan di atas | lambaian kiri kanan di atas bahu; kedua tangan melambai di samping kepala dengan jari terbuka; tepuk tangan dua kali setinggi bahu |
| Badan | bahu memantul; shimmy bahu cepat; bahu turun bergantian; badan atas bergoyang kiri kanan; kepalan memompa ringan setinggi dada; dua kepalan berputar mengelilingi satu sama lain |
| Jeda alami | mengibas rambut ke belakang bahu; satu tangan di pinggang sementara tangan lain bergerak |
| Penutup | condong ke depan dan meraih ponsel seperti menghentikan rekaman |

Yang sengaja tidak ada: menyentuh, merapikan, atau menunjukkan baju; berjalan;
berputar; pose yang ditahan; gerak kaki yang rumit (kaki di luar bingkai).

Mengibas rambut adalah satu-satunya gerak yang menyentuh sesuatu selain udara.
Pakai paling banyak sekali per video.

## 6. Tempo dan kepadatan gerak

Patokan dari tiga video di atas, bukan aturan pasti:

| Tempo | Kata sifat di prompt | Kepadatan |
| --- | --- | --- |
| sekitar 80 BPM | easy, groovy sway; smooth; relaxed | Dua gerak per ketukan waktu, gerak panjang dan mengalun |
| sekitar 100 BPM | fun, catchy; bouncy | Dua sampai tiga gerak, pantulan bahu yang jelas |
| 130 BPM ke atas | cute, quick; bubbly | Tiga gerak kecil dan cepat, dekat wajah dan dada |

Kalau perkiraan tempo memberi dua kandidat berkelipatan (69 dan 138), tulis yang
sesuai dengan energi lagunya. Kalau kandidatnya berbanding 3:2 (82 dan 123), coba
dulu angka yang lebih lambat: pada satu lagu yang terbaca begitu, 82 menghasilkan
ayunan badan yang pas.
