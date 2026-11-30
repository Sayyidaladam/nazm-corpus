# Dossier — QS 2:96–100 (Surah Al-Baqarah)

## Ringkasan eksekutif

- **Token: 75** (2:96 = 25; 2:97 = 18; 2:98 = 12; 2:99 = 10; 2:100 = 10). QAC = Quran.com API v4 = Tanzil, selisih 0. **QAC TERVERIFIKASI pada rentang ini** (halaman word-by-word berpasangan 96+97 dan bertiga 98+99+100). Bayna.co belum terverifikasi (404). **2:96 (25 token) ayat terpanjang rentang ini; 2:61 (59 token) tetap ayat terpanjang Juz 1.** Kumulatif Juz 1 s.d. 2:100 = **1.665 token**.
- **Akar: 36 berbeda, 41 lema; 34 TERVALIDASI, 2 DRAF** warisan (a-l-h *Allāh* 4×, n-w-s *an-nās* 1×). Komposisi: 48 berkonten + 24 fungsi + 3 nama diri (*Jibrīl* 2×, *Mīkāl* 1× — pertama kali muncul di Juz 1). **Cakupan verifikasi morfologi 100% pada giliran ini:** ke-75 halaman `wordmorphology.jsp` QAC dibuka tim anotasi sesi ini (HTTP 200, tanpa satu pun 429); tim validasi membuka 17 lokus secara independen (17/17 berhasil).
- **Teks Arab terverifikasi programatis dari berkas Tanzil v1.1 asli** (SHA-256 identik; koordinator memeriksa ulang secara independen: 5/5 baris Arab di §3 identik byte-per-byte, panjang 226/160/121/95/95 karakter). Tatweel **0×** — deret antar-rentang (2:26–30 s.d. 2:96–100, 15 rentang) kini 0/4/1/1/1/0/0/5/0/1/0/1/1/1/**0**.
- **Mushaf Madinah: kelima ayat hlm. 15** (DRAF sampai cek cetak). **Rukuk 12 = 2:87–96 TERKONFIRMASI tiga saksi** — 'ain kecil Bimas menutup 2:96 dibaca langsung sesi ini; **rukuk 13 = 2:97–103** (ujung 2:103 didukung Bimas 'ain kecil dan Quran.com `ruku_number` 13; batas 2:103/104 untuk dossier berikutnya). **Rub' ke-2 hizb 2 berlanjut** pada kelima ayat (Quran.com `rub_el_hizb_number` 6).
- **Tafsir: rentang keempat berturut-turut yang sepenuhnya seimbang di Juz 1** setelah 2:81–85, 2:86–90, dan 2:91–95. Hamka 5/5 (tetapi dari transkripsi daring tanwir.id, sumber sekunder), Al-Mishbah 5/5 tanpa celah, Kemenag tahlili 5/5, Kemenag ringkas 5/5 — **tetapi ringkas TERBUKTI turunan Al-Mishbah keempat kalinya** (parafrasa/padatan pada kelima ayat; pada 2:98 identik kata-per-kata pada bagian "dua hakikat umum"; bukan saksi independen; D-24). Tidak ada uraian tafsir yang KOSONG pada rentang ini.
- **Klasifikasi ẓarf — bukti baru (D-35):** *bayna* (2:97:14, QAC berlabel LOC) ternyata **BERAKAR** b-y-n → berkonten; *awa-kullamā* (2:100:1, QAC berlabel T) **tanpa akar** → fungsi. Keputusan final tingkat standar tetap menunggu manusia (D-49).
- **Waqf Tanzil vs Bimas berbeda pada 3 dari 5 ayat** — terbanyak sejauh ini: 2:96 berbeda posisi (pasangan ta'ānuq ۛ ×2 pada Bimas menggantikan ۚ tunggal Tanzil, plus ۚ sesudah *sanah*), 2:99 dan 2:100 berbeda codepoint pada posisi yang sama. Quran.com `text_uthmani` identik hanya pada 2:96–97 (+6 tatweel pada 2:98–100 — jangan salin).
- **Tidak ada catatan kaki Kemenag 2019 pada 2:96–100** — penomoran melompat dari no. 31 (2:67) ke no. 32 (2:102); tidak ada catatan kaki pada 2:68–101. **Tetapi** Quran.com resource 33 membawa penanda catatan kaki pada 2:96 (`foot_note=134993`) — isinya belum terambil (endpoint footnotes Quran.com 404; D-28).
- **Daftar DRAF gabungan: D-01 s.d. D-55** (§7).

## §1 — Metadata

| Butir | Isi |
|---|---|
| Surah / ayat | Al-Baqarah (2), ayat 96–100 |
| Juz | 1 |
| Sifat surah | Madaniyah |
| Halaman Mushaf Madinah | Kelima ayat hlm. 15 (2:94 membuka hlm. 15; DRAF sampai cek cetak) |
| Rukuk | 12 = 2:87–96 (berakhir 2:96); rukuk 13 = 2:97–103 |
| Rub' / hizb | Rub' ke-2 hizb 2 (dibuka 2:92) berlanjut pada kelima ayat |
| Token (QAC) | 75 (25/18/12/10/10) |
| Akar / lema | 36 akar, 41 lema; 34 TERVALIDASI, 2 DRAF |
| Teks Arab | Tanzil Uthmani v1.1, SHA-256 `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` |
| Terjemahan | Indonesia: Bimas Kemenag, atribusi Edisi Penyempurnaan 2019 (DRAF); Inggris: Saheeh International |
| Transliterasi | SKB 1987 (bacaan langsung Bimas, DRAF sampai cetakan) |
| Kumulatif Juz 1 | 1.665 token s.d. 2:100 |
| Tanggal dossier | 2026-11-30 |
| Tim | Koordinator + 4 subagen (teks & terjemahan; anotasi kata; perbandingan tafsir; validasi) |

## §2 — Standar edisi yang dipakai (eksplisit)

- **Teks Arab Utsmani:** Tanzil Project, *Tanzil Quran Text (Uthmani,
  Version 1.1)*, CC BY 3.0. Berkas
  `~/workspace/goals/qur-an-corpus-lab/hidden_files/tanzil/quran-uthmani-txt2.txt`
  — SHA-256
  `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f`,
  **identik** dengan SHA-256 yang dicatat dossier 2:26–30 s.d. 2:91–95.
  Jumlah baris 6.266 (6.236 ayat + basmalah surah 2–114 menempel pada
  ayat 1 tiap surah, format txt-2; 30 baris akhir adalah blok hak cipta).
  Ayat 2:96–100 dibaca dari berkas (baris `2|96` s.d. `2|100`). Kolom Arab Tanzil §3 disisipkan
  secara programatik dari berkas (bukan diketik ulang), lalu dicek ulang
  secara programatik setelah penulisan oleh tim validasi (5/5 exact) dan
  oleh koordinator secara independen (5/5 exact, lihat §9).
- **Transliterasi & terjemahan Indonesia:** Bimas Islam, Ditjen Bimbingan
  Masyarakat Islam, Kemenag RI — *Al-Qur'an dan Terjemahannya: Edisi
  Penyempurnaan 2019* (LPMQ). Transliterasi mengikuti standar SKB 1987.
  Tanda (a)/(un)/(u)/(n) adalah penanda waqaf Kemenag. **Pembacaan
  langsung laman Bimas** (`bimasislam.kemenag.go.id/al-quran/al-baqarah`,
  diunduh via curl 2026-11-30, 200 OK, 1.081.605 byte; ukuran sama persis
  dengan salinan yang dipakai dossier 2:31–35 s.d. 2:91–95) — kolom Arab
  Bimas, transliterasi, dan terjemahan Indonesia §3 adalah **hasil baca
  langsung Bimas**, bukan rekonstruksi dari sumber turunan; kolom Arab
  Bimas dan terjemahan dicocokkan ganda lewat ekstraksi blok HTML
  `<li id="ayat-96">` s.d. `ayat-100` DAN objek JSON terstruktur (payload
  RSC) yang tertanam di laman (keduanya cocok kata-per-kata).
  **Label "Edisi Penyempurnaan 2019" tetap tidak tampak eksplisit pada laman yang
  dibaca** (0 kemunculan string "2019", 0 "Penyempurnaan", 0 "LPMQ") —
  atribusi edisi 2019 tetap DRAF (D-05) sampai dicocokkan ke PDF/cetakan
  resmi LPMQ 2019.
- **Terjemahan Inggris:** Saheeh International (ejaan "Saheeh"
  terverifikasi dari AlQuranCloud edisi `en.sahih`, kolom `name` dan
  `englishName`; tahun edisi masih DRAF). Terverifikasi identik
  kata-per-kata di dua sumber independen — AlQuranCloud API `en.sahih`
  dan Quran.com API resource 20 — kecuali perbedaan penyajian macron
  dan sisipan penjelas pada resource 20 (D-05).
- **Terjemahan Indonesia pra-2019:** AlQuranCloud edisi `id.indonesian`
  (diambil langsung 2026-11-30, per ayat — oleh tim teks; tim validasi
  tidak dapat mengakses AlQuranCloud sesi ini, V-28) — dipakai sebagai saksi redaksi
  lama, bukan sebagai 2019 (§3.7).
- **Varian B (redaksi ketiga):** Quran.com API resource 33 ("Indonesian
  Islamic Affairs Ministry", `author_name` "Unknown") — redaksi ketiga,
  BUKAN 2019 dan bukan redaksi lama; jangan sebut "2019" (D-05).
- **Morfologi (hitungan token):** Quranic Arabic Corpus Leeds (QAC),
  halaman word-by-word
  (`corpus.quran.com/wordbyword.jsp?chapter=2&verse=96` s.d. `verse=100`),
  disilang-cek dengan Quran.com API v4 (`by_key/2:96…100?words=true`).
  **QAC terverifikasi pada rentang ini**: halaman menampilkan
  pasangan ayat (96+97) dan bertiga (98+99+100); hitungan token QAC
  diverifikasi lewat tautan morfologi `wordmorphology.jsp?location=(2:96:n)` s.d.
  `(2:100:n)` — rute yang benar; `morphology.jsp` SALAH, jangan pakai.
  **Bayna.co belum terverifikasi** pada rentang ini (404, D-29).
- **Qiraat:** bacaan acuan Ḥafṣ 'an 'Āṣim; seluruh lapisan qiraat selain
  Ḥafṣ berstatus DRAF; tidak ada tabel varian pada tahap ini (§6).
- **Asbabun nuzul / urutan turun:** tidak ada klaim tervalidasi dalam
  dossier ini.
## §3 — Teks per ayat

Kolom Arab (Tanzil) adalah teks otoritatif berkas ini. Kolom Arab (Bimas)
ditampilkan berdampingan sebagai saksi ortografi kedua — **bukan teks
Utsmani Tanzil, tidak boleh disalin ke kolom Arab** (T-02, pemetaan D-02).
Transliterasi adalah bacaan langsung Bimas (SKB 1987, tetap DRAF sampai
cetakan — T-03, pemetaan D-04). Terjemahan Indonesia adalah bacaan langsung
Bimas (atribusi 2019 DRAF — T-01). Sisipan dalam kurung pada terjemahan 2019
adalah **tafsir/penjelas, bukan terjemahan harfiah**.

### §3.1 — QS 2:96

- **Arab (Tanzil Utsmani v1.1):** وَلَتَجِدَنَّهُمْ أَحْرَصَ ٱلنَّاسِ عَلَىٰ حَيَوٰةٍ وَمِنَ ٱلَّذِينَ أَشْرَكُوا۟ ۚ يَوَدُّ أَحَدُهُمْ لَوْ يُعَمَّرُ أَلْفَ سَنَةٍ وَمَا هُوَ بِمُزَحْزِحِهِۦ مِنَ ٱلْعَذَابِ أَن يُعَمَّرَ ۗ وَٱللَّهُ بَصِيرٌۢ بِمَا يَعْمَلُونَ
- **Arab (Bimas, baca langsung):** وَلَتَجِدَنَّهُمْ اَحْرَصَ النَّاسِ عَلٰى حَيٰوةٍ ۛوَمِنَ الَّذِيْنَ اَشْرَكُوْا ۛيَوَدُّ اَحَدُهُمْ لَوْ يُعَمَّرُ اَلْفَ سَنَةٍۚ وَمَا هُوَ بِمُزَحْزِحِهٖ مِنَ الْعَذَابِ اَنْ يُّعَمَّرَۗ وَاللّٰهُ بَصِيْرٌۢ بِمَا يَعْمَلُوْنَ ࣖ
- **Transliterasi (Bimas, SKB 1987):** Wa latajidannahum aḥraṣan-nāsi ‘alā ḥayāh(tin), wa minal-lażīna asyrakū, yawaddu aḥaduhum lau yu‘ammaru alfa sanah(tin), wa mā huwa bi muzaḥziḥihī minal-‘ażābi ay yu‘ammar(a), wallāhu baṣīrum bimā ya‘malūn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** Engkau (Nabi Muhammad) sungguh-sungguh akan mendapati mereka (orang-orang Yahudi) sebagai manusia yang paling tamak akan kehidupan (dunia), bahkan (lebih tamak) daripada orang-orang musyrik. Tiap-tiap orang (dari) mereka ingin diberi umur seribu tahun, padahal umur panjang itu tidak akan menjauhkan mereka dari azab. Allah Maha Melihat apa yang mereka kerjakan.
- **Terjemahan Inggris (Saheeh International):** And you will surely find them the most greedy of people for life - [even] more than those who associate others with Allah. One of them wishes that he could be granted life a thousand years, but it would not remove him in the least from the [coming] punishment that he should be granted life. And Allah is Seeing of what they do.
- **Waqf (Tanzil):** ۚ ×1 (sesudah *ashrakū*, token mandiri #9),
  ۗ ×1 (sesudah *yuʿammara*, token mandiri #23). Bimas: ۛ ×2
  (pasangan ta'ānuq — menempel di awal token *wa-mina* dan *yawaddu*),
  ۚ ×1 (sesudah *sanah*, menempel pada token), ۗ ×1 (sesudah
  *yuʿammara*, menempel pada token), plus 'ain kecil U+08D6 sebagai
  token mandiri di akhir ayat — **berbeda** dari Tanzil (T-08, T-22).
- **Catatan:** ayat terpanjang rentang ini (25 token) dan satu-satunya
  ayat rentang ini yang menutup rukuk ('ain kecil U+08D6 di akhir
  ayat, pada Bimas dan sebagai penanda rukuk 12). Sisipan kurung 2019:
  "(Nabi Muhammad)", "(orang-orang Yahudi)", "(dunia)", "(lebih
  tamak)", "(dari)". **"Allah Maha Melihat" (2019) vs "Allah Maha
  Mengetahui" (redaksi lama)** pada penutup ayat ini (T-15);
  resource 33 memakai "Allah Maha melihat" (huruf kecil, §3.7).
  Transliterasi Bimas menulis *an yuʿammara* sebagai "ay yu'ammar(a)"
  dan *bi-muzahzihihi* terpisah ("bi muzaḥziḥihī"), serta tanwin
  sebagai "(tin)" pada *ḥayāh(tin)* dan *sanah(tin)* (T-03). Bimas
  menulis *yuʿammara* kedua dengan syaddah pada yā' ("يُّعَمَّرَ")
  sedangkan Tanzil tanpa syaddah pada yā' itu, dan menulis ṣilah yā'
  pada *bi-muzahzihihi* dengan U+0656 (T-02). Ayat ini adalah
  **jawaban atas tantangan 2:94–95** — jangan potong 2:95 dari 2:96,
  dan jangan pisahkan 2:96 dari 2:97 (batas rukuk 12/13 ada di antara
  keduanya, tetapi perikop berlanjut). Bandingkan 2:94–95 (§3.6):
  tidak ada satu pun bigram bersama — kaitannya tematik, bukan
  leksikal.

### §3.2 — QS 2:97

- **Arab (Tanzil Utsmani v1.1):** قُلْ مَن كَانَ عَدُوًّا لِّجِبْرِيلَ فَإِنَّهُۥ نَزَّلَهُۥ عَلَىٰ قَلْبِكَ بِإِذْنِ ٱللَّهِ مُصَدِّقًا لِّمَا بَيْنَ يَدَيْهِ وَهُدًى وَبُشْرَىٰ لِلْمُؤْمِنِينَ
- **Arab (Bimas, baca langsung):** قُلْ مَنْ كَانَ عَدُوًّا لِّجِبْرِيْلَ فَاِنَّهٗ نَزَّلَهٗ عَلٰى قَلْبِكَ بِاِذْنِ اللّٰهِ مُصَدِّقًا لِّمَا بَيْنَ يَدَيْهِ وَهُدًى وَّبُشْرٰى لِلْمُؤْمِنِيْنَ
- **Transliterasi (Bimas, SKB 1987):** Qul man kāna ‘aduwwal lijibrīla fa'innahū nazzalahū ‘alā qalbika bi iżnillāhi muṣaddiqal limā baina yadaihi wa hudaw wa busyrā lil-mu'minīn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** Katakanlah (Nabi Muhammad), “Siapa yang menjadi musuh Jibril?” Padahal, dialah yang telah menurunkan (Al-Qur’an) ke dalam hatimu dengan izin Allah sebagai pembenaran terhadap apa (kitab-kitab) yang terdahulu, dan petunjuk serta berita gembira bagi orang-orang beriman.”
- **Terjemahan Inggris (Saheeh International):** Say, "Whoever is an enemy to Gabriel - it is [none but] he who has brought the Qur'an down upon your heart, [O Muhammad], by permission of Allah, confirming that which was before it and as guidance and good tidings for the believers."
- **Waqf (Tanzil):** **tidak ada** waqf pada ayat ini. Bimas: tidak
  ada waqf — **sama persis** (T-08).
- **Catatan:** ayat pembuka rukuk 13. Sisipan kurung 2019:
  "(Nabi Muhammad)", "(Al-Qur'an)", "(kitab-kitab)". **2019
  merumuskan ayat ini sebagai pertanyaan**: "Siapa yang menjadi
  musuh Jibril?" — lalu "Padahal, dialah yang telah menurunkan
  (Al-Qur'an) ke dalam hatimu …" — sedangkan redaksi lama dan
  resource 33 merumuskannya sebagai pernyataan bersyarat ("Barang
  siapa yang menjadi musuh Jibril, maka …") (§3.7). Struktur tanda
  kutip 2019 janggal: kutip buka sebelum "Siapa", tanda tanya
  menutup kalimat tanya itu, lalu kutip tutup baru di akhir ayat
  ("… orang-orang beriman.\"") — dicatat apa adanya, jangan
  dinormalisasi (T-03/T-21). Transliterasi Bimas menulis *ʿaduwwan
  li-Jibrīl* sebagai "'aduwwal lijibrīla" (tanwin + lām) dan
  *muṣaddiqan limā* sebagai "muṣaddiqal limā", serta *hudan
  wa-bushrā* sebagai "hudaw wa busyrā" (tanwin + wāw → "daw")
  (T-03). Bimas menulis *ʿaduwwan* dengan tanwin + syaddah pada wāw
  ("عَدُوًّا") dan *wa-bushrā* dengan syaddah pada wāw ("وَّبُشْرٰى")
  — Tanzil tanpa syaddah pada kedua lokus itu (T-02). Bandingkan
  2:98 (§3.6): pembuka *man kāna ʿaduwwan* identik pada kedua ayat;
  bandingkan 3:3, 5:46, 5:48, 35:31, 46:30 (*muṣaddiqan limā bayna
  yadayhi*, 6×) dan 16:102/27:2 (*hudan wa-bushrā*).

### §3.3 — QS 2:98

- **Arab (Tanzil Utsmani v1.1):** مَن كَانَ عَدُوًّا لِّلَّهِ وَمَلَٰٓئِكَتِهِۦ وَرُسُلِهِۦ وَجِبْرِيلَ وَمِيكَىٰلَ فَإِنَّ ٱللَّهَ عَدُوٌّ لِّلْكَٰفِرِينَ
- **Arab (Bimas, baca langsung):** مَنْ كَانَ عَدُوًّا لِّلّٰهِ وَمَلٰۤىِٕكَتِهٖ وَرُسُلِهٖ وَجِبْرِيْلَ وَمِيْكٰىلَ فَاِنَّ اللّٰهَ عَدُوٌّ لِّلْكٰفِرِيْنَ
- **Transliterasi (Bimas, SKB 1987):** Man kāna ‘aduwwal lillāhi wa malā'ikatihī wa rusulihī wa jibrīla wa mīkāla fa innallāha ‘aduwwul lil-kāfirīn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** Siapa yang menjadi musuh Allah, malaikat-malaikat-Nya, rasul-rasul-Nya, Jibril, dan Mikail, sesungguhnya Allah adalah musuh orang-orang kafir.
- **Terjemahan Inggris (Saheeh International):** Whoever is an enemy to Allah and His angels and His messengers and Gabriel and Michael - then indeed, Allah is an enemy to the disbelievers.
- **Waqf (Tanzil):** **tidak ada** waqf pada ayat ini. Bimas: tidak
  ada waqf — **sama persis** (T-08).
- **Catatan:** satu-satunya ayat dalam Al-Qur'an yang menyebut
  **Mīkāl** (T-14) — jangan samakan dengan penyebutan Jibril
  (3×: 2:97, 2:98, 66:4). **2019 tanpa pembuka "Barang siapa" dan
  tanpa "maka"**: "Siapa yang menjadi musuh Allah, …,
  sesungguhnya Allah adalah musuh orang-orang kafir." — sedangkan
  redaksi lama dan resource 33 memakai "Barang siapa yang menjadi
  musuh Allah, …, maka sesungguhnya Allah (adalah) musuh …"
  (§3.7). Tidak ada sisipan kurung pada 2019 ayat ini. Transliterasi
  Bimas menulis *ʿaduwwan lillāh* sebagai "'aduwwal lillāhi" dan
  *ʿaduwwun lil-kāfirīn* sebagai "'aduwwul lil-kāfirīn(a)" (T-03).
  Bimas menulis *malā'ikatihi* dengan maddah kecil U+06E4 dan
  hamzah bawah U+0655 ("مَلٰۤىِٕكَتِهٖ") menggantikan maddah U+0653
  + hamzah di atas yā' pada Tanzil, dan menulis ṣilah yā' pada
  *malā'ikatihi* dan *rusulihi* dengan U+0656 (T-02). Bandingkan
  2:97 (§3.6): pasangan *man kāna ʿaduwwan* — 2:97 musuh Jibril
  saja, 2:98 musuh Allah, malaikat, rasul, Jibril, dan Mikail.

### §3.4 — QS 2:99

- **Arab (Tanzil Utsmani v1.1):** وَلَقَدْ أَنزَلْنَآ إِلَيْكَ ءَايَٰتٍۭ بَيِّنَٰتٍ ۖ وَمَا يَكْفُرُ بِهَآ إِلَّا ٱلْفَٰسِقُونَ
- **Arab (Bimas, baca langsung):** وَلَقَدْ اَنْزَلْنَآ اِلَيْكَ اٰيٰتٍۢ بَيِّنٰتٍۚ وَمَا يَكْفُرُ بِهَآ اِلَّا الْفٰسِقُوْنَ
- **Transliterasi (Bimas, SKB 1987):** Wa laqad anzalnā ilaika āyātim bayyināt(in), wa mā yakfuru bihā illal-fāsiqūn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** Sungguh, Kami benar-benar telah menurunkan ayat-ayat yang jelas kepadamu (Nabi Muhammad), dan tidaklah ada yang mengingkarinya selain orang-orang fasik.
- **Terjemahan Inggris (Saheeh International):** And We have certainly revealed to you verses [which are] clear proofs, and no one would deny them except the defiantly disobedient.
- **Waqf (Tanzil):** ۖ ×1 (sesudah *bayyināt*, token mandiri #6).
  Bimas: ۚ ×1 (sesudah *bayyināt*, menempel pada token) —
  **tanda berbeda, posisi sama** (T-08).
- **Catatan:** ayat terpendek kedua rentang ini (10 token, sama
  dengan 2:100). Sisipan kurung 2019: "(Nabi Muhammad)". Transliterasi
  Bimas menulis *āyātin bayyinātin* sebagai "āyātim bayyināt(in)"
  (tanwin + bā' → "tim", iqlab tercermin) (T-03). Bimas menulis mīm
  kecil iqlab pada *āyātin* dengan U+06E2 ("اٰيٰتٍۢ") sedangkan
  Tanzil memakai mīm kecil U+06ED ("ءَايَٰتٍۭ") pada lokus yang sama
  (T-02). Bandingkan *āyātin bayyināt* (8×) dan *wa-mā yakfuru bihā
  illā al-fāsiqūn* (1×, §3.6).

### §3.5 — QS 2:100

- **Arab (Tanzil Utsmani v1.1):** أَوَكُلَّمَا عَٰهَدُوا۟ عَهْدًا نَّبَذَهُۥ فَرِيقٌ مِّنْهُم ۚ بَلْ أَكْثَرُهُمْ لَا يُؤْمِنُونَ
- **Arab (Bimas, baca langsung):** اَوَكُلَّمَا عٰهَدُوْا عَهْدًا نَّبَذَهٗ فَرِيْقٌ مِّنْهُمْ ۗ بَلْ اَكْثَرُهُمْ لَا يُؤْمِنُوْنَ
- **Transliterasi (Bimas, SKB 1987):** Awa kullamā ‘āhadū ‘ahdan nabażahū farīqum minhum, bal akṡaruhum lā yu'minūn(a).
- **Terjemahan Indonesia (Bimas, atribusi 2019 DRAF):** Mengapa setiap kali mereka mengikat janji, sekelompok mereka melanggarnya? Bahkan, sebagian besar mereka tidak beriman.
- **Terjemahan Inggris (Saheeh International):** Is it not [true] that every time they took a covenant a party of them threw it away? But, [in fact], most of them do not believe.
- **Waqf (Tanzil):** ۚ ×1 (sesudah *minhum*, token mandiri #7).
  Bimas: ۗ ×1 (sesudah *minhum*, token mandiri #7) —
  **tanda berbeda, posisi sama** (T-08).
- **Catatan:** ayat terpendek rentang ini (10 token, sama dengan
  2:99). Tidak ada sisipan kurung pada 2019 ayat ini. Transliterasi
  Bimas menulis *farīqun minhum* sebagai "farīqum minhum" (tanwin +
  mīm) (T-03). Bimas menulis *ʿahdan* dengan tanwin + syaddah pada
  nūn ("عَهْدًا نَّبَذَهٗ") dan *farīqun* dengan tanwin + syaddah
  pada mīm ("فَرِيْقٌ مِّنْهُمْ") — Tanzil tanpa syaddah pada kedua
  lokus itu (T-02). Bandingkan *ʿāhadū ʿahdan* (1×), *nabadzahū
  farīqun minhum* (1×), dan *bal akṡaruhum lā yu'minūn* (1×, §3.6);
  *farīqun minhum* sendiri 9×, *ʿahdan* 4×.

### §3.6 — Paralelisme lintas-surah (sudah diperiksa kata-per-kata dari berkas Tanzil)

Pencarian dilakukan programatik atas berkas Tanzil v1.1 dengan normalisasi yang sama seperti dossier 2:91–95 (penghapusan diakritik/tatweel/tanda kecil, pemetaan dagger alif → alif, alif waslah → alif, hamzah kursi → huruf dasar, hamzah lepas dihapus, ى → ي, ṣilah kecil U+06E5/U+06E6 dihapus). Angka "×" adalah jumlah kemunculan rangkaian itu di seluruh Al-Qur'an menurut berkas Tanzil. Paralelisme adalah perbandingan, bukan tafsir — jangan jadikan ayat paralel sebagai "tafsir" ayat ini tanpa label perbandingan (D-13).

- **2:96 vs 2:94–95 — pasangan tantangan-jawaban, JANGAN dipisahkan.** Hasil terpenting rentang ini: **tidak ada satu pun bigram bersama** antara 2:96 dan 2:94, dan tidak ada satu pun bigram bersama antara 2:96 dan 2:95 (juga tidak ada trigram bersama). Token bersama hanya kata fungsi dan dua kata isi: 2:94 vs 2:96 — *an-nās, in, min*; 2:95 vs 2:96 — *bimā, wa-Allāh*. Kaitan 2:94–95 ↔ 2:96 bersifat **tematik dan struktural, bukan leksikal**: 2:94 menantang mereka meminta kematian (*fa-tamannaw al-mawt*, 2×: 2:94, 62:6), 2:95 menjawab mereka tidak akan pernah menginginkannya (*wa-lan yatamannawhu abadan bimā qaddamat aydīhim*, 1×), dan 2:96 membalikkan klaim itu — mereka justru paling loba akan hidup (*wa-la-tajidannahum aḥraṣa an-nāsi ʿalā ḥayāh*, 1×, hanya di 2:96; *yawaddu aḥaduhum law yuʿammaru alfa sanah*, 1×, hanya di 2:96). Kedua rentang ditutup dengan pola yang sejajar: 2:95 *wa-Allāhu ʿalīmun biẓ-ẓālimīn* (**4×**: 2:95, 2:246, 9:47, 62:7) vs 2:96 *wa-Allāhu baṣīrun bimā yaʿmalūn* (**3×**: 2:96, 3:163, 5:71). Jangan kutip 2:94–95 sebagai "ayat yang sama" dengan 2:96, dan jangan tampilkan 2:96 tanpa 2:94–95.
- **2:96 — frasa lain.** *Wa-mā huwa bi-muzahzihihi mina al-ʿadhābi an yuʿammara* (8 token) **1×, hanya di 2:96**; *wa-mina alladhīna ashrakū* (3 token) **2×**: 2:96, 3:186; *alfa sanah* (2 token) **4×**: 2:96, 29:14, 32:5, 70:4; kata *yawaddu* **5×**: 2:96, 2:105, 4:42, 15:2, 70:11.
- **2:97 vs 2:98 — pasangan pembuka yang sama.** Rangkaian *man kāna ʿaduwwan* (3 token) muncul **2×, hanya pada 2:97 dan 2:98**. 2:97 membatasi musuh pada Jibril (*qul man kāna ʿaduwwan li-Jibrīl*, 1×, hanya di 2:97); 2:98 memperluasnya (*man kāna ʿaduwwan lillāh wa-malā'ikatihi wa-rusulihi wa-Jibrīl wa-Mīkāl*, 1×, hanya di 2:98). Jangan samakan cakupan kedua ayat itu.
- **2:97 — frasa lain.** *Fa-innahū nazzalahū ʿalā qalbika* (4 token) **1×, hanya di 2:97**; *muṣaddiqan limā bayna yadayhi* (4 token) **6×**: 2:97, 3:3, 5:46, 5:48, 35:31, 46:30; *bi-idhni Allāh* (2 token) **16×** — frasa umum, bukan penanda khusus ayat ini; *wa-hudan wa-bushrā lil-mu'minīn* (dengan wāw, 4 token) **1×, hanya di 2:97** — sedangkan *hudan wa-bushrā lil-mu'minīn* (tanpa wāw) **1×** di 27:2, dan 16:102 memakai *hudan wa-bushrā lil-muslimīn* (bukan *lil-mu'minīn*). Nama *Jibrīl* **3×**: 2:97, 2:98, 66:4.
- **2:98 — Mīkāl.** *Fa-inna Allāha ʿaduwwun lil-kāfirīn* (4 token) **1×, hanya di 2:98**; nama *Mīkāl* **1×, hanya di 2:98** — satu-satunya penyebutan Mikail dalam Al-Qur'an.
- **2:99 — ayat-ayat yang jelas.** Rangkaian *wa-laqad anzalnā ilayka āyātin bayyināt* (5 token) **1×, hanya di 2:99**; *āyātin bayyināt* (2 token) **8×**: 2:99, 3:97, 17:101, 22:16, 24:1, 29:49, 57:9, 58:5; *wa-mā yakfuru bihā illā al-fāsiqūn* (5 token) **1×, hanya di 2:99**.
- **2:100 — pelanggaran janji.** Rangkaian *awa-kullamā ʿāhadū ʿahdan nabadzahū farīqun minhum* (6 token) **1×, hanya di 2:100**; *ʿāhadū ʿahdan* (2 token) **1×**; *nabadzahū farīqun minhum* (3 token) **1×**; *bal akṡaruhum lā yu'minūn* (4 token) **1×, hanya di 2:100** — tetapi *bal akṡaruhum* sendiri **8×** dan *farīqun minhum* **9×** (2:75, 2:100, 3:23, 4:77, 9:117, 24:47, 24:48, 30:33, 33:13); kata *ʿahdan* **4×**: 2:80, 2:100, 19:78, 19:87; kata *awa-kullamā* **1×, hanya di 2:100**.

### §3.7 — Perbedaan redaksi terjemahan Indonesia antar sumber

Tiga redaksi terbukti beredar untuk rentang ini (D-05). **Redaksi lama (pra-2019)** — AlQuranCloud `id.indonesian`, diambil langsung 2026-11-30 oleh tim teks (tim validasi tidak dapat mengakses AlQuranCloud sesi ini, D-46):

- 2:96: Dan sungguh kamu akan mendapati mereka, manusia yang paling loba kepada kehidupan (di dunia), bahkan (lebih loba lagi) dari orang-orang musyrik. Masing-masing mereka ingin agar diberi umur seribu tahun, padahal umur panjang itu sekali-kali tidak akan menjauhkannya daripada siksa. Allah Maha Mengetahui apa yang mereka kerjakan.
- 2:97: Katakanlah: "Barang siapa yang menjadi musuh Jibril, maka Jibril itu telah menurunkannya (Al Quran) ke dalam hatimu dengan seizin Allah; membenarkan apa (kitab-kitab) yang sebelumnya dan menjadi petunjuk serta berita gembira bagi orang-orang yang beriman.
- 2:98: Barang siapa yang menjadi musuh Allah, malaikat-malaikat-Nya, rasul-rasul-Nya, Jibril dan Mikail, maka sesungguhnya Allah adalah musuh orang-orang kafir.
- 2:99: Dan sesungguhnya Kami telah menurunkan kepadamu ayat-ayat yang jelas; dan tak ada yang ingkar kepadanya, melainkan orang-orang yang fasik.
- 2:100: Patutkah (mereka ingkar kepada ayat-ayat Allah), dan setiap kali mereka mengikat janji, segolongan mereka melemparkannya? Bahkan sebagian besar dari mereka tidak beriman.

**Redaksi 2019** (Bimas baca langsung, §3.1–§3.5) berbeda dari redaksi lama pada kelima ayat, antara lain: "paling loba" → "paling tamak", "sekali-kali tidak akan menjauhkannya daripada siksa" → "tidak akan menjauhkan mereka dari azab", **"Allah Maha Mengetahui" → "Allah Maha Melihat"** (2:96, D-36); "Barang siapa yang menjadi musuh Jibril, maka Jibril itu telah menurunkannya" → "Siapa yang menjadi musuh Jibril?" + "Padahal, dialah yang telah menurunkan", "dengan seizin Allah" → "dengan izin Allah" (2:97); "Barang siapa yang … maka sesungguhnya Allah adalah musuh" → "Siapa yang … sesungguhnya Allah adalah musuh" (2:98); "Dan sesungguhnya Kami telah menurunkan kepadamu" → "Sungguh, Kami benar-benar telah menurunkan … kepadamu (Nabi Muhammad)" (2:99); "Patutkah (mereka ingkar kepada ayat-ayat Allah), dan setiap kali" → "Mengapa setiap kali", "segolongan mereka melemparkannya" → "sekelompok mereka melanggarnya" (2:100). Ejaan lama yang hilang pada 2019: "Al Quran", "loba", "daripada siksa", "seizin", "Patutkah".

**Varian B — Quran.com API resource 33 (redaksi ketiga, BUKAN 2019 dan bukan redaksi lama; jangan sebut "2019")** — berbeda dari 2019 pada kelima ayat; pola sistematisnya (pembuka "Dan", "(Alquran)" tanpa tanda hubung, "(Muhammad)" tanpa "Nabi", "Maha melihat" huruf kecil) berlaku sebagai alat uji: 2:96 — pembuka "Engkau (Nabi Muhammad)" (2019) vs "Dan sungguh, engkau (Muhammad)" (res 33), "Tiap-tiap orang (dari) mereka" vs "Masing-masing dari mereka,", "Allah Maha Melihat" vs "Allah Maha melihat", plus penanda catatan kaki `<sup foot_note=134993>1</sup>` sesudah "musyrik." (D-28); 2:97 — bentuk tanya 2019 vs bentuk syarat res 33 dengan sisipan "(ketahuilah)", "(Al-Qur'an)" vs "(Alquran)"; 2:98 — "sesungguhnya Allah adalah musuh orang-orang kafir." vs "maka sesungguhnya Allah musuh bagi orang-orang kafir." (tanpa "adalah", plus "bagi"); 2:99 — "Sungguh, Kami benar-benar telah menurunkan … (Nabi Muhammad)" vs "Dan sungguh, Kami telah menurunkan … (Muhammad)"; 2:100 — "Bahkan, sebagian besar mereka tidak beriman." vs "Sedangkan sebagian besar mereka tidak beriman." (pembuka "Dan").

**Saheeh International — AlQuranCloud `en.sahih` vs Quran.com resource 20:** identik kata-per-kata pada 2:99 dan 2:100; berbeda penyajian pada 3 ayat (D-05): 2:96 — resource 20 memakai "Allāh" bermacron (×2), sedangkan AlQuranCloud "Allah"; 2:97 — resource 20 memakai "[i.e., the Qur'ān]" sedangkan AlQuranCloud "the Qur'an", "[O Muḥammad]" vs "[O Muhammad]", dan "Allāh" bermacron vs "Allah"; 2:98 — resource 20 memakai "Allāh" bermacron (×2), sedangkan AlQuranCloud "Allah".

### §3.8 — Catatan kaki Kemenag 2019

- **Laman Bimas: TIDAK ADA catatan kaki pada 2:96–100.** Kelima ayat tidak memuat satu pun tombol `bi-footnote-ref` ("Catatan Kaki #") pada terjemahannya, baik dalam HTML yang dirender maupun dalam objek JSON terstruktur (RSC payload). Penomoran catatan kaki Al-Baqarah di laman Bimas: #4 (2:1) … #31 (2:67), lalu melompat ke #32 (2:102) — **tidak ada catatan kaki pada 2:68–101**, termasuk rentang ini. Status: temuan laman (bukan cetakan) — atribusi "tidak ada catatan kaki pada rentang ini" tetap DRAF sampai dicocokkan ke PDF/cetakan resmi LPMQ 2019 (D-27).
- **Isi catatan kaki Bimas tidak termuat di HTML laman.** Tombol "Catatan Kaki #" pada ayat-ayat lain hanya memuat nomor, tanpa teks catatan kaki; tidak ada jalur API di laman yang memuat teksnya. Isi catatan kaki Kemenag 2019 karena itu belum bisa dikutip dari laman — perlu cek cetakan atau klik langsung di browser (D-27).
- **Quran.com resource 33: ADA penanda catatan kaki pada 2:96.** Teks JSON API `by_key/2:96` (translations 33) memuat `<sup foot_note=134993>1</sup>` sesudah kata "musyrik." — penanda catatan kaki pertama dan satu-satunya pada rentang ini di sumber mana pun. **Isi catatan kaki itu belum terambil**: endpoint `api.quran.com/api/v4/footnotes/134993` mengembalikan 404, endpoint `quran/translations/33?verse_key=2:96` memuat penandanya tetapi bukan isinya, dan teks laman `quran.com/2/96?translations=33` menampilkan angka "1" tanpa isi catatan kaki (D-28). Resource 20 dan resource 33 pada 2:97–100: tidak ada penanda catatan kaki. Apakah catatan kaki res 33 no. 1 ini berhubungan dengan catatan kaki Bimas (yang tidak ada pada 2:96) belum dapat diputuskan — perlu cek manual di laman/browser.
## §4 — Anotasi kata

### Catatan encoding (dihitung programatik dari berkas Tanzil)

Dihitung dengan skrip Python langsung dari berkas Tanzil (baris `2|96` s.d. `2|100`); angka di bawah adalah hitungan codepoint, bukan perkiraan. Koordinator memeriksa ulang secara independen: semua angka cocok.


| Tanda | 2:96 | 2:97 | 2:98 | 2:99 | 2:100 | Total |
|---|---|---|---|---|---|---|
| Tatweel U+0640 | 0 | 0 | 0 | 0 | 0 | **0** |
| Dagger alif U+0670 | 2 | 2 | 3 | 3 | 1 | **11** |
| Alif waslah U+0671 | 4 | 1 | 1 | 1 | 0 | **7** |
| Maddah U+0653 | 0 | 0 | 1 | 2 | 0 | **3** |
| Maddah kecil U+06E4 | 0 | 0 | 0 | 0 | 0 | 0 |
| Mīm kecil iqlab U+06E2 | 1 | 0 | 0 | 0 | 0 | **1** |
| Mīm kecil U+06ED | 0 | 0 | 0 | 1 | 0 | **1** |
| Nol kecil U+06DF | 1 | 0 | 0 | 0 | 1 | **2** |
| Ṣilah yā' kecil U+06E6 | 1 | 0 | 2 | 0 | 0 | **3** |
| Ṣilah wāw kecil U+06E5 | 0 | 2 | 0 | 0 | 1 | **3** |
| Hamzah atas U+0654 | 0 | 0 | 0 | 0 | 0 | 0 |
| Hamzah bawah U+0655 | 0 | 0 | 0 | 0 | 0 | 0 |
| Alif maqṣūrah U+0649 | 1 | 3 | 1 | 0 | 0 | **5** |
| Yā' kecil U+06E7 | 0 | 0 | 0 | 0 | 0 | 0 |
| Waqf ۖ U+06D6 | 0 | 0 | 0 | 1 | 0 | **1** |
| Waqf ۗ U+06D7 | 1 | 0 | 0 | 0 | 0 | **1** |
| Waqf ۚ U+06DA | 1 | 0 | 0 | 0 | 1 | **2** |
| Rub' ۞ U+06DE | 0 | 0 | 0 | 0 | 0 | 0 |
| Sajdah | 0 | 0 | 0 | 0 | 0 | 0 |

- **Tatweel 0×** — tidak ada tatweel pada rentang ini; deret
  antar-rentang menjadi 0/4/1/1/1/0/0/5/0/1/0/1/1/1/**0**. Jangan
  generalisasi "Tanzil selalu memakai tatweel pada *malā'ikah* /
  *āyāt* / *bayyināt* / *al-fāsiqūn* / *ʿāhadū*" — pada rentang ini
  Tanzil menulis kelima kata itu tanpa tatweel (2:98–100),
  sementara Quran.com menambahkannya (T-07, T-17).
- **Dagger alif 11** — lokus: 2:96 *ʿalā, ḥayāh*; 2:97 *ʿalā,
  bushrā*; 2:98 *malā'ikatihi, Mīkāl, lil-kāfirīn*; 2:99 *āyātin,
  bayyinātin, al-fāsiqūn*; 2:100 *ʿāhadū*.
- **Alif waslah 7** — lokus: 2:96 *an-nās, alladhīna, al-ʿadhāb,
  wa-Allāh* (terbanyak rentang ini, 4×); 2:97 *Allāh*; 2:98
  *Allāh*; 2:99 *al-fāsiqūn*; 2:100 **0×** — satu-satunya ayat
  rentang ini tanpa alif waslah.
- **Maddah U+0653 3×:** 2:98 *malā'ikatihi*; 2:99 *anzalnā, bihā*.
  2:96, 2:97, 2:100 0×. Maddah kecil U+06E4 0× pada Tanzil — tetapi
  Bimas memakai U+06E4 ×1 pada rentang ini (2:98, T-02).
- **Mīm kecil iqlab U+06E2 1×:** 2:96 *baṣīrun* (tanwin sebelum
  bā'). **Mīm kecil U+06ED 1×:** 2:99 *āyātin* (tanwin sebelum bā'
  — ditulis dengan mīm kecil rendah, bukan mīm iqlab U+06E2 seperti
  pada Bimas; lihat T-02).
- **Nol kecil U+06DF 2×:** 2:96 *ashrakū*; 2:100 *ʿāhadū* — keduanya
  alif zaidah sesudah wāw jamak (alif fāriqah). 2:97, 2:98, 2:99 0×
  (tidak ada wāw jamak ber-alif).
- **Ṣilah yā' kecil U+06E6 3×:** 2:96 *bi-muzahzihihi*; 2:98
  *malā'ikatihi, rusulihi*. **Ṣilah wāw kecil U+06E5 3×:** 2:97
  *fa-innahū, nazzalahū*; 2:100 *nabadzahū*. Bimas menulis kelima
  lokus ṣilah ini dengan U+0656/U+0657 (T-02).
- **Hamzah atas U+0654 0× dan hamzah bawah U+0655 0×** — tidak ada
  pada rentang ini (berbeda dari 2:94 yang memakai hamzah atas).
  Bimas memakai hamzah bawah U+0655 ×1 pada rentang ini (2:98,
  T-02).
- **Alif maqṣūrah U+0649 5×:** 2:96 *ʿalā*; 2:97 *ʿalā, hudan,
  bushrā* (terbanyak rentang ini, 3×); 2:98 *Mīkāl*. 2:99 dan 2:100
  0×.
- **Yā' kecil U+06E7 0×** — tidak ada pada rentang ini.
- **Waqf total 4** (ۖ ×1, ۗ ×1, ۚ ×2) — semuanya token mandiri pada
  Tanzil. Tidak ada tanda rub' ۞ dan tidak ada sajdah pada rentang
  ini.
- **Quran.com `text_uthmani` vs Tanzil (T-07):** identik byte-per-byte
  pada 2:96 dan 2:97 (2/5); panjang karakter: 2:96 Tanzil 226 vs
  Quran.com 226; 2:97 160 vs 160; 2:98 121 vs 123; 2:99 95 vs 98;
  2:100 95 vs 96. Selisih seluruhnya berupa sisipan tatweel
  Quran.com: 2:98 +2 (*malā'ikatihi, lil-kāfirīn*); 2:99 +3
  (*āyātin, bayyinātin, al-fāsiqūn*); 2:100 +1 (*ʿāhadū*). Total
  +6 tatweel. Jangan salin tatweel Quran.com ke kolom Arab; kolom
  Arab otoritatif tetap Tanzil.
- **AlQuranCloud `quran-uthmani` vs Tanzil (T-20):** berbeda pada
  **5/5 ayat** — seluruhnya penambahan mīm kecil, pola sistematis:
  2:96 +U+06E2 ×2 (sesudah *ḥayātin* dan *sanatin*; Tanzil hanya
  memakai U+06E2 pada *baṣīrun*); 2:97 +U+06ED ×3 (sesudah
  *ʿaduwwan, muṣaddiqan, hudan*); 2:98 +U+06ED ×2 (sesudah
  *ʿaduwwan, ʿaduwwun*); 2:99 +U+06E2 ×1 (sesudah *bayyinātin* —
  Tanzil memakai U+06ED pada *āyātin* di ayat yang sama); 2:100
  +U+06ED ×2 (sesudah *ʿahdan, farīqun*). Panjang karakter: 2:96
  228 vs 226; 2:97 163 vs 160; 2:98 123 vs 121; 2:99 96 vs 95;
  2:100 97 vs 95. Jangan pakai AlQuranCloud sebagai saksi teks Arab.

### Hitungan token

| Ayat | QAC | Quran.com API v4* | Tanzil (pisah-spasi minus penanda) | Selisih |
|---|---|---|---|---|
| 2:96 | 25 | 25 | 25 | 0 |
| 2:97 | 18 | 18 | 18 | 0 |
| 2:98 | 12 | 12 | 12 | 0 |
| 2:99 | 10 | 10 | 10 | 0 |
| 2:100 | 10 | 10 | 10 | 0 |
| **Total** | **75** | **75** | **75** | **0** |

\* API v4 mengembalikan 26/19/13/11/11 "words" mentah karena penanda
akhir ayat ikut terhitung sebagai satu word (`char_type_name` "end");
dikurangi penanda itu = 25/18/12/10/10, cocok dengan QAC dan Tanzil.
Hitungan pisah-spasi dari berkas Tanzil (termasuk token penanda yang
berdiri sendiri): 2:96 = 27, 2:97 = 18, 2:98 = 12, 2:99 = 11,
2:100 = 11; total 79. Tanpa token penanda (ۚ+ۗ 2:96, ۖ 2:99, ۚ 2:100):
**total 75** — sama persis dengan QAC dan Quran.com. Tidak ada selisih
segmentasi jenis *yā ayyuhā* (2:21), *yā Ādamu* (2:33/2:35), atau
pemisahan prefiks (2:40) pada kelima ayat ini. **2:96 (25 token)
adalah ayat terpanjang rentang ini.** **QAC terverifikasi** pada
rentang ini (T-19): halaman word-by-word menampilkan pasangan ayat
(96+97) dan bertiga (98+99+100); meminta `verse=97` mengembalikan
halaman yang sama dengan `verse=96`, dan meminta `verse=99` atau
`verse=100` mengembalikan halaman yang sama dengan `verse=98`
(paginasi berkelompok, bukan bug off-by-one seperti 2:81–85). Hitungan token lewat tautan morfologi: 25/18/12/10/10,
cocok dengan Quran.com API dan Tanzil. Kumulatif Juz 1 s.d. 2:100 =
**1.665 token** (1.590 s.d. 2:95 + 75). Penetapan akar/lema per token
diserahkan ke tim morfologi berdasarkan hitungan ini.

Kolom transliterasi pada tabel di bawah memakai gaya QAC, bukan SKB 1987 Bimas (§3 memakai SKB 1987) — jangan dicampur (M-05, D-04). Kolom Arab mengikuti segmentasi QAC, yang identik 1:1 dengan pisah-spasi berkas Tanzil v1.1 (tanpa token penanda waqf/rub' yang berdiri sendiri).


### Tabel anotasi per token — QS 2:96 (25 token; 16 berkonten + 9 fungsi + 0 nama diri)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| وَلَتَجِدَنَّهُمْ | walatajidannahum | 2:96:1 | w-j-d | dan sungguh kamu akan mendapati mereka (muḍāriʿ bentuk I, 2ms + lām tawqīd + nūn tawqīd + ḍamīr mafʿūl 3mp) | TERVALIDASI (sesi ini) |
| أَحْرَصَ | aḥraṣa | 2:96:2 | ḥ-r-ṣ | paling loba (ism tafḍīl, wazan afʿal, manṣūb; mafʿūl bih kedua *tajidanna* — M-07) | TERVALIDASI (sesi ini) |
| ٱلنَّاسِ | l-nāsi | 2:96:3 | n-w-s | manusia (jamak, majrūr; muḍāf ilayh *aḥraṣ*) | **DRAF** (akar diperdebatkan, §4) |
| عَلَىٰ | ʿalā | 2:96:4 | — (ḥarf jarr) | terhadap (mutaʿalliq *aḥraṣ*) | fungsi, tanpa akar |
| حَيَوٰةٍ | ḥayātin | 2:96:5 | ḥ-y-y | kehidupan (majrūr sesudah *ʿalā*) | TERVALIDASI (sesi ini) |
| وَمِنَ | wamina | 2:96:6 | — (wāw + *min*) | dan daripada (mutaʿalliq *aḥraṣ*) | fungsi, tanpa akar |
| ٱلَّذِينَ | alladhīna | 2:96:7 | — (ism mawṣūl) | (orang-orang) yang (majrūr sesudah *min*; ṣilah *ashrakū*) | fungsi, tanpa akar |
| أَشْرَكُوا۟ | ashrakū | 2:96:8 | sh-r-k | mempersekutukan (Allah) (māḍī bentuk IV, 3mp; ṣilah *alladhīna*) | TERVALIDASI (sesi ini) |
| يَوَدُّ | yawaddu | 2:96:9 | w-d-d | menginginkan (muḍāriʿ marfūʿ 3ms) | TERVALIDASI (sesi ini) |
| أَحَدُهُمْ | aḥaduhum | 2:96:10 | ʾ-ḥ-d | seorang dari mereka (marfūʿ; fāʿil *yawaddu*; + ḍamīr 3mp) | TERVALIDASI (sesi ini) |
| لَوْ | law | 2:96:11 | — (ḥarf maṣdarī) | seandainya (mutaʿalliq *yawaddu*; ṣilah *yuʿammaru*) | fungsi, tanpa akar |
| يُعَمَّرُ | yuʿammaru | 2:96:12 | ʿ-m-r | diberi umur (panjang) (muḍāriʿ mabnī majhūl bentuk II, 3ms marfūʿ; ṣilah *law*) | TERVALIDASI (sesi ini) |
| أَلْفَ | alfa | 2:96:13 | ʾ-l-f | seribu (manṣūb; ẓarf zamān *yuʿammaru*) | TERVALIDASI (sesi ini) |
| سَنَةٍ | sanatin | 2:96:14 | s-n-w | tahun (majrūr; muḍāf ilayh *alf*) | TERVALIDASI (sesi ini) |
| وَمَا | wamā | 2:96:15 | — (wāw + *mā* nāfiyah) | dan tidak (menafikan *huwa bi-muzaḥziḥihi*) | fungsi, tanpa akar |
| هُوَ | huwa | 2:96:16 | — (ḍamīr) | dia (itu) (mubtada' — *huwa bi-muzaḥziḥihi*) | fungsi, tanpa akar |
| بِمُزَحْزِحِهِۦ | bimuzaḥziḥihi | 2:96:17 | z-ḥ-z-ḥ | (yang) menjauhkannya (ism fāʿil bentuk II dari akar kuadriliteral *zaḥzaḥa*, majrūr sesudah *bi*; + ḍamīr 3ms; khabar *huwa* — M-06) | TERVALIDASI (sesi ini) |
| مِنَ | mina | 2:96:18 | — (ḥarf jarr) | dari (mutaʿalliq *muzaḥziḥ*) | fungsi, tanpa akar |
| ٱلْعَذَابِ | l-ʿadhābi | 2:96:19 | ʿ-dh-b | azab (majrūr sesudah *min*) | TERVALIDASI (sesi ini) |
| أَن | an | 2:96:20 | — (ḥarf maṣdarī) | bahwa (maṣdar muʾawwal fāʿil *muzaḥziḥ*) | fungsi, tanpa akar |
| يُعَمَّرَ | yuʿammara | 2:96:21 | ʿ-m-r | diberi umur (panjang) (muḍāriʿ mabnī majhūl bentuk II, 3ms manṣūb sesudah *an*; akar sama dengan 2:96:12) | TERVALIDASI (sesi ini) |
| وَٱللَّهُ | wal-lahu | 2:96:22 | a-l-h | dan Allah (marfūʿ; mubtada' — *Allāhu baṣīr*) | **DRAF** (akar diperdebatkan, §4) |
| بَصِيرٌۢ | baṣīrun | 2:96:23 | b-ṣ-r | Maha Melihat (ṣifah mubālaghah, marfūʿ; khabar *Allāh*) | TERVALIDASI (sesi ini) |
| بِمَا | bimā | 2:96:24 | — (bi + mā mawṣūl) | terhadap apa (yang) (mutaʿalliq *baṣīr*) | fungsi, tanpa akar |
| يَعْمَلُونَ | yaʿmalūna | 2:96:25 | ʿ-m-l | mereka kerjakan (muḍāriʿ marfūʿ 3mp; ṣilah *mā*) | TERVALIDASI (sesi ini) |

### Tabel anotasi per token — QS 2:97 (18 token; 13 berkonten + 4 fungsi + 1 nama diri)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| قُلْ | qul | 2:97:1 | q-w-l | katakanlah (amr bentuk I, 2ms) | TERVALIDASI (sesi ini) |
| مَن | man | 2:97:2 | — (ism sharṭ) | barang siapa (mubtada' — *man kāna ʿaduwwan…*) | fungsi, tanpa akar |
| كَانَ | kāna | 2:97:3 | k-w-n | adalah (māḍī nāqiṣ, 3ms; fiʿl sharṭ) | TERVALIDASI (sesi ini) |
| عَدُوًّا | ʿaduwwan | 2:97:4 | ʿ-d-w | musuh (manṣūb; khabar *kāna*) | TERVALIDASI (sesi ini) |
| لِّجِبْرِيلَ | lijib'rīla | 2:97:5 | — (nama diri) | terhadap Jibril (lām + nama diri, majrūr; mutaʿalliq *ʿaduww*; QAC: PN) | nama diri, tanpa akar |
| فَإِنَّهُۥ | fa-innahu | 2:97:6 | — (fā' + *inna* + ḍamīr) | maka sesungguhnya dia (jawāb sharṭ; *huwa* ism *inna*) | fungsi, tanpa akar |
| نَزَّلَهُۥ | nazzalahu | 2:97:7 | n-z-l | menurunkannya (māḍī bentuk II, 3ms + ḍamīr mafʿūl 3ms; khabar *inna*) | TERVALIDASI (sesi ini) |
| عَلَىٰ | ʿalā | 2:97:8 | — (ḥarf jarr) | ke atas (mutaʿalliq *nazzala*) | fungsi, tanpa akar |
| قَلْبِكَ | qalbika | 2:97:9 | q-l-b | hatimu (majrūr sesudah *ʿalā*; + ḍamīr 2ms) | TERVALIDASI (sesi ini) |
| بِإِذْنِ | bi-idh'ni | 2:97:10 | ʾ-dh-n | dengan izin (majrūr sesudah *bi*; ḥāl *nazzala*) | TERVALIDASI (sesi ini) |
| ٱللَّهِ | l-lahi | 2:97:11 | a-l-h | Allah (majrūr; muḍāf ilayh *idhn*) | **DRAF** (akar diperdebatkan, §4) |
| مُصَدِّقًا | muṣaddiqan | 2:97:12 | ṣ-d-q | (yang) membenarkan (ism fāʿil bentuk II, manṣūb; ḥāl) | TERVALIDASI (sesi ini; saksi 2:89:7, 2:91:18) |
| لِّمَا | limā | 2:97:13 | — (li + mā mawṣūl) | terhadap apa (yang) (mutaʿalliq *muṣaddiq*) | fungsi, tanpa akar |
| بَيْنَ | bayna | 2:97:14 | b-y-n | di antara/di hadapan (ẓarf makān, manṣūb; QAC: LOC **dan** berakar — M-01) | TERVALIDASI (sesi ini) |
| يَدَيْهِ | yadayhi | 2:97:15 | y-d-y | kedua tangannya (dual *yad*, majrūr; muḍāf ilayh *bayna*; + ḍamīr 3ms) | TERVALIDASI (sesi ini; saksi 2:95:6 *aydīhim*) |
| وَهُدًى | wahudan | 2:97:16 | h-d-y | dan petunjuk (manṣūb; maʿṭūf pada *muṣaddiqan*) | TERVALIDASI (sesi ini) |
| وَبُشْرَىٰ | wabush'rā | 2:97:17 | b-sh-r | dan kabar gembira (manṣūb; maʿṭūf) | TERVALIDASI (sesi ini) |
| لِلْمُؤْمِنِينَ | lil'mu'minīna | 2:97:18 | ʾ-m-n | bagi orang-orang yang beriman (jamak *muʾmin*, ism fāʿil bentuk IV, majrūr sesudah *li*) | TERVALIDASI (sesi ini) |

### Tabel anotasi per token — QS 2:98 (12 token; 8 berkonten + 2 fungsi + 2 nama diri)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| مَن | man | 2:98:1 | — (ism sharṭ) | barang siapa (mubtada' — *man kāna ʿaduwwan…*) | fungsi, tanpa akar |
| كَانَ | kāna | 2:98:2 | k-w-n | adalah (māḍī nāqiṣ, 3ms; fiʿl sharṭ; akar sama dengan 2:97:3) | TERVALIDASI (sesi ini) |
| عَدُوًّا | ʿaduwwan | 2:98:3 | ʿ-d-w | musuh (manṣūb; khabar *kāna*; akar sama dengan 2:97:4) | TERVALIDASI (sesi ini) |
| لِّلَّهِ | lillahi | 2:98:4 | a-l-h | terhadap Allah (majrūr; mutaʿalliq *ʿaduww*) | **DRAF** (akar diperdebatkan, §4) |
| وَمَلَٰٓئِكَتِهِۦ | wamalāikatihi | 2:98:5 | m-l-k | dan malaikat-malaikat-Nya (jamak *malak*, majrūr; + ḍamīr 3ms) | TERVALIDASI (sesi ini) |
| وَرُسُلِهِۦ | warusulihi | 2:98:6 | r-s-l | dan rasul-rasul-Nya (jamak *rasūl*, majrūr; + ḍamīr 3ms) | TERVALIDASI (sesi ini) |
| وَجِبْرِيلَ | wajib'rīla | 2:98:7 | — (nama diri) | dan Jibril (nama diri, majrūr; QAC: PN) | nama diri, tanpa akar |
| وَمِيكَىٰلَ | wamīkāla | 2:98:8 | — (nama diri) | dan Mikail (nama diri, majrūr; QAC: PN) | nama diri, tanpa akar |
| فَإِنَّ | fa-inna | 2:98:9 | — (fā' + *inna*) | maka sesungguhnya (jawāb sharṭ) | fungsi, tanpa akar |
| ٱللَّهَ | l-laha | 2:98:10 | a-l-h | Allah (manṣūb; ism *inna*) | **DRAF** (akar diperdebatkan, §4) |
| عَدُوٌّ | ʿaduwwun | 2:98:11 | ʿ-d-w | musuh (marfūʿ; khabar *inna*; akar sama dengan 2:97:4) | TERVALIDASI (sesi ini) |
| لِّلْكَٰفِرِينَ | lil'kāfirīna | 2:98:12 | k-f-r | bagi orang-orang kafir (jamak *kāfir*, ism fāʿil bentuk I, majrūr sesudah *li*) | TERVALIDASI (sesi ini) |

### Tabel anotasi per token — QS 2:99 (10 token; 5 berkonten + 5 fungsi + 0 nama diri)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| وَلَقَدْ | walaqad | 2:99:1 | — (wāw + lām tawqīd + *qad*) | dan sungguh (pembuka penegasan) | fungsi, tanpa akar |
| أَنزَلْنَآ | anzalnā | 2:99:2 | n-z-l | Kami turunkan (māḍī bentuk IV, 1pl; akar sama dengan 2:97:7, bentuk berbeda) | TERVALIDASI (sesi ini) |
| إِلَيْكَ | ilayka | 2:99:3 | — (ilā + ḍamīr) | kepadamu (mutaʿalliq *anzalnā*) | fungsi, tanpa akar |
| ءَايَٰتٍۭ | āyātin | 2:99:4 | ʾ-y-y | ayat-ayat (jamak *āyah*, manṣūb; mafʿūl bih *anzalnā*; membawa mīm kecil U+06ED — M-08) | TERVALIDASI (sesi ini) |
| بَيِّنَٰتٍ | bayyinātin | 2:99:5 | b-y-n | yang jelas (ṣifah jamak, manṣūb; ṣifah *āyāt*; akar sama dengan *bayna* 2:97:14) | TERVALIDASI (sesi ini) |
| وَمَا | wamā | 2:99:6 | — (wāw + *mā* nāfiyah) | dan tidak (menafikan *yakfuru*) | fungsi, tanpa akar |
| يَكْفُرُ | yakfuru | 2:99:7 | k-f-r | mengingkari (muḍāriʿ marfūʿ 3ms) | TERVALIDASI (sesi ini) |
| بِهَآ | bihā | 2:99:8 | — (bi + ḍamīr) | terhadapnya (mutaʿalliq *yakfuru*) | fungsi, tanpa akar |
| إِلَّا | illā | 2:99:9 | — (adaḥ ḥaṣr) | kecuali (pengecualian *mā yakfuru… illā al-fāsiqūn*) | fungsi, tanpa akar |
| ٱلْفَٰسِقُونَ | l-fāsiqūna | 2:99:10 | f-s-q | orang-orang fasik (jamak *fāsiq*, ism fāʿil bentuk I, marfūʿ; fāʿil *yakfuru*) | TERVALIDASI (sesi ini) |

### Tabel anotasi per token — QS 2:100 (10 token; 6 berkonten + 4 fungsi + 0 nama diri)

| Arab | Transliterasi | Posisi | Akar | Arti / bentuk | Status |
|---|---|---|---|---|---|
| أَوَكُلَّمَا | awakullamā | 2:100:1 | — (hamzah istifhām + wāw + *kullamā*; QAC: T, halaman morfologi TIDAK menyatakan akar — M-02) | apakah setiap kali (ẓarf syarat; protasis *ʿāhadū…*) | fungsi, tanpa akar |
| عَٰهَدُوا۟ | ʿāhadū | 2:100:2 | ʿ-h-d | mereka mengikat (janji) (māḍī bentuk III, 3mp; fiʿl *kullamā*) | TERVALIDASI (sesi ini) |
| عَهْدًا | ʿahdan | 2:100:3 | ʿ-h-d | janji (manṣūb; mafʿūl bih *ʿāhadū*; akar sama dengan 2:100:2) | TERVALIDASI (sesi ini) |
| نَّبَذَهُۥ | nabadhahu | 2:100:4 | n-b-dh | melemparkannya (māḍī bentuk I, 3ms + ḍamīr mafʿūl 3ms; jawāb *kullamā*) | TERVALIDASI (sesi ini) |
| فَرِيقٌ | farīqun | 2:100:5 | f-r-q | segolongan (marfūʿ; fāʿil *nabadha*) | TERVALIDASI (sesi ini) |
| مِّنْهُم | min'hum | 2:100:6 | — (min + ḍamīr) | dari mereka (mutaʿalliq *farīq*) | fungsi, tanpa akar |
| بَلْ | bal | 2:100:7 | — (ḥarf iḍrāb) | bahkan (pengalih: *bal aktharuhum lā yuʾminūn*) | fungsi, tanpa akar |
| أَكْثَرُهُمْ | aktharuhum | 2:100:8 | k-th-r | kebanyakan mereka (ism tafḍīl, wazan afʿal, marfūʿ; mubtada'; + ḍamīr 3mp — M-07) | TERVALIDASI (sesi ini) |
| لَا | lā | 2:100:9 | — (ḥarf nafy) | tidak (menafikan *yuʾminūn*) | fungsi, tanpa akar |
| يُؤْمِنُونَ | yu'minūna | 2:100:10 | ʾ-m-n | beriman (muḍāriʿ bentuk IV, marfūʿ 3mp; khabar *akthar*) | TERVALIDASI (sesi ini) |


### Daftar akar dan status

**36 akar berbeda; 41 lema; 34 TERVALIDASI, 2 DRAF.**
Kolom "Saksi" menunjukkan di mana kalimat akar QAC diverifikasi: "sesi ini" = halaman morfologi dibuka dan kalimat akar diekstrak 2026-11-30 (75/75 halaman, HTTP 200, tanpa 429); rujukan dossier lama adalah saksi tambahan untuk akar yang sudah TERVALIDASI sebelumnya.

| Akar | Lema | Kemunculan | Saksi | Status |
|---|---|---|---|---|
| w-j-d | wajada | 2:96:1 | sesi ini | TERVALIDASI |
| ḥ-r-ṣ | aḥraṣ (ism tafḍīl) | 2:96:2 | sesi ini | TERVALIDASI |
| n-w-s | nās | 2:96:3 | sesi ini (QAC menyatakan n-w-s; diperdebatkan) | **DRAF** |
| ḥ-y-y | ḥayāh | 2:96:5 | sesi ini | TERVALIDASI |
| sh-r-k | ashraka (bentuk IV) | 2:96:8 | sesi ini | TERVALIDASI |
| w-d-d | wadda | 2:96:9 | sesi ini | TERVALIDASI |
| ʾ-ḥ-d | aḥad | 2:96:10 | sesi ini | TERVALIDASI |
| ʿ-m-r | ʿammara (bentuk II) | 2:96:12, 21 | sesi ini | TERVALIDASI |
| ʾ-l-f | alf | 2:96:13 | sesi ini | TERVALIDASI |
| s-n-w | sanah | 2:96:14 | sesi ini | TERVALIDASI |
| z-ḥ-z-ḥ | zaḥzaḥa (kuadriliteral); muzaḥziḥ (ism fāʿil bentuk II) | 2:96:17 | sesi ini | TERVALIDASI |
| ʿ-dh-b | ʿadhāb | 2:96:19 | sesi ini | TERVALIDASI |
| a-l-h | Allāh | 2:96:22; 2:97:11; 2:98:4, 10 | sesi ini (QAC menyatakan ʾ-l-h; diperdebatkan) | **DRAF** |
| b-ṣ-r | baṣīr | 2:96:23 | sesi ini | TERVALIDASI |
| ʿ-m-l | ʿamila | 2:96:25 | sesi ini | TERVALIDASI |
| q-w-l | qāla | 2:97:1 | sesi ini | TERVALIDASI |
| k-w-n | kāna | 2:97:3; 2:98:2 | sesi ini | TERVALIDASI |
| ʿ-d-w | ʿaduww | 2:97:4; 2:98:3, 11 | sesi ini | TERVALIDASI |
| n-z-l | nazzala (bentuk II); anzala (bentuk IV) | 2:97:7; 2:99:2 | sesi ini; 2:91:6, 11 | TERVALIDASI |
| q-l-b | qalb | 2:97:9 | sesi ini; 2:93:17 | TERVALIDASI |
| ʾ-dh-n | idhn | 2:97:10 | sesi ini | TERVALIDASI |
| ṣ-d-q | muṣaddiq (ism fāʿil bentuk II) | 2:97:12 | sesi ini; 2:89:7, 2:91:18 | TERVALIDASI |
| b-y-n | bayna; bayyinah | 2:97:14; 2:99:5 | sesi ini | TERVALIDASI |
| y-d-y | yad (dual *yadāni*) | 2:97:15 | sesi ini; 2:95:6 (*aydī*) | TERVALIDASI |
| h-d-y | hudan | 2:97:16 | sesi ini | TERVALIDASI |
| b-sh-r | bushrā | 2:97:17 | sesi ini | TERVALIDASI |
| ʾ-m-n | āmana (bentuk IV); muʾmin (ism fāʿil bentuk IV) | 2:97:18; 2:100:10 | sesi ini; 2:91:4, 9, 30 | TERVALIDASI |
| m-l-k | malak (jamak *malāʾikah*) | 2:98:5 | sesi ini | TERVALIDASI |
| r-s-l | rasūl (jamak *rusul*) | 2:98:6 | sesi ini | TERVALIDASI |
| k-f-r | kafara; kāfir (ism fāʿil bentuk I) | 2:98:12; 2:99:7 | sesi ini; 2:91:13, 2:93:19 | TERVALIDASI |
| ʾ-y-y | āyah (jamak *āyāt*) | 2:99:4 | sesi ini | TERVALIDASI |
| f-s-q | fāsiq (ism fāʿil bentuk I) | 2:99:10 | sesi ini | TERVALIDASI |
| ʿ-h-d | ʿāhada (bentuk III); ʿahd | 2:100:2, 3 | sesi ini | TERVALIDASI |
| n-b-dh | nabadha | 2:100:4 | sesi ini | TERVALIDASI |
| f-r-q | farīq | 2:100:5 | sesi ini | TERVALIDASI |
| k-th-r | akthar (ism tafḍīl) | 2:100:8 | sesi ini | TERVALIDASI |

Kontrol jumlah token berkonten per akar: w-j-d 1, ḥ-r-ṣ 1, n-w-s 1, ḥ-y-y 1, sh-r-k 1, w-d-d 1, ʾ-ḥ-d 1, ʿ-m-r 2, ʾ-l-f 1, s-n-w 1, z-ḥ-z-ḥ 1, ʿ-dh-b 1, a-l-h 4, b-ṣ-r 1, ʿ-m-l 1, q-w-l 1, k-w-n 2, ʿ-d-w 3, n-z-l 2, q-l-b 1, ʾ-dh-n 1, ṣ-d-q 1, b-y-n 2, y-d-y 1, h-d-y 1, b-sh-r 1, ʾ-m-n 2, m-l-k 1, r-s-l 1, k-f-r 2, ʾ-y-y 1, f-s-q 1, ʿ-h-d 2, n-b-dh 1, f-r-q 1, k-th-r 1 = **48 token berkonten** ✓ (43 TERVALIDASI + 5 DRAF: a-l-h ×4, n-w-s ×1).

**DRAF akar (2 akar):**

1. **a-l-h — *Allāh* (2:96:22, 2:97:11, 2:98:4, 2:98:10 — empat kemunculan): DRAF karena akar diperdebatkan** (standar §3, warisan dari dossier Al-Fatihah/2:1–5). Keempat halaman morfologi dibuka sesi ini dan menyatakan akar *hamza lām hā*; karena perdebatan menyangkut akar itu sendiri, status DRAF wajib.
2. **n-w-s — *an-nās* (2:96:3): DRAF karena akar diperdebatkan** (standar §3, warisan; alternatif ʾ-n-s). Halaman morfologi QAC 2:96:3 dibuka sesi ini dan menyatakan akar *nūn wāw sīn*; status DRAF mengikuti standar.

**Token fungsi — tanpa akar (24 token, bukan DRAF):** 2:96 (9): *ʿalā, wa-mina, alladhīna, law, wa-mā, huwa, mina, an, bi-mā*; 2:97 (4): *man, fa-innahū, ʿalā, li-mā*; 2:98 (2): *man, fa-inna*; 2:99 (5): *wa-laqad, ilayka, wa-mā, bi-hā, illā*; 2:100 (4): *awa-kullamā, min-hum, bal, lā*.
**Nama diri — tanpa akar (3 token):** *Jibrīl* (2:97:5, 2:98:7), *Mīkāl* (2:98:8) — ketiganya QAC: PN dan halaman morfologinya tidak menyatakan akar. Lafaz al-jalālah dihitung berkonten dengan akar DRAF warisan, seperti pada dossier-dossier sebelumnya. Kontrol: 48 + 24 + 3 = 75 ✓; per ayat: 2:96: 16 + 9 + 0 = 25 ✓; 2:97: 13 + 4 + 1 = 18 ✓; 2:98: 8 + 2 + 2 = 12 ✓; 2:99: 5 + 5 + 0 = 10 ✓; 2:100: 6 + 4 + 0 = 10 ✓.


### Catatan morfologi dan iʿrab yang memengaruhi makna

### Catatan ẓarf per lokus (M-01/M-02 — penerapan konvensi D-35 dossier 2:86–90)

- 2:97:14 *bayna* — QAC: LOC (location adverb). Halaman morfologi dibuka sesi ini dan menyatakan akar **b-y-n** ("The location adverb's triliteral root is *bā yā nūn*"). Dihitung berkonten. Akar yang sama muncul sebagai ṣifah *bayyināt* (2:99:5, ADJ, berakar b-y-n) — satu akar, dua lema (*bayna*, *bayyinah*).
- 2:100:1 *awa-kullamā* — QAC mensegmentasi sebagai hamzah istifhām + wāw zā'idah + *kullamā* (T, time adverb). Halaman morfologi dibuka sesi ini: **tidak menyatakan akar**. Dihitung fungsi, tanpa akar — preseden *kullamā* dossier 2:61–65 dan *lammā* (keduanya T tanpa akar). Kontras dengan *abadan* 2:95:3 (T **berakar** ʾ-b-d → berkonten, M-02 dossier 2:91–95): label T saja tidak menentukan; bukti halaman morfologi per lokus yang menentukan.
- **Tidak ada generalisasi per kelas kata**: *bayna* (LOC, berakar) diperlakukan berbeda dari *kullamā* (T, tanpa akar) karena bukti halaman morfologi QAC per lokus yang berbeda — persis seperti yang diminta penugasan.

### Akar-akar sensitif / perdebat pada rentang ini

- **"Musuh Jibril … musuh Allah" (2:97:4, 2:98:3, 2:98:11).** *ʿaduww* — akar **ʿ-d-w**, ketiga halaman morfologi (2:97:4, 2:98:3, 2:98:11) menyatakan akar *ʿayn dāl wāw* → TERVALIDASI. Kata yang sama dipakai untuk musuh Jibril (2:97:4, 2:98:3) dan untuk Allah sebagai musuh orang-orang kafir (2:98:11) — paralelisme ini berada di lapisan tafsir, bukan morfologi.
- **"Paling loba terhadap kehidupan" (2:96:2, 2:96:5).** *aḥraṣa* — akar **ḥ-r-ṣ**, halaman morfologi 2:96:2 menyatakan akar *ḥā rā ṣād* → TERVALIDASI. *ḥayātin* — akar **ḥ-y-y**, halaman morfologi 2:96:5 menyatakan akar *ḥā yā yā* → TERVALIDASI.
- **"Tidak menjauhkannya dari azab" (2:96:17–19).** *bi-muzaḥziḥihi* — akar **kuadriliteral z-ḥ-z-ḥ**, halaman morfologi 2:96:17 menyatakan akar *zāy ḥā zāy ḥā* dan melabel ism fāʿil bentuk II → TERVALIDASI (M-06). *al-ʿadhābi* — akar **ʿ-dh-b**, halaman morfologi 2:96:19 menyatakan akar *ʿayn dhāl bā* → TERVALIDASI.
- **"Ayat-ayat yang jelas … kecuali orang-orang fasik" (2:99:4–5, 2:99:10).** *āyātin* — akar **ʾ-y-y**, halaman morfologi 2:99:4 menyatakan akar *hamza yā yā* → TERVALIDASI. *al-fāsiqūn* — akar **f-s-q**, halaman morfologi 2:99:10 menyatakan akar *fā sīn qāf* → TERVALIDASI.
- **"Melemparkan janji" (2:100:2–4).** *ʿāhadū* / *ʿahdan* — akar **ʿ-h-d**, kedua halaman morfologi menyatakan akar *ʿayn hā dāl* → TERVALIDASI (fiʿl bentuk III + maṣdar/ism yang sama akarnya dalam satu ayat). *nabadha-hū* — akar **n-b-dh**, halaman morfologi 2:100:4 menyatakan akar *nūn bā dhāl* → TERVALIDASI.
- **Akar DRAF warisan pada rentang ini:** a-l-h (*Allāh*, 4×), n-w-s (*an-nās*, 1×) — lihat §7. Tidak ada akar baru yang diperdebatkan pada rentang ini selain keduanya; seluruh akar sensitif di atas TERVALIDASI dari bukti halaman morfologi langsung.

### Catatan lain

- **2:96 — ayat terpanjang rentang ini (25 token)**; 2:61 (59 token) tetap ayat terpanjang Juz 1. 2:99 dan 2:100 (masing-masing 10 token) adalah ayat-ayat terpendek rentang ini.
- **Tatweel 0×** (M-08): pertama kali sejak dossier 2:86–90, tidak satu pun token pada rentang ini membawa tatweel U+0640. Mīm kecil U+06ED 1× pada 2:99:4 *āyātin* (ءَايَٰتٍۭ).
- **Ṣilah wāw kecil U+06E5 3×** — pada 2:97:6 *fa-innahū*, 2:97:7 *nazzalahū*, dan 2:100:4 *nabadha-hū*; ṣilah yā' kecil U+06E6 3× — pada 2:96:17 *muzaḥziḥihī* dan 2:98:5–6 *malāʾikatihī*/*rusulihī*.
- **Pengulangan *yuʿammaru* bentuk II mabnī majhūl** (M-10): 2:96:12 marfūʿ (ṣilah *law*) dan 2:96:21 manṣūb (sesudah *an*) — satu akar ʿ-m-r, dua iʿrab.
- **Pengulangan frasa pembuka syarat:** *man kāna ʿaduwwan* membuka 2:97 dan 2:98 dengan token yang identik (2:97:2–4 = 2:98:1–3). Bukan tafsir — dicatat sebagai paralelisme permukaan untuk tim teks.
## §5 — Perbandingan tafsir

