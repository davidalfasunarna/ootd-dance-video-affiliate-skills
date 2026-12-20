---
name: ootd-character
description: "Membuat karakter model fashion AI yang orisinal dan konsisten lewat konektor Higgsfield: kandidat wajah bernomor, pilihan pengguna, dan lembar karakter tiga panel bila diminta; gambar wajah terpilih dipakai ulang di semua gambar dan video. Pakai skill ini setiap kali pengguna ingin membuat karakter, model, persona, atau influencer AI untuk akun OOTD, afiliasi fashion, atau konten joget; meminta \"kandidat wajah\", \"buat cewek AI\", \"virtual model\", atau wajah yang sama di banyak konten; juga ketika mereka baru mau memulai akun model AI dan belum punya karakter. English: create a consistent original AI fashion character, AI influencer face options, and a character sheet for OOTD / affiliate dance videos."
---

# OOTD character

Skill pertama dari tiga (karakter, outfit, video). Hasilnya satu atau beberapa
karakter orisinal: **gambar wajah** terpilih dan, bila diminta, **lembar
karakter**. Job ID gambar wajah adalah identitas karakter; skill outfit dan video
memakainya sebagai referensi di setiap generasi, jadi jangan lanjut sebelum
pengguna memilih.

Semua generasi berjalan lewat konektor Higgsfield. Kalau konektornya tidak ada di
sesi, katakan itu dan berhenti; jangan mengganti dengan alat gambar lain, karena
job ID Higgsfield dibutuhkan langkah berikutnya.

## Batas yang tidak ditawar

- Karakter adalah orang rekaan dan dewasa (tulis usia 21 tahun ke atas di prompt).
  Jangan membuat karakter dari foto orang nyata, figur publik, atau anak di bawah
  umur, dan jangan meniru karakter akun lain. Alasannya sederhana: akun ini akan
  dipakai berjualan, dan wajah orang nyata tanpa izin adalah masalah hukum dan etika.
