# Cross-check Batch QS 3:26–30 — Status 2026-12-01 12:35+ PST

Batch: dossier final [dossier-ali-imran-3-26-30.md](sandbox://workspace/goals/qur-an-corpus-lab/hidden_files/dossier-ali-imran-3-26-30.md) (121 token; 4 akar baru w-l-j, n-z-ʿ, ṣ-d-r, ʾ-m-d; total lab 477 akar).
Instruksi pengguna 2026-12-01 12:35 PST: "Jangan bekerja sendiri. Libatkan agen-agen lain yang terhubung." — cross-check tiap batch: OpenClaw dulu (maksimalkan sampai 90%), baru Gemini.

## Hasil: BELUM ADA cross-check eksternal yang berhasil untuk batch ini

### 1. OpenClaw (Agent37 "Riset Korpus Qur'an", instance xmie66jimn) — BELUM DIKIRIM, perlu browser

- Jalur akses OpenClaw HANYA lewat dashboard browser (`https://www.agent37.com/dashboard/instances/xmie66jimn#chat`). Semua pengiriman sebelumnya dilakukan lewat browser task oleh agen induk (mis. riset QS 2:6–10 dan 2:16–20). Subagent koordinator ini tidak dapat memakai live browser, dan tidak ada API/CLI Agent37 di workspace.
- Status terakhir yang tercatat (cek 2026-12-01 07:35 PST): Sleeping (bangun saat ada pesan), kredit bulanan $0.20 dari $0.20 HABIS (100%), kredit ekstra $3,82 tersedia, Hours 1.4h tersisa minggu itu, Storage 176 MB / 2 GB, pencarian web 212 dipakai bulan itu.
- Catatan aturan: pemakaian AI sudah melewati ambang 90% dari aturan pengguna — preseden 2026-11-30: tugas riset QS 2:81–85 TIDAK dikirim ke OpenClaw karena alasan yang sama. Instruksi baru 2026-12-01 12:35 PST memerintahkan mencoba OpenClaw dulu dan memakai kredit ekstra bila ada; keputusan kirim/tidak (mengingat ambang 90% sudah terlampaui) diserahkan ke agen induk saat delegasi browser.
- **Prompt siap tempel sudah disiapkan:** [prompt-crosscheck-openclaw-3-26-30.md](sandbox://workspace/goals/qur-an-corpus-lab/hidden_files/prompt-crosscheck-openclaw-3-26-30.md) — riset independen 4 butir (hitung kata, akar + 4 akar baru, ringkasan Hamka/Mishbah/Kemenag, asbab 3:26 dan makna *al-mulk*), dengan aturan DRAF ketat.
- **Yang dibutuhkan dari agen induk:** satu browser task ke chat Agent37 instance xmie66jimn, tempel prompt di atas, tunggu jawaban, simpan hasilnya sebagai `crosscheck-openclaw-ali-imran-3-26-30.md` di hidden_files/.

### 2. Gemini (API, custom.gemini) — GAGAL, free tier tidak tersedia untuk project ini

- Kredensial Gemini tersimpan dan terkonfirmasi `already_connected` (custom.gemini). Konektor dibangun sesi ini: `~/workspace/custom-connectors/custom.gemini/` (CONNECTOR.md + helper `bin/gemini-call.py`, memakai surrogate credential — kunci tidak pernah dibaca/disimpan di berkas).
- Verifikasi koneksi: `GET /v1beta/models` BERHASIL — model `gemini-3.8-flash` tersedia (model yang sama dengan cross-check AI Studio sebelumnya).
- **generateContent GAGAL 403 pada 3 percobaan** (dengan grounding, tanpa grounding; model gemini-3.8-flash dan gemini-2.5-flash — pesan sama, jadi ini masalah project, bukan model):
  > "The Gemini API free tier is not available for this project. To use the Gemini API, please set up billing to upgrade to the paid tier at https://aistudio.google.com/billing."
- **TIDAK dilakukan upgrade/billing** — pengguna lebih suka opsi gratis; upgrade berbayar butuh keputusan pengguna. Jangan mengulang percobaan API sebelum ada billing atau kredensial baru.
- **Prompt siap tempel sudah disiapkan untuk jalur browser AI Studio:** [prompt-crosscheck-gemini-3-26-30.md](sandbox://workspace/goals/qur-an-corpus-lab/hidden_files/prompt-crosscheck-gemini-3-26-30.md) — isi sama dengan prompt OpenClaw (disesuaikan untuk Gemini). **Yang dibutuhkan dari agen induk:** satu browser task ke Google AI Studio (akun ahmadsayyidaladam@mhs.ptiq.ac.id, Temporary chat, model Gemini 3.8 Flash, grounding aktif bila tersedia), tempel prompt, simpan hasilnya sebagai `crosscheck-gemini-ali-imran-3-26-30.md` di hidden_files/.

## Dampak pada dossier

- **Tidak ada perubahan status apa pun di dossier 3:26–30.** Cross-check adalah bahan pembanding, BUKAN validasi; karena tidak ada hasil cross-check, dossier tetap berdiri di atas verifikasi internal (tim teks/anotasi/tafsir/validasi + hitung ulang koordinator). Tidak ada klaim yang dinaikkan atau diturunkan berdasarkan agen luar.
- Pengingat dari cross-check Gemini sebelumnya (QS 2:81–85, 2:82–85, geometri, Juz 'Amma): Gemini berulang kali TIDAK menandai apa pun sebagai DRAF dan mengutip sumber sekunder yang dilarang — bila hasil browser AI Studio nanti datang, perlakukan sama: bahan silang saja, dan catat sumber-sumber sekundernya.
- Rantai dossier TIDAK berhenti: tim 3:31–35 sedang berjalan dengan tim internal sementara cross-check batch ini menunggu delegasi browser.

## Pola untuk batch berikutnya

Untuk tiap batch dossier selesai berikutnya (3:31–35, dst.): (1) siapkan prompt cross-check OpenClaw + Gemini dari template batch ini (ganti rentang/ayat/akar); (2) OpenClaw tetap perlu browser task oleh agen induk; (3) Gemini API tetap TIDAK dapat dipakai (403 free tier) sampai ada billing/kredensial baru — pakai AI Studio via browser; (4) simpan laporan sebagai `crosscheck-openclaw-ali-imran-3-<rentang>.md` / `crosscheck-gemini-ali-imran-3-<rentang>.md`.