Sumber yang dibaca sesi ini: **Hamka**, *Tafsir Al-Azhar* Jilid 1 (Pustaka Nasional PTE LTD, Singapura) — dibaca dari transkripsi daring tanwir.id ("Tafsir Surah Al-Baqarah Ayat 95-96", "Ayat 97-98", "Ayat 99-101"), sumber sekunder, nomor halaman cetak tidak tercantum (DRAF, D-07); **Quraish Shihab**, *Tafsir Al-Mishbah* Jilid 1 (salinan rezaervani.com hlm. 280–287; nomor halaman cetak DRAF, D-07); **Kemenag**, *Al-Qur'an dan Tafsirnya* (tahlili, dibaca dari muslimkita.id via equran.id — belum diverifikasi ke quran.kemenag.go.id, D-07); **Kemenag (ringkas/wajiz)** (litequran.net, D-24). Kelengkapan: Hamka 5/5; Al-Mishbah 5/5 tanpa celah; Kemenag tahlili 5/5; Kemenag ringkas 5/5 (turunan Al-Mishbah, D-24). Tidak ada uraian yang KOSONG pada rentang ini.

### §5.1 — QS 2:96 — "Paling loba terhadap kehidupan; seribu tahun"

**Hamka** (transkripsi tanwir.id, "Ayat 95-96"): "Dan sesungguhnya akan engkau dapati mereka itulah yang seloba-loba manusia terhadap hidup." Meskipun mengaku beriman kepada Kitab Wahyu. "Dan lebih dari orang-orang yang musyrikin" — orang musyrik yang menyembah berhala lebih berani mempertahankan berhalanya, sebab runtuhnya berhala berarti runtuhnya kemegahan mereka dan nenek moyang mereka. Tetapi Bani Israil mempertahankan apa? Yang mereka tuju ialah kemegahan hidup, mengumpul harta-benda sebanyak-banyaknya, walaupun dengan menternakkan uang (riba), menguasai ekonomi setempat dan memeras keringat orang yang lemah. Oleh sebab itu: "Ingin setiap orang dari mereka jikalau diberi umur seribu tahun" — karena terikatnya hati kepada dunia, tidak lagi ingat kepada mati; meskipun lidah tidak mengatakan ingin hidup seribu tahun, kesan dari sikap dan perbuatan menunjukkan demikian. Untuk menghindarkan penyakit itu Nabi saw. bersabda: "Beramallah untuk duniamu seakan-akan kamu akan hidup untuk selamanya. Dan beramallah untuk akhiratmu seakan-akan engkau akan meninggal besok." (Atribusi hadis DRAF, D-07.) Ada juga pendapat bahwa kerakusan itu karena dalam Kitab Taurat sendiri tidak dibentangkan hal akhirat — Hamka membantahnya: meskipun Taurat yang sekarang memang tidak banyak menyinggung hidup sesudah mati, dalam hati sanubari manusia yang beriman mesti ada kesan tentang akhirat; pelajaran Budha pun tidak banyak menyinggung akhirat, tetapi pemeluk Budha tidak serakus orang Yahudi akan harta. "Padahal tidaklah akan menunda-nundanya dari azab panjang umur itu" — betapapun panjang umur, akhirnya mesti mati; usia seratus tahun saja pun jasmani telah mulai lemah dan rohani tidak berdaya. Bertambah panjang umur tanpa amal hanya menambah banyak jumlah dosa. Tepatlah ungkapan penyair Chairil Anwar: "Hidup hanyalah menunda kekalahan." (Atribusi DRAF, D-07.) "Dan Allah adalah Maha Melihat apa yang mereka kerjakan" — ke mana pun menyembunyikan diri, teropong penglihatan Tuhan tidak lepas dari mereka; kebohongan, iman pura-pura, kerakusan kepada dunia, membanggakan diri tetapi takut mati, semuanya keruntuhan jiwa yang akan dipertanggungjawabkan kelak.

