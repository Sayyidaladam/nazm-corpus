# Juz 29 — Gelombang 1 (Fase 2): sintesis

Tanggal: 2026-12-01. Koordinator: subagent cb9e3f4a. Prototipe Geometri Al-Qur'an (slug `prototipe-geometri-al-qur-an`): **77 → 84 model**. Semua model baru DRAF; tidak ada kenaikan status.

## 1. Model baru yang masuk (7 model)

| Surah | Model | Skema | Pusat | Primer |
|---|---|---|---|---|
| QS 44 ad-Dukhan | `dukhan` | AyahGuide ABC/D/C′B′A′ | D 34–42, titik balik ay. 38 | AyahGuide dibaca langsung; jangkar leksikal 12/12 OK vs Tanzil; `ar` 7/7 byte-identik |
| QS 70 al-Ma'arij | `maarij` | Linear 4 tahap (bukan cincin) | — (pivot −1) | Konvergensi Quran Architecture + AyahGuide + Corpus Coranicum/Neuwirth I 1–7 / II 8–35 / III 36–44; maqsud + kaitan 69→70→71→72→73 dari al-Biqa'i j. 20 |
| QS 71 Nuh | `nuh` | AyahGuide ABC/D/C′B′A′ | D 13–20 | AyahGuide; bingkai klasik al-Biqa'i «فقد انطبق الآخر على الأول» (71:28 ↔ 71:1) |
| QS 72 al-Jinn | `jinn` | AyahGuide ABCDE/D′C′B′A′ PARSIAL | E ay. 18 | AyahGuide; 15 ayat tidak terpetakan dinyatakan eksplisit (5, 7, 10–17, 19, 21, 23–25) |
| QS 73 al-Muzzammil | `muzzammil` | Heavenly Order ABA′ | B 9–19 | HO (rentang eksplisit, artikel Islamicneekah) + SRA Asnawi dkk. 2025 sebagai varian TIDAK dimasukkan (pusat 12–19 ≠ 9–19) |
| QS 75 al-Qiyamah | `qiyamah` | Heavenly Order ABC/C′B′A′ | pasangan C/C′ 16–21 | HO + Quran Architecture 7 tahap; Asnawi 2018 hanya abstrak (teks penuh tidak terbuka) |
| QS 76 al-Insan | `insan` | Heavenly Order ABC/B′A′ | C 7–10 | HO + Quran Architecture 2 gerakan + sub-cincin B′ |

Verifikasi teks Arab: QS 44 7/7, QS 70–72 20/20 ayat pertama segmen, QS 73/75/76 14/14 — semuanya byte-identik Tanzil v1.1. Terjemahan ID/EN per segmen masih DRAF (belum dicek ke cetakan).

### Keputusan koordinator (dalam wewenang DRAF)
- **QS 70**: masuk sebagai model linear 4 tahap; cincin-mikro AyahGuide 22–34 dicatat lengkap di catatan model, BUKAN model terpisah. Skema HO 10-label tidak dimasukkan (rentang hanya di diagram, tidak terbaca).
- **QS 72**: masuk sebagai cincin parsial dengan 15 ayat yang hilang dinyatakan eksplisit (preseden QS 96).
- **QS 75/76**: rentang HO direkonstruksi dari deskripsi prosa HO + batas tahap QA yang berhimpit; catatan kejujuran wajib tampil bahwa verifikasi visual diagram HO masih tertunda sebelum kedua model dianggap final (preseden catatan model QS 99).

### Hasil negatif (dicatat jujur)
- Cuypers dan Farrin: tidak ada skema QS 70–72, 73/75/76, atau 44 (Apocalypse hanya 81–114; Farrin App. A tidak memuat ketiganya; QS 44 tidak di App. A).
- TafsirLab QS 70 sengaja tidak dipakai (preseden Nur A2).
- Belum dibaca: Marasid Suyuti QS 70–72, Tanasuq Suyuti (pasangan 69–70–71–72–73), ʿamud Islahi QS 70–72; Neuwirth/Corpus Coranicum untuk QS 73/75/76.

## 2. QS 77 al-Mursalat — dossier perbandingan SAJA (tidak masuk prototipe)

Berkas: `hidden_files/juz-29-qs77-perbandingan.md` (322 baris). Ketiga primer dibaca langsung.
- **AyahGuide** — pivot D 25–28 (bumi *kifātan*); semua batas segmen jatuh tepat pada refrain; cermin seimbang.
- **Tesis UIN Sunan Kalijaga 2025** (Rida Sopiah Wardah, eprint 73241) — pivot D 29–40; metode Farrin + Nevin Reda; BAB IV belum terbaca (hanya BAB I, V, Daftar Pustaka terbuka); skema timpang (B 8 ↔ B′ 2; C 13 ↔ C′ 5) dan melintasi refrain. Koreksi atribusi: Farrin sendiri TIDAK punya skema cincin QS 77 (hanya pasangan 77–78 di App. B) — tesis itu menerapkan metodenya.
- **Heavenly Order** — paralel ABC/A′B′C′ tanpa pivot; rentang ayat rekonstruksi dari deskripsi isi (diagram tidak menampilkan nomor ayat).
- Saksi klasik: al-Biqa'i memberi maqsud (dua ujung balasan di Hari Pemisahan) — bukan saksi untuk cincin mana pun.

