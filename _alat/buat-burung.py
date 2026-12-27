# Bangun ~/alih-aksara-burung/index.html dari halaman Jawa (pola yang sama dengan buat-lontara.py di repo Lontara)
import json, re, subprocess, html, os

SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-jawa', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'index.html')
MESIN = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'transliterasi.js'))
s = open(SUMBER).read()
s = re.sub(r'((?:fonts/[\w.-]+\.woff2|transliterasi\.js))\?v=[0-9a-f]+', r'\1', s)   # buang penanda versi halaman Jawa (versi.py menambahkan milik sendiri)
# Buang bagian khusus Jawa (pangrangkep, tanda hiasan) yang ditandai JAWA-SAJA
s = re.sub(r'(?m)^[ \t]*(?:<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/)\n|<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/', '', s, flags=re.S)

def burung(*teks, spasi=True):
    js = 'const B=require(%s);console.log(JSON.stringify(%s.map(t=>B.alihAksara(t,{spasi:%s}))))' % (
        json.dumps(MESIN), json.dumps(list(teks)), 'true' if spasi else 'false')
    return json.loads(subprocess.check_output(['node', '-e', js]))

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:120])
    s = s.replace(a, b)

def potong(awal, akhir, baru, ikut_akhir=True):
    """Ganti dari awal sampai akhir (akhir ikut diganti bila ikut_akhir)."""
    global s
    i = s.index(awal); j = s.index(akhir, i)
    if ikut_akhir: j += len(akhir)
    s = s[:i] + baru + s[j:]

(JUDUL, AKSARA_BURUNG, TERIMA, UNGKAPAN_A, HURUF_A, TANDA_A, ANGKA_A, BACA_A, TANYA_A, GAMBAR_A, TABE) = burung(
    'Jangang-jangang', 'Aksara Burung', 'Terima kasih', 'Ungkapan', 'Huruf', 'Tanda vokal', 'Tanda angka', 'Tanda baca', 'Tanya jawab', 'Gambar', "Tabe'")
C_MAKASSAR, C_RURA, C_MAMI, C_KAKAK, C_MAHAL, C_RUMAH, C_IA, C_SELAMAT, C_GOWA = burung('Makassar', 'rura', 'mami', 'kakak', 'mahal', 'rumah', 'ia', 'selamat', 'Gowa')
KA = '𑻠'
LANG = 'mak-Maka'

# ---------------- Kepala dokumen ----------------
DESK = 'Ubah tulisan Latin ke aksara Burung (jangang-jangang, aksara Makassar lama) secara langsung, lengkap dengan tanda vokal, tanda angka, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
DESK_LAMA = 'Ubah tulisan Latin ke aksara Jawa (hanacaraka) secara langsung, lengkap dengan pasangan, sandhangan, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
s = s.replace(DESK_LAMA, DESK)
s = s.replace('Alih aksara Jawa · © 2026', 'Alih aksara Burung · © 2026')
rep('<title>Alih Aksara Jawa Online: Latin ke Aksara Jawa (Hanacaraka) dan Sebaliknya</title>',
    '<title>Alih Aksara Burung Online: Latin ke Aksara Burung (Jangang-jangang Makassar) dan Sebaliknya</title>')
s = s.replace('Alih Aksara Jawa: Latin ⇄ aksara Jawa dengan pasangan', 'Alih Aksara Burung: Latin ⇄ aksara jangang-jangang Makassar')
s = s.replace('https://aksara.terus.in/jawa', 'https://aksara.terus.in/burung')
s = s.replace("'aksara.terus.in/jawa'", "'aksara.terus.in/burung'")
s = s.replace('aksara-jawa.png', 'aksara-burung.png')
rep('content="#efe5d6" media', 'content="#f3eddc" media')
rep('content="#1e1712" media', 'content="#1a160c" media')
rep(f'content="Alih aksara Jawa: tulisan ꦲꦏ꧀ꦱꦫ ꦗꦮ dan gambar keris"', f'content="Alih aksara Burung: tulisan {JUDUL} pada lembar naskah dan kawanan burung terbang"')
rep('<link rel="preload" href="fonts/NotoSansJavanese-Regular.woff2"', '<link rel="preload" href="fonts/NotoSerifMakasar-Regular.woff2"')
potong('<meta name="claude:search" content="', '">',
       '<meta name="claude:search" content="Alat alih aksara Latin ke aksara Burung (ukiri\' jangang-jangang, aksara Makassar lama dari Sulawesi Selatan, Unicode Makasar) dan sebaliknya, dengan tanda vokal i, u, é, o, tanda angka untuk konsonan berulang, passimbang, uraian tiap suku kata, editor gambar untuk meletakkan aksara di atas foto, serta ungkapan dan semboyan Makassar. Tampilannya berwarna emas dan krem kertas naskah, dengan kawanan burung yang mengepakkan sayap di atas lembar naskah.">')
potong("@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Regular.woff2')", "U+A980-A9DF}\n@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Bold.woff2') format('woff2');font-weight:551 700;font-display:swap;unicode-range:U+20,U+A0,U+200C,U+200D,U+25CC,U+A980-A9DF}",
       "@font-face{font-family:'Aksara Burung';src:url('fonts/NotoSerifMakasar-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;unicode-range:U+20,U+A0,U+200B-200D,U+25CC,U+11EE0-11EFF}")
s = s.replace("'Aksara Jawa','Noto Sans Javanese'", "'Aksara Burung','Noto Serif Makasar'")
s = s.replace('"Aksara Jawa"', '"Aksara Burung"')

# Palet emas (mahkota Salokoa kerajaan Gowa) dan krem kertas naskah
potong(' --hero:light-dark(#efe5d6,#1e1712);', ' --aks:light-dark(#3a2717,#f5ede3);',
       ' --hero:light-dark(#f3eddc,#1a160c);--g1:light-dark(#d3bd86,#6a5a2e);--g2:light-dark(#dfcda0,#564926);--g3:light-dark(#e9dcbb,#43391e);--g4:light-dark(#efe6cd,#2e2816);\n'
       ' --aksen:light-dark(#8a6410,#e6c46a);\n'
       ' --lempeng-garis:light-dark(#2b2414,#efe3c4);--lempeng-isi:light-dark(#f1e4bd,#3a3322);--kilau:light-dark(#ffffff,#f5ebcf);--bulan:light-dark(#faf6ea,#231e12);--aksen-ink:light-dark(#ffffff,#1d1606);\n'
       ' --kayu:light-dark(#7a5a2a,#b08a50);--tali:light-dark(#8a6410,#e6c46a);\n'
       ' --bg:light-dark(#fbf8ef,#14120b);--card:light-dark(#fffdf7,#1e1b12);--ink:light-dark(#2b2414,#f2ead6);\n'
       ' --soft:light-dark(#73684f,#b8ab8c);--line:light-dark(#ece3cc,#3a3322);--hover:light-dark(#f6efdc,#2a2518);\n'
       ' --aks:light-dark(#2b2414,#f6efdc);')
