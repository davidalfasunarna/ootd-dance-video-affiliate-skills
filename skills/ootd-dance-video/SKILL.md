---
name: ootd-dance-video
description: "Membuat video joget OOTD vertikal 15 detik satu take dengan Seedance 2.6 di Higgsfield: karakter AI memakai look pilihan dan berjoget gaya TikTok mengikuti audio yang disiapkan pengguna sendiri, dari frame pembuka, prompt koreografi, pemeriksaan frame, sampai versi 4K dan catatan posting. Pakai skill ini setiap kali pengguna meminta video joget, dance, atau OOTD untuk karakter atau model AI, menyebut Seedance, mengirim lagu atau \"backsound\" untuk dibuatkan video, mengeluh gerakannya \"kayak jualan baju\" atau kaku, atau ingin menaikkan video yang sudah disetujui ke 4K. English: make a TikTok-style AI OOTD dance video with Seedance 2.6 on Higgsfield for fashion affiliate content."
---

# OOTD dance video

Skill ketiga dari tiga. Masukannya **gambar wajah** karakter (`ootd-character`),
**gambar look** terpilih (`ootd-outfit`), dan **audio yang disiapkan pengguna
sendiri**. Keluarannya video 9:16 berdurasi 15 detik, satu take, kamera diam.

## Pelajaran utama: joget, bukan peragaan baju

Versi pertama resep ini gagal dengan cara yang mudah terulang: karakter maju
memperlihatkan bahan, berputar pelan, lalu berpose. Hasilnya terlihat seperti iklan
baju, dan itu bukan yang membuat format ini ditonton. Di akun OOTD joget yang
ramai, bajunya terlihat jelas semata karena bingkainya dekat; orangnya hanya
berjoget.

| Hal | Gagal: terasa jualan | Berhasil: terasa joget |
| --- | --- | --- |
| Bingkai | Seluruh badan, kamera sekitar 3 meter | Setengah paha ke atas, kamera sekitar 1,5 meter setinggi dada |
| Pembuka | Berdiri diam, lalu maju menunjukkan bahan | Sudah bergerak sejak frame pertama |
| Isi | Langkah samping ringan dan satu putaran pelan | Koreografi tangan gaya TikTok tanpa jeda, tiap gerak jatuh di ketukan |
| Wajah | Senyum dengan bibir tertutup | Ekspresif, berganti-ganti, sesekali ikut menyanyi |
| Penutup | Pose ditahan satu detik | Condong dan meraih ponsel, berakhir di tengah gerakan |
| Larangan di prompt | Tidak ada | Menyentuh atau memamerkan baju, pose model, berjalan, berputar memamerkan outfit |

Kalau pengguna bilang gerakannya kaku atau seperti jualan, jangan menambal prompt
lama. Pindah ke resep kolom kanan dan buat ulang frame pembukanya, karena bingkai
jauh tidak bisa diperbaiki lewat prompt video.

Kalau pengguna menunjuk akun atau video contoh untuk gaya geraknya, lihat dengan
sampel rapat, sekitar tiga frame per detik. Resep yang gagal di atas lahir dari
membaca beberapa frame saja per video. Yang diambil dari contoh tetap tata bahasa
formatnya (bingkai, tempo, jenis gerak), bukan footage atau urutan koreografinya.

## Batas yang tidak ditawar

- **Audio selalu dari pengguna.** Skill ini tidak memilih, mencari, mengunduh,
  atau membuat lagu, dan tidak mengambil suara dari video orang lain atas
  inisiatif sendiri. Pengguna yang tahu lagu mana yang boleh ia pakai dan yang
  sedang ramai di pasarnya. Tanpa file audio dari pengguna, video tidak dirender.
- **Gerakan ditulis, bukan disalin.** Jangan memakai video joget orang lain sebagai
  `video_references`, dan jangan menyalin urutan koreografi satu video tertentu.
  Yang diambil dari format ini hanya kosakata gerak umumnya. Kalau file audio
  dari pengguna berupa klip video, yang dipakai hanya suaranya; gambarnya tidak
  pernah menjadi referensi gerak.
- **Penolakan hak cipta tidak diakali.** Bila job berstatus `ip_detected` atau
  errornya menyebut hak cipta, kredit dikembalikan otomatis. Jangan mencoba lagi
  dengan lagu yang sama, dan jangan mengubah nada, tempo, atau potongannya supaya
  lolos. Katakan ke pengguna dan minta mereka menyiapkan audio lain.
- **Karakter dewasa, konten untuk penonton umum.** Gerakan ringan dan sopan, tanpa
  gaya yang menonjolkan tubuh.
- **Label AI saat posting.** Lihat `references/posting.md`.

## Alur