**Quraish Shihab (Al-Mishbah)** (salinan rezaervani, hlm. 280–282): ayat ini menguraikan apa yang lebih buruk dari hal yang dijelaskan pada ayat sebelumnya — setelah menjelaskan bahwa mereka tidak akan menginginkan kematian (2:95), ayat ini menguraikan bahwa mereka justru paling loba terhadap kehidupan. "Sungguh demi Tuhanmu wahai Muhammad saw. engkau pasti akan mendapati yakni mengetahui mereka yang mengaku kekasih Allah itu adalah manusia yakni anak cucu Adam semuanya yang paling loba atas kehidupan duniawi bahkan lebih loba dari orang-orang musyrik, karena sejak semula orang musyrik tidak percaya pada Allah dan hari Kemudian, sehingga hidup mereka hanya dihabiskan untuk meraih kenikmatan duniawi. Mereka tidak mengharap lagi ada kenikmatan akhirat. Ini berbeda dengan orang-orang Yahudi yang mengakui wujud Tuhan dan keniscayaan hari Kemudian." Kehidupan dunia yang didambakan itu, bagi mereka tidak harus merupakan kehidupan yang menyenangkan, apalagi yang dihiasi nilai-nilai luhur — yang penting dapat menarik dan menghembuskan nafas; demikianlah makna kata *ḥayāh* yang digunakan dalam bentuk nakirah (indefinit). Betapapun sengsara dan buruknya kehidupan dunia ini, ia pada hakikatnya lebih baik dari siksa neraka. Masing-masing mereka menginginkan sesuatu yang mustahil, sebagaimana dipahami dari kata *law* yang digunakan untuk mengandaikan sesuatu yang mustahil — ingin seandainya diberi umur seribu tahun, yakni hidup sepanjang mungkin di dunia, karena mereka tahu amal-amal mereka tidak akan membantu mereka di hari Kemudian. Padahal seandainya seseorang mencapai usia sepanjang apa pun, umur panjang sekali-kali tidak akan menggesernya sedikit pun dari siksa — menggeser sedikit pun tidak, apalagi membebaskan atau menjauhkannya. Masing-masing akan mendapat sanksi sesuai dosa-dosanya, karena Allah Maha Mengetahui apa yang mereka kerjakan. Jangan berkata bahwa Al-Qur'an sendiri menginformasikan Nabi Nuh hidup bersama kaumnya seribu tahun kurang lima puluh tahun — bisa saja perhitungan tahun pada masa beliau berbeda dengan perhitungan tahun Bani Israil; bisa jadi setahun pada masa Nuh sama dengan semusim pada masa kini. Di sisi lain, penyebutan "seribu" tidak harus dipahami harfiah (di bawah 1001 dan di atas 999) — maksudnya mereka ingin menentukan sendiri masa hidup mereka, padahal kematian ditentukan Allah. Sayyid Quthb memahami angka itu dalam arti mereka enggan bertemu dengan Allah. (Penjelasan umur Nuh dan atribusi Sayyid Quthb DRAF, D-07.)