for a, b in [('#3a2717', '#2b2414'), ('%233a2717', '%232b2414'), ('#8b5a2b', '#8a6410'), ('#e0b787', '#e6c46a'),
             ('#6e4520', '#2b2414'), ('#f8f1e6', '#faf5e8')]:
    s = s.replace(a, b)
rep("soga: ['#ecd7b8', '#cfa676']", "pasir: ['#f1e4c4', '#d8bf86']")
rep("sogan: ['#5a3518', '#26140a']", "losari: ['#173b4a', '#07161d']")
s = s.replace("['#8a6410', 'soga']", "['#8a6410', 'emas']").replace("['#2b2414', 'cokelat sogan']", "['#2b2414', 'tinta gelap']")

# ---------------- Hero: lembar naskah dan kawanan burung ----------------
BILAH = re.search(r'<path id="bilah" d="([^"]+)"', s).group(1)
s = s.replace('.keris-svg', '.lempeng-svg').replace('--keris-garis', '--lempeng-garis').replace('--keris-isi', '--lempeng-isi')
rep('#keris{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 570px}',
    '#lempeng{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 420px}\n'
    '.lempeng-svg text{font-family:\'Aksara Burung\',\'Noto Serif Makasar\',serif;fill:var(--lempeng-garis)}\n'
    '.kawanan path{fill:var(--aksen);transform-box:fill-box;transform-origin:50% 60%;animation:kepak 2.6s ease-in-out infinite}\n'
    '.kawanan path:nth-child(2){animation-delay:-.9s;animation-duration:2.2s}.kawanan path:nth-child(3){animation-delay:-1.7s;animation-duration:2.9s}\n'
    '@keyframes kepak{50%{transform:scaleY(.62) translateY(4%)}}\n'
    '@media (prefers-reduced-motion:reduce){.kawanan path{animation:none}}')
rep('.lempeng-svg{right:max(4vw,8px);top:clamp(90px,10vw,120px);height:calc(100% - clamp(210px,20vw,240px));width:auto;max-width:48vw}',
    '.lempeng-svg{right:max(3vw,8px);top:clamp(96px,10vw,124px);height:calc(100% - clamp(220px,21vw,250px));width:auto;max-width:50vw}')
rep('  .lempeng-svg{display:block;opacity:1;top:54px;right:-4px;height:196px;width:auto;max-width:none}',
    '  .lempeng-svg{display:block;opacity:1;top:56px;right:-24px;height:190px;width:auto;max-width:none}')

# Tulisan pada lembar naskah
BARIS = burung('Allah subhanahu wa taala', 'Mahésa Muhammad Élba', "Siri' na pacce", 'Jangang-jangang', spasi=True)
UKURAN = (34, 34, 38, 42)
TEKS = ''.join(f'<text x="262" y="{y}" text-anchor="middle" font-size="{u}">{t}</text>' for t, y, u in zip(BARIS, (330, 394, 458, 522), UKURAN))
def burung_svg(cx, cy, k):
    return (f'<path d="M{cx},{cy} C{cx-14*k:.1f},{cy-18*k:.1f} {cx-34*k:.1f},{cy-22*k:.1f} {cx-54*k:.1f},{cy-8*k:.1f} '
            f'C{cx-34*k:.1f},{cy-11*k:.1f} {cx-17*k:.1f},{cy-4*k:.1f} {cx},{cy+9*k:.1f} '
            f'C{cx+17*k:.1f},{cy-4*k:.1f} {cx+34*k:.1f},{cy-11*k:.1f} {cx+54*k:.1f},{cy-8*k:.1f} '
            f'C{cx+34*k:.1f},{cy-22*k:.1f} {cx+14*k:.1f},{cy-18*k:.1f} {cx},{cy} Z"/>')
PUSTAKA = f'''  <svg class="lempeng-svg" viewBox="0 0 520 780" aria-hidden="true">
    <defs>
      <linearGradient id="kilau" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="140" y2="70" gradientTransform="translate(230 80)">
        <stop offset="0" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".42" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".5" style="stop-color:var(--kilau)" stop-opacity=".7"/>
        <stop offset=".58" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset="1" style="stop-color:var(--kilau)" stop-opacity="0"/>
      </linearGradient>
      <!-- Bilah keris, dipakai pola "Keris" di editor gambar -->
      <path id="bilah" d="{BILAH}"/>
    </defs>
    <g class="lapis" data-d=".25"><circle cx="262" cy="410" r="232" fill="var(--bulan)"/></g>
    <g class="lapis" data-d=".6" fill="none" stroke="var(--g1)" stroke-width="1.5" stroke-linecap="round" opacity=".8">
      <path d="M-40,250 C40,236 90,262 160,250 S280,236 340,250"/>
      <path d="M300,640 C360,626 410,654 470,640 S560,628 600,638"/>
    </g>
    <g class="lapis" data-d="1">
      <!-- Lembar naskah Makassar. Tulisan: nama Allah Subhanahu wa Ta'ala, nama pembuat "Mahesa Muhammad Elba",
           "Siri' na pacce" (harga diri dan rasa iba kepada sesama), dan "Jangang-jangang" (burung-burung), nama aksara ini. -->
      <g id="lempeng" role="presentation">
        <path d="M126,262 C204,252 322,270 398,260 L406,590 C326,600 204,582 118,592 Z" fill="var(--lempeng-isi)" stroke="var(--lempeng-garis)" stroke-width="2.6" stroke-linejoin="round"/>
        <path d="M150,284 C220,276 316,290 378,282 M146,566 C220,558 316,572 382,566" fill="none" stroke="var(--kayu)" stroke-width="1" opacity=".3"/>
        {TEKS}
        <rect x="118" y="252" width="290" height="350" fill="url(#kilau)" opacity=".9"/>
      </g>
    </g>
    <g class="lapis" data-d="1.5">
      <!-- Kawanan burung (jangang) yang memberi nama aksara ini -->
      <g class="kawanan">{burung_svg(178, 176, 1.15)}{burung_svg(300, 126, .82)}{burung_svg(372, 196, .6)}</g>
    </g>
  </svg>
'''
potong('  <svg class="keris-svg" viewBox="0 0 520 820" aria-hidden="true">', '  <svg class="gunung"', PUSTAKA + '  <svg class="gunung"')