- Fashion untuk penonton umum. Proporsi badan ditulis wajar ("natural, unemphasised
  proportions"), tanpa gaya yang menonjolkan tubuh.
- Sejak awal ingatkan sekali bahwa konten AI realistis perlu diberi label AI saat
  diposting. Rinciannya ada di skill video.

## Alur

### 1. Tanyakan yang belum jelas saja

Yang dibutuhkan: berapa karakter, dan untuk tiap karakter gambaran singkatnya
(asal atau tipe wajah, rentang usia, warna kulit, rambut, kesan). Kalau pengguna
sudah menyebut tipe ("Chindo, Sunda, Jawa"), jangan tanya ulang; isi sisanya
dengan variasi yang wajar dan sebutkan apa yang kamu pilih.

### 2. Cek alat dan biaya

- `get_preferences`: kalau ada `working_folder`, hasil otomatis masuk ke sana.
  Jangan membuat proyek baru kecuali diminta.
- `get_memory` sekali sebelum generasi pertama.
- `models_explore` (action `get`) untuk model yang dipakai, karena nama model dan
  parameternya berubah dari waktu ke waktu.
- Minta penawaran dengan `estimate_image_cost` dan sebutkan totalnya sebelum
  generasi. Angka yang pernah teramati ada di bagian Biaya, tetapi penawaran
  terbaru yang berlaku.

### 3. Kandidat wajah

Buat **tiga kandidat per tipe** dengan `generate_image_batch` (model `soul_2`,
`aspect_ratio` 3:4, `quality` 2k, `use_case` `portrait_fashion`, tanpa gambar
referensi). Templat dan slotnya ada di `references/prompts.md`. Beri tiap kandidat
nomor urut yang stabil, karena pengguna akan memilih dengan nomor.

Variasikan antar kandidat: usia (22 sampai 27), warna kulit, panjang dan tekstur
rambut, dan baris ekspresi (glamor atau manis). Tiga kandidat yang nyaris kembar
tidak memberi pilihan.

Pelajaran soal kata asal:

- Tiga kandidat pernah meleset dari wajah Indonesia; ketiganya memakai bentuk
  "Sundanese Indonesian" atau "Javanese Indonesian", dua di antaranya dengan
  "olive skin". Versi perbaikannya memakai "Indonesian of Sundanese descent" atau
  "Indonesian of Javanese descent" dengan kata kulit sederhana, dan hasilnya lebih
  dekat. Bentuk pertama tidak selalu gagal (dua wajah yang akhirnya dipilih
  memakainya), jadi mulai dari mana saja dan pindah ke bentuk kedua bila meleset.
- Untuk asal yang jarang dikenali model, "Indonesian of ... descent" saja belum
  cukup: tiga kandidat "Indonesian of Balinese descent" semuanya condong ke wajah
  Asia Selatan. Menambahkan jangkar kawasan ("Southeast Asian woman, Indonesian of
  Balinese descent") mengembalikan dua dari tiga. Pakai jangkar itu sejak awal
  untuk asal di luar tiga yang sudah teruji (Jawa, Sunda, Tionghoa-Indonesia).
- Hindari "olive skin". Tulis warna kulit dengan kata sederhana: fair, light
  brown, lightly tanned, tan.
- Perbedaan antar tipe sebagian besar datang dari warna kulit dan rambut yang kamu
  tulis, bukan dari kata asalnya. Katakan itu ke pengguna dengan jujur; model tidak
  "tahu" wajah suatu suku, dan menyederhanakannya menjadi stereotip itu keliru.

### 4. Periksa sebelum menampilkan

Lihat sendiri tiap gambar (bukan hanya status job). Yang dicek: satu orang, kepala
dan rambut utuh, latar putih polos, wajah terlihat dewasa, dan cocok dengan
gambaran yang diminta. Kandidat yang meleset dibuat ulang **satu kali** dengan
kata asal atau warna kulit yang diperbaiki; kalau masih meleset, tampilkan dan
katakan apa adanya.

Kalau sebuah kandidat kembali dengan status `nsfw` (ditandai sistem keamanan),
job itu tidak dikenai biaya. Jangan mencoba mengakali penandaannya. Periksa
promptnya: potret ini seharusnya berpakaian sopan dan jelas, jadi pastikan kalimat
pakaiannya eksplisit (templat memakai kaus putih berleher bulat), lalu buat ulang
satu kali. Kalau ditandai lagi, lewati kandidat itu dan katakan ke pengguna.

Tampilkan semua kandidat dalam satu galeri (`show_generation_by_ids`) berurutan
nomornya, lalu minta pengguna memilih satu per tipe.

### 5. Lembar karakter (opsional)

Skill outfit dan video hanya memakai gambar wajah. Lembar karakter adalah catatan
penampilan (badan dari depan, tampak belakang, potret dekat) yang berguna saat
butuh tampak belakang atau saat memakai workflow Higgsfield lain yang meminta
lembar karakter. Tawarkan; kalau pengguna hanya ingin cepat sampai ke video,
lewati dan katakan itu.

Lembar karakter adalah wilayah workflow `/character-sheet` milik Higgsfield
(`get_preset_instructions`), rute Realism: wajah, flat-lay outfit, lalu lembar
tiga panel. Workflow itu panjang dan meminta beberapa teks penulis prompt dimuat.
Dua jalan:

- **Outfit dasar kaus putih, jeans, sneakers** (yang disarankan, karena atasan
  akan diganti produk di tiap video): pakai langsung dua prompt di
  `references/prompts.md`. Keduanya keluaran workflow itu untuk outfit ini dan
  sudah dipakai untuk empat karakter. Flat-lay dengan `seedream_5_5` (3:4,
  `resolution` 2k, `use_case` `product`); satu flat-lay boleh dipakai untuk semua
  karakter. Lembar dengan `gpt_image_2_6` (16:9, `resolution` 2k, `quality` high,
  `use_case` `characters`), media berurutan dengan role `image_references`:
  **wajah, lalu flat-lay**.
- **Outfit dasar lain, gaya selain foto realistis, atau look dalam bentuk
  lembar**: muat workflow-nya dan ikuti, dengan wajah terpilih sebagai wajah yang
  sudah disetujui.

Aturan satu wajah: lembar seharusnya hanya menampilkan wajah di panel kanan,
tetapi panel kiri hampir selalu ikut menampilkan wajah kecil. Buat ulang paling
banyak satu kali; kalau wajah kecil itu cocok dengan wajah utama, pakai saja dan
catat. Jangan menghabiskan kredit mengejar ini.

### 6. Catat untuk skill berikutnya

Tulis ke folder proyek pengguna (lihat Konvensi proyek):

- `karakter/daftar-aset.md`: tiap aset dengan label, job ID, link, model, kredit,
  dan catatan mutu. Tandai mana yang terpilih, dan untuk tiap karakter terpilih
  tulis frasa SIAPA dan RAMBUT-nya (lihat `references/prompts.md`), karena frasa
  yang sama dipakai lagi di prompt look dan frame pembuka.
- `karakter/prompt-karakter.md`: prompt yang benar-benar dipakai, supaya bisa
  diulang.

Job ID bisa langsung dipakai sebagai nilai `medias` di generasi berikutnya, jadi
gambar tidak perlu diunggah ulang. Itu sebabnya job ID harus tercatat rapi.

Kalau jaringan sesi tidak bisa mengunduh dari host file Higgsfield, jangan
berputar-putar: tulis link dan sebuah skrip unduh (`curl` per file ke nama file
tujuan) ke folder proyek, lalu katakan bahwa pengguna bisa menjalankannya sendiri
atau mengizinkan host itu di pengaturan jaringannya.

### 7. Serah terima

Tutup dengan ringkas: karakter mana yang jadi, di mana catatannya, berapa kredit
terpakai, dan langkah berikutnya (skill `ootd-outfit`). Kalau ada lebih dari satu
karakter, tanyakan satu hal saja bila belum jelas: apakah semuanya akan menjadi
persona sendiri-sendiri, atau satu dulu untuk uji coba. Biaya video berlipat
mengikuti jumlah karakter.

## Konvensi proyek

Ketiga skill memakai susunan folder yang sama supaya bisa saling melanjutkan:

```
<folder proyek>/
  karakter/daftar-aset.md      semua aset: job ID, link, biaya, catatan mutu
  karakter/prompt-karakter.md  prompt yang dipakai
  docs/riset-outfit.md         hasil skill ootd-outfit
  audio/                       file lagu dari pengguna
  audio/potongan/              potongan 15 detik
  video/rencana-video.md       pasangan karakter, look, audio, prompt, hasil
```

Kalau pengguna menghubungkan sebuah folder, tulis catatan di sana. Kalau tidak ada
folder yang terhubung, tulis di direktori kerja dengan susunan yang sama dan kirim
filenya ke pengguna di akhir, dengan pesan untuk melampirkannya lagi saat
melanjutkan di chat lain. Tanpa catatan itu, langkah berikutnya tidak tahu job ID
mana yang dipakai.

## Biaya yang pernah teramati

Desember 2026, satu gambar: Soul 2 (2k, 3:4) 0,12 kredit; Seedream 5.5 (2k) 1,5
kredit; GPT Image 2.6 (2k, high) 2 kredit. Tiga kandidat wajah dengan satu putaran
ulang menghabiskan kurang dari 1 kredit; flat-lay dan satu lembar karakter 3,5
kredit. Harga berubah; pakai angka ini hanya untuk memberi gambaran, lalu minta
penawaran.

## Referensi

- `references/prompts.md`: templat wajah, outfit dasar, dan lembar karakter beserta
  slot dan contoh isinya. Baca sebelum menulis prompt pertama.