**Rekomendasi untuk pengguna (belum diterapkan): kedua skema cincin sebagai varian DRAF bersaing, AyahGuide sebagai varian utama (DRAF); HO pembanding ketiga (DRAF).** Tidak ada yang TERVALIDASI. Langkah lanjut: peroleh BAB IV tesis, periksa al-Biqa'i QS 77 langsung, verifikasi rentang HO dari diagram, cari skema SRA/Cuypers QS 77 bila ada.

## 3. Normalisasi teks Arab model lama

Berkas koreksi: `hidden_files/normalisasi-arab-buruj-ala-haqqah-muddaththir.md` (36 segmen, 149 ayat, tiap ayat ber-hash SHA-256; verifikasi 149/149 byte-identik Tanzil).
- 17 field `ar` prototipe (`buruj` 7 + `ala` 3 + `haqqah` 4 + `muddaththir` 3) diganti dengan teks Tanzil mentah tanpa normalisasi Unicode; **14 segmen berubah byte-nya** (syaddah-dulu menggantikan vokal-dulu, termasuk basmalah tiap surah dan teks penuh QS 74:31 yang sebelumnya terpotong); 3 segmen (85:4, 85:17, 87:6) sudah identik.
- Rentang segmen prototipe dipertahankan (segmentasi prototipe untuk `ala`/`haqqah`/`muddaththir` lebih kasar daripada dossier — tiap segmen menerima teks Tanzil ayat pertamanya sesuai konvensi `ar`).
- Peringatan yang diteruskan ke edit: NFC mengubah 117/149 ayat, NFD 130/149 — jangan pernah normalkan Unicode saat menempel teks Tanzil.

## 4. Insiden hitungan 81 vs 84 — TERSELESAIKAN, tidak ada yang hilang

Edit normalisasi melaporkan "jumlah kunci RING_MODELS tetap 81", padahal setelah edit QS 73/75/76 totalnya 84. Pemeriksaan artefak (inspection 6e1a2ff0) mengonfirmasi: **84 kunci**, `muzzammil`/`qiyamah`/`insan` hadir lengkap sebagai DRAF; tabel Lapis Validasi hasil render menampilkan 84 baris; MODEL_NAMES, switcher (84 tombol), dan RING_FOR_SURAH sama-sama 84. Angka 81 kemungkinan dihitung dari salinan sebelum edit terakhir mendarat (77+1+3=81) — penyebab pasti tidak dapat ditentukan (log edit tidak ada di bundel bukti). Tidak ada perbaikan data yang diperlukan. Rekomendasi pemeriksa (opsional, belum diterapkan): buat angka hero dihitung runtime dari `Object.keys(RING_MODELS).length`.

## 5. Tindak lanjut (di luar gelombang ini)

- **Keputusan pengguna menunggu: QS 77** — rekomendasi di §2 di atas (bawa sebagai formulir keputusan).
- **Koreksi Gemini cross-check Juz 'Amma** (MEMORY.md 2026-12-01): label QS 109 "PARALEL" dinilai salah (AB/B′A′ adalah cermin); notasi QS 111 salah (yang benar A B C B′ A′). Perlu diverifikasi dari primer lalu diterapkan.
- Verifikasi visual diagram Heavenly Order untuk QS 75/76 (dan QS 70/71, ada/tidaknya struktur QS 72).
- Ekstraksi Marasid/Tanasuq/Islahi untuk QS 70–72; BAB IV tesis UIN QS 77.
- Gelombang berikut (Fase 2): QS 74 sudah ada; sisa Juz 29 yang belum masuk: QS 77 (menunggu keputusan), QS 78–80 sudah ada. Setelah QS 77 diputuskan, Fase 2 Gelombang 1 tuntas; gelombang berikut: surah-surah tanpa skema terbit (Fase 3) atau QS 60 (Ernst 2011, perlu baca primer) dan QS 32/34/57/61 dari survei model-lain-2.

## Berkas

- `hidden_files/juz-29-gelombang-1.md` (sintesis ini)
- `hidden_files/juz-29-70-71-72.md` (+ `models_70_71_72` bila ada)
- `hidden_files/juz-29-73-75-76.md`, `hidden_files/models_73_75_76.py`
- `hidden_files/juz-29-qs44.md`, `hidden_files/models_qs44.py`, `hidden_files/model_qs44_block.js`
- `hidden_files/juz-29-qs77-perbandingan.md`
- `hidden_files/normalisasi-arab-buruj-ala-haqqah-muddaththir.md`