# Interaksi hero
rep("  // Hero: keris memiring dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)",
    "  // Hero: lembar naskah memiring dan berkilau mengikuti tetikus, burung, kabut, dan bulan bergeser (paralaks)")
rep("  const keris = document.getElementById('keris');", "  const keris = document.getElementById('lempeng');")
rep("  // Klik keris: kilau menyapu bilah dari pangkal ke ujung", "  // Klik naskah: kilau menyapu lembarnya")
rep("keris.style.transform = `rotate(${(cx * 6).toFixed(2)}deg)`;", "keris.style.transform = `rotate(${(cx * 3).toFixed(2)}deg)`;")
rep("sapu = (1 - (1 - p) ** 3) * 460;", "sapu = -60 + (1 - (1 - p) ** 3) * 480;")
rep("    l.value = 'Aksara Jawa';", "    l.value = 'Jangang-jangang';")

# Nav dan judul
rep('<li class="basa"><a href="../sunda/" title="Alih aksara Sunda">Aksara Sunda</a></li>',
    '<li class="basa"><a href="../lontara/" title="Alih aksara Lontara">Aksara Lontara</a></li>')
rep('<a class="merek" href="#alat"><span class="aks" aria-hidden="true">ꦗ</span>Alih aksara Jawa</a>',
    f'<a class="merek" href="#alat"><span class="aks" aria-hidden="true">{burung("ja")[0]}</span>Alih aksara Burung</a>')
rep('<li class="teks"><a href="#paribasan">Paribasan</a></li>', '<li class="teks"><a href="#ungkapan">Ungkapan</a></li>')
rep('<p class="salam"><span class="aks" lang="jv-Java">ꦱꦸꦒꦼꦁ ꦫꦮꦸꦃ</span> Sugeng rawuh</p>',
    f'<p class="salam"><span class="aks" lang="{LANG}">{TABE}</span> Tabe\'</p>')
rep('<h1>Alih aksara <i>Jawa</i></h1>', '<h1>Alih aksara <i>Burung</i></h1>')
rep('<a href="#paribasan">Paribasan</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../sunda/">Aksara Sunda</a>',
    '<a href="#ungkapan">Ungkapan</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a href="belajar/">Belajar</a><a class="ganti-basa" href="../lontara/">Aksara Lontara</a>')
rep('<li class="teks"><a href="dokumen/">Dokumen</a></li>', '<li class="teks"><a href="dokumen/">Dokumen</a></li><li class="teks"><a href="belajar/">Belajar</a></li>')
rep('<p class="lead">Ketik dalam huruf Latin, aksara Jawa langsung muncul, lengkap dengan pasangan dan sandhangan. Bisa juga sebaliknya, dari aksara ke Latin.</p>',
    '<p class="lead">Ketik dalam huruf Latin, aksara Burung (<i>jangang-jangang</i>, aksara Makassar lama) langsung muncul. Bisa juga sebaliknya, dari aksara ke Latin.</p>')
seg = json.loads(subprocess.check_output(['node', '-e', 'const B=require(%s);console.log(JSON.stringify(B.analisis("Jangang-jangang").map(s=>[s.a,s.l])))' % json.dumps(MESIN)]))
spans = ''.join(f'<span data-l="{l}">{a}</span>' if l.strip() else ' ' for a, l in seg)
potong('<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Aksara Jawa di kotak Latin">', '</button>',
       f'<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Jangang-jangang di kotak Latin">{spans}</button>')

# ---------------- Alat ----------------
potong('<button type="button" id="tik-swara-hp"', '</button>', '')
potong('        <button type="button" id="tik-swara"', '</button>\n', '')
rep('''<textarea id="latin" spellcheck="false" autocomplete="off">Sugeng rawuh ing tanah Jawa.
Alon-alon waton kelakon.</textarea>''',
    '''<textarea id="latin" spellcheck="false" autocomplete="off">Selamat datang di tanah Makassar.
Siri' na pacce, abbulo sibatang.</textarea>''')
rep('<button type="button" id="pb-acak" class="hanya-maju">Paribasan acak</button>', '<button type="button" id="pb-acak" class="hanya-maju">Ungkapan acak</button>')
potong('      <p class="cat hanya-balik">Tempel tulisan aksara Jawa di sini.', '</p>\n      <p class="cat hanya-maju">',
       '      <p class="cat hanya-balik">Tempel tulisan aksara Burung di sini. Konsonan akhir tidak tertulis, jadi hasil Latinnya hanya suku kata terbuka; lengkapi sendiri, misalnya <i>Makasa</i> menjadi <i>Makassar</i>.</p>\n      <p class="cat hanya-maju">')
potong('<p class="cat hanya-maju">e = pepet', '</p>',
       f'<p class="cat hanya-maju">Aksara Burung tidak punya virama: konsonan di akhir suku kata, termasuk ng, n, glotal, dan huruf rangkap, <b>tidak ditulis</b>: <b>Makassar</b> → <span class="aks">{C_MAKASSAR}</span>. '
       f'Tidak ada pepet, jadi <b>e</b> dan <b>é</b> sama-sama memakai tanda é. Tidak ada huruf ha: <b>h</b> di depan vokal ditulis dengan huruf a, <b>mahal</b> → <span class="aks">{C_MAHAL}</span>. '
       f'Konsonan yang sama dengan suku kata sebelumnya diganti <b>tanda angka</b>: <b>rura</b> → <span class="aks">{C_RURA}</span>. '
       f'Titik dan koma menjadi passimbang <span class="aks">𑻷</span>; ketik <b>§</b> untuk tanda akhir bagian <span class="aks">𑻸</span>. Angka tetap 0–9.</p>')
rep(f'<span id="lbl-kanan">Aksara Jawa</span> <span class="aks hanya-maju" aria-hidden="true">ꦲꦏ꧀ꦱꦫ ꦗꦮ</span>',
    f'<span id="lbl-kanan">Aksara Burung</span> <span class="aks hanya-maju" aria-hidden="true">{JUDUL}</span>')