### 1. Kumpulkan bahan

Dari `karakter/daftar-aset.md` di folder proyek: job ID wajah dan job ID look
terpilih tiap karakter. Dari pengguna: **satu file audio per video** (di folder
`audio/` proyek atau dilampirkan di chat) dan, kalau ada, gambaran lokasi. Kalau look belum dipilih, kembali ke `ootd-outfit`; jangan
memilihkan diam-diam.

Kalau catatan itu tidak ada (misalnya chat baru tanpa folder), minta pengguna
melampirkan `daftar-aset.md` atau mengunggah gambar wajah dan gambar look-nya; ID
media hasil unggahan dipakai sebagai referensi persis seperti job ID. Wajah
referensi harus karakter rekaan milik pengguna: kalau gambarnya tampak seperti
foto orang sungguhan, tanyakan asalnya, dan jangan lanjut bila itu orang lain,
figur publik, atau anak.

Kalau audionya belum ada, minta ke pengguna dan jelaskan yang dibutuhkan:

- File audio atau video (mp3, m4a, wav, mp4), satu per video, diberi nama yang
  menunjukkan untuk karakter mana.
- Paling pendek sepanjang videonya (15 detik). Lebih enak lagi kalau sudah
  dipotong tepat di bagian yang mau dipakai; kalau lebih panjang, tanyakan mau
  mulai dari detik berapa, atau pakai dari awal dan sebutkan itu.
- Lagu yang memang boleh ia pakai untuk konten promosi (lihat
  `references/posting.md`).

Sambil menunggu audio, frame pembuka (langkah 3) boleh dikerjakan dulu karena tidak
bergantung pada lagu. Prompt video dan render menunggu audionya.

Konektor Higgsfield punya workflow video bawaan (misalnya try-on UGC) yang
berbentuk monolog dengan beberapa potongan. Bentuk itu tidak cocok untuk joget
satu take, jadi skill ini memakai generasi langsung.

### 2. Baca audio dari pengguna

Audionya sudah disiapkan pengguna; tugas di sini hanya membacanya dan
menyesuaikan panjangnya dengan video.

```bash
python3 scripts/prepare_audio.py <file-dari-pengguna> audio/potongan/<nama>_15s.mp3 --start 0 --duration 15
```

Jalankan dari folder proyek, dengan path skrip dari folder skill ini. Skrip
mengambil 15 detik mulai dari `--start` (MP3 192 kbps), mencetak SHA-256 hasilnya,
dan memperkirakan tempo. SHA-256 itu hanya untuk mencocokkan file yang sama persis
dengan salinannya yang terunggah; potongan yang dibuat ulang di mesin lain punya
SHA berbeda walau isinya sama.
File asli pengguna tidak diubah. Kalau file pengguna sudah tepat 15 detik,
hasilnya sama panjang dan skrip tetap berguna untuk tempo. Titik mulai adalah pilihan pengguna: jangan menggesernya
sendiri, kecuali mereka menyerahkannya, dan kalau begitu katakan detik berapa yang
dipakai.

Tempo itu perkiraan dari analisa ketukan: untuk satu lagu bisa keluar dua kandidat
yang sama masuk akalnya (misalnya 82 dan 123, atau 69 dan 138). `tempo_bpm` adalah
pilihan skrip: kandidat terkuat, atau kandidat yang hampir sama kuat tetapi berada
di rentang 80 sampai 160 BPM, rentang ketukan badan untuk lagu joget. Sebutkan ke
pengguna bahwa itu perkiraan, dan kalau mereka tahu tempo lagunya, pakai angka
mereka.

Audio harus ada di Higgsfield sebelum render. Kalau lingkungan kerja bisa
menjangkau host unggahnya: `media_upload`, PUT file ke URL yang diberikan, lalu
`media_confirm`. Kalau tidak, pengguna mengunggahnya sendiri lewat
`media_upload_widget`, yang dipanggil sebagai satu-satunya alat di giliran itu.
Widget itu menerima **satu audio per widget**, jadi tiga lagu berarti tiga widget.
Catat ID media tiap audio di `video/rencana-video.md`. Audio yang sudah pernah
diunggah dan ID medianya tercatat di sana tidak perlu diunggah ulang.

### 3. Frame pembuka

Satu gambar diam per video dengan `gpt_image_2_6` (9:16, `resolution` 2k,
`quality` high, `use_case` `ugc`). Referensi berurutan dengan role
`image_references`: **gambar look, gambar wajah**, dan bila ada, frame lama di
lokasi yang sama sebagai referensi ketiga. Templat dan contoh lokasi ada di
`references/prompts.md`.

