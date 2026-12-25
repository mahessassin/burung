# Alih Aksara Burung

Kode sumber situs **[aksara.terus.in/burung](https://aksara.terus.in/burung/)**: alat gratis untuk menulis aksara Burung (*ukiri' jangang-jangang*), aksara lama bahasa Makassar dari Sulawesi Selatan.

- **Alih aksara**: ubah tulisan Latin ke aksara Burung dan sebaliknya. Tanda vokal i, u, é, o dipasang otomatis. Konsonan di akhir suku kata tidak ditulis, seperti dalam naskah. Konsonan yang sama dengan suku kata sebelumnya diganti tanda angka. Bahasa Makassar tidak punya pepet, jadi e ditulis dengan tanda é. Aksara ini tidak punya huruf ha: h di depan vokal ditulis dengan huruf a. Titik dan koma menjadi passimbang. Angka tetap 0–9.
- **Gambar**: jadikan tulisan aksara gambar untuk media sosial.
- **Dokumen**: tulis dokumen beraksara Burung, sisipkan gambar, lalu cetak atau simpan PDF.
- **Ungkapan**: ungkapan dan semboyan Makassar.
- **Tabel huruf**: huruf, tanda angka, tanda vokal, dan tanda baca.

Aksara ditampilkan dengan font Noto Serif Makasar.

## Cara kerja

Situs ini hanya berisi HTML, CSS, dan JavaScript biasa. Mesin alih aksara ada di `transliterasi.js` (`AksaraBurung.alihAksara(teks, { angka: false })` untuk mematikan tanda angka). `index.html` dibangun oleh `_alat/buat-burung.py` dari halaman [Alih Aksara Jawa](https://github.com/mahessassin/jawa), dan `dokumen/index.html` oleh `_alat/buat-dokumen.py` dari halaman Dokumen [Alih Aksara Kawi](https://github.com/mahessassin/kawi); ubah skrip itu, jangan berkas HTML-nya langsung. Semua pengolahan teks terjadi di browser pengguna.

## Lisensi

- **Kode program**: MIT
- **Materi dan tulisan**: CC BY-NC-SA 4.0
- **Font**: SIL Open Font License 1.1

Rinciannya ada di [LICENSE](LICENSE).

Dibuat oleh **Mahesa Muhammad Elba**.