rep('<div id="hasil" class="aks" lang="jv-Java" aria-live="polite"></div>', f'<div id="hasil" class="aks" lang="{LANG}" aria-live="polite"></div>')
rep('<p><b>Mau menulis aksara Jawa di aplikasi lain?</b> Pasang font aksara Jawa, misalnya Noto Sans Javanese, agar pasangannya tampil seperti di sini. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Font Noto</a>',
    '<p><b>Mau menulis aksara Burung di aplikasi lain?</b> Pasang font Noto Serif Makasar agar hurufnya tampil seperti di sini. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="https://fonts.google.com/noto/specimen/Noto+Serif+Makasar">Font Noto</a>')
rep('title="Tulisan baku: kata disambung tanpa spasi, konsonan akhir kata disambung pasangan"', 'title="Kata disambung tanpa spasi"')
rep('title="Kata dipisah spasi agar mudah dibaca, konsonan akhir kata diberi pangkon"', 'title="Kata dipisah spasi, seperti dalam naskah Makassar"')
rep("#tik-swara .aks{font-size:18px;line-height:1;margin-left:2px;color:var(--aksen)}\n", '')
rep(".swara-cepat{font-family:'Aksara Burung','Noto Serif Makasar',sans-serif!important}\n", '')
rep('  #tik-e,#tik-swara,#hapus{display:none}\n  .swara-cepat{min-width:44px;padding:0 8px;font-size:18px}\n', '  #tik-e,#hapus{display:none}\n')

# Skrip alat
rep("  const { alihAksara, analisis, balik, NGLEGENA } = window.AksaraJawa;",
    "  const { alihAksara, analisis, balik, KONS, VOKAL, A, ANGKA, PASSIMBANG, BAGIAN, NAMA_VOKAL } = window.AksaraBurung;")
s = s.replace("'aksj-'", "'aksbr-'")
rep("encodeURIComponent('Alih aksara Jawa')", "encodeURIComponent('Alih aksara Burung')")
rep("$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Jawa';", "$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Burung';")
rep("$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Jawa' : 'Tulisan Latin';", "$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Burung' : 'Tulisan Latin';")
rep("    hasil.lang = a === 'maju' ? 'jv-Java' : 'jv';\n    latin.lang = a === 'maju' ? 'jv' : 'jv-Java';",
    f"    hasil.lang = a === 'maju' ? '{LANG}' : 'mak';\n    latin.lang = a === 'maju' ? 'mak' : '{LANG}';")
rep("  const CONTOH = ['Sugeng énjing', 'Yogyakarta', 'Surakarta', 'Semarang', 'sastra', 'kraton', 'Indonésia', 'Ajining dhiri dumunung ana ing lathi'];",
    "  const CONTOH = ['Jangang-jangang', 'Makassar', 'Gowa', 'Tallo', 'Mangkasara', 'Sulawési', 'Losari', 'Pinisi', 'Ewako'];")
rep("  setSpasi(ambil('spasi') === 'ya');", "  setSpasi(ambil('spasi') !== 'tidak');")

HURUF_JS = r'''  const tile = (aks, lat, nama, sisipan = lat) =>
    `<button type="button" class="tile" data-s="${sisipan}"><span class="aks">${aks}</span><b>${lat}</b>${nama ? `<small>${nama}</small>` : ''}</button>`;
  const NAMA_K = { ng: 'nga', ny: 'nya' };
  const DASAR = ['k', 'g', 'ng', 'p', 'b', 'm', 't', 'd', 'n', 'c', 'j', 'ny', 'y', 'r', 'l', 'w', 's'];
  $('g-wyanjana').innerHTML = DASAR.map(l => tile(KONS[l], NAMA_K[l] || l + 'a')).join('') + tile(A, 'a', 'huruf vokal');
  $('g-ngimbang').innerHTML = tile(ANGKA, 'angka', 'pengulang konsonan', '') + tile(KONS.r + VOKAL.u + ANGKA, 'rura', 'ru + angka') + tile(KONS.m + ANGKA + VOKAL.i, 'mami', 'ma + angka-i');
  $('g-sandhangan').innerHTML = ['i', 'u', 'é', 'o'].map(v => tile(KONS.k + VOKAL[v], 'k' + v, NAMA_VOKAL[v].replace(/^tanda /, ''))).join('');
  $('g-pada').innerHTML = tile(PASSIMBANG, '.', 'passimbang') + tile(BAGIAN, '§', 'akhir bagian');
  document.querySelector('.ref').addEventListener('click', e => {
    const b = e.target.closest('.tile'); if (!b || !b.dataset.s) return;
    sisip(b.dataset.s);
  });
'''
potong("  const SANDHANGAN = [['ꦏꦶ', 'ki', 'wulu']", "    sisip((b.closest('#g-swara, #g-murda') ? '^' : '') + b.dataset.s);\n  });\n", HURUF_JS)
rep("$('status').textContent = arah === 'maju' ? 'Tersalin. Pasang font aksara Jawa agar pasangan tampil, atau pakai Buat gambar.' : 'Tersalin';",
    "$('status').textContent = arah === 'maju' ? 'Tersalin. Pasang font Noto Serif Makasar agar tampil, atau pakai Buat gambar.' : 'Tersalin';")
potong("  // Aksara gedhé:", "  // Tombol é di atas kotak", "  // Tombol é di atas kotak")

# ---------------- Ungkapan Makassar (pengganti paribasan) ----------------
UNGKAPAN = [
    {'l': "Siri' na pacce",
     'a': 'Harga diri dan rasa pedih atas penderitaan sesama: dua nilai utama orang Makassar.', 's': 'Ungkapan Makassar'},
    {'l': 'Abbulo sibatang',
     'a': 'Bersatu seperti sebatang bambu.', 's': 'Ungkapan Makassar'},
    {'l': "Takunjunga' bangun turu', nakugunciri' gulingku, kualleangi tallanga na towalia",
     'a': 'Aku tak serta-merta ikut angin buritan lalu memutar kemudiku; lebih baik tenggelam daripada berbalik surut.', 's': 'Semboyan pelaut Makassar'},
    {'l': "Punna tena siri'nu, pa'niaki paccenu",
     'a': 'Bila harga dirimu telah hilang, setidaknya tumbuhkan rasa iba kepada sesama.', 's': 'Ungkapan Makassar'},
    {'l': 'Ewako',
     'a': 'Ayo, maju! Seruan penyemangat orang Makassar.', 's': 'Seruan Makassar'},
]
for k in UNGKAPAN:
    k['x'] = burung(k['l'])[0]
