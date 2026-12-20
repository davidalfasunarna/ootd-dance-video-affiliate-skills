# OOTD Dance Video Affiliate Skills

Tiga skill untuk Claude yang membuat konten afiliasi fashion dengan model AI:
sebuah karakter orisinal, outfit yang dipilih dari data penjualan, dan video joget
vertikal 15 detik yang dibuat dengan Seedance 2.6 di Higgsfield.

Skill ini bukan produk resmi Higgsfield maupun Anthropic. Isinya resep kerja yang
dicatat dari satu produksi nyata pada Desember 2026.

## Isi

| Urutan | Skill | Yang dikerjakan | Hasil |
| --- | --- | --- | --- |
| 1 | [`ootd-character`](skills/ootd-character/SKILL.md) | Kandidat wajah bernomor, pilihanmu, outfit dasar, lembar karakter | Gambar wajah dan lembar karakter yang dipakai ulang di semua konten |
| 2 | [`ootd-outfit`](skills/ootd-outfit/SKILL.md) | Riset outfit terlaris per pasar, daftar look per karakter, pratinjau look | Dokumen riset bersumber dan gambar karakter memakai tiap look |
| 3 | [`ootd-dance-video`](skills/ootd-dance-video/SKILL.md) | Frame pembuka, prompt koreografi, render Seedance 2.6, pemeriksaan frame, 4K | Video joget 9:16, 15 detik, satu take |

Tiap skill bisa dipakai sendiri, tetapi hasil skill sebelumnya menjadi masukan
skill berikutnya.

## Yang perlu kamu siapkan

- **Claude dengan konektor Higgsfield** yang sudah tersambung, dan kredit
  Higgsfield. Semua gambar dan video dibuat lewat konektor itu.
- **Audio sendiri.** Skill video tidak mencari atau membuat lagu. Siapkan satu
  file audio atau video per video (mp3, m4a, wav, mp4), paling pendek 15 detik,
  dari lagu yang boleh kamu pakai untuk konten promosi.
- **Produk nyata** untuk video yang menautkan barang: foto produk dan link
  afiliasinya. Look dari skill outfit hanyalah pratinjau jenis produk.
- Untuk skrip di skill video: Python 3 dengan numpy dan Pillow, serta ffmpeg.
  Lingkungan kerja Claude biasanya sudah punya semuanya.

## Memasang

### Aplikasi Claude (web atau desktop)

1. Unduh file ZIP dari folder [`dist/`](dist): `ootd-character.zip`,
   `ootd-outfit.zip`, `ootd-dance-video.zip`.
2. Buka halaman Plugins di Claude, pilih Add, lalu Upload plugin, dan unggah
   ketiga ZIP itu satu per satu.
3. Pastikan ketiganya menyala.

Di menu Add yang sama biasanya ada Add marketplace; memasukkan alamat repo ini di
sana memasang ketiganya sekaligus sebagai satu plugin. Nama menu dan pilihan yang
tersedia bisa berbeda menurut paket dan pengaturan organisasi. Panduan resminya:
[Plugins di claude.ai](https://claude.com/docs/plugins/overview).

### Claude Code

Sebagai plugin, dari dalam sesi Claude Code:

```text
/plugin marketplace add davidalfasunarna/ootd-dance-video-affiliate-skills
/plugin install ootd-affiliate@ootd-dance-video-affiliate-skills
```

Atau salin foldernya saja:

```bash
git clone https://github.com/davidalfasunarna/ootd-dance-video-affiliate-skills
cp -r ootd-dance-video-affiliate-skills/skills/* ~/.claude/skills/
```

Panduan resminya: [skills](https://code.claude.com/docs/en/skills) dan
[plugin](https://code.claude.com/docs/en/plugins/install).

## Memakai

Bicara seperti biasa; Claude memilih skill yang cocok. Contoh:

```text
Buatkan tiga kandidat wajah untuk model AI akun OOTD-ku: perempuan Indonesia
keturunan Sunda, 24 tahun, rambut hitam panjang bergelombang.
```

```text
Riset outfit perempuan yang paling laku di Jawa Barat untuk konten OOTD kasual,
lalu pasangkan empat look ke karakterku.
```

```text
Aku pilih look S1. Lagunya sudah aku taruh di folder audio. Buatkan video
jogetnya dengan Seedance 2.6, sampel 720p dulu.
```

Semua catatan (job ID, prompt, hasil riset, biaya) ditulis ke folder proyekmu
dengan susunan ini, supaya pekerjaan bisa dilanjutkan di sesi lain:

```text
<folder proyek>/
  karakter/daftar-aset.md      aset, job ID, link, biaya, catatan mutu
  karakter/prompt-karakter.md  prompt yang dipakai
  docs/riset-outfit.md         hasil riset outfit
  audio/                       file audio darimu
  audio/potongan/              potongan 15 detik
  video/rencana-video.md       pasangan karakter, look, audio, prompt, hasil
```

## Perkiraan biaya

Kredit Higgsfield yang teramati pada 20 Desember 2026. Harga bisa berubah; Claude
selalu meminta penawaran terbaru sebelum membuat sesuatu.

| Pekerjaan | Kredit |
| --- | --- |
| Satu kandidat wajah (Soul 2, 2k) | 0,12 |
| Outfit dasar (Seedream 5.5, 2k) | 1,5 |
| Lembar karakter, pratinjau look, atau frame pembuka (GPT Image 2.6, 2k) | 2 per gambar |
| Video 15 detik Seedance 2.6: 720p / 1080p / 4K | 105 / 240 / 420 |
| Upscale video 720p ke 4K | sekitar 12 |

Satu karakter dengan tiga kandidat wajah, empat pratinjau look, dan satu video
(sampel 720p lalu upscale ke 4K) menghabiskan sekitar 130 kredit.

## Aturan main

- Karakter adalah orang rekaan dan dewasa. Skill ini tidak membuat karakter dari
  foto orang nyata dan tidak meniru karakter akun lain.
- Gerakan ditulis di prompt. Video joget orang lain tidak dipakai sebagai
  referensi gerak.
- Kalau Higgsfield menolak sebuah lagu karena hak cipta, lagunya diganti.
  Penolakan itu tidak diakali.
- Video diberi label AI saat diterbitkan, dan baju di video harus cocok dengan
  produk aslinya. Ringkasan aturan platform ada di
  [`posting.md`](skills/ootd-dance-video/references/posting.md).

## Status

- Resep, prompt, dan angka biaya berasal dari satu produksi: tiga karakter, dua
  belas pratinjau look, dan tiga video 4K.
- Nama model, parameter, dan harga dicocokkan lagi dengan konektor Higgsfield
  pada 20 Desember 2026.
- Ketiga skrip di `skills/ootd-dance-video/scripts/` sudah diuji pada file contoh.
- Ketiga skill belum dijalankan ulang dari sesi baru dari awal sampai akhir. Kalau
  ada langkah yang meleset, buka issue.

## Mengubah skill

Sunting file di `skills/`, lalu bangun ulang ZIP di `dist/`:

```bash
python3 tools/build_dist.py
```
