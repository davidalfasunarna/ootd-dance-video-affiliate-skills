# Cara riset outfit terlaris

Isi:

1. Pernyataan marketplace
2. Minat cari per provinsi (Google Trends)
3. Perkiraan per jenis produk
4. Deskripsi gaya dari kreator
5. Contoh temuan: Indonesia, Desember 2026
6. Kalimat jujur untuk batas riset

## 1. Pernyataan marketplace

Marketplace besar rutin merilis tren belanja lewat siaran pers, sering dikutip
media nasional dan daerah. Satu atau dua pencarian
yang sempit per pasar sudah cukup; hasil pencarian yang lebar hanya memenuhi
konteks. Cari dengan pola:

- `[marketplace] produk fesyen terlaris [provinsi] [tahun]`
- `[marketplace] tren belanja [provinsi]`
- `[marketplace] [momen promo, misalnya 12.12] fesyen terlaris`
- `Hari Batik [tahun] [marketplace] tren`

Yang dicatat dari tiap artikel: cakupan (nasional atau provinsi), periode
pembanding, apakah angkanya kenaikan atau peringkat, dan tanggal artikel. Buka
artikelnya, jangan hanya mengandalkan cuplikan hasil pencarian; cuplikan sering
memotong cakupan dan periode.

Cara membacanya: "naik 3 kali" berarti pertumbuhan dari basis yang tidak
disebutkan, bukan "paling banyak terjual". Tulis apa adanya.

## 2. Minat cari per provinsi (Google Trends)

Google Trends bisa membandingkan lima kata sekaligus dan memecahnya per provinsi.
Itu sinyal permintaan per wilayah yang paling segar yang tersedia gratis.

Langkah:

1. Buka `https://trends.google.com/trends/explore?date=today%2012-m&geo=ID&q=kata1,kata2,kata3,kata4,kata5&hl=id`.
   Kalau permintaan pertama dibalas "429 Too Many Requests", buka dulu halaman
   depan Google Trends lalu muat ulang alamat itu satu kali. Kalau masih ditolak,
   berhenti dan katakan ke pengguna; jangan mencari jalan memutar.
2. Ambil porsi per provinsi. Angkanya tidak ada di teks halaman: widget peta
   perbandingan per subwilayah hanya menampilkan legenda, dan angkanya baru muncul
   saat kursor diarahkan ke peta. Cara yang andal: tunggu sekitar lima detik
   sampai halaman termuat, lalu jalankan `scripts/trends_shares.js` lewat alat
   JavaScript browser. Skrip itu meminta ulang data yang dipakai halaman itu
   sendiri dan mengembalikan tabel semua provinsi; porsi kelima kata di tiap
   provinsi berjumlah sekitar 100. Tombol unduh di widget memberi CSV yang sama,
   tetapi mengunduh file biasanya butuh izin pengguna.
3. Rata-rata nasional tiap kata dan daftar kueri yang sedang naik per kata ada
   di teks halaman (baris "Rata-rata" di bawah grafik, dan bagian kueri terkait).
   Kueri yang naik sering memberi kata kunci produk yang lebih tajam, misalnya
   "kulot rayon" atau "celana kulot linen".

Nama widget dan labelnya berubah-ubah menurut bahasa dan versi halaman, jadi
jangan mencari teks label tertentu. Lapis ini butuh alat browser; tanpa itu,
lewati dan catat di batas riset bahwa minat cari per provinsi tidak diperiksa.

Cara menyusun perbandingan:

- Maksimal lima kata. Untuk lebih dari lima, buat beberapa perbandingan dengan satu
  kata jangkar yang sama.
- Jangan campur satu kata raksasa dengan kata kecil. Satu kata yang jauh lebih
  besar menekan yang lain ke angka 0 sampai 6 dan pembedanya hilang. Pisahkan ke
  perbandingan sendiri.
- Pakai kata yang diketik pembeli ("kulot", "cardigan rajut", "celana cutbray"),
  bukan istilah editorial.