kartu = '\n'.join(
    f'''    <figure class="kutip" data-i="{i}">
      <blockquote><p class="aks" lang="{LANG}">{html.escape(k['x'])}</p><p class="l" lang="mak">{html.escape(k['l'])}</p></blockquote>
      <p class="arti">{html.escape(k['a'])}</p>
      <figcaption>{html.escape(k['s'])}</figcaption>
      <div class="row"><button type="button" data-aksi="tulis">Tulis di alat</button><button type="button" data-aksi="gambar">Jadikan gambar</button></div>
    </figure>''' for i, k in enumerate(UNGKAPAN))
UNGKAPAN_HTML = f'''<section class="kt" id="ungkapan"><div class="wrap">
  <div class="pb-kepala">
    <p class="kicker"><span class="aks" aria-hidden="true">{UNGKAPAN_A}</span> Pesan leluhur</p>
    <h2>Ungkapan dan semboyan Makassar</h2>
    <p class="isi">Nilai-nilai orang Makassar yang masih hidup sampai sekarang, ditulis dalam aksara yang dulu dipakai kerajaan Gowa dan Tallo. Klik <b>Tulis di alat</b> untuk melihat uraian tiap suku katanya.</p>
  </div>
  <div class="kutip-daftar">
{kartu}
  </div>
</div></section>'''
potong('<section class="pb" id="paribasan"><div class="wrap">', '</div></section>', UNGKAPAN_HTML)

UNGKAPAN_CSS = '''
/* Ungkapan */
.kt{padding:clamp(56px,8vw,96px) 0 clamp(24px,4vw,40px)}
.kutip-daftar{columns:3 300px;column-gap:16px;margin-top:28px}
.kutip{margin:0 0 16px;break-inside:avoid;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px 22px 18px;display:flex;flex-direction:column;gap:10px}
.kutip blockquote{margin:0}
.kutip .aks{font-size:30px;line-height:1.8;color:var(--aks);margin:0}
.kutip .l{font:italic 400 19px/1.45 var(--serif);color:var(--ink);margin:6px 0 0}
.kutip .arti{margin:0;color:var(--soft);font-size:15px}
.kutip figcaption{font-size:13px;color:var(--aksen);font-weight:600}
.kutip .row{margin-top:auto;padding-top:6px}
'''
rep('/* Arah & uraian */', UNGKAPAN_CSS + '\n/* Arah & uraian */')

UNGKAPAN_JS = '''<script>
{
  // Ungkapan Makassar: tulis ke alat atau jadikan gambar
  const { alihAksara } = window.AksaraBurung;
  const $ = id => document.getElementById(id);
  const DATA = %s;
  const isi = u => {
    const l = $('latin'); if ($('arah-balik').getAttribute('aria-pressed') === 'true') $('arah-maju').click();
    l.value = u.l; l.dispatchEvent(new Event('input', { bubbles: true }));
  };
  const segarkan = () => {
    const spasi = $('m-spasi').getAttribute('aria-pressed') === 'true';
    document.querySelectorAll('.kutip').forEach(f => { f.querySelector('.aks').textContent = alihAksara(DATA[f.dataset.i].l, { spasi }); });
  };
  ['m-spasi', 'm-rapat'].forEach(id => $(id).addEventListener('click', segarkan));
  segarkan();
  document.querySelector('.kutip-daftar').addEventListener('click', e => {
    const b = e.target.closest('button[data-aksi]'); if (!b) return;
    const u = DATA[b.closest('.kutip').dataset.i];
    if (b.dataset.aksi === 'tulis') { isi(u); $('alat').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
    else { window.editorAksara?.muat(u.l, { pasangan: true, spasi: $('m-spasi').getAttribute('aria-pressed') === 'true' }); $('gambar').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  });
  // Tombol "Ungkapan acak" di alat alih aksara
  $('pb-acak').addEventListener('click', () => isi(DATA[Math.floor(Math.random() * DATA.length)]));
}
</script>''' % json.dumps([{'l': k['l']} for k in UNGKAPAN], ensure_ascii=False)
potong('<script>\n{\n  // Lorem ipsum paribasan Jawa', '</script>', UNGKAPAN_JS)

# ---------------- Huruf ----------------
HURUF_HTML = f'''<section class="ref" id="huruf"><div class="wrap">
  <div class="judul">
    <h2>Huruf dan tanda aksara Burung</h2>
    <span class="aks" aria-hidden="true">{JUDUL}</span>
    <p class="cat">Klik huruf untuk menambahkannya ke kotak Latin.</p>
    <p class="cat">Ingin belajar dari dasar? Ikuti <a href="belajar/">4 pelajaran aksara Burung</a>, lengkap dengan latihan.</p>
  </div>
  <h3>Huruf <span class="aks" aria-hidden="true">{HURUF_A}</span><small>17 huruf konsonan yang berbunyi a, ditambah huruf a untuk vokal di awal suku kata; tidak ada huruf ha</small></h3>
  <div class="grid" id="g-wyanjana"></div>
  <h3>Tanda angka <span class="aks" aria-hidden="true">{ANGKA_A}</span><small>mengulang konsonan suku kata sebelumnya; dipasang otomatis</small></h3>
  <div class="grid" id="g-ngimbang"></div>
  <h3>Tanda vokal <span class="aks" aria-hidden="true">{TANDA_A}</span><small>mengubah bunyi a; tidak ada pepet</small></h3>
  <div class="grid" id="g-sandhangan"></div>
  <h3>Tanda baca <span class="aks" aria-hidden="true">{BACA_A}</span><small>passimbang untuk titik dan koma; tanda akhir bagian, ketik §</small></h3>
  <div class="grid" id="g-pada"></div>
</div></section>'''
potong('<section class="ref" id="huruf"><div class="wrap">', '</div></section>', HURUF_HTML)

