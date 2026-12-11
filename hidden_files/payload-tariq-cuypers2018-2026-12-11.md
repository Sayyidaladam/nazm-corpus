# Payload siap-terap varian `tariq` Cuypers 2018 — BELUM DITERAPKAN

**Tanggal disiapkan:** 2026-12-11
**Status: BELUM DITERAPKAN — menunggu scan ILL UCR tiba dan terverifikasi.**
Keputusan pengguna 2026-12-11 (Gelombang 17 Q1): payload disiapkan sekarang,
varian diterapkan SESUDAH scan ILL bab QS 85–92 (hlm. 71–162) tiba.
Berkas ini persiapan saja; tidak mengubah prototipe/standar, tidak ada push.

## 1. Skema persis dari laporan pratinjau

Sumber: Michel Cuypers, *A Qur'anic Apocalypse* (Lockwood Press, 2018),
dibaca dari pratinjau terbatas Google Books, hlm. 87–92 terlihat cukup
lengkap (laporan: `bacaan-pratinjau-cuypers2018-2026-12-11.md`).

- QS 86 dibagi **dua bagian paralel** (bukan cermin): **ayat 1–10** dan
  **ayat 11–17** (hlm. 88).
- Masing-masing bagian terdiri atas dua potongan:
  - Bagian I: **1–4** dan **5–10**.
  - Bagian II: **11–14** dan **15–17** (hlm. 88–92).
- Potongan pertama tiap bagian diawali rangkaian sumpah; potongan kedua
  adalah apodosis/jawaban sumpah. Awal kedua potongan apodosis memakai
  penanda yang sama (hlm. 92; penanda persisnya belum dicatat dari
  pratinjau — verifikasi dari scan, lihat §4).
- **Tidak ada pusat tunggal** yang dinyatakan untuk keseluruhan surah
  pada halaman yang terlihat.
- Penempatan pasangan: 85–86 dalam rangkaian 85–88 (hlm. 71) — sudah
  tercatat di modelNote `tariq` (§9A 256).

Berbeda dari model utama live `tariq` (`validated`, skema konsentris
Cuypers 2001: A 1–7 / x 8–10 / A′ 11–17). Perbedaan ini sudah dicatat
sebagai pembanding di modelNote `tariq` (§9A 256).

## 2. Rancangan segmen model varian

Kunci usul: `tariqCuypers2018` (verifikasi belum ada kunci sama di live
sebelum menerapkan). Empat segmen mengikuti potongan Cuypers; karena
skema paralel tanpa pusat, `pivotIndex: -1` (seperti model sekuensial).
Label segmen di bawah adalah **label lab usulan**, bukan istilah Cuypers
yang terverifikasi — sesuaikan dengan istilah persis di scan (§4).

| # | Rentang | Label usul (ID) | Peran |
|---|---------|-----------------|-------|
| 1 | 86:1–4 | Bagian I, potongan 1 — sumpah | pembuka Bagian I |
| 2 | 86:5–10 | Bagian I, potongan 2 — apodosis | jawaban sumpah I |
| 3 | 86:11–14 | Bagian II, potongan 1 — sumpah | pembuka Bagian II |
| 4 | 86:15–17 | Bagian II, potongan 2 — apodosis | jawaban sumpah II |

- Tiling: 4+6+4+3 = 17 ayat, tanpa celah/tumpang tindih.
- Teks Arab segmen: Tanzil v1.1 saja, byte-identik (disiplin lab).
- Terjemahan ID: Kemenag 2019; EN: Saheeh International; format mengikuti
  model varian yang ada (ayat digabung, sufiks rentang). AR `trans.ar`
  hanya bila ada teks Arab asli; jangan karang.
- Status saat penerapan: **putusan pengguna saat itu** — DRAF berlabel,
  atau penilaian `validatedAttr` (atribusi terbaca penuh dari primer).
  Payload ini tidak mengasumsikan salah satunya. Dampak hero bila masuk
  sebagai DRAF: total 204→205, DRAF 57→58, hijau tetap 145.
- Tombol/nama model tiga bahasa mengikuti pola varian penulis-tahun
  yang ada (mis. `baqarahFarrin2010`); verifikasi pola live.