**Kemenag (tahlili) 2:96:** Allah swt menjelaskan bahwa Nabi Muhammad saw. akan menjumpai orang-orang yang menginginkan kehidupan yang kekal di muka bumi dan berusaha dengan cara apa pun agar dapat hidup kekal. Mereka itu sebenarnya tidak yakin akan dugaan dan sangkaan mereka sendiri. Meskipun yang dinyatakan dalam ayat ini hanya mengenai orang-orang yang hidup pada masa turunnya ayat, ketentuan itu berlaku terus sepanjang masa. Bahkan orang Yahudi itu orang yang paling tamak di antara seluruh manusia, bahkan melebihi orang-orang musyrikin. Sikap demikian mendapat celaan dan kemarahan yang besar dari Allah — karena orang musyrik tidak percaya adanya hari kebangkitan, ketamakan mereka terhadap kenikmatan dunia bukanlah hal yang aneh; tetapi orang Yahudi yang percaya pada Al-Kitab dan mengakui adanya hari pembalasan seharusnya tidak terlalu tamak terhadap kehidupan dunia. Mereka menginginkan hidup di dunia seribu tahun atau lebih. Panjang umur mereka di dunia tidak dapat menolong dan tidak pula menjauhkan dari siksaan yang tersedia bagi mereka di akhirat; lagi pula umur betapapun panjangnya pasti akan berakhir. Allah Maha Mengetahui perbuatan-perbuatan mereka, baik yang tersembunyi ataupun yang terang-terangan; seluruh perbuatan itu pasti diberi balasan yang setimpal.

**Kemenag (ringkas) 2:96:** parafrasa Al-Mishbah (lihat §5.6): "Dan tidak saja mereka enggan segera mati, sungguh demi Tuhanmu, engkau, wahai Muhammad, akan mendapati mereka, yakni orang-orang Yahudi yang mengaku kekasih Allah itu, manusia yang paling tamak atas kehidupan dunia, bahkan lebih tamak dari orang-orang musyrik, karena orang musyrik sejak semula tidak percaya kepada wujud Tuhan dan akhirat. Ini berbeda dengan orang-orang Yahudi yang mengakui wujud Tuhan dan keniscayaan akhirat. Betapa tamaknya mereka, sehingga masing-masing dari mereka ingin diberi umur seribu tahun, yakni hidup selama mungkin di dunia, padahal seandainya mereka diberi umur sepanjang apa pun, umur panjang itu tidak akan menjauhkan mereka dari azab. Dan masing-masing akan mendapat sanksi sesuai dosa-dosanya karena Allah Maha Melihat apa yang mereka kerjakan." Perbedaan kecil: ringkas menutup dengan "Allah Maha Melihat", sedangkan Al-Mishbah yang dibaca menutup dengan "Allah Maha Mengetahui" (D-24).

**Pola (2:96):** ketiga mufasir independen sepakat ayat ini adalah jawaban atas tantangan 2:94–95 — mereka yang menolak mengharapkan kematian ternyata justru paling loba hidup, bahkan lebih loba dari musyrik yang tidak percaya akhirat, padahal umur panjang tidak menjauhkan dari azab. Perbedaan: **Hamka** satu-satunya yang membandingkan keberanian musyrik mempertahankan berhala dengan Bani Israil yang mempertahankan kemegahan hidup (riba, menguasai ekonomi, memeras yang lemah), yang mencatat lidah mereka tidak mengucapkan ingin seribu tahun tetapi perbuatan menunjukkan demikian, yang membawa hadis "beramallah untuk duniamu…", dan yang membantah pendapat "Taurat tidak membentangkan akhirat" dengan perbandingan pemeluk Budha. **Al-Mishbah** satu-satunya yang menganalisis redaksi — *ḥayāh* nakirah (kehidupan apa pun, asalkan bernapas), *law* sebagai pengandaian mustahil — dan yang menjawab keberatan umur Nuh (perhitungan tahun/musim berbeda) serta yang memaknai "seribu" sebagai keinginan menentukan sendiri masa hidup (dengan atribusi Sayyid Quthb: enggan bertemu Allah). **Kemenag (tahlili)** satu-satunya yang menegaskan ketentuan ayat ini berlaku sepanjang masa (bukan hanya generasi masa turunnya ayat) dan yang merumuskan celaan itu sebagai kemarahan besar Allah karena mereka tidak yakin pada dugaan mereka sendiri.

### §5.2 — QS 2:97 — Musuh Jibril

**Hamka** (transkripsi tanwir.id, "Ayat 97-98"): "Katakanlah: Barangsiapa yang jadi musuh dari Jibril, maka sesungguhnya dia itu telah menurunkannya ke dalam hati engkau dengan izin Allah." Ayat ini lanjutan dari tempelak-tempelak Tuhan yang terdahulu. Mereka mengatakan hanya mau percaya kepada Kitab yang diturunkan kepada mereka saja. Menurut satu riwayat yang bertemu di dalam kitab-kitab tafsir, salah seorang pemuka mereka bernama Abdullah bin Shuriya pernah bertanya kepada Nabi saw.: Malaikat mana yang menurunkan Al-Qur'an kepada Muhammad? Rasulullah menjawab yang membawanya dari Tuhan ialah Malaikat Jibril. Terus dengan serta-merta Abdullah bin Shuriya berkata mereka tidak mau percaya Al-Qur'an karena Jibril yang membawanya; coba kalau Malaikat Mikail yang membawa, barangkali mereka bisa iman. "Kami orang Bani Israil, musuh dengan Jibril." Ketika ditanyakan apa sebab Jibril mereka musuhi, dia menjawab karena Jibril itulah yang dahulu pernah menyampaikan bahwa Baitul Maqdis satu waktu kelak akan hancur — dan memang hancurlah Baitul Maqdis setelah negeri Israel diserang dan dihancurkan oleh Bukhtunashr (Nabukadneshar) Raja Babil, dan orang-orang Yahudi ditawan dan dibawa ke Babil beribu-ribu orang banyaknya. Satu riwayat lagi: pada suatu hari Umar bin Khathab masuk ke salah satu madrasah Yahudi; ketika bercakap-cakap tersebutlah oleh beliau Jibril; serta-merta Yahudi di situ berkata Jibril itu musuh kami, sebab dia banyak sekali membuka rahasia-rahasia kami kepada Muhammad — itulah malaikat yang banyak merusak dan membawa azab; lain dengan Mikail, malaikat yang membawa kesuburan dan damai. "Meskipun kedua sebab turun ayat ini tersebut dalam kitab-kitab tafsir dan hati kita kurang mantap menerimanya, terutama riwayat yang kedua, namun suatu hal adalah nyata, yaitu bahwa mereka tidak senang kepada Jibril; mengapa masih saja membawa wahyu yang baru lagi, padahal Taurat sudah cukup. Mengapa datang lagi kepada seorang Nabi yang bukan Bani Israil, sehingga martabat Bani Israil menjadi direndahkan, sebab sudah ada pula Nabi lain dari bangsa lain, yaitu bangsa Arab." Tetapi dengan ayat ini faham yang amat dangkal itu dibantah: apa sangkut-paut Jibril maka dia dimusuhi? Bukankah dia hanya utusan? Bukan dari kehendaknya sendiri — dia hanya menyampaikan wahyu dari Allah, dengan izin Allah ke dalam hati Muhammad. "Menyetujui apa yang ada di hadapannya" — pokok isi Al-Qur'an tidak berselisih, bahkan bersetuju dengan isi Kitab Taurat, yaitu menegakkan Tauhid kepada Allah. "Dari petunjuk dan khabar gembira bagi orang-orang yang beriman." Kamu musuhi Jibril lantaran dia membawa wahyu Al-Qur'an kepada Muhammad, padahal isi Al-Qur'an tidak bertentangan dengan isi Taurat kamu; kalau bertentangan patutlah dia kamu musuhi. (Kedua riwayat sebab turun DRAF; keraguan Hamka sendiri dicatat apa adanya — D-08.)

**Quraish Shihab (Al-Mishbah)** (salinan rezaervani, hlm. 282–283): ayat ini masih merupakan kecaman terhadap orang Yahudi yang hidup pada masa Nabi Muhammad saw. Kali ini keburukan yang dilukiskan sungguh aneh. Mereka tahu malaikat-malaikat adalah makhluk-makhluk yang suci, tidak menyaingi mereka dalam kehidupan material, karena mereka tidak makan dan minum, tidak juga memiliki birahi. Mereka juga tahu malaikat Jibril bertugas menyampaikan wahyu-wahyu Ilahi. Tetapi karena malaikat pembawa wahyu itu telah menyampaikan wahyu kepada Nabi Muhammad saw., sedangkan mereka sangat iri hati terhadap beliau, maka tanpa malu dan segan, dan secara terang-terangan mereka menyatakan permusuhan terhadapnya. Dalam satu riwayat diuraikan bahwa mereka berkata, "Kami membenci Jibril karena malaikat itu membawa bencana, menyampaikan wahyu, dan membongkar rahasia kami kepada Nabi Muhammad saw." Nabi saw. diperintahkan menyampaikan kepada mereka: "Katakanlah: Barang siapa yang menjadi musuh terhadap Jibril maka dia tidak mendapatkan sesuatu kecuali mudharat bagi dirinya sendiri. Karena malaikat Jibril sedemikian agung dan tidak dapat disentuh mudharat sedikit pun oleh ulah manusia, kecuali atas izin Allah. Malaikat itu sangat dekat kepada-Nya dan dipercaya oleh-Nya. Tidaklah wajar memusuhinya, karena sesungguhnya dia telah menurunkannya, yakni Al-Qur'an atas izin Allah, bukan atas kehendaknya atau kehendakmu hai Muhammad. Ini berarti juga siapa yang memusuhi Jibril maka dia memusuhi pula Allah." Apalagi wahyu-wahyu yang disampaikannya itu membenarkan apa yakni kitab-kitab suci yang sebelumnya termasuk kitab yang dibawa oleh Nabi Musa as. Dan wahyu-wahyu itu juga menjadi petunjuk dan berita gembira bagi orang-orang mukmin. Dengan demikian, memusuhi Jibril berarti memusuhi Allah, dan memusuhi Allah berarti memusuhi semua makhluk-Nya yang taat. Bila seorang memusuhi Allah, Allah pun memusuhinya, walaupun manusia yang dimusuhi-Nya itu mencintai sebagian makhluk-Nya. Konon orang Yahudi memusuhi malaikat Jibril, tetapi menyukai malaikat Mikail — ini karena mereka percaya Mikail membawa rahmat, menurunkan hujan dan menumbuhkan tumbuhan. Kata Jibril adalah kata majemuk yang terdiri dari kata *jib* yang dalam bahasa Ibrani berarti hamba atau kekuatan, sedang kata kedua adalah *il* yang merupakan salah satu nama Allah. Permusuhan orang-orang Yahudi terhadap malaikat Jibril cukup populer, hanya yang mengherankan adalah mereka memusuhinya padahal dalam saat yang sama mereka mengakuinya sebagai utusan Tuhan (baca antara lain Perjanjian Lama Daniel 8:15-16; di sana Jibril datang untuk mengajarkan makna mimpi, dan Daniel 9:22-23, Jibril mengakui datang membawa firman Allah). (Riwayat "dalam satu riwayat" tanpa sanad DRAF; rujukan Daniel DRAF — D-07.)

**Kemenag (tahlili) 2:97:** pada ayat ini Allah menjelaskan tentang penolakan alasan-alasan yang dikemukakan orang Yahudi dengan menyuruh Nabi Muhammad saw. menyampaikan kepada orang-orang Yahudi bahwa barang siapa yang memusuhi Jibril berarti ia telah memusuhi wahyu Allah, karena tugasnya antara lain menurunkan Al-Qur'an kepada Nabi Muhammad saw. Barang siapa memusuhi wahyu Allah, berarti ia telah mendustakan Taurat dan kitab-kitab Allah yang lain. Alasan yang dikemukakan orang-orang Yahudi adalah alasan yang timbul dari kelemahan dan kerusakan iman. Hal ini menunjukkan bahwa permusuhan orang-orang Yahudi terhadap Jibril tidaklah pantas dijadikan alasan untuk tidak mempercayai kitab yang diturunkan Allah. (Tahlili tidak membawa riwayat sebab permusuhan terhadap Jibril pada ayat ini; jangan isi dari Hamka atau Al-Mishbah.)

**Kemenag (ringkas) 2:97:** parafrasa Al-Mishbah (lihat §5.6): "Dalam satu riwayat disebutkan bahwa orang-orang Yahudi berkata, 'Kami benci Jibril karena ia membawa bencana dengan menyampaikan wahyu bukan kepada golongan kami. Ia juga membongkar rahasia kami.' Menjawab pernyataan itu, katakanlah, wahai Nabi Muhammad, 'Barang siapa menjadi musuh Jibril maka ketahuilah bahwa dia hanya akan mendapatkan keburukan, karena sesungguhnya dialah, Jibril, yang telah menurunkan Al-Qur'an ke dalam hatimu dengan izin Allah, bukan atas kehendaknya sendiri dan bukan pula atas kehendakmu. Dengan demikian, memusuhi Jibril sama dengan memusuhi Allah. Sungguh aneh kalau kamu memusuhinya padahal wahyu-wahyu yang disampaikannya membenarkan apa yang terdahulu, yakni kitab-kitab suci termasuk Taurat, dan wahyu-wahyu itu juga menjadi petunjuk serta berita gembira bagi orang-orang beriman.' Memusuhi Jibril berarti memusuhi Allah, dan memusuhi Allah berarti memusuhi semua makhluk-Nya yang taat. Bila seseorang memusuhi Allah, maka Allah pun akan memusuhinya dan menjauhkan rahmat darinya." Tambahan "bukan kepada golongan kami" dan "menjauhkan rahmat darinya" tidak ditemukan pada halaman Al-Mishbah yang dibaca (D-24).

**Pola (2:97):** ketiga mufasir independen sepakat ayat ini membantah alasan penolakan yang baru — memusuhi Jibril pembawa wahyu — dengan logika: Jibril hanya utusan yang menurunkan wahyu dengan izin Allah, bukan atas kehendaknya sendiri; wahyu itu pula membenarkan Taurat, sehingga memusuhi Jibril berarti memusuhi Allah dan mendustakan Taurat sendiri. Perbedaan: **Hamka** satu-satunya yang membawa dua riwayat sebab permusuhan (Abdullah bin Shuriya — ramalan hancurnya Baitul Maqdis; Umar di madrasah — Jibril pembongkar rahasia dan pembawa azab, Mikail pembawa kesuburan dan damai) sambil menyatakan keraguannya sendiri, terutama atas riwayat kedua, dan yang merumuskan akar persoalan sebagai Nabi dari bangsa Arab yang merendahkan martabat Bani Israil. **Al-Mishbah** satu-satunya yang menjelaskan keanehan permusuhan itu (malaikat suci, tidak makan-minum, tidak bersaing dalam kehidupan material), yang menamai motifnya iri hati terhadap Muhammad, yang menguraikan etimologi Jibril (*jib* + *il*), dan yang menunjukkan paradoksnya lewat Kitab Daniel (mereka mengakui Jibril sebagai penyampai firman Allah namun memusuhinya). **Kemenag (tahlili)** paling ringkas pada ayat ini dan satu-satunya yang merumuskan alasan itu sebagai "kelemahan dan kerusakan iman" tanpa membawa riwayat apa pun.