# ---------------- Tanya jawab ----------------
A_ = lambda t: f'<span class="aks" lang="{LANG}">{t}</span>'
FAQ = [
    ('Apa itu aksara Burung?',
     "Aksara Burung adalah aksara lama bahasa Makassar dari Sulawesi Selatan. Orang Makassar menyebutnya ukiri' jangang-jangang dan orang Bugis menyebutnya uki' manu'-manu'; keduanya berarti huruf burung, mungkin karena bentuk hurufnya mirip burung. Aksara ini dipakai untuk urusan resmi kerajaan Gowa dan Tallo pada abad ke-17, misalnya dalam catatan sejarah dan kronik kerajaan, dan dipakai berdampingan dengan aksara Lontara. Lambat laun aksara Lontara menggantikannya, dan kini aksara Burung tidak lagi dipakai sehari-hari. Aksara ini masuk Unicode pada versi 11.0 tahun 2018 dengan nama Makasar.",
     "Aksara Burung adalah aksara lama bahasa <b>Makassar</b> dari Sulawesi Selatan. Orang Makassar menyebutnya <i>ukiri' jangang-jangang</i> dan orang Bugis menyebutnya <i>uki' manu'-manu'</i>; keduanya berarti huruf burung, mungkin karena bentuk hurufnya mirip burung. Aksara ini dipakai untuk urusan resmi kerajaan Gowa dan Tallo pada abad ke-17, misalnya dalam catatan sejarah dan kronik kerajaan, dan dipakai berdampingan dengan <a href=\"../lontara/\">aksara Lontara</a>. Lambat laun aksara Lontara menggantikannya, dan kini aksara Burung tidak lagi dipakai sehari-hari. Aksara ini masuk Unicode pada versi 11.0 tahun 2018 dengan nama Makasar."),
    ('Bagaimana cara mengubah tulisan Latin ke aksara Burung?',
     'Ketik atau tempel tulisan Latin di kotak alih aksara. Aksara Burung langsung muncul di sebelahnya. Sorot atau sentuh suku kata untuk melihat uraiannya, misalnya bagian mana yang memakai tanda angka dan konsonan akhir mana yang tidak ditulis. Untuk arah sebaliknya, pilih Aksara → Latin.',
     'Ketik atau tempel tulisan Latin di <a href="#alat">kotak alih aksara</a>. Aksara Burung langsung muncul di sebelahnya. Sorot atau sentuh suku kata untuk melihat uraiannya, misalnya bagian mana yang memakai tanda angka dan konsonan akhir mana yang tidak ditulis. Untuk arah sebaliknya, pilih <b>Aksara → Latin</b>.'),
    ('Kenapa konsonan di akhir suku kata tidak ditulis?',
     'Aksara Burung tidak punya virama (tanda pemati). Konsonan di akhir suku kata, seperti ng, n, bunyi glotal, dan konsonan rangkap, tidak ditulis; pembaca menebaknya dari konteks. Makassar ditulis ma-ka-sa. Karena itu, hasil alih aksara dari aksara Burung ke Latin hanya berisi suku kata terbuka dan perlu dilengkapi sendiri.',
     f'Aksara Burung tidak punya virama (tanda pemati). Konsonan di akhir suku kata, seperti <b>ng, n</b>, bunyi glotal, dan konsonan rangkap, <b>tidak ditulis</b>; pembaca menebaknya dari konteks. <i>Makassar</i> ditulis {A_(C_MAKASSAR)} (ma-ka-sa). Karena itu, hasil alih aksara dari aksara Burung ke Latin hanya berisi suku kata terbuka dan perlu dilengkapi sendiri.'),
    ('Apa itu tanda angka?',
     'Tanda angka dipakai bila suku kata berikutnya dalam satu kata diawali konsonan yang sama dengan suku kata sebelumnya. Konsonan kedua itu diganti tanda angka, mirip kebiasaan menulis angka 2 untuk kata ulang. Rura ditulis ru + angka, mami ditulis ma + angka dengan tanda i, dan kakak ditulis ka + angka. Bentuk tanda ini berasal dari angka 2 Arab. Alat ini memasangnya otomatis.',
     f'Tanda angka dipakai bila suku kata berikutnya dalam satu kata diawali konsonan yang sama dengan suku kata sebelumnya. Konsonan kedua itu diganti tanda angka, mirip kebiasaan menulis angka 2 untuk kata ulang: <i>rura</i> {A_(C_RURA)} (ru + angka), <i>mami</i> {A_(C_MAMI)} (ma + angka dengan tanda i), <i>kakak</i> {A_(C_KAKAK)}. Bentuk tanda ini berasal dari angka 2 Arab. Alat ini memasangnya otomatis.'),
    ('Kenapa tidak ada pepet dan huruf ha?',
     'Bahasa Makassar tidak punya bunyi pepet, jadi e dan é sama-sama ditulis dengan tanda é, misalnya selamat. Aksara Burung juga tidak punya huruf ha. Di alat ini, h di depan vokal ditulis dengan huruf a, misalnya mahal menjadi ma-a, dan h di akhir suku kata tidak ditulis, misalnya rumah menjadi ru-ma.',
     f'Bahasa Makassar tidak punya bunyi pepet, jadi <b>e</b> dan <b>é</b> sama-sama ditulis dengan tanda é: <i>selamat</i> {A_(C_SELAMAT)}. Aksara Burung juga tidak punya huruf ha. Di alat ini, <b>h</b> di depan vokal ditulis dengan huruf a: <i>mahal</i> {A_(C_MAHAL)} (ma-a), dan h di akhir suku kata tidak ditulis: <i>rumah</i> {A_(C_RUMAH)}.'),
    ('Apa beda aksara Burung dan aksara Lontara?',
     'Keduanya berkerabat dan cara menulisnya mirip: huruf berbunyi a, empat tanda vokal, tanpa virama, dan konsonan akhir tidak ditulis. Bedanya, bentuk huruf aksara Burung lebih melengkung, tidak ada huruf ha, huruf sengau ngka, mpa, nra, nca, maupun pepet, dan ada tanda angka. Aksara Lontara dipakai untuk bahasa Bugis, Makassar, dan Mandar, sedangkan aksara Burung khusus untuk bahasa Makassar.',
     'Keduanya berkerabat dan cara menulisnya mirip: huruf berbunyi a, empat tanda vokal, tanpa virama, dan konsonan akhir tidak ditulis. Bedanya, bentuk huruf aksara Burung lebih melengkung, tidak ada huruf ha, huruf sengau ngka, mpa, nra, nca, maupun pepet, dan ada <b>tanda angka</b>. <a href="../lontara/">Aksara Lontara</a> dipakai untuk bahasa Bugis, Makassar, dan Mandar, sedangkan aksara Burung khusus untuk bahasa Makassar.'),
    ('Bagaimana menulis vokal di awal kata, angka, dan tanda baca?',
     'Vokal di awal suku kata ditulis dengan huruf a ditambah tanda vokal, misalnya ia. Tanda bacanya adalah passimbang, tiga titik tegak untuk memisahkan kalimat; titik, koma, dan tanda sejenis otomatis menjadi passimbang. Akhir bagian ditandai enam titik berbentuk segitiga; ketik § untuk menulisnya. Aksara Burung tidak punya angka sendiri: naskahnya memakai angka yang mirip angka Latin atau angka Arab, jadi angka di alat ini tetap 0–9.',
     f'Vokal di awal suku kata ditulis dengan huruf a ditambah tanda vokal: <i>ia</i> {A_(C_IA)}. Tanda bacanya adalah <b>passimbang</b> {A_("𑻷")}, tiga titik tegak untuk memisahkan kalimat; titik, koma, dan tanda sejenis otomatis menjadi passimbang. Akhir bagian ditandai enam titik berbentuk segitiga {A_("𑻸")}; ketik <b>§</b> untuk menulisnya. Aksara Burung tidak punya angka sendiri: naskahnya memakai angka yang mirip angka Latin atau angka Arab, jadi angka di alat ini tetap 0–9.'),
    ('Kenapa aksara Burung tampil kotak-kotak?',
     'Perangkatmu belum punya font aksara Burung. Pasang font Noto Serif Makasar. Untuk dibagikan ke WhatsApp atau Instagram, jadikan gambar dengan editor gambar.',
     'Perangkatmu belum punya font aksara Burung. Pasang font <a href="https://fonts.google.com/noto/specimen/Noto+Serif+Makasar">Noto Serif Makasar</a>. Untuk dibagikan ke WhatsApp atau Instagram, jadikan gambar dengan <a href="#gambar">editor gambar</a>.'),
    ('Apakah alih aksara Burung ini gratis dan aman?',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.'),
]
PEMBUAT_TANYA = 'Siapa yang membuat alih aksara Burung ini?'
PEMBUAT_TEKS = 'Situs ini dibuat oleh Mahesa Muhammad Elba, yang juga membuat alih aksara Sunda, Jawa, Kawi, Bali, Batak, Rejang, dan Lontara, serta font Sunda Pasangan.'

daftar = []
for i, (q, _, h) in enumerate(FAQ):
    daftar.append(f'''    <details{' open' if i == 0 else ''}>
      <summary><h3>{q}</h3></summary>
      <p>{h}</p>
    </details>''')
lama_pembuat = re.search(r'    <details>\n      <summary><h3>Siapa yang membuat alih aksara Jawa ini\?</h3></summary>.*?</details>', s, re.S).group(0)
baru_pembuat = lama_pembuat.replace('Siapa yang membuat alih aksara Jawa ini?', PEMBUAT_TANYA).replace(
    'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di',
    'yang juga membuat alih aksara <a href="../sunda/">Sunda</a>, <a href="../jawa/">Jawa</a>, <a href="../kawi/">Kawi</a>, <a href="../bali/">Bali</a>, <a href="../batak/">Batak</a>, <a href="../rejang/">Rejang</a>, dan <a href="../lontara/">Lontara</a>, serta font')
assert baru_pembuat != lama_pembuat
TANYA_HTML = f'''<section class="tanya" id="tanya"><div class="wrap">
  <div class="judul">
    <h2>Tanya jawab seputar aksara Burung</h2>
    <span class="aks" aria-hidden="true">{TANYA_A}</span>
  </div>
  <div class="daftar-tanya">
{chr(10).join(daftar)}
{baru_pembuat}
  </div>
</div></section>'''
potong('<section class="tanya" id="tanya"><div class="wrap">', '</div></section>', TANYA_HTML)

# JSON-LD
ld_awal = s.index('<script type="application/ld+json">') + len('<script type="application/ld+json">')
ld_akhir = s.index('</script>', ld_awal)
ld = json.loads(s[ld_awal:ld_akhir])
for node in ld['@graph']:
    if node['@type'] == 'Person':
        node['url'] = 'https://aksara.terus.in/burung/'; node['image'] = 'https://aksara.terus.in/burung/ikon/mahesa.jpg'
    if node['@type'] == 'WebApplication':
        node['@id'] = 'https://aksara.terus.in/burung/#aplikasi'; node['name'] = 'Alih Aksara Burung'
        node['url'] = 'https://aksara.terus.in/burung/'; node['description'] = DESK; node['image'] = 'https://aksara.terus.in/burung/og.png'
        node['featureList'] = ['Alih aksara Latin ke aksara Burung (jangang-jangang)', 'Alih aksara aksara Burung ke Latin',
                               'Tanda angka otomatis', 'Uraian tiap suku kata', 'Editor gambar aksara Burung', 'Ungkapan dan semboyan Makassar']
    if node['@type'] == 'FAQPage':
        node['@id'] = 'https://aksara.terus.in/burung/#tanya'
        node['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': t}} for q, t, _ in FAQ] + [
            {'@type': 'Question', 'name': PEMBUAT_TANYA, 'acceptedAnswer': {'@type': 'Answer', 'text': PEMBUAT_TEKS}}]
