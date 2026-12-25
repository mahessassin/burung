# Bangun ~/alih-aksara-burung/dokumen/index.html dari halaman Dokumen Kawi
import os, re
SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-kawi', 'dokumen', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'dokumen', 'index.html')
s = open(SUMBER, encoding='utf-8').read()
# Buang bagian khusus Kawi (pilihan ejaan dan koreksi ketikan) yang ditandai KAWI-EJAAN
s = re.sub(r'[ \t]*<!-- KAWI-EJAAN -->.*?<!-- /KAWI-EJAAN -->\n|[ \t]*/\* KAWI-EJAAN \*/.*?/\* /KAWI-EJAAN \*/\n', '', s, flags=re.S)

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

def potong(awal, akhir, baru):
    global s
    a = s.index(awal); z = s.index(akhir, a)
    s = s[:a] + baru + s[z:]

# ---------- Kepala ----------
rep('<title>Dokumen Aksara Kawi: Tulis dalam Latin, Jadi Aksara Kawi, Sisipkan Gambar, lalu Cetak</title>',
    '<title>Dokumen Aksara Burung: Tulis dalam Latin, Jadi Aksara Burung (Jangang-jangang Makassar), Sisipkan Gambar, lalu Cetak</title>')
rep('<meta name="description" content="Buat dokumen dalam aksara Kawi (aksara Jawa Kuno) langsung di browser. Ketik huruf Latin dengan ejaan ilmiah atau ketikan mudah, aksaranya muncul otomatis lengkap dengan pasangan dan layar. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">',
    '<meta name="description" content="Buat dokumen dalam aksara Burung (jangang-jangang, aksara Makassar lama) langsung di browser. Ketik huruf Latin, aksaranya muncul otomatis lengkap dengan tanda vokal dan tanda angka. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">')
rep('content="#ece4dc" media="(prefers-color-scheme: light)"', 'content="#f3eddc" media="(prefers-color-scheme: light)"')
rep('content="#1b1513" media="(prefers-color-scheme: dark)"', 'content="#1a160c" media="(prefers-color-scheme: dark)"')
rep('<link rel="preload" href="../fonts/NotoSansKawi-VF.woff2" as="font" type="font/woff2" crossorigin>',
    '<link rel="preload" href="../fonts/NotoSerifMakasar-Regular.woff2" as="font" type="font/woff2" crossorigin>')
rep("@font-face{font-family:'Aksara Kawi';src:url('../fonts/NotoSansKawi-VF.woff2') format('woff2');font-weight:100 900;font-display:swap;unicode-range:U+20,U+A0,U+200B-200D,U+25CC,U+11F00-11F5F}",
    "@font-face{font-family:'Aksara Burung';src:url('../fonts/NotoSerifMakasar-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;unicode-range:U+20,U+A0,U+200B-200D,U+25CC,U+11EE0-11EFF}")
# Palet emas dan krem kertas naskah dari halaman alih aksara Burung
for a, b in [('--hero:light-dark(#ece4dc,#1b1513);--g1:light-dark(#cfa48a,#7d5444);', '--hero:light-dark(#f3eddc,#1a160c);--g1:light-dark(#d3bd86,#6a5a2e);'),
             ('--aksen:light-dark(#a24e2a,#eaa27c);--aksen-ink:light-dark(#ffffff,#1d110c);', '--aksen:light-dark(#8a6410,#e6c46a);--aksen-ink:light-dark(#ffffff,#1d1606);'),
             ('--bg:light-dark(#f8f3ef,#15100e);--card:light-dark(#fffcf9,#1e1714);--ink:light-dark(#33231b,#f1e6df);', '--bg:light-dark(#fbf8ef,#14120b);--card:light-dark(#fffdf7,#1e1b12);--ink:light-dark(#2b2414,#f2ead6);'),
             ('--soft:light-dark(#7a6458,#bba297);--line:light-dark(#ead9cf,#3b2c25);--hover:light-dark(#f5e9e1,#2b201b);', '--soft:light-dark(#73684f,#b8ab8c);--line:light-dark(#ece3cc,#3a3322);--hover:light-dark(#f6efdc,#2a2518);'),
             ('--aks:light-dark(#33231b,#f6ece6);', '--aks:light-dark(#2b2414,#f6efdc);'),
             ('.hasil{overflow:auto;background:light-dark(#ebe3dc,#0d0907);', '.hasil{overflow:auto;background:light-dark(#ece6d6,#0c0a06);')]:
    rep(a, b)