### §5.3 — QS 2:98 — Musuh Allah, malaikat, rasul, Jibril, Mikail

**Hamka** (transkripsi tanwir.id, "Ayat 97-98"): maka pada ayat yang selanjutnya Tuhan bertindak membela Utusan-Nya, baik utusan yang berupa Malaikat ataupun yang berupa manusia: "Katakanlah: barangsiapa yang jadi musuh dari Allah dan malaikat-malaikat-Nya, dan Rasul-rasul-Nya, dan Jibril dan Mikail, maka sesungguhnya Allah adalah musuh bagi orang-orang yang kafir." Meskipun mereka hanya menyebut memusuhi Jibril, berarti mereka memusuhi Allah. Barang siapa memusuhi Rasul Allah, baik Muhammad atau rasul mana yang lain, berarti mereka memusuhi Allah. Demikian juga terhadap Jibril khusus, atau Mikail, yang di ayat ini disebut *Mikala* (ejaan Hamka pada transkripsi ini — D-07). Meskipun mulut mereka tidak menyebut memusuhi Allah, namun dengan demikian mereka telah memusuhi Allah. Sebab itu Tuhan mendahulukan bahwa si pemusuh itu terlebih dahulu adalah memusuhi Allah. Kalau telah ada yang memandang musuh kepada Jibril, sebab dia yang membawa wahyu Al-Qur'an, tentu akan ada pula kelak yang memusuhi Mikala atau Mikail, kalau terlambat datang musim hujan atau ladang kurang menghasilkan buah. Padahal baik rasul-rasul bangsa manusia, atau rasul-rasul bangsa malaikat, satu pun tidak ada yang memegang kuasa — mereka hanya suruhan; tanggung jawab adalah pada Allah semua dan mutlak. Dan akhirnya dengan tegas Tuhan menyatakan permusuhan yang dihadapkan oleh orang kafir kepada malaikat-malaikat dan rasul-rasul itu adalah nyata menentang Allah. Sebab itu Allah pun memusuhi pula kepada orang-orang yang kafir itu. Maka kalau terjadi pertentangan dengan Allah, siapa yang kalah?

**Quraish Shihab (Al-Mishbah)** (salinan rezaervani, hlm. 284–285): ayat ini merupakan lanjutan komentar atas sikap sementara orang Yahudi kepada malaikat Jibril. Siapa yang menjadi musuh Allah? Musuh adalah yang berusaha atau yang menimpakan mudharat pada yang dimusuhinya. Jika Allah memusuhi seseorang, itu berarti ancaman siksa atau jatuhnya siksa itu atasnya. Di sisi lain, seseorang dinilai memusuhi Allah jika ia melanggar perintah-Nya dengan sengaja dan angkuh. Demikian itu maknanya, karena tidak satu pun yang dapat memusuhi-Nya, dalam arti berusaha atau yang menimpakan mudharat pada-Nya. Barang siapa yang menjadi musuh Allah, dengan memusuhi salah satu makhluk-Nya yang taat, atau memusuhi salah satu dari malaikat-malaikat-Nya, atau salah seorang dari rasul-rasul-Nya, atau Jibril (malaikat pembawa wahyu), dan Mikail (malaikat pembawa rezeki), maka sesungguhnya dia telah kafir dan mengantar dirinya kepada kebinasaan karena memusuhi Allah. Sesungguhnya Allah adalah musuh terhadap orang-orang kafir. Kata Mikail ada yang berpendapat terambil dari kata *malakut* Allah, ada juga yang memahaminya serupa dengan kata Jibril yakni *mik* berarti hamba dan *il* berarti Tuhan, hanya saja kata *mik* mengandung makna pengecilan — yakni hamba Allah yang kecil, atau dalam bahasa Arab *Ubaidillah*, ini tentu jika dibandingkan dengan malaikat Jibril yang merupakan *Abdullah* (hamba Allah) tanpa mengandung makna pengecilan. Al-Jamal dalam komentar terhadap tafsir al-Jalalain menyebut sumber pendapat ini dari al-Mawardi yang menisbahkannya kepada Ibn Abbas, sambil berkata: "Kami tidak mengetahui ada yang berbeda pendapat dengan Ibn Abbas dalam hal ini." (Etimologi Mikail dan atribusi Ibn Abbas DRAF — D-07.) Ayat di atas menegaskan dua hakikat yang berlaku umum. Pertama, bahwa Allah tidak membeda-bedakan para rasul dan malaikat-Nya. Kepercayaan, ketaatan, dan kecintaan kepada mereka adalah satu paket. Yang memusuhi mereka atau salah seorang dari mereka, menjadi musuh Allah pula. Selanjutnya, yang menjadi musuh Allah adalah orang-orang kafir, dan semua tahu bagaimana perlakuan Allah terhadap orang-orang kafir. Kedua, bahwa sanksi terhadap yang melanggar bukan hanya terhadap orang Yahudi, tetapi terhadap siapa pun yang kafir dan memusuhi-Nya, atau memusuhi salah satu malaikat atau makhluk yang taat kepada-Nya. Demikianlah makna yang dipahami dari penutup ayat di atas.

**Kemenag (tahlili) 2:98:** pada ayat ini Allah menerangkan bahwa barang siapa memusuhi Allah dan malaikat-malaikat-Nya dan orang-orang yang menjauhkan diri dari-Nya, berarti orang itu telah menganiaya dirinya sendiri, karena orang yang demikian itu memusuhi orang-orang yang menyampaikan seruan Allah, yang berarti pula orang itu telah mendengar seruan Allah kepada jalan yang benar, tetapi tidak mau mendengarkan seruan itu. Ia telah berbuat zalim karena tidak mau mendengarkan seruan sebagaimana mestinya, padahal seruan itu sangat berguna bagi dirinya sendiri. Dalam ayat ini terdapat ancaman yang keras yang dinyatakan Allah secara terang-terangan, yaitu ketentuan bahwa orang-orang Yahudi digolongkan orang-orang kafir karena mereka memusuhi kebenaran dan memusuhi pula setiap orang yang menyerukan kebenaran itu. Orang-orang Yahudi semestinya harus mengerti bahwa memusuhi Al-Qur'an berarti memusuhi seluruh kitab-kitab samawiyah, karena tujuan dari kitab-kitab itu hanyalah satu, yaitu memberikan hidayah pada semua manusia dan menunjuki mereka pada jalan yang lurus. Memusuhi Nabi Muhammad pun berarti memusuhi seluruh nabi, karena tugas para nabi pada hakikatnya satu, dan tujuannya pun juga satu.

**Kemenag (ringkas) 2:98:** parafrasa Al-Mishbah (lihat §5.6): "Barang siapa menjadi musuh Allah dengan memusuhi salah satu makhluk-Nya yang taat, atau memusuhi salah satu dari malaikat-malaikat-Nya, atau salah seorang dari rasul-rasul-Nya, atau Jibril yang membawa wahyu dan Mikail yang pembawa rezeki, maka sesungguhnya dia telah kafir dan mengantar dirinya menuju kebinasaan. Sesungguhnya Allah musuh bagi orang-orang kafir. Dua ayat di atas menegaskan dua hal. Pertama, Allah tidak membeda-bedakan para rasul dan malaikat-Nya. Kepercayaan, ketaatan, dan kecintaan kepada mereka adalah satu paket. Siapa pun yang memusuhi mereka atau salah seorang dari mereka, maka ia akan menjadi musuh Allah. Kedua, sanksi kepada pelanggar tidak hanya diterapkan kepada orang Yahudi, tetapi kepada siapa saja yang kafir dan memusuhi-Nya." Pada ayat ini ringkas paling dekat ke verbatim terhadap Al-Mishbah.

**Pola (2:98):** ketiga mufasir independen sepakat ayat ini memperluas 2:97 menjadi kaidah umum: memusuhi satu utusan — Allah, malaikat, rasul, Jibril, Mikail — berarti memusuhi Allah, dan Allah pun menjadi musuh bagi orang-orang kafir. Perbedaan: **Hamka** satu-satunya yang merumuskan ayat ini sebagai pembelaan Tuhan atas para utusan-Nya, yang mencatat bahwa mulut mereka tidak menyebut memusuhi Allah namun perbuatannya demikian, dan yang memberi contoh tandingan — kelak orang bisa memusuhi Mikail bila hujan terlambat atau ladang gagal panen — serta yang menutup dengan pertanyaan retoris "kalau terjadi pertentangan dengan Allah, siapa yang kalah?" **Al-Mishbah** satu-satunya yang mendefinisikan "musuh" (yang berusaha menimpakan mudharat; tidak ada yang dapat memudharatkan Allah; "Allah memusuhi" berarti ancaman/jatuhnya siksa; "memusuhi Allah" berarti melanggar perintah dengan sengaja dan angkuh), yang menguraikan etimologi Mikail, dan yang merumuskan dua hakikat umum (tidak membeda-bedakan rasul dan malaikat — satu paket; sanksi berlaku bagi siapa pun, bukan hanya Yahudi). **Kemenag (tahlili)** satu-satunya yang merumuskan permusuhan itu sebagai penganiayaan terhadap diri sendiri dan yang memperluas logikanya: memusuhi Al-Qur'an berarti memusuhi seluruh kitab samawi; memusuhi Muhammad berarti memusuhi seluruh nabi, karena tugas dan tujuan para nabi satu.

### §5.4 — QS 2:99 — Ayat-ayat yang jelas; hanya orang fasik yang mengingkari

**Hamka** (transkripsi tanwir.id, "Ayat 99-101"): "Dan sesungguhnya telah Kami turunkan kepada engkau akan ayat-ayat yang jelas-jelas." Ayat-ayat itu ialah perintah, suruhan dan larangan dan peraturan dan perbandingan, dan ajakan buat berfikir. Semuanya diturunkan dengan jelas dan dengan keterangan yang cukup, tidak ada yang mendatangkan ragu. Kalau orang sudi berfikir dan mempergunakan akal, pastilah Al-Qur'an itu diterimanya dengan baik. "Dan tidaklah kafir kepadanya, melainkan orang-orang yang fasik." Orang yang fasik, yang keluar daripada jalan yang benar, orang yang telah sakit jiwanya, sebagaimana syair dari Bukhari: "Kadang-kadang mata melawan matahari, karena dia ditimpa penyakit belas (ramad atau trachom). Dan mulut menentang manisnya air karena ditimpa demam." (Atribusi syair "dari Bukhari" DRAF — D-07.) Sehingga keterangan betapapun jelasnya, tidak mau masuk lagi ke dalam jiwa, karena diri telah dipenuhi oleh kefasikan, kejahatan dan kedurjanaan. Segala helah dan dalih yang mereka pakai sehingga sampai memusuhi Malaikat segala, lain tidak memanglah karena jiwa telah mendurhaka. Karena kedurhakaan itu akan macam-macam saja jawab mereka yang tidak masuk akal, yang remeh dan yang bisa dipatahkan oleh orang yang berakal sihat.