Cara membacanya: bandingkan porsi sebuah kata antar provinsi. Kata dengan porsi 12%
di provinsi A dan 4% di provinsi B berarti relatif tiga kali lebih dicari di A di
dalam kelompok kata itu. Itu minat cari di Google, bukan penjualan, dan kata umum
seperti "cardigan" atau "one set" mencakup banyak niat.

## 3. Perkiraan per jenis produk

Alat pemantau listing marketplace (berbayar maupun gratis) menampilkan per kata
kunci: jumlah listing yang dipantau, harga median, perkiraan unit terjual, dan
porsi asal penjual. Gunanya tiga:

- Urutan kasar jenis produk menurut volume.
- Kisaran harga yang realistis.
- Sentra penjual per jenis produk.

Selalu tulis bahwa ini perkiraan pihak ketiga, kumulatif pada listing yang
dipantau, dan bahwa lokasi adalah asal penjual. Kalau alatnya tidak menjelaskan
rumusnya, tulis itu juga.

## 4. Deskripsi gaya dari kreator

Untuk kawasan atau komunitas yang tidak punya data (misalnya satu kawasan
perumahan), cari unggahan kreator yang menjelaskan gayanya ("outfit ala ...",
"how to dress like ..."). Catat ciri yang berulang di beberapa unggahan berbeda:
kombinasi pakaian, palet warna, aksesori. Satu unggahan bukan pola.

Tulis sebagai deskripsi gaya, bukan data, dan hindari menempelkannya ke suku atau
kelas sosial. Istilahnya sendiri sering berupa label media sosial.

## 5. Contoh temuan: Indonesia, Desember 2026

Contoh ini memperlihatkan bentuk hasil yang diharapkan. Angkanya potret satu
waktu; ulangi risetnya untuk pemakaian nyata.

Pernyataan marketplace:

- TikTok Shop by Tokopedia, sepanjang 2025: fesyen wanita terlaris adalah blus dan
  kemeja, set pakaian wanita, celana, gaun kasual, jeans.
- ShopTokopedia, Januari 2025: fesyen perempuan terlaris T-shirt, celana flare
  (cutbray), cardigan rajut.
- Jawa Barat, semester I 2024: kenaikan tertinggi termasuk fesyen muslim perempuan
  dan atasan perempuan; blus dan kemeja naik lebih dari tiga kali.
- Jawa Tengah, kuartal IV 2024: kenaikan tertinggi jeans, blouse dan outerwear,
  hijab, baju tidur, sandal dan sepatu; atasan batik dan kain batik naik hampir
  empat kali.

Minat cari, porsi per provinsi dalam tiga perbandingan lima kata (12 bulan):

| Kata | DKI Jakarta | Jawa Barat | Jawa Tengah |
| --- | --- | --- | --- |
| gamis (perbandingan 1) | 65% | 75% | 83% |
| kulot (perbandingan 1) | 13% | 12% | 10% |
| crop top (perbandingan 1) | 12% | 7% | 4% |
| blouse (perbandingan 2) | 13% | 9% | 6% |
| tunik (perbandingan 2) | 5% | 12% | 13% |
| batik wanita (perbandingan 2) | 3% | 3% | 5% |
| cardigan (perbandingan 3) | 54% | 50% | 45% |
| one set (perbandingan 3) | 22% | 21% | 19% |
| celana cutbray (perbandingan 3) | 5% | 9% | 14% |

Perkiraan Shopee per jenis produk (harga median; perkiraan terjual; asal penjual
terbesar):

| Jenis produk | Harga median | Perkiraan terjual | Asal penjual terbesar |
| --- | --- | --- | --- |
| Kemeja wanita oversize | Rp90 ribu | 2,8 juta+ | Jakarta Barat, Pekalongan |
| Crop top wanita | Rp39 ribu | 2,5 juta+ | Jakarta Barat 50% |
| Blouse lengan panjang | Rp79 ribu | 2,1 juta+ | Pekalongan 30% |
| Cardigan panjang | Rp58 ribu | 1,7 juta+ | Bandung 39% |
| One set batik | Rp97 ribu | 1,6 juta+ | Pekalongan 72% |
| Celana jeans wanita | Rp101 ribu | 1,5 juta+ | Pekalongan 58% |
| Celana kulot | Rp39 ribu | 1,3 juta+ | Cirebon 51% |
| One set rajut | Rp129 ribu | 609 ribu+ | Bandung 33% |
| Kebaya modern | Rp118 ribu | 584 ribu+ | Jakarta Barat, Tasikmalaya |