s = s[:ld_awal] + '\n' + json.dumps(ld, ensure_ascii=False, indent=1) + '\n' + s[ld_akhir:]

# ---------------- Footer ----------------
rep('<div class="pamit aks" lang="jv-Java">ꦩꦠꦸꦂ ꦤꦸꦮꦸꦤ꧀<small>Matur nuwun</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>',
    f'<div class="pamit aks" lang="{LANG}">{TERIMA}<small>Terima kasih</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>')
rep('Aksara Jawa di halaman ini ditampilkan dengan font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Noto Sans Javanese</a> (SIL Open Font License 1.1).\n    Ingin menulis aksara lain? Buka <a href="../sunda/">alih aksara Sunda</a>, <a href="../kawi/">alih aksara Kawi</a>, <a href="../bali/">alih aksara Bali</a>, <a href="../batak/">alih aksara Batak</a>, <a href="../rejang/">alih aksara Rejang</a>, <a href="../lontara/">alih aksara Lontara</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.',
    'Aksara Burung di halaman ini ditampilkan dengan font <a href="https://fonts.google.com/noto/specimen/Noto+Serif+Makasar">Noto Serif Makasar</a> (SIL Open Font License 1.1).\n    Ingin menulis aksara lain? Buka alih aksara <a href="../sunda/">Sunda</a>, <a href="../jawa/">Jawa</a>, <a href="../kawi/">Kawi</a>, <a href="../bali/">Bali</a>, <a href="../batak/">Batak</a>, <a href="../rejang/">Rejang</a>, <a href="../lontara/">Lontara</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.')