**Quraish Shihab (Al-Mishbah)** (salinan rezaervani, hlm. 285–286): sebelum ini, ayat yang lalu telah mengemukakan sikap orang-orang Yahudi terhadap Nabi Muhammad saw. dan Al-Qur'an yang diturunkan kepada beliau melalui malaikat Jibril as. Nabi Muhammad juga diperintahkan berkali-kali dalam ayat-ayat yang lalu untuk membantah ucapan-ucapan mereka. Kali ini, Allah menghibur Nabi-Nya sekaligus memuji kitab suci Al-Qur'an dan menegaskan bahwa ia penuh dengan tanda-tanda kebenaran: "Dan demi (Tuhan), sesungguhnya Kami telah menurunkan kepadamu ayat-ayat yang jelas; dan tidak ada yang ingkar kepadanya, melainkan orang-orang yang fasik." Yang dimaksud dengan orang-orang fasik di sini adalah orang-orang Yahudi yang menolak kenabian Muhammad saw. serta kebenaran Al-Qur'an — ini dipahami demikian, karena ayat ini merupakan bagian dari bantahan terhadap mereka. Kendati demikian, tidak keliru jika ada yang berpendapat bahwa ia bersifat umum, mencakup orang-orang Yahudi dan siapa pun yang fasik. Ayat di atas menyatakan: dan demi Tuhan tidaklah wajar orang-orang Yahudi itu — bahkan siapa pun — menolak kebenaran Al-Qur'an karena sesungguhnya Kami Allah Yang Maha Agung, dengan menugaskan malaikat Jibril, telah menurunkan kepadamu, wahai Muhammad, ayat-ayat yang jelas kandungannya serta bukti-bukti kebenarannya dan kebenaranmu sebagai Rasul. Dan karena itu, tidak ada yang ingkar kepadanya, dari orang-orang yang hidup pada masamu atau sesudahmu, melainkan orang-orang yang fasik. Kata *anzalnā*, oleh sementara ulama dibedakan dengan kata *nazzalnā*, yang keduanya biasa diterjemahkan dengan "kami telah turunkan" — yang pertama berarti menurunkan sedikit demi sedikit, sedangkan yang kedua berarti menurunkan sekaligus. Memang, sebagian ulama mengatakan bahwa Al-Qur'an turun ke kalbu Nabi saw. sedikit demi sedikit selama dua puluh dua tahun lebih, dan turun ke Lauh al-Mahfuzh atau ke langit dunia sekaligus secara sempurna. Turunnya Al-Qur'an dipahami dalam arti ditampakkannya ayat-ayat tersebut ke pentas dunia, setelah tadinya — sebelum Nabi Muhammad saw. diangkat menjadi nabi — tidak tampak, dalam arti tidak diketahui oleh manusia. Ia turun, dalam arti berpindah dari kedudukan Yang Maha Tinggi, kepada kedudukan manusia dengan segala peringkat mereka. (Pembedaan *anzala*/*nazzala* dan angka "dua puluh dua tahun lebih" DRAF — D-07.)

**Kemenag (tahlili) 2:99:** Allah swt menerangkan bahwa ayat-ayat yang diturunkan kepada Nabi Muhammad saw. mengandung kebenaran, karena antara teori-teori i'tiqadiyah-nya dengan dalil-dalilnya terdapat keserasian, demikian pula antara hukum-hukumnya yang bersifat amali dengan segi-segi kemanfaatannya. Tidak diperlukan dalil lain untuk membuktikan kebenaran ayat-ayat itu. Ia laksana cahaya yang menyinari segala sesuatu, yang terang benderang dengan sendirinya, tidak memerlukan sesuatu pun untuk membantu kecerahannya. Orang-orang yang telah dipancari kebenaran, tetapi lebih suka mencari kegelapan, sebabnya tiada lain karena hasad pada orang yang menampakkan hak, juga karena sifat congkak dan sombong yang timbul dari mereka.

**Kemenag (ringkas) 2:99:** parafrasa Al-Mishbah (lihat §5.6): "Konteks ayat ini adalah bagian dari bantahan Allah terhadap orang-orang Yahudi. Namun demikian, siapa pun yang berperilaku seperti disebut dalam ayat ini, maka mereka disebut fasik. Dan demi Tuhan, tidaklah wajar bila orang-orang Yahudi itu atau siapa pun menolak kebenaran Al-Qur'an karena sungguh Kami, dengan menugaskan Jibril, telah menurunkan ayat-ayat yang jelas kandungannya serta bukti-bukti kebenarannya dan kebenaranmu sebagai rasul kepadamu, Muhammad. Dan tidaklah ada yang mengingkarinya, baik dari golongan manusia yang hidup pada masamu atau sesudahmu, selain orang-orang fasik. Bukti-bukti kebenaran Al-Qur'an sudah sangat jelas; tidak ada yang mengingkarinya selain mereka yang tertutup mata hatinya. Mereka itulah yang disebut sebagai orang-orang fasik." Kalimat penutup "Bukti-bukti kebenaran Al-Qur'an sudah sangat jelas; tidak ada yang mengingkarinya selain mereka yang tertutup mata hatinya" tidak ditemukan pada halaman Al-Mishbah yang dibaca (D-24).

**Pola (2:99):** ketiga mufasir independen sepakat ayat ini adalah penutup bantahan sekaligus penghiburan bagi Nabi: Al-Qur'an itu ayat-ayat yang jelas — isinya, dalilnya, dan bukti kerasulannya — sehingga penolakan atasnya hanya datang dari orang fasik, bukan dari kekurangan kejelasan. Perbedaan: **Hamka** satu-satunya yang merinci isi "ayat-ayat yang jelas" (perintah, suruhan, larangan, peraturan, perbandingan, ajakan berpikir) dan yang menjelaskan penolakan dengan analogi jiwa yang sakit (syair Bukhari: mata melawan matahari karena penyakit mata; mulut menolak manisnya air karena demam). **Al-Mishbah** satu-satunya yang membaca ayat ini sebagai penghiburan sekaligus pujian atas Al-Qur'an, yang membatasi *al-fāsiqūn* pada konteks (Yahudi penolak) sambil membuka bacaan umum, dan yang membahas pembedaan *anzala* vs *nazzala* serta makna "turun" sebagai penampakan ke pentas dunia. **Kemenag (tahlili)** satu-satunya yang menjelaskan kejelasan itu dengan keserasian (i'tiqad dengan dalil; hukum amali dengan kemanfaatan) dan analogi cahaya yang terang dengan sendirinya, serta yang menamai sebab penolakan: hasad dan congkak/sombong.

### §5.5 — QS 2:100 — Setiap kali mengikat janji, segolongan melemparkannya

**Hamka** (transkripsi tanwir.id, "Ayat 99-101"): "Apakah tiap tiap kali mereka membuat perjanjian, dilenyapkan (saja) oleh segolongan dari mereka? Bahkan yang terbanyak di antara mereka tidaklah percaya." Inilah satu ayat tempelak yang jitu. Berkali-kali mereka telah memperbuat perjanjian dengan Allah, dengan perantaraan Rasul Allah Musa a.s., pemimpin mereka sendiri, dan tertulis bunyi perjanjian itu di dalam Kitab yang mereka pegang setia; maka berkali-kali pula mereka mungkiri perjanjian itu, meskipun mereka mengatakan bersedia memegang Hukum Taurat. Sekarang datang Utusan Tuhan yang baru; isi seruannya adalah memperkuat yang dahulu itu. Maka apakah akan berulang lagi laku yang lama? Diperbuat janji yang baru, lalu segolongan memungkirinya lagi dan melemparkan saja janji itu, sebagai kata ahli-ahli siasat kita sekarang "janji di atas kertas?" (Atribusi frasa DRAF — D-07.) Yang segolongan membuat janji untuk dimungkiri, dan bagian yang terbesar tidak mau berjanji, karena tidak percaya.

**Quraish Shihab (Al-Mishbah)** (salinan rezaervani, hlm. 286–287): setelah diuraikan dan dibuktikan betapa jelas ajaran yang dibawa oleh Nabi Muhammad saw., ayat berikut kembali mengecam sementara orang-orang Yahudi. "Apakah setiap kali mereka mengikat janji, segolongan mereka melemparkannya? Bahkan sebagian besar dari mereka tidak beriman." Kali ini kecaman disampaikan dalam redaksi pertanyaan yang mengandung bukti-bukti yang dipaparkan oleh Allah: apakah patut setiap kali mereka mengikat janji dengan Allah, termasuk janji untuk percaya jika nabi yang diutus-Nya datang, atau janji kepada Nabi Muhammad untuk tidak memihak kepada orang-orang musyrik dalam memerangi Nabi saw., segolongan mereka melemparkannya? Benar, telah berkali-kali mereka ingkar janji. Mereka ingkar janji kepada Allah melalui Nabi Musa as. untuk tidak mempersekutukan Allah, namun mereka menyembah anak sapi; untuk tidak mengail di hari Sabtu, tetapi mereka membendung ikan dan mengambilnya di hari lain; dan masih banyak yang lain. Mereka juga mengingkari janji terhadap Nabi Muhammad saw., antara lain dalam peristiwa perang Khandaq — ketika itu mereka bermaksud memberi kesempatan kepada kaum musyrik untuk menyerang kaum muslim. Jika demikian, mengingkari janji telah menjadi sifat yang melekat dan membudaya pada diri mereka. Karena itu, tidak perlu terlalu sedih, wahai Muhammad, atas sikap dan perlakuan mereka terhadapmu, dan terhadap ajaran yang engkau bawa. Jangan juga menduga bahwa hanya sebagian kecil yang bersifat demikian. Tidak! Bahkan sebagian besar dari mereka tidak beriman untuk masa kini dan datang, sebagaimana dipahami dari bentuk kata kerja yang digunakan oleh kata beriman (*yuʾminūn*), pada penutup ayat ini. Namun, yang sebagian kecil masih diharapkan dapat beriman. Pengecualian ini membuka kesempatan kepada yang ingin sadar di antara mereka, sekaligus menggambarkan kenyataan orang-orang Yahudi sejak dahulu hingga kini. Kata *awa kullamā* terdiri dari tiga kata: pertama alif yang digunakan untuk bertanya, yang di sini bertujuan mengecam; kedua waw yang diperselisihkan oleh ulama apa fungsinya dalam ayat ini; ketiga *kullamā* yang berarti setiap kali. Yang didiskusikan oleh ulama adalah huruf waw — ada yang memahaminya sekadar tambahan yang berfungsi sebagai penguat dan jika demikian ia tidak perlu diterjemahkan; ada juga yang memahaminya dalam arti kata penghubung (*ʿaṭf*) sedang kata yang dihubungkannya tidak tersurat, tetapi tersirat yakni mengkufuri (pendapat yang antara lain dikemukakan oleh penafsir al-Jalalain). (Analisis waw dan atribusi al-Jalalain DRAF — D-15.)

**Kemenag (tahlili) 2:100:** pantaslah mereka itu mengingkari ayat Allah, karena setiap mereka mengadakan perjanjian, sebagian besar mereka mengkhianati janji. Janji yang dimaksudkan dalam ayat ini ialah janji mereka kepada Nabi Muhammad saw., dan janji yang mereka buat itu tidak sedikit. Tegasnya, orang-orang Yahudi mempunyai watak yang tidak setia, bahkan sebagian besar dari mereka suka menyalahi janji. Allah menerangkan dalam ayat ini ketidakjujuran yang dilakukan orang-orang Yahudi dalam mengingkari ayat-ayat yang terdapat dalam kitab Taurat dan tidak mau menjalankan ajarannya.

**Kemenag (ringkas) 2:100:** parafrasa Al-Mishbah (lihat §5.6): "Ayat ini berisi kecaman dengan redaksi pertanyaan yang mengandung bukti-bukti yang dipaparkan oleh Allah. Dan mengapa setiap kali mereka mengikat janji dengan Allah, termasuk janji untuk percaya jika nabi yang diutus-Nya datang, sekelompok mereka melanggarnya, menyepelekannya, dan mengingkarinya? Sedikit sekali dari mereka yang menepati janji, sedangkan sebagian besar mereka tidak beriman. Sikap-sikap buruk sudah berkumpul sedemikian rupa dalam diri sebagian besar Bani Israil. Mereka adalah pendengki, keras kepala, licik, dan selalu mengingkari janji. Namun demikian, masih ada sebagian kecil dari mereka yang beriman." Daftar sifat "pendengki, keras kepala, licik" tidak ditemukan pada halaman Al-Mishbah yang dibaca (D-24).

**Pola (2:100):** ketiga mufasir independen sepakat ayat ini memberi bukti watak yang menjelaskan penolakan 2:99 — ingkar janji adalah kebiasaan berulang mereka, bukan kejadian sekali, dan akarnya adalah kebanyakan mereka memang tidak beriman. Perbedaan: **Hamka** satu-satunya yang merumuskan ayat ini sebagai "tempelak yang jitu", yang membedakan dua kelompok (segolongan yang membuat janji untuk dimungkiri; bagian terbesar yang tidak mau berjanji karena tidak percaya), dan yang mengaitkannya dengan janji baru kepada Utusan yang baru ("janji di atas kertas?"). **Al-Mishbah** satu-satunya yang merinci isi janji (janji dengan Allah termasuk percaya bila nabi datang; janji kepada Muhammad untuk tidak memihak musyrik) dan contoh-contoh pelanggarannya (anak sapi; membendung ikan hari Sabtu; Khandaq), yang membaca *yuʾminūn* sebagai penafian iman masa kini dan masa datang, yang menyisakan harapan bagi sebagian kecil yang sadar, dan yang menganalisis huruf waw pada *awa kullamā*. **Kemenag (tahlili)** satu-satunya yang memusatkan janji pada janji kepada Nabi Muhammad saw. dan yang merumuskan watak mereka secara langsung ("watak yang tidak setia") serta mengaitkan ingkar janji dengan pengingkaran ayat-ayat Taurat.

### §5.6 — Verifikasi khusus: apakah Kemenag ringkas turunan Al-Mishbah di 2:96–100?

**Jawaban: YA, pola 2:81–85, 2:86–90, dan 2:91–95 terulang keempat kalinya.** Ringkas adalah parafrasa/padatan Al-Mishbah pada kelima ayat, bukan saksi independen. Frasa-frasa kunci, urutan argumentasi, contoh, dan kesimpulan sama dengan Al-Mishbah; beberapa kalimat ringkas bahkan identik kata-per-kata.

1. **2:96 — turunan, hampir verbatim.** Ringkas: "sungguh demi Tuhanmu, engkau, wahai Muhammad, akan mendapati mereka, yakni orang-orang Yahudi yang mengaku kekasih Allah itu, manusia yang paling tamak atas kehidupan dunia, bahkan lebih tamak dari orang-orang musyrik, karena orang musyrik sejak semula tidak percaya kepada wujud Tuhan dan akhirat. Ini berbeda dengan orang-orang Yahudi yang mengakui wujud Tuhan dan keniscayaan akhirat" = Al-Mishbah: "Sungguh demi Tuhanmu wahai Muhammad saw. engkau pasti akan mendapati yakni mengetahui mereka yang mengaku kekasih Allah itu adalah manusia yakni anak cucu Adam semuanya yang paling loba atas kehidupan duniawi bahkan lebih loba dari orang-orang musyrik, karena sejak semula orang musyrik tidak percaya pada Allah dan hari Kemudian… Ini berbeda dengan orang-orang Yahudi yang mengakui wujud Tuhan dan keniscayaan hari Kemudian." Ringkas: "masing-masing dari mereka ingin diberi umur seribu tahun, yakni hidup selama mungkin di dunia" = Al-Mishbah: "Masing-masing mereka ingin seandainya diberi umur seribu tahun, yakni ingin hidup sepanjang mungkin di dunia." Ringkas: "Dan masing-masing akan mendapat sanksi sesuai dosa-dosanya" = Al-Mishbah: "Masing-masing akan mendapat sanksi sesuai dosa-dosanya" (**identik**). Yang dihilangkan ringkas: analisis *ḥayāh* nakirah dan *law*, keberatan umur Nuh, dan atribusi Sayyid Quthb. Perbedaan kecil: ringkas menutup "Allah Maha Melihat", Al-Mishbah yang dibaca menutup "Allah Maha Mengetahui" (D-24). Pembuka ringkas "Dan tidak saja mereka enggan segera mati" memadatkan uraian Al-Mishbah 2:95–96 — ringkas menjembatani 2:95 dan 2:96 seperti Al-Mishbah.
2. **2:97 — turunan, hampir verbatim.** Ringkas: "Dalam satu riwayat disebutkan bahwa orang-orang Yahudi berkata, 'Kami benci Jibril karena ia membawa bencana dengan menyampaikan wahyu… Ia juga membongkar rahasia kami'" = Al-Mishbah: "Dalam satu riwayat diuraikan bahwa mereka berkata, 'Kami membenci Jibril karena malaikat itu membawa bencana, menyampaikan wahyu, dan membongkar rahasia kami kepada Nabi Muhammad saw.'" Ringkas: "dialah, Jibril, yang telah menurunkan Al-Qur'an ke dalam hatimu dengan izin Allah, bukan atas kehendaknya sendiri dan bukan pula atas kehendakmu" = Al-Mishbah: "dia telah menurunkannya, yakni al-Qur'an atas izin Allah, bukan atas kehendaknya atau kehendakmu hai Muhammad." Ringkas: "memusuhi Jibril sama dengan memusuhi Allah… memusuhi Allah berarti memusuhi semua makhluk-Nya yang taat. Bila seseorang memusuhi Allah, maka Allah pun akan memusuhinya" = Al-Mishbah: "siapa yang memusuhi Jibril maka dia memusuhi pula Allah… memusuhi Allah, berarti memusuhi semua makhluk-Nya yang taat. Bila seorang memusuhi Allah, Allah pun memusuhinya" (hampir **identik**). Yang dihilangkan ringkas: keanehan malaikat suci yang tidak makan-minum, motif iri hati, etimologi Jibril, dan rujukan Daniel. Tambahan ringkas: "bukan kepada golongan kami" dan "menjauhkan rahmat darinya" (D-24).
3. **2:98 — turunan, paling dekat ke verbatim.** Ringkas: "Barang siapa menjadi musuh Allah dengan memusuhi salah satu makhluk-Nya yang taat, atau memusuhi salah satu dari malaikat-malaikat-Nya, atau salah seorang dari rasul-rasul-Nya, atau Jibril yang membawa wahyu dan Mikail yang pembawa rezeki, maka sesungguhnya dia telah kafir dan mengantar dirinya menuju kebinasaan" = Al-Mishbah: "Barang siapa yang menjadi musuh Allah, dengan memusuhi salah satu makhluk-Nya yang taat, atau memusuhi salah satu dari malaikat-malaikat-Nya, atau salah seorang dari rasul-rasul-Nya, atau Jibril (malaikat pembawa wahyu), dan Mikail (malaikat pembawa rezeki), maka sesungguhnya dia telah kafir dan mengantar dirinya kepada kebinasaan karena memusuhi Allah" (hampir **identik**). Ringkas: "Dua ayat di atas menegaskan dua hal. Pertama, Allah tidak membeda-bedakan para rasul dan malaikat-Nya. Kepercayaan, ketaatan, dan kecintaan kepada mereka adalah satu paket. Siapa pun yang memusuhi mereka atau salah seorang dari mereka, maka ia akan menjadi musuh Allah. Kedua, sanksi kepada pelanggar tidak hanya diterapkan kepada orang Yahudi, tetapi kepada siapa saja yang kafir dan memusuhi-Nya" = Al-Mishbah (hlm. 284–285) **identik kata-per-kata** kecuali penyesuaian kecil. Yang dihilangkan ringkas: definisi "musuh" dan etimologi Mikail.
4. **2:99 — turunan, hampir verbatim.** Ringkas: "Konteks ayat ini adalah bagian dari bantahan Allah terhadap orang-orang Yahudi. Namun demikian, siapa pun yang berperilaku seperti disebut dalam ayat ini, maka mereka disebut fasik" = Al-Mishbah: "ayat ini merupakan bagian dari bantahan terhadap mereka… tidak keliru jika ada yang berpendapat bahwa ia bersifat umum, mencakup orang-orang Yahudi dan siapa pun yang fasik." Ringkas: "dengan menugaskan Jibril, telah menurunkan ayat-ayat yang jelas kandungannya serta bukti-bukti kebenarannya dan kebenaranmu sebagai rasul kepadamu, Muhammad. Dan tidaklah ada yang mengingkarinya, baik dari golongan manusia yang hidup pada masamu atau sesudahmu, selain orang-orang fasik" = Al-Mishbah: "dengan menugaskan malaikat Jibril, telah menurunkan kepadamu, wahai Muhammad, ayat-ayat yang jelas kandungannya serta bukti-bukti kebenarannya dan kebenaranmu sebagai Rasul… tidak ada yang ingkar kepadanya, dari orang-orang yang hidup pada masamu atau sesudahmu, melainkan orang-orang yang fasik" (**identik**). Yang dihilangkan ringkas: pembedaan *anzala*/*nazzala* dan makna "turun". Tambahan ringkas: penutup "Bukti-bukti kebenaran Al-Qur'an sudah sangat jelas; tidak ada yang mengingkarinya selain mereka yang tertutup mata hatinya" (D-24).
5. **2:100 — turunan, hampir verbatim.** Ringkas: "Ayat ini berisi kecaman dengan redaksi pertanyaan yang mengandung bukti-bukti yang dipaparkan oleh Allah. Dan mengapa setiap kali mereka mengikat janji dengan Allah, termasuk janji untuk percaya jika nabi yang diutus-Nya datang, sekelompok mereka melanggarnya, menyepelekannya, dan mengingkarinya?" = Al-Mishbah: "kecaman disampaikan dalam redaksi pertanyaan yang mengandung bukti-bukti yang dipaparkan oleh Allah: Apakah patut setiap kali mereka mengikat janji dengan Allah, termasuk janji untuk percaya jika nabi yang diutus-Nya datang… segolongan mereka melemparkannya?" Ringkas: "Sedikit sekali dari mereka yang menepati janji, sedangkan sebagian besar mereka tidak beriman… masih ada sebagian kecil dari mereka yang beriman" = Al-Mishbah: "sebagian besar dari mereka tidak beriman… Namun, yang sebagian kecil masih diharapkan dapat beriman." Yang dihilangkan ringkas: contoh-contoh pelanggaran (anak sapi, membendung ikan hari Sabtu, Khandaq), analisis *yuʾminūn*, dan analisis waw pada *awa kullamā*. Tambahan ringkas: "Mereka adalah pendengki, keras kepala, licik, dan selalu mengingkari janji" (D-24).

**Kesimpulan §5.6 (D-24):** pada 2:96–100, Kemenag ringkas bukan saksi independen terhadap Al-Mishbah. Dalam dossier gabungan, poin yang hanya didukung ringkas + Al-Mishbah dihitung SATU suara (Al-Mishbah), bukan dua. Pola ini konsisten dengan 2:81–85, 2:86–90, dan 2:91–95, dengan tingkat keverbatimannya pada rentang ini paling tinggi pada 2:98 (identik kata-per-kata pada bagian dua hakikat umum) dan 2:99. Satu-satunya pengecualian verifikasi adalah tambahan-tambahan ringkas yang tidak ditemukan pada Al-Mishbah yang dibaca (D-24) — kemungkinan tambahan ringkas; perlu verifikasi ke cetakan.

### §5.7 — Pola umum kelima ayat dan perbedaan penekanan ketiga mufasir

- **Rangkaian bantahan yang memuncak dan menutup rukuk 12.** 2:96 menutup pasangan tantangan-jawaban 2:94–95: mereka yang menolak mengharapkan kematian justru paling loba hidup — bukti bahwa klaim surga khusus itu dusta, dan penutup rukuk 12. 2:97–98 membuka rangkaian baru: alasan penolakan bergeser dari klaim surga dan iman-selektif ke permusuhan terhadap pembawa wahyu, dan dibantah dengan kaidah umum (memusuhi satu utusan = memusuhi Allah). 2:99 menutup seluruh bantahan 2:87–99 dengan penegasan ayat-ayat yang jelas. 2:100 memberi bukti watak yang menjelaskan semua penolakan itu: ingkar janji yang berulang. Busur ini melanjutkan 2:91–95 (dalih → bukti sejarah → jawaban durhaka → ujian → sebab penolakan) dan menyiapkan 2:101 (Rasul yang membenarkan kitab mereka, lalu kitab itu dilempar ke belakang punggung).
- **Hamka — reflektif, kontemporer, dan berani meragukan riwayat.** Ciri khasnya pada rentang ini: (a) perbandingan musyrik yang berani mempertahankan berhala dengan Bani Israil yang mempertahankan kemegahan hidup, riba, dan pemerasan ekonomi (2:96); (b) dua riwayat sebab permusuhan Jibril disertai keraguan eksplisit — "hati kita kurang mantap menerimanya, terutama riwayat yang kedua" (2:97); (c) contoh tandingan memusuhi Mikail bila hujan terlambat dan pertanyaan "siapa yang kalah?" bila bertentangan dengan Allah (2:98); (d) analogi jiwa sakit dari syair Bukhari (2:99); (e) pembedaan dua kelompok pada 2:100 (segolongan berjanji untuk dimungkiri; bagian terbesar tidak mau berjanji) dan frasa "janji di atas kertas".
- **Al-Mishbah — analitis, argumentatif, dan paling kaya redaksi.** Ciri khasnya: (a) analisis redaksi (*ḥayāh* nakirah; *law* mustahil; *anzala*/*nazzala*; *yuʾminūn* masa kini dan datang; waw pada *awa kullamā*); (b) menjawab keberatan yang mungkin timbul (umur Nuh; "seribu" bukan angka harfiah); (c) definisi istilah ("musuh"); (d) etimologi nama malaikat (Jibril, Mikail) dan rujukan silang ke Kitab Daniel; (e) rumusan kaidah umum (dua hakikat 2:98; bacaan khusus dan umum *al-fāsiqūn* 2:99); (f) contoh-contoh konkret pelanggaran janji (anak sapi, ikan hari Sabtu, Khandaq).
- **Kemenag (tahlili) — sistematis dan paling "lengkap" secara faktual, tetapi paling ringkas pada 2:97.** Ciri khasnya: (a) ketentuan ayat berlaku sepanjang masa (2:96); (b) alasan permusuhan Jibril dirumuskan sebagai "kelemahan dan kerusakan iman" tanpa riwayat (2:97); (c) perluasan logika: memusuhi Al-Qur'an = memusuhi seluruh kitab samawi; memusuhi Muhammad = memusuhi seluruh nabi (2:98); (d) keserasian i'tiqad-dalil dan hukum-kemanfaatan serta analogi cahaya (2:99); (e) janji dipusatkan pada janji kepada Nabi Muhammad dan watak tidak setia (2:100).
- **Keseimbangan per ayat.** 2:96: seimbang; paling kaya analisis redaksi (Al-Mishbah), paling kontemporer (Hamka). 2:97: seimbang; paling kaya riwayat (Hamka, dengan keraguan), paling analitis (Al-Mishbah), paling ringkas (tahlili). 2:98: seimbang; ringkas paling dekat ke verbatim terhadap Al-Mishbah. 2:99: seimbang; ketiga mufasir sepakat soal fungsi ayat sebagai penutup bantahan dan penghiburan. 2:100: seimbang; paling kaya contoh (Al-Mishbah). Tidak ada ayat yang timpang di antara ketiga saksi independen pada rentang ini.

### §5.8 — Topik sensitif: pluralitas pendapat berlabel sumber

1. **Sebab permusuhan terhadap Jibril (2:97).** **Hamka:** dua riwayat — (a) Abdullah bin Shuriya bertanya malaikat mana yang membawa wahyu; dijawab Jibril; ia berkata mereka memusuhi Jibril karena Jibril pernah menyampaikan Baitul Maqdis akan hancur (dan memang hancur oleh Bukhtunashr/Nabukadneshar, lalu tawanan dibawa ke Babil); seandainya Mikail yang membawa, barangkali mereka bisa iman; (b) Umar bin Khathab masuk ke madrasah Yahudi; Yahudi berkata Jibril musuh kami karena banyak membuka rahasia mereka kepada Muhammad, pembawa azab dan kerusakan, sedangkan Mikail pembawa kesuburan dan damai. Hamka sendiri menyatakan: "Meskipun kedua sebab turun ayat ini tersebut dalam kitab-kitab tafsir dan hati kita kurang mantap menerimanya, terutama riwayat yang kedua" — keraguan ini dicatat apa adanya. Di balik kedua riwayat itu, Hamka merumuskan akar yang nyata: mereka tidak senang Jibril membawa wahyu baru padahal Taurat sudah cukup, dan Nabi datang dari bangsa Arab bukan Bani Israil sehingga martabat Bani Israil direndahkan. **Al-Mishbah:** satu riwayat tanpa sanad — "Kami membenci Jibril karena malaikat itu membawa bencana, menyampaikan wahyu, dan membongkar rahasia kami kepada Nabi Muhammad saw." — plus motif iri hati terhadap Muhammad; mereka menyukai Mikail karena membawa rahmat, hujan, dan tumbuhan. Paradoks: mereka mengakui Jibril sebagai utusan Tuhan (Daniel 8:15-16; 9:22-23) namun memusuhinya. **Kemenag (tahlili):** tidak membawa riwayat apa pun; alasan itu dirumuskan sebagai "kelemahan dan kerusakan iman" dan "tidaklah pantas dijadikan alasan untuk tidak mempercayai kitab yang diturunkan Allah". **Kemenag (ringkas):** mengikuti Al-Mishbah, dengan tambahan "wahyu bukan kepada golongan kami" (D-24). **Catatan tim:** ketiga tafsir sepakat bahwa permusuhan itu tidak beralasan secara teologis (Jibril hanya utusan; wahyu membenarkan Taurat); mereka berbeda pada tingkat riwayat sebabnya, dan hanya Hamka yang menyatakan keraguan atas riwayat yang dibawanya.
2. **Makna "seribu tahun" (2:96) — harfiah atau kiasan.** **Hamka:** lidah mereka tidak mengucapkan ingin hidup seribu tahun, tetapi sikap dan perbuatan menunjukkan demikian; yang dikejar adalah kegagahan dunia dan harta, sehingga persediaan akhirat tidak diacuhkan. Hamka juga mencatat pendapat bahwa kerakusan itu karena Taurat tidak membentangkan akhirat, lalu membantahnya dengan perbandingan pemeluk Budha yang ajarannya juga tidak banyak menyinggung akhirat tetapi tidak serakus itu (D-07). **Al-Mishbah:** *law* menunjukkan pengandaian mustahil — usia seribu tahun mustahil dicapai; "seribu" tidak harus dipahami harfiah (di bawah 1001 dan di atas 999), melainkan mereka ingin menentukan sendiri masa hidup mereka, padahal kematian ditentukan Allah. Keberatan umur Nuh (seribu tahun kurang lima puluh) dijawab: perhitungan tahun masa Nuh bisa berbeda (setahun = semusim; dua belas bulan kini = empat tahun masa lalu) — D-07. Sayyid Quthb memahami angka itu sebagai keengganan bertemu Allah (D-07). **Kemenag (tahlili):** "seribu tahun atau lebih" — tanpa pembahasan harfiah/kiasan; penekanannya: umur betapapun panjang pasti berakhir dan tidak menjauhkan dari siksaan. **Kemenag (ringkas):** "hidup selama mungkin di dunia" — mengikuti Al-Mishbah. **Latar (Ibnu Katsir, via ibnukatsironline.com, DRAF — D-08):** Abul Aliyah memahami "masing-masing dari mereka" sebagai orang-orang Majusi; Ibnu Abbas menyamakan dengan ucapan Persia "Dah hazarsal" (sepuluh ribu tahun) dan "Hazarsal nuruz wa mahrajan" (semoga usia sepuluh ribu tahun penuh kegembiraan); Mujahid berkata, "Aku berharap semoga sepanjang usia mereka dipenuhi dengan dosa-dosa." Latar ini bukan bagian dari ketiga tafsir.
3. **Siapa "segolongan" yang melempar janji (2:100).** **Hamka:** segolongan membuat janji untuk dimungkiri, dan bagian terbesar tidak mau berjanji karena tidak percaya; janji itu adalah perjanjian dengan Allah melalui Musa, tertulis dalam Taurat, yang berkali-kali dimungkiri; kini janji baru kepada Utusan yang baru terancam diulang polanya ("janji di atas kertas?"). **Al-Mishbah:** *farīq* adalah segolongan yang melempar janji dengan Allah — termasuk janji untuk percaya bila nabi yang diutus-Nya datang, atau janji kepada Nabi Muhammad untuk tidak memihak musyrik dalam memerangi beliau; contoh pelanggaran: janji tidak mempersekutukan Allah (dilanggar dengan anak sapi), janji tidak mengail hari Sabtu (dilanggar dengan membendung ikan), dan janji pada perang Khandaq (memberi kesempatan musyrik menyerang kaum muslim). Ingkar janji telah membudaya pada diri mereka. Penutup *yuʾminūn* menunjukkan sebagian besar tidak beriman untuk masa kini dan datang, tetapi sebagian kecil masih diharapkan beriman. **Kemenag (tahlili):** janji yang dimaksud adalah janji mereka kepada Nabi Muhammad saw., dan janji itu tidak sedikit; watak mereka tidak setia; sebagian besar suka menyalahi janji; ini juga pengingkaran ayat-ayat Taurat. **Kemenag (ringkas):** mengikuti Al-Mishbah (janji dengan Allah termasuk percaya bila nabi datang), dengan tambahan daftar sifat "pendengki, keras kepala, licik" (D-24). **Catatan tim:** ketiga tafsir sepakat *farīq* adalah sebagian, bukan seluruhnya — dan ayat sendiri menegaskan sebagian kecil masih mungkin beriman; tidak satu pun dari ketiga tafsir yang menamai tokoh atau kelompok tertentu sebagai *farīq* itu pada ayat ini.
4. **Makna "ayat-ayat yang jelas" (2:99).** **Hamka:** ayat-ayat itu ialah perintah, suruhan, larangan, peraturan, perbandingan, dan ajakan berpikir — semuanya jelas dengan keterangan yang cukup, tidak mendatangkan ragu; yang menolak adalah orang fasik yang jiwanya sakit (analogi mata melawan matahari karena penyakit mata; mulut menolak manisnya air karena demam). **Al-Mishbah:** ayat-ayat yang jelas kandungannya serta bukti-bukti kebenarannya dan kebenaran Muhammad sebagai Rasul; *al-fāsiqūn* dalam konteks ini adalah Yahudi penolak, tetapi bacaan umum (siapa pun yang fasik) tidak keliru; ditambah pembedaan *anzala*/*nazzala* dan makna turun sebagai penampakan ke pentas dunia. **Kemenag (tahlili):** ayat-ayat itu mengandung kebenaran karena keserasian antara teori i'tiqadiyah dengan dalil-dalilnya dan antara hukum amali dengan kemanfaatannya; seperti cahaya yang terang dengan sendirinya; penolakan disebabkan hasad dan congkak/sombong. **Kemenag (ringkas):** mengikuti Al-Mishbah, ditambah penutup "tertutup mata hatinya" (D-24). **Catatan tim:** ketiga tafsir sepakat kejelasan itu mencakup isi dan bukti, bukan sekadar lafaz; mereka berbeda dalam menjelaskan sebab penolakan (jiwa sakit; kefasikan; hasad dan sombong) — ketiganya dirumuskan sebagai sebab moral, bukan sebab kekurangan bukti.
5. **Makna "musuh Allah" (2:98).** **Hamka:** meskipun mulut mereka tidak menyebut memusuhi Allah, perbuatan mereka demikian; Tuhan mendahulukan "musuh Allah" karena itulah hakikatnya; tidak ada utusan — manusia maupun malaikat — yang memegang kuasa; tanggung jawab mutlak pada Allah; pertentangan dengan Allah pasti berakhir dengan kekalahan pihak yang menentang. **Al-Mishbah:** musuh adalah yang berusaha menimpakan mudharat; tidak satu pun dapat memudharatkan Allah, sehingga "memusuhi Allah" berarti melanggar perintah-Nya dengan sengaja dan angkuh, sedangkan "Allah memusuhi" berarti ancaman atau jatuhnya siksa; memusuhi satu makhluk Allah yang taat sudah cukup untuk dinilai memusuhi Allah. **Kemenag (tahlili):** memusuhi Allah berarti menganiaya diri sendiri — menolak seruan yang berguna bagi dirinya; memusuhi Al-Qur'an berarti memusuhi seluruh kitab samawi; memusuhi Muhammad berarti memusuhi seluruh nabi. **Kemenag (ringkas):** mengikuti Al-Mishbah (satu paket; sanksi umum). **Catatan tim:** ketiga tafsir sepakat permusuhan itu pada hakikatnya merugikan pelakunya sendiri, bukan Allah.
6. **Kaitan 2:96 dengan 2:94–95 — jangan pisahkan.** **Ketiga mufasir sepakat** 2:96 adalah jawaban atas tantangan 2:94–95. **Hamka (2:95–96):** artikel tanwir.id menggabungkan 2:95 dan 2:96 dalam satu uraian ("Mereka Takut Akan Akhirat") — takut mati karena dosa dan lekatnya hati pada dunia, lalu loba terhadap hidup. **Al-Mishbah (2:96):** "Setelah menjelaskan bahwa mereka tidak akan menginginkan kematian, maka ayat ini menguraikan apa yang lebih buruk dari hal tersebut" — 2:96 dinyatakan sebagai kelanjutan dan peningkatan dari 2:95. **Kemenag (ringkas) 2:96:** dibuka dengan "Dan tidak saja mereka enggan segera mati, sungguh demi Tuhanmu…" — jembatan eksplisit dari 2:95. **Kemenag (tahlili) 2:96:** tidak merujuk eksplisit ke 2:94–95, tetapi menggambarkan orang yang sama (yang menginginkan hidup kekal) dengan logika yang sama (takut akan hukuman). **Catatan lintas-ayat:** pasangan tantangan-jawaban ini adalah penutup rukuk 12; 2:96 adalah ayat terakhir rukuk 12 (2:87–96).

### §5.9 — Asbabun nuzul

- **2:96, 2:98, 2:99, 2:100: tidak ada riwayat asbabun nuzul berantai dalam ketiga tafsir pada sesi ini.** Yang ada hanya pernyataan konteks umum: yang dibicarakan adalah orang-orang Yahudi di Madinah pada masa Nabi Muhammad saw. (Al-Mishbah 2:97–98; Kemenag tahlili 2:97–98) dan nenek moyang mereka di masa Musa untuk janji-janji 2:100 (Hamka; Al-Mishbah). Konteks umum bukan asbabun nuzul; jangan tampilkan asbabun nuzul untuk keempat ayat ini.
- **2:97: ada riwayat sebab permusuhan terhadap Jibril — DRAF.** (a) **Hamka:** dua riwayat — Abdullah bin Shuriya (ramalan hancurnya Baitul Maqdis) dan Umar bin Khathab di madrasah Yahudi (Jibril pembongkar rahasia) — dengan catatan keraguan Hamka sendiri: "hati kita kurang mantap menerimanya, terutama riwayat yang kedua" (D-08). (b) **Al-Mishbah:** satu riwayat tanpa sanad — "Kami membenci Jibril karena malaikat itu membawa bencana, menyampaikan wahyu, dan membongkar rahasia kami kepada Nabi Muhammad saw." (D-08). (c) **Kemenag (tahlili):** tidak membawa riwayat sebab turun untuk 2:97. Ketiga riwayat ini hanya dari sumber sekunder dan belum dicek ke sumber primer — tampilkan hanya dengan label DRAF atau jangan tampilkan sebagai asbabun nuzul tervalidasi.
- **Latar (DRAF, bukan ketiga tafsir — jangan tampilkan sebagai asbabun nuzul tervalidasi):** *Tafsir al-Jalalain* sebagaimana dikutip ibnothman.com untuk 2:99–100 — 2:99 sebagai sanggahan atas ucapan Ibnu Shuriya kepada Nabi ("Kamu datang kepada kami tanpa membawa sesuatu apa pun!"); 2:100 tentang janji kepada Allah untuk beriman kepada nabi bila dibangkitkan, atau janji kepada Nabi untuk tidak membantu musyrik menentangnya (D-08).
## §6 — Qiraat

Seluruh qiraat dalam rentang ini **DRAF** (D-10). Tidak ada varian yang disajikan — daftar varian harus dibaca dari sumber primer (mushaf qiraat atau kitab qiraat), bukan dari ingatan atau agregator.

- 2:96 — tidak ada varian yang dilaporkan dalam dossier ini.
- 2:97 — *Jibrīl*: tidak ada varian yang dilaporkan dalam dossier ini. Hamka mencatat kata "Jibril" sebagai kata majemuk Ibrani (*jib* + *il*); Al-Mishbah merinci etimologi yang sama (*jib* = hamba/kekuatan, *il* = nama Allah).
- 2:98 — *Mīkāl*: tidak ada varian yang dilaporkan dalam dossier ini. Al-Mishbah menguraikan etimologi Mikail (*mik* = hamba kecil, *il* = Tuhan; bandingkan Jibril *Abdullah*). Hamka menulis "Mikala" pada transkripsi tanwir.id — ejaan ini perlu cek ke cetakan (F-22, D-07).
- 2:99–100 — tidak ada varian yang dilaporkan dalam dossier ini.

**Perlu diperhatikan pada rentang ini (D-10):** *Mīkāl* pada 2:98 adalah salah satu dari hanya tiga nama diri pada rentang ini (bersama *Jibrīl* 2:97 dan 2:98) dan satu-satunya penyebutan Mikail dalam Al-Qur'an; pastikan penulisan nama malaikat konsisten dengan standar transliterasi yang dipilih (SKB 1987 di §3).

## §7 — Daftar butir DRAF bernomor (validasi manusia sebelum publikasi)

### D-01 — Encoding Arab: tatweel 0× pada rentang ini; deret antar-rentang diperpanjang
Tatweel U+0640 muncul 0× pada rentang ini. Deret antar-rentang (2:26–30 s.d. 2:96–100, 15 rentang) kini **0/4/1/1/1/0/0/5/0/1/0/1/1/1/0**. Dihitung programatik dari berkas Tanzil (§4); koordinator memeriksa ulang secara independen — semua angka cocok. Jangan generalisasi "Tanzil selalu memakai tatweel pada *malā'ikah*/*āyāt*/*bayyināt*/*al-fāsiqūn*/*ʿāhadū*" — pada rentang ini Tanzil menulis kata-kata itu tanpa tatweel (2:98–100), sementara Quran.com menambahkannya (D-26).

### D-02 — Rasm 'Utsmānī vs imla'i: pilihan standar tampilan belum diputuskan
Kolom Arab Bimas memakai ortografi yang disederhanakan (alif waslah 0 vs 7 Tanzil; nol kecil 0 vs 2; maddah kecil U+06E4 ×1 — 2:98 — yang tidak ada di Tanzil; ṣilah yā' U+06E6 ditulis U+0656 ×3, ṣilah wāw U+06E5 ditulis U+0657 ×3; hamzah bawah U+0655 ×1 — 2:98 — yang tidak ada di Tanzil; dagger alif 16 vs 11; sukun 49 vs 31; mīm kecil U+06ED pada 2:99 ditulis U+06E2). Tambahan pada rentang ini: Bimas menandai idghām dengan syaddah pada huruf berikutnya (2:96 *yuʿammara* kedua, 2:97 *ʿaduwwan* dan *wa-bushrā*, 2:100 *ʿahdan* dan *farīqun*) sedangkan Tanzil tidak; dan Bimas menulis waqf menempel pada token (2:96, 2:99) sedangkan Tanzil menulisnya sebagai token mandiri. Jangan salin ortografi Bimas ke kolom Arab. Standar tampilan rasm vs imla'i belum diputuskan satu atau dua lapisan berlabel (standar §2).

### D-03 — Tanda waqf antar mushaf berbeda codepoint-nya; mana yang ditampilkan belum diputuskan
Waqf Tanzil vs Bimas berbeda pada 3 dari 5 ayat (D-14). Mana yang mengikuti Mushaf Madinah cetak perlu cek cetak.

### D-04 — Konsistensi transliterasi: satu sistem Kemenag SKB 1987, jangan campur
Transliterasi Bimas sudah diambil langsung, tetap DRAF sampai cetakan. Artefak/konvensi pada laman: "ay yu'ammar(a)" dan "bi muzaḥziḥihī" terpisah serta "ḥayāh(tin)"/"sanah(tin)" (2:96), "'aduwwal lijibrīla", "muṣaddiqal limā", "hudaw wa busyrā" (2:97), "'aduwwal lillāhi" dan "'aduwwul lil-kāfirīn(a)" (2:98), "āyātim bayyināt(in)" (2:99), "farīqum minhum" (2:100). Struktur tanda kutip 2019 pada 2:97 (tanya di tengah kutipan) dicatat apa adanya; jangan dinormalisasi diam-diam (D-52). Perlu cek cetakan. Tabel anotasi memakai gaya QAC — jangan campur gaya QAC dengan SKB 1987 (M-05).

### D-05 — Edisi terjemahan: Kemenag 2019 vs pra-2019 vs redaksi ketiga
Label "Edisi Penyempurnaan 2019" tidak tampak eksplisit pada laman Bimas (0 kemunculan "2019", "Penyempurnaan", "LPMQ") — atribusi 2019 tetap DRAF sampai dicocokkan ke PDF/cetakan resmi LPMQ 2019. Quran.com resource 33 adalah redaksi ketiga, BUKAN 2019 dan bukan redaksi lama; res 33 berbeda dari 2019 pada 5 dari 5 ayat (§3.7). Redaksi lama (AlQuranCloud `id.indonesian`) dibandingkan oleh tim teks; tim validasi tidak dapat mengakses AlQuranCloud sesi ini (D-46) — perbandingan redaksi lama tidak terverifikasi independen giliran ini. Saheeh International: resource 20 memakai "Allāh" bermacron dan sisipan kurung — tahun edisi masih DRAF.

### D-06 — Konvensi pencatatan akar: cakupan verifikasi langsung
Tim anotasi membuka ke-75 halaman morfologi QAC sesi ini (HTTP 200, tanpa 429); tim validasi membuka 17 lokus secara independen (17/17 berhasil). Label TERVALIDASI pada akar rentang ini didukung bukti halaman morfologi per lokus; meski demikian, label itu bukan putusan final morfologi per kata sebelum manusia memverifikasi ulang lokus-lokus itu lewat tautan kata pada halaman word-by-word QAC atau `wordmorphology.jsp`, satu per satu dengan jeda. Keputusan sementara yang menunggu manusia: *bayna* (D-49) dan *awa-kullamā* (D-50).

### D-07 — Nomor jilid / juz / halaman tafsir belum terverifikasi dari cetakan
Hamka dibaca dari transkripsi daring tanwir.id (bukan pemindaian archive.org seperti sesi 2:91–95); transkripsi mengandung huruf garbled; nomor halaman cetak tidak tercantum (F-01). Al-Mishbah hlm. salinan rezaervani 280–287 = nomor halaman salinan daring, bukan nomor halaman cetak; nomor halaman cetak Lentera Hati = DRAF sampai dicek ke cetakan; selisih PDF vs cetak +17 dari sesi 2:91–95 tidak diterapkan di sini karena penomoran rezaervani belum tentu sama dengan penomoran PDF storage.googleapis.com (F-02). Kemenag tahlili dibaca dari muslimkita.id (via equran.id), belum dicek langsung ke quran.kemenag.go.id (F-03). Kemenag ringkas dibaca dari litequran.net, belum dicek ke cetakan *Tafsir Ringkas/Wajiz* (F-04). Jangan tebak nomor halaman dari ingatan. Ejaan "Mikala" pada Hamka 2:98 mengikuti transkripsi tanwir.id; perlu cek ke cetakan apakah ejaan Hamka memang demikian (F-22). Atribusi hadis, syair, dan kutipan Hamka/Al-Mishbah — lihat D-55.

### D-08 — Klaim urutan turun dan asbabun nuzul QS 2:96–100 hanya dari sumber sekunder
Tidak ada riwayat asbabun nuzul berantai dalam ketiga tafsir pada sesi ini. Riwayat sebab permusuhan terhadap Jibril (Hamka: Abdullah bin Shuriya dan Umar di madrasah Yahudi; Al-Mishbah: satu riwayat tanpa sanad) belum dicek ke sumber primer; keraguan Hamka sendiri dicatat apa adanya (F-11, F-12). Latar Ibnu Katsir (2:96) dan al-Jalalain (2:99–100) hanya dari sumber sekunder — tampilkan hanya dengan label DRAF atau jangan tampilkan (F-21, F-22). Jangan tampilkan klaim asbabun nuzul/urutan turun sebagai tervalidasi.

### D-09 — Topik tafsir khusus perikop ini — jangan diputuskan oleh draf AI
Loba terhadap kehidupan dan seribu tahun (2:96); permusuhan terhadap Jibril (2:97); permusuhan terhadap Allah, malaikat, rasul, Jibril, dan Mikail (2:98); ayat-ayat yang jelas dan orang-orang fasik (2:99); janji yang dilempar segolongan (2:100). Disajikan sebagai pluralitas berlabel sumber (§5.8), bukan satu keputusan.

### D-10 — Qirā'āt selain Ḥafṣ belum diperiksa (seluruh lapisan DRAF)
Hanya daftar lokus wajib-periksa di §6, tanpa tabel varian dari ingatan.

### D-11 — Metadata, penomoran, dan konsistensi lintas-bahasa
Halaman mushaf (D-33), batas rukuk (D-32), rub' (D-34) — saksi Quran.com API + Bimas sepakat, tetap DRAF sampai cek cetak; saksi AlQuranCloud untuk halaman/rukuk tersedia bagi tim teks sesi ini tetapi tidak bagi tim validasi (D-46). Hipotesis 'ain kecil = akhir rukuk tetap DRAF sampai cek cetak. Halaman word-by-word QAC memuat ayat tetangga (D-41).

### D-12 — Glosarium perikop ini: *aḥraṣ*, *ḥayāt*, *alfa sanah*, *muzahzih*, *ʿaduww*, *Jibrīl*, *Mīkāl*, *āyāt bayyināt*, *al-fāsiqūn*, *ʿahd*, *nabadha*, *farīq*
Makna leksikal dipisah dari identifikasi tafsir. "Paling tamak" (2019) vs "paling loba" (redaksi lama) pada 2:96 — lihat D-36. "Segolongan mereka melanggarnya" (2019) vs "segolongan mereka melemparkannya" (redaksi lama) pada 2:100 — lihat D-05. "Ayat-ayat yang jelas" pada 2:99 — lihat D-19.

### D-13 — Paralelisme lintas-surah: sudah diperiksa kata-per-kata, penulisan tafsirnya tetap DRAF
2:96 vs 2:94–95 tanpa bigram bersama (kaitan tematik, bukan leksikal); *man kāna ʿaduwwan* sama pembukanya tetapi cakupan musuh berbeda (2:97 vs 2:98); *wa-hudan wa-bushrā lil-mu'minīn* (2:97) vs *hudan wa-bushrā lil-mu'minīn* (27:2) vs *hudan wa-bushrā lil-muslimīn* (16:102); *āyātin bayyināt* 8×; *awa-kullamā ʿāhadū ʿahdan nabadzahū farīqun minhum* 1×. Jangan samakan ayat-ayat paralel itu (T-13, T-14).

### D-14 — Pemenggalan waqf: posisi Tanzil vs Bimas berbeda pada 3 dari 5 ayat; codepoint berbeda pada 3 dari 5 ayat
Tanzil total 4 (2:96 ۚ ×1 + ۗ ×1; 2:99 ۖ ×1; 2:100 ۚ ×1; 2:97 dan 2:98 tanpa waqf). Bimas total 6 (2:96 ۛ ×2 + ۚ ×1 + ۗ ×1; 2:99 ۚ ×1; 2:100 ۗ ×1) — tidak termasuk 'ain kecil U+08D6. Perbedaan: 2:96 (pasangan ta'ānuq ۛۛ menggantikan ۚ tunggal, plus ۚ sesudah *sanah*), 2:99 (ۖ→ۚ), 2:100 (ۚ→ۗ). Mana yang mengikuti Mushaf Madinah cetak perlu cek cetak. Perbedaan paling substansial ada pada 2:96: Tanzil menandai satu titik waqf (ۚ sesudah *ashrakū*), sedangkan Bimas menandai dua titik alternatif (pasangan ۛۛ) — keduanya tidak dapat dipakai bersamaan tanpa penjelasan (T-08, T-22).

### D-15 — I'rāb penentu makna
Antara lain: *law* sebagai pengandaian mustahil pada 2:96; *man kāna ʿaduwwan* sebagai syarat pada 2:97–98; *fa-innahū*/*fa-inna* sebagai jawāb syarat; *awa-kullamā* (hamzah istifhām + wāw + *kullamā*) sebagai ẓarf syarat pada 2:100; *yuʿammaru* bentuk II mabnī majhūl marfūʿ (2:96:12, ṣilah *law*) vs manṣūb (2:96:21, sesudah *an*) — satu akar ʿ-m-r, dua iʿrab (M-10). Belum diperiksa ke kitab i'rāb — DRAF.

### D-16 — Loba terhadap kehidupan 2:96 (lanjutan 2:94–95)
Tantangan (2:94, *fa-tamannaw al-mawt in kuntum ṣādiqīn*) dan jawaban (2:95, *wa-lan yatamannawhu abadan*) ditutup 2:96: mereka justru paling loba hidup, bahkan lebih loba dari musyrik — jangan potong 2:95 dari 2:96, dan jangan pisahkan 2:96 dari 2:97 (batas rukuk 12/13 ada di antara keduanya, tetapi perikop berlanjut). Siapa "mereka", dan apa makna "seribu tahun" (harfiah atau kiasan) — pluralitas tafsir, jangan diputuskan satu (§5.1, §5.8 butir 2 dan 6).

### D-17 — Musuh Jibril 2:97
Alasan penolakan yang baru — memusuhi Jibril pembawa wahyu — dibantah dengan logika: Jibril hanya utusan yang menurunkan wahyu dengan izin Allah, bukan atas kehendaknya sendiri; wahyu itu pula membenarkan Taurat. Sebab permusuhan (dua riwayat Hamka, satu riwayat Al-Mishbah) — lihat D-08. Etimologi Jibril (*jib* + *il*) — lihat D-55.

### D-18 — Musuh Allah, malaikat, rasul, Jibril, Mikail 2:98
Memusuhi satu utusan berarti memusuhi Allah, dan Allah pun menjadi musuh bagi orang-orang kafir. Definisi "musuh" (Al-Mishbah) dan etimologi Mikail (F-14) — lihat D-55. Perluasan logika Kemenag tahlili (memusuhi Al-Qur'an = memusuhi seluruh kitab samawi; memusuhi Muhammad = memusuhi seluruh nabi) disajikan sebagai pluralitas berlabel sumber (§5.3, §5.8 butir 5).

### D-19 — Ayat-ayat yang jelas 2:99
Penutup bantahan sekaligus penghiburan bagi Nabi: Al-Qur'an itu ayat-ayat yang jelas — isinya, dalilnya, dan bukti kerasulannya — sehingga penolakan atasnya hanya datang dari orang fasik. Pembedaan *anzala*/*nazzala* dan "dua puluh dua tahun lebih" (Al-Mishbah) — lihat D-55. Sebab penolakan (jiwa sakit; kefasikan; hasad dan sombong) dirumuskan sebagai sebab moral, bukan sebab kekurangan bukti (§5.4, §5.8 butir 4).

### D-20 — Janji yang dilempar 2:100
Ingkar janji adalah kebiasaan berulang mereka, bukan kejadian sekali, dan akarnya adalah kebanyakan mereka memang tidak beriman. Isi janji dan contoh-contoh pelanggarannya (anak sapi; membendung ikan hari Sabtu; Khandaq) menurut Al-Mishbah; janji dipusatkan pada janji kepada Nabi Muhammad menurut Kemenag tahlili (§5.5, §5.8 butir 3). Analisis waw pada *awa kullamā* — lihat D-55. Ayat ini menyambung 2:101 (Rasul yang membenarkan kitab mereka) — jangan potong tampilan di antara 2:100 dan 2:101.

### D-21 — Hamka 2:96–100 sudah terbaca
Hamka dibaca dari transkripsi daring tanwir.id (sumber sekunder, F-01); nomor halaman cetak tidak tercantum. Transkripsi mengandung huruf garbled; ringkasan hanya memakai bagian yang terbaca jelas. Hamka mengutip terjemahan ayat dengan redaksinya sendiri — itu redaksi Hamka, bukan terjemahan Kemenag 2019. Perlu baca dari pemindaian archive.org atau cetakan Pustaka Nasional untuk menutup F-01 dan memverifikasi nomor halaman serta ejaan "Mikala" (F-22).

### D-22 — Tafsir 2:96–100 DIBACA tim tafsir giliran ini, tanpa celah
Hamka 5/5, Al-Mishbah 5/5, Kemenag tahlili 5/5, Kemenag ringkas 5/5. Tidak ada uraian yang KOSONG pada rentang ini — rentang keempat berturut-turut yang sepenuhnya seimbang di Juz 1 (setelah 2:81–85, 2:86–90, dan 2:91–95). Berkas validasi ditulis sebelum laporan tafsir selesai — V-21 ("tafsir belum dibaca sesi ini") dan V-22 ("pola ringkas belum diperiksa") sudah tidak berlaku apa adanya (lihat §9).

### D-23 — Kemenag (tahlili) 2:96–100: jalur baca belum langsung ke situs resmi
Dibaca dari muslimkita.id (via equran.id); belum dicek langsung ke quran.kemenag.go.id (F-03). Terjemahan Indonesia yang dikutip di tiap ayat adalah terjemahan Kemenag dari muslimkita.id; atribusi "Edisi Penyempurnaan 2019" tetap DRAF (D-05).

### D-24 — Kemenag (ringkas) 2:96–100 bukan saksi independen terhadap Al-Mishbah — **TERBUKTI**
Parafrasa/padatan Al-Mishbah pada kelima ayat, kali ini dengan tingkat keverbatimannya paling tinggi pada 2:98 (identik kata-per-kata pada bagian "dua hakikat umum") dan 2:99 (frasa kunci identik kata-per-kata; lihat §5.6). Dalam dossier gabungan, poin yang hanya didukung ringkas + Al-Mishbah dihitung SATU suara (Al-Mishbah), bukan dua. Pola ini konsisten dengan 2:81–85, 2:86–90, dan 2:91–95. Kalimat tambahan ringkas yang tidak ditemukan pada Al-Mishbah yang dibaca (penutup 2:96 "Allah Maha Melihat"; 2:97 "bukan kepada golongan kami" dan "menjauhkan rahmat darinya"; penutup 2:99 "Bukti-bukti kebenaran Al-Qur'an sudah sangat jelas; tidak ada yang mengingkarinya selain mereka yang tertutup mata hatinya"; 2:100 "Mereka adalah pendengki, keras kepala, licik, dan selalu mengingkari janji") — kemungkinan tambahan ringkas; perlu verifikasi; jangan jadikan poin Al-Mishbah (F-18). Verifikasi akhir ke cetakan *Tafsir Ringkas/Wajiz* dan cetakan *Al-Mishbah* masih diperlukan sebelum kesimpulan ini tampil sebagai rujukan (F-19).

### D-25 — Konteks sejarah 2:96–100 (Baitul Maqdis; Bukhtunashr; perang Khandaq)
Hamka menyebut hancurnya Baitul Maqdis oleh Bukhtunashr (Nabukadneshar) Raja Babil dan tawanan dibawa ke Babil — dari riwayat sebab permusuhan Jibril (D-08). Al-Mishbah menyebut janji pada perang Khandaq (memberi kesempatan musyrik menyerang kaum muslim) dan pelanggaran janji anak sapi serta membendung ikan hari Sabtu — contoh pelanggaran janji (D-20). Latar Ibnu Katsir (2:96) hanya dari sumber sekunder — DRAF, bukan bagian ketiga tafsir (F-21). Jangan tampilkan konteks sejarah sebagai tervalidasi tanpa rujukan primer.

### D-26 — Tatweel tambahan Quran.com: +6 pada rentang ini — SUDAH DIPERIKSA
Quran.com `text_uthmani` tidak identik dengan Tanzil pada 3 dari 5 ayat (2:96 dan 2:97 identik): 2:98 +2, 2:99 +3, 2:100 +1; satu-satunya codepoint berbeda adalah U+0640. Jangan salin tatweel Quran.com ke kolom Arab.

### D-27 — Catatan kaki Bimas: tidak ada pada 2:96–100 — SUDAH DIPERIKSA
Penanda catatan kaki Bimas melompat dari no. 31 (2:67) langsung ke no. 32 (2:102) — tidak ada catatan kaki pada 2:68–101, termasuk rentang ini. Diverifikasi dari laman Bimas yang diunduh sesi ini. Isi catatan kaki Bimas tidak termuat di HTML — perlu cetakan/klik browser.

### D-28 — Isi catatan kaki Quran.com belum terambil
Ada penanda footnote dalam teks JSON API Quran.com (resource 33) untuk 2:96 (`foot_note=134993`) — pertama dan satu-satunya pada rentang ini — tetapi isinya belum terambil: endpoint `api.quran.com/api/v4/footnotes/134993` mengembalikan 404. Resource 20 dan 33 pada 2:97–100: tidak ada penanda catatan kaki. Apakah catatan kaki res 33 no. 1 ini berhubungan dengan catatan kaki Bimas (yang tidak ada pada 2:96) belum dapat diputuskan — perlu cek manual di laman/browser.

### D-29 — Bayna.co belum terverifikasi (404)
`bayna.co/2/96` dan `bayna.co/words/2/96` mengembalikan HTTP 404 (dicek sesi ini oleh tim anotasi dan tim validasi; tim teks: `bayna.co/quran/2/96` 404, root 302). Pola URL pembaca ayat Bayna tidak terekspos — perlu pengecekan lewat browser langsung. Silang-cek morfologi hanya QAC + Quran.com API v4.

### D-30 — Ayat terpanjang: 2:61 (59 token) tetap terpanjang Juz 1 — SUDAH DIPERIKSA
2:96 (25 token) adalah ayat terpanjang rentang ini dan tidak melampaui 59 token 2:61; klaim "ayat terpanjang" 2:61 **tidak perlu pembaruan cakupan**. 2:85 (49 token) tetap terpanjang kedua. Ayat terpendek rentang ini 2:99 dan 2:100 (masing-masing 10 token).

### D-31 — Kumulatif Juz 1 s.d. 2:100 = 1.665 — DIPUTUSKAN (hitung ulang programatis)
1.590 (s.d. 2:95, terkonfirmasi ulang) + 75 (rentang ini) = **1.665**. Hitung ulang programatis seluruh Juz 1 cocok persis dengan klaim tiap dossier untuk semua 19 rentang sebelumnya, setelah koreksi basmalah 2:1 (4 token, format txt-2) dan ketujuh codepoint penanda berdiri sendiri (D-42). Selisih dengan angka berapa pun yang memakai basis lain berasal dari basis, bukan dari hitungan rentang ini (75, disepakati QAC = Quran.com = Tanzil).

### D-32 — Rukuk 12 = 2:87–96 — TERKONFIRMASI (saksi 'ain kecil 2:96 baru); rukuk 13 mulai 2:97
Rukuk 12 berakhir di 2:96: Bimas 'ain kecil U+08D6 menutup 2:96 (dibaca langsung sesi ini — saksi yang menutup batas rukuk 12); Quran.com API `ruku_number` 12 untuk 2:96, 13 mulai 2:97; AlQuranCloud `ruku` 12 untuk 2:96, 13 mulai 2:97 (tim teks). Hipotesis umum 'ain kecil = akhir rukuk tetap DRAF sampai cek cetak. Peta 'ain kecil Bimas pada laman yang sama menutup 2:7, 2:20, 2:29, 2:39, 2:46, 2:59, 2:61, 2:71, 2:82, 2:86, **2:96**, 2:103, … — semuanya cocok dengan batas-batas rukuk dossier sebelumnya.

### D-33 — Halaman mushaf: kelima ayat hlm. 15 — dua saksi, tetap DRAF sampai cetak
Quran.com API `by_key` `page_number` 15 untuk 2:96–100; AlQuranCloud `page` 15 untuk 2:96–100 (tim teks). **2:94 membuka hlm. 15** (dossier 2:91–95). Saksi kedua (AlQuranCloud) tidak tersedia bagi tim validasi sesi ini (D-46).

### D-34 — Rub' 2 hizb 2 berlanjut pada kelima ayat — TERKONFIRMASI
Quran.com `rub_el_hizb_number` 6 dan AlQuranCloud `hizbQuarter` 6 untuk kelima ayat; tidak ada batas rub' baru pada rentang ini. Rukuk 13 (2:97–103) seluruhnya berada dalam rub' ini. Status penanda pada cetakan tetap DRAF.

### D-35 — Klasifikasi ẓarf (lanjutan D-35/D-47 dossier 2:86–90): bukti baru, keputusan tetap menunggu manusia
Bukti baru dari rentang ini: *bayna* 2:97:14 — QAC melabel LOC tetapi halaman morfologinya menyatakan akar b-y-n; *awa-kullamā* 2:100:1 — QAC melabel T dan halaman morfologinya TIDAK menyatakan akar. Polanya konsisten dengan rekomendasi validasi (ẓarf berakar = berkonten, per lokus, bukan per kelas maupun per label): **label T saja tidak membuktikan tanpa akar** (*abadan* 2:95 membuktikannya; *bayna* membuktikan label LOC pun tidak menentukan). Keputusan final tetap menunggu validasi manusia — bila rekomendasi diterima, dossier 2:61–65 perlu direvisi (*ʿinda* dan *fawqa* berkonten, D-47) dan lokus *bayna* di sini dihitung berkonten; bila diputuskan sebaliknya (semua ẓarf = fungsi), hitungan berkonten/fungsi/akar rentang-rentang yang memuat ẓarf berubah. Hitungan token rentang ini (75) tidak terpengaruh keputusan ini.

### D-36 — "Maha Melihat" (2019) vs "Maha Mengetahui" (redaksi lama) pada 2:96
2019 memakai "Allah Maha Melihat apa yang mereka kerjakan" (menerjemahkan *baṣīr*), sedangkan redaksi lama memakai "Allah Maha Mengetahui apa yang mereka kerjakan"; resource 33 memakai "Allah Maha melihat" (huruf kecil). Perbedaan kata kerja penutup ayat ini dicatat apa adanya; jangan disimpulkan sebabnya dan jangan diseragamkan diam-diam — serahkan ke tim tafsir. Terkait: "paling loba" (lama) vs "paling tamak" (2019 dan res 33) pada 2:96.

### D-37 — Ortografi Arab Bimas pada rentang ini
Lihat D-02. Bimas memakai maddah kecil U+06E4 ×1 (2:98 *malā'ikatihi*), ṣilah U+0656 ×3 (2:96 *bi-muzahzihihi*, 2:98 *malā'ikatihi, rusulihi*), ṣilah U+0657 ×3 (2:97 *fa-innahū, nazzalahū*, 2:100 *nabadzahū*), hamzah bawah U+0655 ×1 (2:98), dagger alif 16 vs 11 Tanzil, sukun 49 vs 31. Jangan salin ke kolom Arab.

### D-38 — AlQuranCloud `quran-uthmani` bukan Tanzil
Berbeda pada **5/5 ayat** — seluruhnya penambahan mīm kecil, pola sistematis: 2:96 +U+06E2 ×2; 2:97 +U+06ED ×3; 2:98 +U+06ED ×2; 2:99 +U+06E2 ×1; 2:100 +U+06ED ×2. Jangan pakai AlQuranCloud sebagai saksi teks Arab. (Temuan tim teks; tim validasi tidak dapat mengakses AlQuranCloud sesi ini — D-46.)

### D-39 — Catatan kaki no. 12 pada 2:29 tetap belum dicatat di dossier 2:26–30 — TERBUKA
("Langit yang bermakna ruang di luar bumi…" — ditemukan validasi 2:61–65, tidak tercatat di dossier 2:26–30, masih terbuka menurut dossier 2:66–70, 2:71–75, 2:86–90, dan 2:91–95.) Tambahkan sebagai tafsir; verifikasi ke cetakan 2019.

### D-40 — Pemakaian resource 33 sebagai saksi 2019 pada dossier 2:26–30 dan 2:31–35 masih perlu diperbaiki — TERBUKA
Rentang ini (2:96–100) **tidak** mengulangi kesalahan itu — resource 33 hanya dikutip sebagai pembanding berlabel "redaksi ketiga" (§3.7).

### D-41 — QAC `wordbyword.jsp` menampilkan ayat tetangga — perilaku penyajian, bukan kesalahan hitungan
`verse=96` dan `verse=97` memuat 2:96–97; `verse=98`, `verse=99`, dan `verse=100` memuat 2:98–100. Hitungan token QAC terverifikasi lewat tautan morfologi dan cocok dengan Quran.com API v4 dan Tanzil (75).

### D-42 — Cakupan verifikasi morfologi dan koreksi konvensi hitung ulang
Tim anotasi membuka ke-75 halaman morfologi QAC sesi ini (100% cakupan rentang ini); tim validasi membuka 17 lokus secara independen. Caveat pola D-42 dossier 2:86–90 karena itu sebagian besar tertutup untuk rentang ini, tetapi label TERVALIDASI tetap bukan putusan final sebelum manusia memverifikasi ulang lokus-lokus itu satu per satu dengan jeda. **Konvensi hitung ulang (temuan metodologis dossier 2:91–95):** token penanda yang berdiri sendiri pada berkas Tanzil tidak hanya 5 codepoint — ada tujuh: {U+06D6, U+06D7, U+06D8, U+06D9, U+06DA, U+06DB, U+06DE}. Dengan ketujuh codepoint dikecualikan, **semua 19 rentang cocok persis** dengan klaim tiap dossier dan kumulatif 1.665 terkonfirmasi.

### D-43 — Batas perikop 2:95/2:96, 2:96/2:97, dan 2:97/2:98
2:96 adalah jawaban atas tantangan 2:94–95 — jangan potong 2:95 dari 2:96. 2:96 menutup rukuk 12; 2:97 membuka rukuk 13 dan rangkaian baru (permusuhan terhadap Jibril) — batas rukuk ada di antara keduanya, tetapi perikop berlanjut. 2:97 dan 2:98 adalah pasangan pembuka yang sama (*man kāna ʿaduwwan*) dengan cakupan musuh yang berbeda — jangan samakan keduanya. 2:100 menyambung 2:101 — jangan potong tampilan di antara 2:100 dan 2:101. Usulan batas perikop rentang ini DRAF untuk diputuskan manusia. Rukuk 12 (2:87–96) melintasi batas rub' (2:92) — tampilkan batas rukuk dan batas rub' sebagai dua penanda yang berbeda, bukan digabung.

### D-44 — Nama diri dan kata ganti: jangan beri akar buatan
*Jibrīl* (2:97:5, 2:98:7) dan *Mīkāl* (2:98:8) — QAC: PN, halaman morfologinya tidak menyatakan akar; dicatat sebagai nama diri tanpa akar (3 token). *Mīkāl* pertama kali muncul di Juz 1 pada rentang ini. Lafaz al-jalālah dihitung berkonten dengan akar DRAF warisan (a-l-h), seperti pada dossier-dossier sebelumnya.

### D-45 — Koreksi lintas-dossier: deret tatweel berkas teks giliran ini — DIPUTUSKAN koordinator
Berkas teks menulis deret "0/4/1/1/1/0/0/5/0/1/1/1/0" (13 angka) — melewatkan 2:71–75 (= 1) dan 2:76–80 (= 0), kekeliruan yang sama seperti di dossier 2:91–95. Deret yang benar, sesuai hitungan programatik koordinator: **0/4/1/1/1/0/0/5/0/1/0/1/1/1/0** (15 rentang, 2:26–30 s.d. 2:96–100). Berkas teks tidak diubah (arsip kerja); dossier ini memakai deret 15 angka.

### D-46 — Keterbatasan giliran ini
AlQuranCloud gagal diakses tim validasi sesi ini (HTTP 000, 3 percobaan — bukan bukti layanan mati; host lain berhasil diakses sesi yang sama): redaksi lama `id.indonesian` tidak bisa dibandingkan dengan 2019 oleh tim validasi; Saheeh `en.sahih` tidak bisa dibandingkan dengan resource 20 oleh tim validasi; saksi kedua halaman mushaf dan rukuk hilang bagi tim validasi. Perlu percobaan ulang dari jaringan lain / giliran berikutnya. Kitab qirā'āt primer, kitab i'rāb, cetakan LPMQ 2019, cetakan tafsir, Mushaf Madinah cetak tidak diperiksa sesi ini — DRAF eksplisit.

### D-47 — Revisi dossier 2:61–65: *ʿinda* dan *fawqa* ternyata berakar — TERBUKA, menunggu manusia
Halaman morfologi *ʿinda* (2:62:17) dan *fawqa* (2:63:5) ternyata menyatakan akar ʿ-n-d dan f-w-q — klaim dossier 2:61–65 "LOC adverb tanpa akar" salah pada bukti halamannya. Bukti independen keempat kini ada: *bayna* 2:97:14 berakar b-y-n (rentang ini). Keputusan final tingkat standar tetap menunggu manusia.

### D-48 — Perubahan status akar sh-r-y: DRAF → TERVALIDASI — koreksi dossier 2:76–80 — TERBUKA
Dossier 2:76–80 perlu diperbarui (berlaku juga 2:79:12 dan 2:90:2). Rentang ini tidak memuat *ishtarā*.

### D-49 — Keputusan sementara: *bayna* (2:97:14) dihitung berkonten — perlu keputusan manusia
QAC berlabel LOC (location adverb) tetapi halaman morfologi menyatakan akar b-y-n ("The location adverb's triliteral root is *bā yā nūn*"). Dihitung berkonten mengikuti aturan per-lokus D-35 (berakar → berkonten). Ini kasus pertama LOC-berakar; seluruh preseden LOC sebelumnya (*ʿinda*, *fawqa*, *baʿdihi*, *qablu*) juga berakar — polanya konsisten. Bila koordinator memutuskan label LOC selalu fungsi tanpa melihat akar, hitungan berubah: berkonten 47, fungsi 25; akar TERVALIDASI tetap 34 karena b-y-n tetap tervalidasi lewat *bayyinah* 2:99:5. Tim validasi mengonfirmasi bukti ini secara independen (17 lokus yang dibuka termasuk *bayna*).

### D-50 — Keputusan sementara: *awa-kullamā* (2:100:1) dihitung fungsi tanpa akar — perlu keputusan manusia
QAC mensegmentasi sebagai hamzah istifhām + wāw zā'idah + *kullamā* (T, time adverb); halaman morfologi TIDAK menyatakan akar. Dihitung fungsi, tanpa akar — preseden *kullamā* dossier 2:61–65 dan *lammā* (keduanya T tanpa akar). Kontras dengan *abadan* 2:95:3 (T berakar ʾ-b-d → berkonten, D-49 dossier 2:91–95): label T saja tidak menentukan; bukti halaman morfologi per lokus yang menentukan. Bila koordinator memutuskan semua ẓarf = berkonten tanpa melihat akar, hitungan berubah: berkonten 49, fungsi 23.

### D-51 — Pasangan ta'ānuq U+06DB pada Bimas 2:96
Bimas menulis tanda tiga titik U+06DB ×2 (menempel di awal *wa-mina* dan *yawaddu*) pada lokus yang Tanzil tandai dengan ۚ tunggal sesudah *ashrakū*. Identifikasi pasangan ini sebagai waqf at-ta'ānuq (dua titik waqf alternatif) masih DRAF sampai cek cetakan; yang terverifikasi programatik baru codepoint-nya (U+06DB ×2) dan posisinya (T-22).

### D-52 — Tanda kutip tidak tertutup / struktur kutip janggal 2:97
Redaksi lama `id.indonesian` 2:97 membuka tanda kutip ("Barang siapa …) tanpa menutupnya; 2019 2:97 menutup kutip di akhir ayat tetapi dengan kalimat tanya di tengah kutipan ("Siapa yang menjadi musuh Jibril?" … "… orang-orang beriman.\""). Kemungkinan artefak sumber; jangan normalisasi diam-diam; perlu cek edisi lain bila tim validasi memintanya (T-21).

### D-53 — Ujung rukuk 13 (2:103); batas 2:103/104 untuk dossier berikutnya
Bimas 'ain kecil berikutnya menutup 2:103 dan Quran.com `ruku_number` 13 pada 2:103 — tetapi batas 2:103/2:104 sendiri (apakah rukuk 14 mulai 2:104) belum diverifikasi dalam dossier ini dan menjadi tugas dossier berikutnya (2:101–105) (T-23).

### D-54 — Keunikan leksikal 2:96–100; *Mīkāl* hanya 1× di seluruh Al-Qur'an
Frasa-frasa 1× (§3.6): *wa-la-tajidannahum aḥraṣa an-nāsi ʿalā ḥayāh*, *yawaddu aḥaduhum law yuʿammaru alfa sanah*, *wa-mā huwa bi-muzahzihihi mina al-ʿadhābi an yuʿammara*, *qul man kāna ʿaduwwan li-Jibrīl*, *fa-innahū nazzalahū ʿalā qalbika*, *man kāna ʿaduwwan lillāh wa-malā'ikatihi wa-rusulihi wa-Jibrīl wa-Mīkāl*, *fa-inna Allāha ʿaduwwun lil-kāfirīn*, *wa-laqad anzalnā ilayka āyātin bayyināt*, *wa-mā yakfuru bihā illā al-fāsiqūn*, *awa-kullamā ʿāhadū ʿahdan nabadzahū farīqun minhum*, *ʿāhadū ʿahdan*, *nabadzahū farīqun minhum*, *bal akṡaruhum lā yu'minūn* — semuanya hanya muncul sekali dalam Al-Qur'an. Nama *Mīkāl* hanya 1× di seluruh Al-Qur'an (2:98). Implikasi tafsir diserahkan ke tim tafsir (T-14).

### D-55 — Atribusi hadis, syair, kutipan, dan etimologi pada tafsir — DRAF
Hamka 2:96 — hadis "Beramallah untuk duniamu…" tanpa sanad atau sumber kitab (F-06); pendapat "Taurat tidak membentangkan akhirat" dan sanggahan via Budha tanpa nama (F-07); kutipan Chairil Anwar "Hidup hanyalah menunda kekalahan" (F-08). Hamka 2:99 — syair "dari Bukhari" tanpa rujukan kitab yang spesifik (F-09). Hamka 2:100 — frasa "janji di atas kertas" dinisbatkan kepada "ahli-ahli siasat kita sekarang" tanpa nama (F-10). Al-Mishbah 2:96 — penjelasan umur Nuh dan atribusi Sayyid Quthb (F-15). Al-Mishbah 2:97 — rujukan Daniel 8:15-16 dan 9:22-23 (F-13). Al-Mishbah 2:98 — etimologi Mikail/Jibril dan atribusi Ibn Abbas via al-Mawardi dan al-Jamal atas al-Jalalain (F-14). Al-Mishbah 2:99 — pembedaan *anzala*/*nazzala* dan "dua puluh dua tahun lebih" (F-16). Al-Mishbah 2:100 — analisis waw pada *awa kullamā* dengan atribusi al-Jalalain (F-17). Semua atribusi di atas DRAF sampai dicek ke sumber primer.

## §8 — Berkas kerja

| Berkas | Isi | Baris |
|---|---|---|
| `dossier-teks-terjemahan-qs-2-96-100.md` | Teks & terjemahan (T-01 s.d. T-23) | 935 |
| `anotasi-al-baqarah-2-96-100.md` | Anotasi kata (M-01 s.d. M-10) | 247 |
| `tafsir-al-baqarah-2-96-100.md` | Perbandingan tafsir (F-01 s.d. F-22) | 1.425 |
| `validasi-al-baqarah-2-96-100.md` | Validasi (V-01 s.d. V-44) | 1.146 |

Pemetaan nomor lokal ke nomor D global (§7):

- Teks: T-01→D-05, T-02→D-02/D-37, T-03→D-04, T-04→D-33, T-05→D-32, T-06→D-34, T-07→D-26, T-08→D-03/D-14, T-09→D-27, T-10→D-28, T-11→D-05, T-12→D-05, T-13→D-13, T-14→D-54, T-15→D-36, T-16→D-29, T-17→D-01, T-18→D-10, T-19→D-41, T-20→D-38, T-21→D-52, T-22→D-51, T-23→D-53.
- Anotasi: M-01→D-35/D-49, M-02→D-50, M-03→D-44, M-04→D-29, M-05→D-04, M-06→D-15, M-07→D-15, M-08→D-01, M-09→D-13, M-10→D-15.
- Tafsir: F-01→D-07/D-21, F-02→D-07, F-03→D-23, F-04→D-07, F-05→D-05, F-06→D-55, F-07→D-55, F-08→D-55, F-09→D-55, F-10→D-55, F-11→D-08, F-12→D-08, F-13→D-55, F-14→D-55, F-15→D-55, F-16→D-55, F-17→D-55, F-18→D-24, F-19→D-24, F-20→D-11, F-21→D-08/D-25, F-22→D-07/D-08.
- Validasi: V-01→D-01, V-02→D-02, V-03→D-03, V-04→D-04, V-05→D-05, V-06→D-06, V-07→D-07, V-08→D-08, V-09→D-09, V-10→D-10, V-11→D-11, V-12→D-12, V-13→D-13, V-14→D-14, V-15→D-15, V-16→D-43, V-17→D-17/D-18, V-18→D-20, V-19→D-16, V-20→D-34, V-21→D-22, V-22→D-24, V-23→D-23, V-24→D-26, V-25→D-27, V-26→D-28, V-27→D-29, V-28→D-46, V-29→D-30, V-30→D-31, V-31→D-32, V-32→D-33, V-33→D-34, V-34→D-35, V-35→D-06, V-36→D-06/D-44, V-37→D-02/D-04, V-38→D-39/D-40/D-48, V-39→D-42, V-40→D-43, V-41→D-05, V-42→D-05, V-43→D-41, V-44→D-06/D-42.

## §9 — Rekonsiliasi

### §9.1 — Rekonsiliasi konflik (diputuskan koordinator)

1. **Deret tatweel: 15 angka, bukan 13 (koreksi atas berkas teks).** Berkas teks menulis deret "0/4/1/1/1/0/0/5/0/1/1/1/0" (13 angka) — melewatkan 2:71–75 (= 1) dan 2:76–80 (= 0), kekeliruan yang sama seperti di dossier 2:91–95. Deret yang benar, sesuai hitungan programatik koordinator: **0/4/1/1/1/0/0/5/0/1/0/1/1/1/0** (15 rentang, 2:26–30 s.d. 2:96–100). Berkas teks tidak diubah (arsip kerja); dossier ini memakai deret 15 angka (D-45).
2. **Tafsir: berkas validasi ditulis sebelum laporan tafsir selesai.** V-21 ("tafsir belum dibaca sesi ini") dan V-22 ("pola ringkas belum diperiksa") sudah tidak berlaku apa adanya: tim tafsir membaca ketiga mufasir 5/5 dan memeriksa pola ringkas (§5.6) — ringkas TERBUKTI turunan Al-Mishbah keempat kalinya. Berkas validasi tidak diubah (arsip kerja); dossier ini memakai hasil tim tafsir (D-22, D-24).
3. **AlQuranCloud: tim teks berhasil, tim validasi gagal.** Tim teks mengambil `quran-uthmani`, `en.sahih`, dan `id.indonesian` langsung 2026-11-30 dan membandingkan redaksi lama serta Saheeh (§3.7, T-20, T-21). Tim validasi gagal 3× (HTTP 000) dari VM sesi ini dan mencatatnya sebagai DRAF (V-28). Perbandingan redaksi lama dan Saheeh karena itu hanya bersandar pada tim teks giliran ini — perlu percobaan ulang dari jaringan lain (D-46).
4. **Cakupan verifikasi morfologi — caveat sebagian besar tertutup giliran ini.** Berkas validasi V-06/V-44 mencatat hanya 17 lokus dibuka langsung oleh tim validasi dan 58 lokus "belum dibuka" — itu cakupan tim validasi saja. Tim anotasi membuka **ke-75 halaman morfologi QAC sesi ini** (HTTP 200, tanpa 429) dan mengekstrak kalimat akar per lokus. Gabungan keduanya: seluruh 75 lokus dibuka oleh anotasi; 17 lokus dibuka ulang secara independen oleh validasi (17/17 berhasil, termasuk *bayna*, *awa-kullamā*, *Jibrīl*, *Mīkāl*, *al-malāʾikah*). Caveat pola D-42 dossier 2:86–90 karena itu sebagian besar tertutup untuk rentang ini (D-42), tetapi label TERVALIDASI tetap bukan putusan final sebelum verifikasi ulang manusia satu per satu dengan jeda.
5. **Waqf 2:96 — deskripsi teks vs validasi adalah fakta yang sama dari dua sisi.** Tim teks mencatat pasangan ta'ānuq ۛ ×2 pada Bimas menggantikan ۚ tunggal Tanzil; tim validasi mencatat perbedaan yang sama dari sisi Bimas. Tidak ada konflik — kedua deskripsi merujuk pada perbedaan yang sama (D-14, D-51).
6. **Kolom Arab otoritatif = §3 (Tanzil);** tatweel tambahan Quran.com (+6) tidak boleh disalin; segmentasi Bimas (waqf menempel pada token; syaddah idghām) tidak boleh disalin.
7. **Batas perikop (D-43):** 2:95 jangan dipisahkan dari 2:96 (pasangan tantangan-jawaban); 2:96 menutup rukuk 12 dan 2:97 membuka rukuk 13 — batas rukuk bukan batas perikop; 2:97–98 pasangan pembuka yang sama jangan disamakan cakupannya; 2:100 jangan dipisahkan dari 2:101.

### §9.2 — Koreksi lintas-dossier

- Rukuk 12 = 2:87–96 kini terkonfirmasi tiga saksi (saksi 'ain kecil 2:96 baru); rukuk 13 = 2:97–103 (ujung 2:103 didukung Bimas 'ain kecil dan Quran.com `ruku_number` 13; batas 2:103/104 untuk dossier berikutnya, D-53). Rub' 2 hizb 2 dibuka 2:92 — berlanjut pada rentang ini (D-34).
- Catatan kaki no. 12 pada 2:29 **tetap belum dicatat** di dossier 2:26–30 (D-39, terbuka sejak dossier 2:61–65).
- Pemakaian resource 33 sebagai saksi 2019 pada dossier 2:26–30 dan 2:31–35 **tetap terbuka** (D-40).
- Dossier 2:76–80 perlu diperbarui: akar sh-r-y naik DRAF → TERVALIDASI (D-48, terbuka sejak dossier 2:86–90).
- Dossier 2:61–65 perlu direvisi: *ʿinda* dan *fawqa* ternyata berakar (D-47, terbuka sejak dossier 2:86–90); bukti independen keempat kini ada (*bayna* 2:97:14).
- Tidak ada koreksi yang diperlukan pada dossier 2:86–90 dan 2:91–95.
- Konvensi hitung ulang: 7 codepoint penanda berdiri sendiri (bukan 5) — D-42. Angka-angka dossier sebelumnya sudah benar; yang dikoreksi hanya dokumentasi konvensinya.
- Deret tatweel berkas teks giliran ini dikoreksi 13 → 15 angka (D-45).

### §9.3 — Verifikasi akhir oleh koordinator (independen)

- SHA-256 berkas Tanzil `4b91f9e6e8ac645d039e4ed85b3be492e795232a31cd22d668ac58238722e26f` identik; 6.266 baris.
- Kelima baris Arab di §3 dibandingkan programatik dengan berkas Tanzil asli — **exact=True 5/5** (226/160/121/95/95 karakter).
- Hitungan encoding §4 diperiksa ulang programatik — semua angka cocok (tatweel 0, dagger alif 11, alif waslah 7, maddah 3, mīm iqlab U+06E2 1, mīm kecil U+06ED 1, nol kecil 2, ṣilah yā' 3, ṣilah wāw 3, alif maqṣūrah 5, waqf ۖ 1/ۗ 1/ۚ 2).
- Aritmetika: 25+18+12+10+10 = 75; 1.590+75 = 1.665; komposisi 48+24+3 = 75; akar 34 TERVALIDASI + 2 DRAF = 36.
- D-01 s.d. D-55 lengkap tanpa yang hilang.

### §9.4 — Langkah berikutnya

- Dossier berikutnya QS 2:101–105 (perhatikan: rukuk 13 berlanjut melampaui 2:100 — batas akhirnya di 2:103, rukuk 14 mulai 2:104 belum terverifikasi; 2:97–98 satu rangkaian jangan dipotong; 2:100–2:101 satu rangkaian jangan dipotong).
- Butir DRAF paling mendesak untuk validasi manusia: D-49 (keputusan *bayna*), D-50 (keputusan *awa-kullamā*), D-35/D-47 (keputusan standar klasifikasi ẓarf), D-28 (isi catatan kaki res 33 pada 2:96), D-07 (nomor halaman tafsir ke cetakan), D-05 (cetakan LPMQ 2019), D-10 (qiraat), D-33 (halaman mushaf 15 ke cetakan), D-39/D-40 (butir lintas-dossier yang tetap terbuka).
- Keputusan standar yang menunggu: klasifikasi ẓarf (D-35/D-47/D-49/D-50) dan batas perikop 2:95/2:96 dan 2:100/2:101 (D-43).
- Tidak ada pekerjaan lain yang saya mulai di luar tugas ini.

---

*Dossier selesai. Kumulatif Juz 1 s.d. QS 2:100 = 1.665 token. Batch berikutnya: QS 2:101–105.*
