---
name: ootd-outfit
description: "Meriset outfit perempuan yang paling laku untuk pasar tertentu, menyusunnya menjadi daftar look per karakter, dan membuat pratinjau tiap karakter memakai look itu di Higgsfield. Pakai skill ini setiap kali pengguna bertanya outfit atau OOTD apa yang laku di suatu daerah atau segmen, ingin \"pasangkan outfit ke karakter\", butuh ide look untuk akun model AI atau afiliasi fashion, atau mau mengganti baju karakter yang sudah ada, juga bila mereka hanya bilang \"cariin baju yang cocok buat karakter ini\". English: research best-selling women's outfits by region, build a lookbook per AI character, and generate outfit previews for OOTD affiliate content."
---

# OOTD outfit

Skill kedua dari tiga. Masukannya karakter dari `ootd-character` (job ID wajah);
keluarannya **daftar look berbasis data** dan **gambar pratinjau** tiap karakter
memakai look itu. Pengguna memilih satu look per karakter untuk dibawa ke
`ootd-dance-video`.

Dua hal yang paling sering salah, jadi pegang dari awal:

1. **Jujur soal data.** Data penjualan publik hampir tidak pernah sampai tingkat
   kawasan atau kelurahan. Yang ada biasanya pernyataan marketplace per provinsi,
   minat cari per provinsi, dan perkiraan pihak ketiga. Katakan mana yang data
   penjualan, mana yang minat cari, mana yang perkiraan, dan mana yang hanya
   deskripsi gaya. Pengguna akan memakai ini untuk memutuskan produk apa yang
   dipromosikan.
2. **Pratinjau bukan produk.** Gambar look menggambarkan jenis produk. Untuk video
   yang menautkan barang, look harus dibuat ulang dari foto produk aslinya supaya
   baju di video sama dengan barang yang diterima pembeli.

## Bahan dan catatan

Job ID wajah tiap karakter ada di `karakter/daftar-aset.md`, di folder proyek atau
di file yang dilampirkan pengguna. Kalau catatan itu tidak ada, minta pengguna
mengunggah gambar wajah karakternya; ID media hasil unggahan dipakai sebagai
referensi persis seperti job ID.

Wajah referensi harus karakter rekaan milik pengguna. Kalau gambar yang diberikan
tampak seperti foto orang sungguhan, tanyakan asalnya, dan jangan lanjut bila itu
orang lain, figur publik, atau anak.

Kalau pengguna menghubungkan sebuah folder, tulis catatan di sana. Kalau tidak ada
folder yang terhubung, tulis di direktori kerja dengan susunan yang sama dan kirim
filenya ke pengguna di akhir, dengan pesan untuk melampirkannya lagi saat
melanjutkan di chat lain. Tanpa catatan itu, langkah berikutnya tidak tahu job ID
mana yang dipakai.

## Alur

### 1. Pahami pasar dan batasannya

Tanyakan hanya yang belum disebut: pasar atau daerah tiap karakter, marketplace
tujuan afiliasi, dan kategori yang tidak cocok dengan konsep video. Kalau pengguna
mengecualikan kategori (misalnya "hindari gamis, tidak sesuai konsep"), ikuti, dan
sebutkan sekali bila kategori itu ternyata yang terbesar di pasarnya. Itu
informasi yang perlu mereka tahu, bukan bantahan.

### 2. Riset berlapis

Kerjakan lapis demi lapis dan berhenti menambah lapis begitu polanya konsisten.
Cara kerja tiap lapis, kata kunci, dan cara membaca hasilnya ada di
`references/riset-pasar.md`.

| Lapis | Sumber | Menjawab | Kelemahan |
| --- | --- | --- | --- |
| Pernyataan marketplace | Siaran pers Tokopedia, TikTok Shop, Shopee yang dikutip media | Kategori dan produk dengan transaksi atau kenaikan tertinggi, kadang per provinsi | Sering berupa kenaikan, bukan volume; cepat basi |
| Minat cari per provinsi | Google Trends, perbandingan lima kata | Jenis pakaian mana yang relatif lebih dicari di provinsi A dibanding B | Minat cari bukan pembelian; angka relatif dalam satu perbandingan |
| Perkiraan per jenis produk | Alat pemantau listing marketplace | Harga median, perkiraan terjual, asal penjual | Perkiraan pihak ketiga; asal penjual bukan lokasi pembeli |
| Deskripsi gaya | Unggahan kreator | Ciri gaya suatu kawasan atau komunitas saat data tidak ada | Bukan data; mudah menjadi stereotip |

Cari dulu sebelum menyimpulkan, karena tren fashion berubah per musim dan
angka dari ingatan hampir pasti basi. Catat tanggal tiap sumber.

Pola yang sering paling tajam justru **asal penjual**: sentra produksi tertentu
menguasai jenis produk tertentu. Itu memberi karakter daerah sebuah cerita yang
masuk akal ("produk dari daerahnya sendiri") tanpa harus mengklaim tahu apa yang
dibeli warga daerah itu.

