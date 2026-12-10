# Prompt cross-check OpenClaw — Dossier QS 14 Ibrahim 14:11–15

**Status: DITULIS saja — JANGAN dikirim oleh pekerja dossier. Hanya koordinator yang memutuskan pengiriman.**

Periksa 10 klaim berikut dari dossier `dossier-ibrahim-14-11-15.md` (rentang 14:11–15, 2026-12-10). Untuk tiap klaim: BENAR / SALAH / TIDAK DAPAT DIPERIKSA, beserta bukti (sumber primer yang kamu baca langsung — Tanzil, QAC Leeds, Quran.com, surahquran.com, qurano.com — bukan dari ingatan). Cross-check adalah perbandingan saja, BUKAN validasi.

1. NTOK rentang 14:11–15 adalah 29/17/16/10/5 = 77 token; waqf berdiri sendiri 6 (14:11 ۖ ×1 + ۚ ×1; 14:12 ۚ ×2; 14:13 ۖ ×1; 14:14 ۚ ×1); batas mushaf halaman 257 semua, rukuk 212 (11–12) → 213 (13–15), hizb 26, rubʿ 103, Juz 13 (QC + AQC sepakat 5/5).
2. SHA-256 per ayat (Tanzil): 14:11 `e4aa1c8eb34757bd6cf5cb4478eb1a80425c47b124377cac889b667cd8407df8`; 14:12 `9dadc1c5bf5e20afedad2c54000d7095d944c2e55dd76f70bbef756e179f490c`; 14:13 `8cae4bc92eb946ab33edfd98361d009b136e26eba6a4d71b4263b2f6e2aae798`; 14:14 `5c1dbf7fcf3dac01c03f91b165227cc315bd485a9ffd8556b045cd4f9a196230`; 14:15 `a3e7e6ff5070c6d21520620f9912b166328a273de3e8b6198023a44dcea49a58`.
3. Tidak ada codepoint baru vs Surah 2 di rentang ini (`[]`); tidak ada tanda sajdah; tatweel Tanzil 0×; tatweel QC 3 (14:11 kata 9 dan 22; 14:13 kata 16); QC `text_uthmani` strict 3/5 dan 5/5 sesudah strip tatweel.
4. Komposisi morfologi rentang: berkonten 48 (43 TERVALIDASI + 5 DRAF), fungsi 29, total 77; 5 lokus DRAF semuanya ʾ-l-h (11:10, 11:25, 11:27, 12:6, 12:15); akar berbeda 37, lema berbeda 38; akar berlema ganda hanya w-k-l (*tawakkala*, *mutawakkil*).
5. Kelas-kelas yang terbelah: *walākinna* 11:9 dicatat CONJ (preseden REM 11× / CONJ 10×); *waqad* 12:7 dicatat CIRC (preseden CONJ 6× / CIRC 3× / REM 3×); *falyatawakkali* 11:28 + 12:16 dicatat V, lema *tawakkala* (preseden 3× V); *lirusulihim* 13:4 dicatat N (tanpa preseden langsung; li* berkonten N 139 vs P 24).
6. Bimas gagal (web-api 403, 34 byte, md5 `733f2b119fcb5a31e3b9656575ebee4a`) dan Bayna.co mati (404, 5.419 byte, md5 `0c24938b4b90337691cef5c94cad171a`) untuk rentang ini; quran.kemenag.go.id 000.
7. AQC vs Tanzil: 14:12, 14:13, 14:14 identik; 14:11 beda U+06ED ×1 (kata 7 *basharun*); 14:15 beda U+06E2 ×1 (kata 5 *ʿanīdin*, akhir ayat); strip U+06ED saja 4/5, strip U+06ED+U+06E2 5/5, normBOTH 5/5; residu pasca-strip [] semua.
8. Qurano "Tafsir Ringkas Kemenag" vs Wajiz surahquran: rasio difflib 0,9447 / 0,9875 / 0,9143 / 0,9464 / 1,0000 (14:15 same-norm True) — Qurano = Wajiz yang sama dengan perbedaan spasi/tanda baca.
9. D-1503 tidak berubah: strip-rub 99 grup / 774 pasang; keep-rub 98 grup / 773 pasang; kelima ayat utuh-unik (maximal 4+ = ayat penuh). Tautan terkuat: 14:11 ↔ 49:17 (*l-laha yamunnu*), 14:13 ↔ 7:88 (*aw lataʿūdunna fī millatinā*), 14:15 ↔ 11:59 (*kullu jabbārin ʿanīdin*).
10. Hamka dan Mishbah TIDAK ADA untuk QS 14 di sumber lokal (`hamka02.txt` berakhir di penutup QS 4; `mishbah2.txt` berakhir di tengah ayat 153 QS 4) — sehingga F-334 tidak terukur dan tetap 95; 'Ibrahim'/'Ibrāhīm' 0× sesudah akhir QS 4 di hamka02.txt.