s = s.replace('#2a1d16', '#2b2414').replace('#c98a66', '#b8923a').replace('#d9bba8', '#ddcb9c').replace('#f6ede6', '#f6efdc').replace('#55443a', '#5a4f36')
# Glif Noto Serif Makasar pendek: baris kertas bisa lebih rapat daripada Kawi
for a, b in [('.kertas p.aks-teks{font-size:var(--ukuran);line-height:2.25;', '.kertas p.aks-teks{font-size:var(--ukuran);line-height:2;'),
             ('.kertas .aks-daftar{font-size:var(--ukuran);line-height:2.25;', '.kertas .aks-daftar{font-size:var(--ukuran);line-height:2;')]:
    rep(a, b)

# ---------- Bilah dan alat tulis ----------
rep('<span class="aks" aria-hidden="true">𑼒</span><h1>Dokumen aksara Kawi</h1>', '<span class="aks" aria-hidden="true">𑻪</span><h1>Dokumen aksara Burung</h1>')
rep('title="Tulisan baku seperti di prasasti: kata disambung tanpa spasi"', 'title="Kata disambung tanpa spasi"')
potong('      <div class="papan" id="papan"', '      <p class="catat">',
       '      <div class="papan" id="papan" role="group" aria-label="Sisipkan huruf"><button type="button" data-h="é" title="é (tanda e)" aria-label="Sisipkan é">é</button>'
       '<button type="button" data-h="§" class="tanda" title="Tanda akhir bagian" aria-label="Sisipkan tanda akhir bagian">§ akhir bagian</button></div>\n')
potong('      <p class="catat">', '</p>',
       '      <p class="catat">Konsonan akhir tidak ditulis. Tidak ada pepet: <b>e</b> dan <b>é</b> sama-sama tanda é. Konsonan berulang memakai tanda angka. Titik dan koma menjadi passimbang. Pilih kata lalu klik <b>B</b>, <i>I</i>, atau 🔗.')
rep('.papan button:hover{border-color:var(--aksen)}', '.papan button:hover{border-color:var(--aksen)}\n.papan button.tanda{font:500 13px var(--sans);padding:0 10px}\n'
    '')
rep('placeholder="Misalnya: Prasasti Canggal"', 'placeholder="Misalnya: Ungkapan Makassar"')

# ---------- Bantuan ----------
potong('    <h3>Menulis</h3>', '    <h3>Tebal, miring, ukuran, dan tautan</h3>', """    <h3>Menulis</h3>
    <p>Ketik dalam huruf Latin di kolom <b>Tulis</b>. Hasilnya langsung tampil dalam aksara Burung di kertas. Klik bagian mana pun di kertas untuk menyuntingnya.</p>
    <ul>
      <li>Aksara Burung tidak punya virama: konsonan di akhir suku kata, termasuk ng, n, glotal, dan huruf rangkap, <b>tidak ditulis</b>: <i>Makassar</i> → <span class="aks" data-aks="Makassar"></span>.</li>
      <li>Bahasa Makassar tidak punya pepet: <b>e</b> dan <b>é</b> sama-sama ditulis dengan tanda é: <i>selamat</i> → <span class="aks" data-aks="selamat"></span>.</li>
      <li>Tidak ada huruf ha: <b>h</b> di depan vokal ditulis dengan huruf a, dan h di akhir suku kata tidak ditulis: <i>mahal</i> → <span class="aks" data-aks="mahal"></span>.</li>
      <li>Bila suku kata berikutnya diawali konsonan yang sama dengan suku kata sebelumnya, konsonan itu diganti <b>tanda angka</b>: <i>rura</i> → <span class="aks" data-aks="rura"></span>, <i>mami</i> → <span class="aks" data-aks="mami"></span>.</li>
      <li>Titik, koma, dan tanda sejenis menjadi passimbang <span class="aks" data-aks="."></span>. Ketik <b>§</b> untuk tanda akhir bagian <span class="aks" data-aks="§"></span>. Angka tetap 0–9.</li>
      <li>Bawaannya ditulis <b>berspasi</b>, seperti naskah Makassar. Pilih <b>Tanpa spasi</b> di atas kolom Tulis bila ingin kata disambung.</li>
    </ul>
""")
potong('    <h3>Menempel ke Word atau aplikasi lain</h3>', '  </div>\n</dialog>', """    <h3>Menempel ke Word atau aplikasi lain</h3>
    <p><b>Dokumen → Salin teks aksara</b> menyalin teksnya dalam aksara Burung (Unicode, blok Makasar). Agar tampil di Word, pakai font <a href="https://fonts.google.com/noto/specimen/Noto+Serif+Makasar" target="_blank" rel="noopener">Noto Serif Makasar</a>. Untuk dikirim ke orang lain, PDF lebih aman.</p>
""")
rep('Nomornya otomatis ditulis dengan angka Kawi, misalnya <span class="aks" data-aks="1"></span>, <span class="aks" data-aks="2"></span>.',
    'Nomornya ditulis dengan angka biasa (1, 2, 3) karena aksara Burung tidak punya angka.')

