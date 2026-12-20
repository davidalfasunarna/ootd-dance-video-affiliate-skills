// Porsi pencarian per provinsi dari halaman perbandingan Google Trends.
//
// Angka per provinsi tidak ada di teks halaman: widget petanya hanya
// menampilkan legenda, dan angkanya baru muncul saat kursor diarahkan ke peta.
// Halaman itu sendiri mengambil angkanya dari satu permintaan data
// (widgetdata/comparedgeo). Fungsi ini meminta ulang data yang sama dari dalam
// halaman dan mengembalikannya sebagai tabel.
//
// Cara pakai:
//   1. Buka halaman perbandingan di alat browser, misalnya
//      https://trends.google.com/trends/explore?date=today%2012-m&geo=ID&q=kata1,kata2,kata3,kata4,kata5&hl=id
//   2. Tunggu sekitar lima detik sampai grafiknya termuat.
//   3. Jalankan fungsi di bawah lewat alat JavaScript browser.
//
// Hasil: {kata: [...], provinsi: [[nama, porsi1, ..., porsi5], ...]}.
// Porsi tiap provinsi berjumlah sekitar 100. Urutan porsi mengikuti urutan
// kata di alamat halaman. Halaman dengan satu kata saja tidak punya data ini.
(async () => {
  const kata = (new URL(location.href).searchParams.get('q') || '').split(',');
  const urls = [...new Set(
    performance.getEntriesByType('resource')
      .map((e) => e.name)
      .filter((n) => /widgetdata\/comparedgeo/.test(n))
  )];
  for (const u of urls) {
    const txt = await fetch(u).then((r) => r.text());
    const rows = JSON.parse(txt.slice(txt.indexOf('{'))).default.geoMapData;
    if (rows.length && rows[0].value.length > 1) {
      return JSON.stringify({
        kata,
        provinsi: rows
          .filter((r) => r.hasData.some(Boolean))
          .map((r) => [r.geoName, ...r.value]),
      });
    }
  }
  return JSON.stringify({ kata, provinsi: null, catatan: 'Data perbandingan belum termuat. Tunggu beberapa detik lalu jalankan lagi.' });
})();
