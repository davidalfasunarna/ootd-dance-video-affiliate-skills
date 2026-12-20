// Lembar frame di dalam browser, untuk saat file video tidak bisa diunduh ke
// lingkungan kerja tetapi bisa dibuka lewat alat browser.
//
// Cara pakai:
//   1. Buka halaman apa saja yang mengizinkan video itu dimuat. Yang paling aman
//      adalah sebuah gambar di host yang sama dengan videonya. Jangan membuka
//      URL videonya langsung, karena akan diputar dengan suara.
//   2. Jalankan fungsi di bawah lewat alat JavaScript browser dengan URL video,
//      jumlah frame, dan jumlah kolom. Lebar tiap frame dihitung sendiri supaya
//      semua baris muat di jendela; isi angka keempat hanya untuk memaksanya.
//      Angka kelima adalah bagian atas frame yang dipakai (0-1). Untuk melihat
//      wajah dan tangan dari dekat: ('URL', 6, 3, 0, 0.6).
//   3. Ambil screenshot. Hasil fungsi berisi ukuran, durasi, waktu tiap frame,
//      dan ada_suara: true atau false di browser berbasis Chromium, null bila
//      browsernya tidak bisa memberi tahu.
//   4. Bersihkan: document.getElementById('__ootd_frames')?.remove()
//
// Frame hanya ditampilkan, tidak dibaca pikselnya, jadi video dari host lain
// tetap bisa digambar.
(async (url, count = 18, cols = 6, cellW = 0, top = 1) => {
  document.getElementById('__ootd_frames')?.remove();
  const grid = document.createElement('div');
  grid.id = '__ootd_frames';
  grid.style.cssText =
    'position:fixed;inset:0;z-index:2147483647;background:#111;display:grid;gap:2px;' +
    'overflow:auto;align-content:start;grid-template-columns:repeat(' + cols + ',' + cellW + 'px)';
  document.body.appendChild(grid);

  // Videonya harus ada di halaman, kalau tidak sebagian browser tidak
  // menyajikan frame hasil seek dan semua kotak berisi frame pertama.
  const v = document.createElement('video');
  v.muted = true;
  v.preload = 'auto';
  v.playsInline = true;
  v.style.cssText = 'position:fixed;left:0;top:0;width:2px;height:2px;opacity:0.01;pointer-events:none';
  document.body.appendChild(v);
  v.src = url;
  await new Promise((ok, no) => {
    v.onloadedmetadata = ok;
    v.onerror = () => no(new Error('video tidak bisa dimuat'));
  });

  // Selesai saat frame baru benar-benar tersaji; jeda 300 ms setelah seek
  // menjadi cadangan untuk browser tanpa requestVideoFrameCallback.
  const seekTo = (t) =>
    new Promise((ok) => {
      let done = false;
      const finish = () => {
        if (!done) {
          done = true;
          ok();
        }
      };
      if (v.requestVideoFrameCallback) v.requestVideoFrameCallback(finish);
      v.addEventListener('seeked', () => setTimeout(finish, 300), { once: true });
      v.currentTime = t;
    });

  // Putar sebentar tanpa suara untuk melihat apakah ada audio yang ter-decode.
  let adaSuara = null;
  if ('webkitAudioDecodedByteCount' in v) {
    try {
      await v.play();
      await new Promise((ok) => setTimeout(ok, 600));
      v.pause();
      adaSuara = v.webkitAudioDecodedByteCount > 0;
    } catch (e) {
      adaSuara = null;
    }
  }

  if (!cellW) {
    const rows = Math.ceil(count / cols);
    const byWidth = Math.floor(innerWidth / cols) - 2;
    const byHeight = Math.floor(((innerHeight / rows - 2) * v.videoWidth) / (v.videoHeight * top));
    cellW = Math.max(60, Math.min(byWidth, byHeight));
    grid.style.gridTemplateColumns = 'repeat(' + cols + ',' + cellW + 'px)';
  }
  const cellH = Math.round((cellW * v.videoHeight * top) / v.videoWidth);
  const out = { lebar: v.videoWidth, tinggi: v.videoHeight, durasi_detik: +v.duration.toFixed(2), ada_suara: adaSuara, waktu_detik: [] };
  for (let i = 0; i < count; i++) {
    const t = ((i + 0.5) * v.duration) / count;
    await seekTo(t);
    const c = document.createElement('canvas');
    c.width = cellW;
    c.height = cellH;
    const g = c.getContext('2d');
    g.drawImage(v, 0, 0, v.videoWidth, v.videoHeight * top, 0, 0, cellW, cellH);
    g.fillStyle = 'rgba(0,0,0,0.75)';
    g.fillRect(0, 0, 46, 16);
    g.fillStyle = '#fff';
    g.font = '11px sans-serif';
    g.fillText(t.toFixed(1) + 's', 4, 12);
    grid.appendChild(c);
    out.waktu_detik.push(+t.toFixed(2));
  }
  v.removeAttribute('src');
  v.load();
  v.remove();
  return JSON.stringify(out);
})('URL_VIDEO', 18, 6);