### 3. Susun daftar look

Untuk tiap karakter buat **empat look**, masing-masing satu baris:

| Kode | Look | Kata kunci produk | Dasar |
| --- | --- | --- | --- |
| C1 | One set rajut krem: crop top dan rok mini | one set rajut, one set wanita | Data atau deskripsi yang mendukung, satu kalimat |

Aturan menyusunnya:

- Beri kode pendek yang stabil (huruf karakter + nomor). Pengguna memilih dengan
  kode itu, dan kode yang sama dipakai sampai video.
- Tiap look harus bisa ditelusuri ke sebuah temuan. Kalau tidak ada dasarnya,
  jangan dimasukkan hanya karena terlihat bagus.
- Antar look dalam satu karakter berbeda bentuk dan warna, supaya feed tidak
  monoton.
- Kolom kata kunci berisi kata yang benar-benar dipakai pembeli di marketplace,
  karena pengguna akan memakainya untuk mencari produk nyata.
- Catat kisaran harga median per jenis produk. Itu patokan produk yang realistis
  untuk dipromosikan.

### 4. Pratinjau look

Satu gambar per look dengan `generate_image_batch`: model `gpt_image_2_6`, 9:16,
`resolution` 2k, `quality` high, **satu referensi: gambar wajah karakter**
(role `image_references`), `use_case` `portrait_fashion`. Seluruh badan di latar
studio abu-abu polos. Templat dan contoh kalimat outfit ada di
`references/prompts.md`.

Kenapa hanya wajah, bukan lembar karakter: lembar karakter membawa outfit dasar dan
tata letak tiga panel, dan keduanya suka bocor ke hasil. Rambut dan postur cukup
ditulis di prompt.

Minta penawaran dulu (`estimate_image_cost`) dan sebut totalnya. Dua belas
pratinjau pernah menghabiskan 24 kredit.

### 5. Periksa, tampilkan, minta pilihan

Lihat semua hasil dalam satu lembar berlabel kode. Yang dicek: seluruh badan masuk
bingkai, outfit sesuai kalimatnya (jenis, warna, panjang), satu orang, dan wajah
cocok dengan karakter. Bandingkan wajah dengan gambar wajah aslinya dari dekat,
bukan hanya dari gambar kecil.

Tampilkan dalam satu galeri berurutan kode, lalu minta pengguna memilih satu look
per karakter. Pilihan itulah yang dibawa ke video.

### 6. Tulis hasilnya

`docs/riset-outfit.md` di folder proyek, dengan urutan: ringkasan, data
marketplace (tabel dengan periode dan sumber), minat cari, perkiraan per jenis
produk, temuan per pasar, daftar look per karakter, batas riset, sumber berlink.
Tambahkan job ID dan link tiap pratinjau ke `karakter/daftar-aset.md`.

Bagian "batas riset" wajib ada dan spesifik: apa yang tidak ada datanya, umur
data, dan apa yang hanya perkiraan.

### 7. Sebelum video yang menjual

Jelaskan ke pengguna, singkat:

- Cari produk nyata dengan kata kunci di daftar look, lalu buat ulang look dari
  foto produknya supaya potongan, warna, dan motifnya sama dengan barang aslinya.
  Templatnya ada di `references/prompts.md`, bagian "Dari pratinjau ke produk
  nyata". Foto produk datang dari pengguna, dari halaman barang yang memang ia
  promosikan, dan diunggah ke Higgsfield seperti media lain (`media_upload`, atau
  widget unggah bila lingkungan kerja tidak bisa menjangkau host unggahnya).
- Tiap video butuh link produk yang bisa dilacak, bukan hanya link etalase.
- Cek pedoman konten AI marketplace yang dipakai. Saat skill ini ditulis
  (Desember 2026) halaman bantuan Shopee Singapura meminta konten AI di Shopee
  Video diberi label dan sesuai dengan produk aslinya; aturan seperti ini berubah
  dan bisa berbeda per negara, jadi cek yang terbaru.

## Yang perlu dihindari

- Menyimpulkan selera suatu suku atau agama dari nama daerah. Pegang data produk
  per wilayah; jangan menebak siapa pembelinya.
- Menjanjikan penonton datang dari daerah karakter. Platform menyebarkan video
  menurut minat penonton; pembagian per daerah berguna untuk persona dan kurasi
  produk, bukan jaminan sebaran.
- Outfit yang tidak pantas untuk penonton umum (pakaian dalam, transparan, gaya
  yang menonjolkan tubuh).

## Referensi

- `references/riset-pasar.md`: cara riset tiap lapis, cara membaca Google Trends
  per provinsi, dan dua contoh temuan Indonesia (Desember 2026) sebagai gambaran.
- `scripts/trends_shares.js`: mengambil porsi pencarian per provinsi dari halaman
  perbandingan Google Trends lewat alat browser.
- `references/prompts.md`: templat pratinjau look dan dua belas contoh kalimat
  outfit.