Pola yang terbaca:

- Jakarta dan Tangerang kuat di crop top, one set, dan mini dress.
- Bandung kuat di rajut (cardigan, sweater, one set rajut); Cirebon di kulot.
- Pekalongan kuat di set batik, blus, jeans, dan celana wide leg.
- Harga median hampir semuanya di bawah Rp130 ribu.
- Busana muslim (gamis, hijab) adalah kategori terbesar di Jawa Barat dan Jawa
  Tengah. Kalau konsep video tidak memakainya, yang dimainkan adalah lapis kedua,
  dan pengguna perlu tahu itu.

Contoh kedua, pasar yang lain bentuknya: Bali, dua perbandingan (12 bulan sampai
20 Desember 2026).

| Kata | Bali | DKI Jakarta | Jawa Barat | Jawa Tengah | Jawa Timur |
| --- | --- | --- | --- | --- | --- |
| daster (perbandingan A) | 28% | 23% | 32% | 38% | 42% |
| kulot (A) | 16% | 12% | 17% | 21% | 19% |
| crop top (A) | 15% | 12% | 10% | 8% | 8% |
| cardigan (A) | 24% | 38% | 29% | 23% | 22% |
| one set (A) | 17% | 15% | 12% | 10% | 9% |
| dress bali (perbandingan B) | 54% | 4% | 2% | 1% | 2% |
| long dress (B) | 25% | 56% | 57% | 57% | 55% |
| mini dress (B) | 18% | 32% | 31% | 30% | 32% |

Yang terbaca: di Bali porsi crop top dan one set paling tinggi di antara provinsi
ini dan cardigan lebih rendah daripada di Jakarta; "dress bali" mendominasi
kelompok dress di Bali dan hampir tidak dicari di tempat lain. Ditambah satu
artikel tentang penjual pakaian rayon di Bali, itu cukup untuk empat look: crop
top dengan kulot rayon bermotif, one set linen, dress rayon bermotif, dan outer
kimono endek (yang terakhir hanya berdasar deskripsi produk lokal, dan ditulis
begitu). "dress bali" adalah kata umum yang mencakup banyak niat, jadi dicatat
sebagai minat cari, bukan bukti penjualan.

Sumber contoh (untuk ditelusuri, bukan untuk dikutip mentah):

- https://wartaekonomi.co.id/read596688/tiktok-shop-by-tokopedia-perkuat-ekosistem-fesyen-nasional-lewat-fashion-playground
- https://harianjatim.net/tokopedia-dan-shoptokopedia-bagikan-tren-belanja-online/
- https://www.radarbandung.id/2024/08/19/kisah-brand-lokal-jabar-sukses-raup-ratusan-juta-rupiah-berkat-tokopedia-dan-shoptokopedia/
- https://ekonomi.espos.id/jelang-hut-kota-solo-tokopedia-dan-shoptokopedia-rekomendasikan-brand-lokal-2060757
- https://larisid.com/riset/

## 6. Kalimat jujur untuk batas riset

Pakai dan sesuaikan:

- "Tidak ada data penjualan publik untuk kawasan ini; dasarnya deskripsi gaya dari
  kreator dan data provinsinya."
- "Angka provinsi adalah kenaikan transaksi dari siaran pers [tahun], bukan
  peringkat volume."
- "Google Trends mengukur minat cari, bukan pembelian, dan angkanya relatif di
  dalam tiap perbandingan."
- "Perkiraan terjual berasal dari alat pihak ketiga; lokasi adalah asal penjual."
- "Pratinjau look menggambarkan jenis produk, bukan produk nyata."