Kenapa gambar diam dulu: frame pembuka menentukan bingkai, lokasi, outfit, dan
wajah untuk seluruh video. Memperbaikinya di sini 2 kredit; memperbaikinya setelah
video jadi 105 kredit atau lebih.

Periksa tiap frame sebelum lanjut:

- Bingkai setengah paha ke atas, kepala utuh dengan sedikit ruang di atasnya.
  Untuk dress atau bawahan panjang, bingkai cenderung melebar sampai seluruh
  pakaian terlihat; catatan pakaian panjang di `references/prompts.md`
  menjelaskan cara menulisnya.
- Wajah cocok dengan gambar wajah karakter (bandingkan dari dekat).
- Outfit sama dengan look: jenis, warna, panjang, motif. Tanpa tas.
- Sudah di tengah gerakan: satu tangan melambai, satu di pinggang, senyum terbuka.
- Dua lengan, dua tangan, jari wajar. Satu orang, tanpa cermin, tanpa teks.

### 4. Tulis prompt video

Susunan dan tiga prompt yang sudah teruji ada di `references/prompts.md`. Baca
sebelum menulis. Intinya:

- Lima bagian: `Style & Mood`, `Narrative Summary`, `Dynamic Description`, `Audio`,
  `Avoid`.
- `Dynamic Description` dibuka dengan kalimat pengunci (perempuan, outfit, bingkai,
  dan tempat yang sama sepanjang klip; tetap di tempat), lalu enam ketukan waktu
  untuk 15 detik: 0-2, 2-5, 5-8, 8-11, 11-14, 14-15. Tiap ketukan berisi dua atau
  tiga gerak tangan yang konkret.
- Sesuaikan kepadatan gerak dengan tempo: sekitar 80 BPM mengalun dan sedikit
  gerak, sekitar 100 BPM memantul, 130 BPM ke atas kecil, cepat, dan imut.
- Tulis tempo di bagian `Audio` ("at about 97 beats per minute").
- Bagian `Avoid` memuat larangan memamerkan baju. Jangan dipangkas; itulah yang
  menjaga video tetap terasa joget.
- Beri tiap karakter rangkaian gerak sendiri. Tiga karakter dengan koreografi yang
  sama terlihat seperti satu templat.

### 5. Penawaran, lalu satu sampel dulu

Parameter (`generate_video_batch`, atau `generate_video` untuk satu video):

| Parameter | Nilai |
| --- | --- |
| `model` | `seedance_2_6` |
| `mode` | `omni_reference` |
| `aspect_ratio` | `9:16` |
| `duration` | `15` |
| `resolution` | `720p` untuk sampel |
| `generate_audio` | `true` |
| `medias` | `start_image`: frame pembuka. `image_references`: gambar wajah. `audio_references`: potongan lagu |

Baca dulu `models_explore` (action `get`, model `seedance_2_6`) karena parameter
bisa berubah, lalu minta penawaran dengan `estimate_video_cost` dan sebutkan
totalnya ke pengguna sebelum render.

Kalau ada beberapa karakter dan resepnya belum pernah disetujui pengguna, render
**satu video 720p** dulu, tunjukkan, dan tunggu pendapatnya. Satu sampel yang
salah arah berharga 105 kredit; tiga video 4K yang salah arah berharga 1.260.
Setelah arahnya disetujui, sisanya boleh langsung di resolusi akhir.

### 6. Tunggu dan tangani hasil

Render 15 detik memakan sekitar 4 sampai 7 menit. Pantau dengan `jobs_wait`
(batas waktu pendek, diulang). Konektor tidak menyediakan pembatalan untuk job
video yang sudah dikirim, jadi pastikan parameter benar sebelum mengirim.

- Selesai: lanjut ke pemeriksaan.
- `ip_detected` atau error hak cipta: lihat Batas. Video lain di batch yang sama
  tidak terpengaruh.
- `nsfw` (ditandai sistem keamanan): jangan mengakali penandaannya. Periksa bahwa
  frame pembuka dan prompt memang sopan dan jelas berpakaian, perbaiki bila
  perlu, kirim ulang satu kali, lalu laporkan. Pada gambar, job yang ditandai
  tidak dikenai biaya; untuk video belum pernah teramati, jadi cek saldonya.
- Gagal karena sebab lain: baca errornya, perbaiki penyebabnya, baru kirim ulang.

### 7. Periksa sebelum menunjukkan

Buat lembar frame dan lihat sendiri:

```bash
python3 scripts/frame_sheet.py video.mp4 lembar.jpg --count 18
python3 scripts/frame_sheet.py video.mp4 wajah.jpg --top 0.5 --times 1,5,9,13 --cols 4 --width 480
```