rep('<small class="kredit">Font Noto Sans Javanese © The Noto Project Authors, SIL Open Font License 1.1.</small>',
    '<small class="kredit">Font Noto Serif Makasar © The Noto Project Authors, SIL Open Font License 1.1.</small>')
s = s.replace('Tulis%20aksara%20Jawa%20lengkap%20dengan%20pasangannya', 'Tulis%20aksara%20Burung%20(jangang-jangang%20Makassar)')
s = s.replace('aksara.terus.in%2Fjawa%2F', 'aksara.terus.in%2Fburung%2F')

# ---------------- Editor gambar ----------------
s = s.replace('AksaraJawa', 'AksaraBurung')
rep('<p class="isi">Teks yang disalin ke WhatsApp atau Instagram biasanya kehilangan pasangannya.', '<p class="isi">Teks yang disalin ke WhatsApp atau Instagram hampir pasti tampil kotak-kotak karena fontnya tidak ada.')
rep("garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: r.t.replace(/\\^/g, ''), font: huruf(r) })),",
    "garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: AksaraBurung.latinRapi(r.t), font: huruf(r) })),")
rep("src: 'Sugeng rawuh', jenis: 'aksara'", "src: 'Jangang-jangang', jenis: 'aksara'")
rep("st.lapis.push(lapisBaru({ src: 'Sugeng rawuh',", "st.lapis.push(lapisBaru({ src: 'Ewako',")
rep("lapisBaru({ src: 'Alon-alon\\nwaton kelakon.', jenis: 'dua', ukuran: 96, ukuranLatin: 34, y: .46 })",
    "lapisBaru({ src: 'Abbulo\\nsibatang', jenis: 'dua', ukuran: 96, ukuranLatin: 34, y: .46 })")
rep("pasangan: true, spasi: false, manual: false", "pasangan: true, spasi: true, manual: false")
rep("  const HURUF_POLA = 'ꦲꦤꦕꦫꦏꦢꦠꦱꦮꦭꦥꦝꦗꦪꦚꦩꦒꦧꦛꦔ';", "  const HURUF_POLA = [...'𑻠𑻡𑻢𑻣𑻤𑻥𑻦𑻧𑻨𑻩𑻪𑻫𑻬𑻭𑻮𑻯𑻰𑻱'];")  # huruf di luar BMP: pecah per titik kode
s = s.replace("measureText('ꦗ')", f"measureText('{KA}')").replace("ctx.fillText('ꦗ',", f"ctx.fillText('{KA}',")
rep("const KETERANGAN = 'Ditulis dengan aksara Jawa di aksara.terus.in/jawa';", "const KETERANGAN = 'Ditulis dengan aksara Burung di aksara.terus.in/burung';")
rep("document.fonts.load('400 100px \"Aksara Burung\"', 'ꦗꦮ'),", f"document.fonts.load('400 100px \"Aksara Burung\"', '{KA}'),")
rep("document.fonts.load('700 100px \"Aksara Burung\"', 'ꦗ'),", f"document.fonts.load('700 100px \"Aksara Burung\"', '{KA}'),")
rep('<button type="button" id="g-tik-swara" class="aks" title="Aksara murda/swara untuk kata ini" aria-label="Tulis kata ini dengan aksara murda atau swara">ꦄ</button>', '')
potong("  $('g-tik-swara').addEventListener('click',", "\n", '')

# Sisa: judul, teks umum
s = s.replace('Alih aksara Jawa', 'Alih aksara Burung').replace('alih aksara Jawa ini', 'alih aksara Burung ini')
s = s.replace('* https://aksara.terus.in/jawa', '* https://aksara.terus.in/burung')
s = s.replace('aksara Jawa', 'aksara Burung').replace('Aksara Jawa', 'Aksara Burung')
s = s.replace('aksara <a href="../jawa/">Burung</a>', 'aksara <a href="../jawa/">Jawa</a>')
s = s.replace('lang="jv-Java"', f'lang="{LANG}"')

# Pemenggalan baris di editor: tanpa virama, setiap huruf boleh menjadi awal potongan
rep('const LEKAT = /[\\uA9C0\\u{11F42}\\u{11F02}]/u;', 'const LEKAT = /(?!)/u;')
rep('&& !LEKAT.test(akhir)) kata.push(', '&& !LEKAT.test(g)) kata.push(')

rep('<span class="aks" aria-hidden="true">ꦒꦩ꧀ꦧꦂ</span> Bagikan ke media sosial', f'<span class="aks" aria-hidden="true">{GAMBAR_A}</span> Bagikan ke media sosial')
rep("'%cꦲꦏ꧀ꦱꦫ ꦗꦮ%c", f"'%c{JUDUL}%c")
rep('/* Paribasan */', '/* Kepala bagian ungkapan */')
sisa = re.findall('[ꦀ-꧟]+', s)
assert not sisa, ('masih ada aksara Jawa', sisa[:10])
import motif
# Di layar sempit keterangan judul tabel turun ke baris sendiri
rep('h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}',
    'h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}\nh3 .aks{flex-shrink:0}\n@media (max-width:640px){h3:has(small){flex-wrap:wrap;row-gap:4px}h3 small{flex-basis:100%;margin-left:0}}')

s = motif.pasang(s, 'burung', '#2b2414')
# Kalimat pembuat diseragamkan: tidak mendaftar aksara satu per satu agar tidak usang setiap ada aksara baru
def _seragam_pembuat(s):
    import re as _re
    return _re.sub(r'yang juga membuat .*?\.(?=[\s"<])', lambda m: ('yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di <a href="/">aksara.terus.in</a>.' if '<' in m.group(0) else 'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di aksara.terus.in.'), s)

s = _seragam_pembuat(s)
open(TUJUAN, 'w').write(s)
print('selesai', len(s))
