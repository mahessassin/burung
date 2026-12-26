/*!
 * Alih aksara Burung: mesin alih aksara Latin ⇄ aksara Burung (jangang-jangang, aksara Makassar lama)
 * © 2026 Mahesa Muhammad Elba
 * https://aksara.terus.in/burung
 */
// Alih aksara Latin ⇄ aksara Burung (Unicode blok Makasar, U+11EE0–U+11EFF).
// 17 huruf konsonan berbunyi a dan huruf a; tanda vokal i, u, é, o. Tidak ada virama, huruf ha, atau pepet:
// konsonan di akhir suku kata (termasuk ng, n, dan glotal) tidak ditulis, e dibaca é, dan h tidak ditulis
// (vokal sesudahnya memakai huruf a). Bila suku kata berikutnya dalam satu kata diawali konsonan yang sama
// dengan suku kata sebelumnya, konsonan itu diganti tanda angka 𑻲 (rura → ru + angka, mami → ma + angka-i).
// Titik, koma, dan tanda baca sejenis menjadi passimbang 𑻷. § = tanda akhir bagian 𑻸. Angka tetap 0–9.
(function (root) {
  const KONS = {
    k: '𑻠', g: '𑻡', ng: '𑻢', p: '𑻣', b: '𑻤', m: '𑻥', t: '𑻦', d: '𑻧', n: '𑻨',
    c: '𑻩', j: '𑻪', ny: '𑻫', y: '𑻬', r: '𑻭', l: '𑻮', w: '𑻯', s: '𑻰'
  };
  const A = '𑻱', ANGKA = '𑻲';
  const VOKAL = { a: '', i: '𑻳', u: '𑻴', 'é': '𑻵', o: '𑻶' };
  const PASSIMBANG = '𑻷', BAGIAN = '𑻸';
  const NAMA_VOKAL = { i: 'tanda i', u: 'tanda u', 'é': 'tanda é', o: 'tanda o' };
  const NAMA_KONS = { ng: 'nga', ny: 'nya' };
  const namaKons = x => NAMA_KONS[x] || x + 'a';

  const TOKEN = /ng|ny|[aiuéo]|[bcdghjklmnprstwy]|[0-9]+|§|[.,;:!?]+|[\s\S]/g;
  const isV = x => x in VOKAL;
  const isK = x => x in KONS;

  function siapkan(teks) {
    return String(teks).normalize('NFC').toLowerCase()
      .replace(/(?<=^|[\s\p{L}'^])\.e/gu, 'é')   // .e = é (taling), pintasan untuk keyboard tanpa é
      .replace(/[èêēëĕəe]/g, 'é').replace(/[ôō]/g, 'o').replace(/[āàâ]/g, 'a').replace(/[īìî]/g, 'i').replace(/[ūùû]/g, 'u')
      .replace(/[’‘`]/g, "'")
      .replace(/x/g, 'ks').replace(/q/g, 'k').replace(/f/g, 'p').replace(/v/g, 'b').replace(/z/g, 'j');
  }
  const latinRapi = t => t.replace(/§/g, '').replace(/(?<=^|[\s\p{L}'^])\.([eE])/gu, (m, b) => b === 'E' ? 'É' : 'é');

  // Memecah teks menjadi suku kata aksara: [{a: aksara, l: bacaan Latin, k: keterangan}]
  // Opsi angka (bawaan true): pakai tanda angka untuk konsonan yang sama dengan suku kata sebelumnya.
  function analisisInti(teks, { spasi = true, angka = true } = {}) {
    let t = siapkan(teks).match(TOKEN) || [];
    if (!spasi) t = t.filter(x => !(x === ' ' || x === '\t' || x === ' ' || x === '-'));
    const seg = [];
    let cur = null, butuhVokal = false, sesudahVokal = false;
    let konsLalu = null;   // konsonan awal suku kata sebelumnya dalam kata yang sama (untuk tanda angka)
    const baru = (a, l, k) => { cur = { a, l, k: [k] }; seg.push(cur); };

    for (let i = 0; i < t.length; i++) {
      const x = t[i], lanjut = t[i + 1];

      if (isV(x)) {
        if (butuhVokal) {                                                   // konsonan + vokal
          cur.a += VOKAL[x]; cur.l += x; if (x !== 'a') cur.k.push(NAMA_VOKAL[x]);
          butuhVokal = false;
        } else {                                                            // vokal di awal suku kata: huruf a + tanda vokal
          baru(A + VOKAL[x], x, x === 'a' ? 'huruf a' : `huruf a + ${NAMA_VOKAL[x]}`);
          konsLalu = null;
        }
        sesudahVokal = true;
        continue;
      }

      if (x === 'h') {                                                      // tidak ada huruf ha
        if (sesudahVokal && cur && !isV(lanjut)) { cur.l += x; cur.k.push('h akhir tidak ditulis'); sesudahVokal = false; continue; }
        if (isV(lanjut)) {                                                  // h + vokal: ditulis dengan huruf a
          baru(A, 'h', 'h ditulis dengan huruf a (tidak ada huruf ha)');
          butuhVokal = true; sesudahVokal = false; konsLalu = null;
          continue;
        }
        if (cur) { cur.l += x; cur.k.push('h tidak ditulis'); }
        continue;
      }

      if (isK(x)) {
        if (isV(lanjut)) {                                                  // awal suku kata
          if (angka && konsLalu === x) baru(ANGKA, x, `angka (mengulang ${namaKons(x)})`);
          else baru(KONS[x], x, namaKons(x));
          konsLalu = x;
          butuhVokal = true; sesudahVokal = false;
          continue;
        }
        if (sesudahVokal && cur) {                                          // konsonan akhir: tidak ditulis
          cur.l += x; cur.k.push(`${x} akhir tidak ditulis`);
          sesudahVokal = false;
          continue;
        }
        // Gugus konsonan (misalnya "tr" pada sastra): huruf ditulis dengan bunyi a
        baru(KONS[x], x, `${namaKons(x)} (gugus, dibaca dengan a)`);
        konsLalu = x;
        butuhVokal = false; sesudahVokal = false;
        continue;
      }

      // Bukan huruf: kata berakhir
      butuhVokal = false; sesudahVokal = false; konsLalu = null;
      if (x === "'") {                                                      // glotal: tidak ditulis
        if (cur) { cur.l += "'"; cur.k.push('glotal tidak ditulis'); }
        continue;
      }
      if (x === '§') seg.push({ a: BAGIAN, l: '§', k: ['tanda akhir bagian'] });
      else if (/^[.,;:!?]+$/.test(x)) seg.push({ a: PASSIMBANG, l: x, k: ['passimbang (tanda baca)'] });
      else seg.push({ a: x, l: x, k: /^[0-9]+$/.test(x) ? ['angka 0–9 (aksara Burung tidak punya angka sendiri)'] : [] });
      cur = null;
    }
    return seg.map(s => ({ a: s.a, l: s.l, k: s.k.filter(Boolean).join(' + ') }));
  }

  // Tulis sesuai ucapan (pilihan, bawaannya mati): dua vokal yang bertemu disambung bunyi peluncur seperti
  // ucapannya: i/é + vokal disisipi y (setiap → setiyap, siapa → siyapa), u/o + vokal disisipi w
  // (keluarga → keluwarga, doa → dowa). Pilihan diatur dengan aturUcapan(true) atau opsi { ucapan: true }.
  let ucapanAktif = false;
  const aturUcapan = v => (ucapanAktif = !!v);
  function sesuaiUcapan(teks) {
    return String(teks).normalize('NFC')
      .replace(/([iīIĪ])(?=[aeouéèêĕāōAEOUÉÈÊĔĀŌ])/gu, '$1y')
      .replace(/([éèÉÈ])(?=[aouāōAOU])/gu, '$1y')
      .replace(/([uūUŪ])(?=[aeioéèêĕāīōAEIOÉÈÊĔ])/gu, '$1w')
      .replace(/([oōOŌ])(?=[aeéèAEÉÈ])/gu, '$1w');
  }
  function analisis(teks, opsi = {}) {
    const ucapan = opsi && typeof opsi.ucapan === 'boolean' ? opsi.ucapan : ucapanAktif;
    return analisisInti(ucapan ? sesuaiUcapan(teks) : teks, opsi);
  }

  function alihAksara(teks, opsi) {
    return analisis(teks, opsi).map(s => s.a).join('');
  }

  // Aksara Burung → Latin. Konsonan akhir tidak tertulis, jadi hasilnya hanya suku kata terbuka.
  const BALIK_K = Object.fromEntries(Object.entries(KONS).map(([l, a]) => [a, l]));
  const BALIK_V = Object.fromEntries(Object.entries(VOKAL).filter(([, a]) => a).map(([l, a]) => [a, l]));
  function balik(teks) {
    let out = '', suku = null, lalu = '';
    const tutup = () => { if (suku) { out += suku.c + suku.v; lalu = suku.c; suku = null; } };
    for (const c of String(teks).normalize('NFC')) {
      if (c in BALIK_K) { tutup(); suku = { c: BALIK_K[c], v: 'a' }; }
      else if (c === ANGKA) { tutup(); suku = { c: lalu, v: 'a' }; }
      else if (c === A) { tutup(); suku = { c: '', v: 'a' }; }
      else if (c in BALIK_V && suku) { suku.v = BALIK_V[c] === 'é' ? 'e' : BALIK_V[c]; }
      else { tutup(); lalu = ''; out += c === PASSIMBANG ? '.' : c === BAGIAN ? '§' : c; }
    }
    tutup();
    return out.replace(/(^|[.!?]\s*|\n\s*)(\p{Ll})/gu, (m, a, b) => a + b.toUpperCase());
  }

  const TENTANG = Object.freeze({
    nama: 'Alih aksara Burung',
    pembuat: 'Mahesa Muhammad Elba',
    situs: 'https://aksara.terus.in/burung',
    hakCipta: '© 2026 Mahesa Muhammad Elba'
  });

  root.AksaraBurung = { aturUcapan, sesuaiUcapan, get ucapan() { return ucapanAktif; }, alihAksara, analisis, balik, siapkan, latinRapi, KONS, VOKAL, A, ANGKA, PASSIMBANG, BAGIAN, NAMA_VOKAL, TENTANG };
  if (typeof module !== 'undefined') module.exports = root.AksaraBurung;
})(typeof window !== 'undefined' ? window : globalThis);