## 3. Teks modelNote siap pakai (ID/EN/AR)

Label kejujuran wajib dipertahankan; sesudah scan terverifikasi, ganti
klausa pratinjau dengan sitasi teks penuh (hlm. 87–92) — jangan biarkan
label pratinjau basi.

**ID:**
> Varian Cuypers 2018: QS 86 dibagi dua bagian paralel, ayat 1–10 dan
> 11–17, masing-masing dua potongan (1–4 + 5–10; 11–14 + 15–17), tanpa
> pusat tunggal (Cuypers, *A Qur'anic Apocalypse*, 2018, hlm. 88–92;
> dibaca dari pratinjau Google Books, halaman terlihat saja; teks penuh
> menunggu scan ILL). Skema ini BERBEDA dari skema konsentris Cuypers
> 2001 (A 1–7 / x 8–10 / A′ 11–17) pada model utama `tariq` — revisi
> penulis yang sama atas surahnya sendiri.

**EN:**
> Cuypers 2018 variant: Q 86 is divided into two parallel parts, vv.
> 1–10 and 11–17, each of two pieces (1–4 + 5–10; 11–14 + 15–17), with
> no single centre (Cuypers, *A Qur'anic Apocalypse*, 2018, pp. 88–92;
> read from the Google Books preview, visible pages only; full text
> awaiting the ILL scan). This scheme DIFFERS from the concentric
> Cuypers 2001 scheme (A 1–7 / x 8–10 / A′ 11–17) of the main `tariq`
> model — the same author's revision of his own sūrah.

**AR:**
> صيغة كويبرز 2018: تُقسَّم سورة الطارق إلى قسمين متوازيين، الآيات 1–10
> و11–17، وكل قسم من قطعتين (1–4 + 5–10؛ 11–14 + 15–17)، دون مركز واحد
> (كويبرز، *A Qur'anic Apocalypse*، 2018، ص 88–92؛ قُرئ من معاينة Google
> Books، الصفحات الظاهرة فقط؛ النص الكامل بانتظار نسخة الإعارة بين
> المكتبات). تختلف هذه الصيغة عن صيغة كويبرز 2001 المتراكزة
> (A 1–7 / x 8–10 / A′ 11–17) في النموذج الرئيس `tariq` — مراجعة
> المؤلف نفسه لصورته السابقة.

(Catatan: teks AR di atas komposisi lab untuk modelNote, bukan kutipan;
periksa gaya AR modelNote live sebelum menerapkan.)

## 4. Daftar verifikasi terhadap scan ILL sebelum menerapkan

Scan bab QS 85–92 (hlm. 71–162) harus cocok pada butir berikut; bila
ada yang tidak cocok, payload dikoreksi dulu dan perbedaan dicatat:

1. Hlm. 88: pembagian dua bagian paralel 1–10 / 11–17 dinyatakan
   eksplisit; tidak ada pusat tunggal dinyatakan di mana pun dalam
   analisis QS 86 (hlm. 87–92 utuh, termasuk catatan kaki).
2. Batas potongan persis 1–4, 5–10, 11–14, 15–17; tidak ada subpotongan
   tambahan yang mengubah tiling empat segmen (subpotongan boleh dicatat
   di modelNote, tidak mengubah segmen tanpa putusan).
3. Istilah persis Cuypers untuk bagian/potongan dan penanda awal kedua
   apodosis (hlm. 92) — catat verbatim singkat; sesuaikan label segmen.
4. Rangkaian sumpah potongan pertama tiap bagian: ayat mana saja yang
   Cuypers hitung sebagai sumpah vs apodosis, cocok dengan batas 4|5
   dan 14|15.
5. Hlm. 71: pasangan 85–86 dan rangkaian 85–88 — cocok dengan anotasi
   yang sudah tercatat (§9A 256).
6. Tidak ada errata/koreksi di akhir bab yang mengubah skema QS 86.
7. Sesudah cocok: perbarui label sumber di modelNote dari pratinjau ke
   teks penuh; putuskan status (DRAF vs `validatedAttr`) bersama
   pengguna; terapkan tiga bahasa dengan anchor verbatim live,
   `node --check`, invarian hero dilaporkan apa adanya.