Kalau file tidak bisa diunduh ke lingkungan kerja tetapi ada alat browser,
`scripts/browser_frames.js` membuat lembar yang sama di halaman browser untuk
di-screenshot. Ukurannya menyesuaikan jendela. Panggil lagi dengan enam frame,
tiga kolom, dan bagian atas 0,6 untuk melihat wajah dan tangan dari dekat. Di
browser berbasis Chromium hasilnya juga menyebut ada tidaknya trek suara.

Yang dicek:

- Bingkai tetap setengah paha ke atas; kepala tidak pernah keluar bingkai.
- Tetap di tempat; tidak berjalan, tidak berputar, tidak menyentuh baju.
- Bergerak sejak frame pertama sampai terakhir; berakhir condong ke kamera.
- Wajah, rambut, outfit, motif, dan lokasi sama dari awal sampai akhir.
- Tangan: dua, jari wajar di frame yang tangannya dekat kamera.
- Ukuran, durasi, dan trek suara sesuai permintaan (dari keluaran skrip).

Soal suara, jujurlah tentang apa yang diperiksa. Lembar frame tidak membuktikan
apa pun tentang musik. Yang pernah terukur: suara di video bertempo sama dengan
lagu acuan tetapi bukan salinan rekamannya (korelasi pola ketukan 0,27 sampai
0,36), artinya Seedance memainkan ulang musiknya. Minta pengguna mendengarkan
sendiri, dan lihat catatan musik di `references/posting.md`.

Cacat yang pernah muncul, supaya tahu apa yang dicari: kaus di balik cardigan
berubah bentuk saat cardigannya dibuka, dan kepala keluar bingkai saat karakter
mendekat ke kamera. Keduanya datang dari aksi yang kini dilarang di `Avoid`.

### 8. Resolusi akhir

Dua jalan ke 4K, dan bedanya penting:

| Jalan | Biaya 15 detik | Gerakan |
| --- | --- | --- |
| `upscale_video` dari versi 720p yang disetujui | sekitar 12 kredit | Persis sama dengan yang disetujui |
| Render ulang Seedance di `4k` | 420 kredit | Hasil baru; gerakan tidak identik |

Untuk video yang sudah disetujui pengguna, pakai upscale: yang mereka setujui
adalah gerakan itu, dan render ulang menggantinya. Parameter yang teruji:
`provider` `bytedance`, `preset` `aigc`, `fps` 24, `resolution` `4k`, ditambah
`width` dan `height` video sumber (720 dan 1280). Alat ini tidak punya penawaran
biaya di muka. Setelah selesai, bandingkan beberapa frame pada waktu yang sama
dengan versi 720p: pose harus identik dan wajah tidak berubah.

Render langsung di 4K masuk akal untuk video yang belum punya versi 720p dan
arahnya sudah disetujui lewat sampel karakter lain. Kalau permintaan resolusinya
bisa dibaca dua cara ("gas semua ke 4K" saat satu video sudah disetujui), tanyakan
sekali: upscale yang disetujui, atau render ulang.

### 9. Catat dan serahkan

Tulis `video/rencana-video.md` di folder proyek: pasangan karakter, look, audio,
lokasi; ID media dan job; prompt yang dipakai; hasil pemeriksaan; kredit. Tambahkan
video ke `karakter/daftar-aset.md`. Kalau tidak ada folder yang terhubung, tulis
di direktori kerja dan kirim kedua file itu ke pengguna.

Tampilkan hasil dengan `show_generation_by_ids`. Kalau file tidak bisa diunduh ke
folder pengguna, beri link dan skrip unduh, dan katakan itu apa adanya.

Tutup dengan: video mana yang jadi, apa yang lolos pemeriksaan, apa yang belum
diperiksa (biasanya suara), kredit terpakai, dan yang perlu dilakukan sebelum
posting.

## Biaya yang pernah teramati

Desember 2026, Seedance 2.6, 9:16, 15 detik, `omni_reference`: 720p 105 kredit,
1080p 240 kredit, 4K 420 kredit (7, 16, dan 28 kredit per detik). Frame pembuka 2
kredit. Upscale 720p ke 4K 12,06 kredit. Satu video dengan sampel 720p dan upscale
sekitar 120 kredit; render langsung 4K sekitar 420. Selalu minta penawaran terbaru.

## Referensi

- `references/prompts.md`: templat frame pembuka, contoh lokasi, susunan prompt
  video, tiga prompt teruji, dan kosakata gerak. Baca sebelum langkah 3 dan 4.
- `references/posting.md`: label AI, musik, akurasi produk, dan link produk
  sebelum video diterbitkan. Baca sebelum serah terima.
- `scripts/prepare_audio.py`, `scripts/frame_sheet.py`, `scripts/browser_frames.js`.