# ---------- Skrip ----------
rep("  const { alihAksara, latinRapi } = window.AksaraKawi;", "  const { alihAksara, latinRapi } = window.AksaraBurung;")
rep("""  // tanpa memisahkan pasangan (sesudah penyambung U+11F42) atau layar (U+11F02) dari konsonannya
  const putus = t => t.replace(/(?<=[^\\s\\u{11F42}\\u{11F02}\\p{Nd}])(?=[\\p{Lo}\\p{Nd}])/gu, '\\u200B');""",
    """  // Aksara Burung tidak punya virama: setiap huruf boleh menjadi awal baris baru
  const putus = t => t.replace(/(?<=[^\\s])(?=\\p{Lo})/gu, '\\u200B');""")
rep("  const SETELAN = { spasi: false, ukuran: 18, rata: 'kiri', latin: false };", "  const SETELAN = { spasi: true, ukuran: 18, rata: 'kiri', latin: false };")
rep("  const aks = t => { const h = alihAksara(t, { pasangan: true, spasi: !!dok.setelan.spasi }); return garis(dok.setelan.spasi ? h : putus(h)); };",
    "  const aks = t => { const h = alihAksara(t, { spasi: !!dok.setelan.spasi }); return garis(dok.setelan.spasi ? h : putus(h)); };")
rep("""      { id: idBaru(), jenis: 'judul', teks: 'Swasti śrī' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Bhinnêka tunggal ika tan hana dharma mangrwa.' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ini contoh dokumen dalam aksara Kawi. Tulis dengan huruf Latin, aksaranya langsung muncul. Angka juga otomatis, misalnya tahun 1948 Śaka.' },""",
    """      { id: idBaru(), jenis: 'judul', teks: 'Jangang-jangang' },
      { id: idBaru(), jenis: 'paragraf', teks: "Siri' na pacce, abbulo sibatang." },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ini contoh dokumen dalam aksara Burung. Tulis dengan huruf Latin, aksaranya langsung muncul.' },""")
rep("pesan('Teks aksara disalin. Di Word, pakai font Noto Sans Kawi agar tampil benar.');", "pesan('Teks aksara disalin. Di Word, pakai font Noto Serif Makasar agar tampil benar.');")
rep("const A = window.AksaraKawi;", "const A = window.AksaraBurung;")
rep("el.textContent = A.alihAksara(el.dataset.aks, { pasangan: true, spasi: false }); el.lang = 'kaw-Kawi';",
    "el.textContent = A.alihAksara(el.dataset.aks); el.lang = 'mak-Maka';")
rep("    const A = x => alihAksara(x, { pasangan: true, spasi: !!dok.setelan.spasi });", "    const A = x => alihAksara(x, { spasi: !!dok.setelan.spasi });")

# ---------- Penggantian umum ----------
s = s.replace("'Aksara Kawi','Noto Sans Kawi'", "'Aksara Burung','Noto Serif Makasar'")
s = s.replace(' (aksara Jawa Kuno)', '')
s = s.replace('beraksara Kawi', 'beraksara Burung')
s = s.replace('Alih aksara Kawi', 'Alih aksara Burung').replace('aksara Kawi', 'aksara Burung').replace('Aksara Kawi', 'Aksara Burung')
s = s.replace('/kawi/', '/burung/').replace('aksara-kawi', 'aksara-burung').replace('dokumen-kawi', 'dokumen-burung')
s = s.replace('kaw-Kawi', 'mak-Maka').replace('kaw-Latn', 'mak-Latn').replace('"inLanguage": ["id", "kaw"]', '"inLanguage": ["id", "mak"]')

sisa = re.findall(r'.{0,50}(?:Kawi|kawi|[\U00011F00-\U00011F5F]|prasasti|Śaka|ejaan ilmiah|pasangan|Lontara|Bugi).{0,30}', s)
assert not sisa, sisa
os.makedirs(os.path.dirname(TUJUAN), exist_ok=True)
open(TUJUAN, 'w', encoding='utf-8').write(s)
print('selesai', len(s))

# Fitur bersama (urungkan, pengaturan halaman, seret blok, cari, tanpa internet): berkas yang sama dengan Dokumen Kawi
import shutil
for nama in ('fitur.js', 'sw.js'):
    shutil.copy(os.path.join(os.path.dirname(SUMBER), nama), os.path.join(os.path.dirname(TUJUAN), nama))
