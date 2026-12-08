# Asisten HR untuk pertanyaan tentang THR

Asisten ini menjawab pertanyaan dalam bahasa Indonesia berdasarkan satu dokumen, [Permenaker No. 6 Tahun 2016 tentang THR](data/raw/Permenaker%20No.%206%20Tahun%202016%20-%20THR.pdf). Sebelum menampilkan jawaban Gemini, CLI memperlihatkan bukti yang diterima model. Tutor dapat menelusuri setiap penanda seperti `[S1]` ke teks chunk, ID, nama PDF, dan nomor halaman. Jika dokumen tidak mencakup pertanyaan, asisten diminta menjelaskan keterbatasan buktinya.

## Contoh demo aktual

**Pertanyaan C:** Dalam mata uang apa perusahaan harus membayarkan THR?

**Kutipan hasil peringkat pertama:** “diberikan dalam bentuk uang dengan ketentuan menggunakan mata uang rupiah Negara Republik Indonesia.”

**Jawaban Gemini pada uji live awal:**

> Berdasarkan teks sumber, Tunjangan Hari Raya (THR) Keagamaan wajib diberikan dalam bentuk uang dengan ketentuan menggunakan mata uang rupiah Negara Republik Indonesia [S1].

**Halaman sumber:** `[S1]` merujuk ke Pasal 6, halaman PDF 5, chunk `Permenaker No. 6 Tahun 2016 - THR.pdf:p5:w0`. Nomor penanda berlaku dalam satu jawaban. [Jawaban aktual dan pemetaan sumber](reports/qa/generation.md)

## Alur dari PDF ke jawaban

1. **Ingestion.** PyMuPDF membaca 7 halaman, merapikan spasi, dan membuat chunk maksimal 120 kata dengan overlap 30 kata di dalam halaman yang sama. Di halaman 4, posisi kata dan garis pecahan dipakai untuk menulis rumus sebagai `(masa kerja / 12) x 1 (satu) bulan upah.` Setiap baris menyimpan `chunk_id`, `source`, `page`, dan `text`. [Dataset 14 chunk dan contoh teks lengkap](data/processed/thr_chunks.jsonl)
2. **Embedding lokal.** Model CPU `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` menghasilkan satu vektor ternormalisasi per chunk. Teks panjang dipecah sesuai batas token model dan vektornya digabung dengan bobot jumlah token. Matriks 14 × 384 disimpan bersama urutan ID dan nama model. [Indeks NumPy](data/processed/thr_index.npz)
3. **Penyimpanan dan pencarian.** Saat demo live, CLI menyinkronkan collection Qdrant Cloud `mini_project_3_thr` dengan indeks dan metadata lokal. Collection yang belum ada dibuat dengan metrik cosine. Point yang kurang ditambahkan dengan ID stabil. Uji live mencatat 14 point. Qdrant mencari tiga chunk dengan skor tertinggi untuk embedding pertanyaan.
4. **Konteks dan generasi.** Untuk setiap hasil Top-3, CLI mengambil satu chunk sebelum dan sesudahnya menurut urutan JSONL selama masih dalam PDF yang sama, termasuk lintas halaman. Teks duplikat ditampilkan sekali. Hanya hasil berperingkat memiliki skor. Pertanyaan dan konteks berpenanda dikirim langsung ke Gemini melalui `google-genai`, dengan instruksi untuk menyertakan sitasi pada klaim dan mengakui bukti yang kurang.

## Setup dan demo dari root repo

Gunakan PowerShell di folder `mini-project-3-RAG`. Pengujian menggunakan Python 3.12 di Conda. Jika environment `pr-fastapi` sudah ada, mulai dari perintah aktivasi.

```powershell
conda create -n pr-fastapi python=3.12
conda activate pr-fastapi
python -m pip install -r requirements.txt
if (!(Test-Path .env)) { Copy-Item .env.example .env }
```

Isi empat variabel di `.env` lokal. `QDRANT_HOST` adalah endpoint HTTPS cluster Qdrant Cloud, dan `QDRANT_API_KEY` memerlukan akses untuk membaca serta mengisi collection. `GEMINI_API_KEY` digunakan untuk Gemini API langsung. Isi `LLM_MODEL` dengan ID model yang tersedia untuk key tersebut. Uji B–D menggunakan `gemini-3.5-flash-lite`. [Templat konfigurasi](.env.example) · [Dependensi langsung](requirements.txt)

**Menyiapkan data dan cache model pada mesin baru.** PDF, JSONL, dan NPZ sudah disertakan. Perintah berikut mereproduksi artefak lokal dan mengunduh model embedding pada penggunaan pertama. Jika memakai artefak repo dan model sudah ada di cache, langsung jalankan demo.

```powershell
python -m src.asisten_hr.ingestion "data/raw/Permenaker No. 6 Tahun 2016 - THR.pdf"
python -m src.asisten_hr.embeddings
```

**Demo live Qdrant Cloud dan Gemini.** Perintah ini menampilkan Top-3 dengan skor, teks konteks bersumber, lalu jawaban Gemini.

```powershell
python -m src.asisten_hr.generation "Dalam mata uang apa perusahaan harus membayarkan THR?"
```

**Inspeksi retrieval lokal.** Untuk melihat hasil dari indeks NPZ tanpa memanggil layanan cloud, jalankan perintah berikut. Hapus `--neighbors 1` untuk melihat Top-3 saja.

```powershell
python -m src.asisten_hr.retrieval "Dalam mata uang apa perusahaan harus membayarkan THR?" --neighbors 1
```

## Hasil evaluasi

| Kasus | Pertanyaan uji | Temuan dari jawaban aktual |
|---|---|---|
| A | Berapa lama seseorang harus bekerja agar berhak mendapat THR? | Gemini menemukan ambang satu bulan terus-menerus. Bukti langsung Pasal 2 ayat (1) berasal dari chunk tetangga di halaman 3. |
| B | Saya baru enam bulan bekerja. Bagaimana menghitung bagian tunjangan hari raya saya? | **Awal:** aturan proporsional tersedia, tetapi teks halaman 4 menghilangkan garis pecahan. Gemini memberi rumus pasti. **Uji ulang:** halaman 3 mendukung aturan proporsional dan halaman 4 kini menyatakan rumus secara eksplisit. Jawaban masih melewatkan syarat minimal satu bulan terus-menerus dan tidak menyederhanakan 6/12. |
| C | Dalam mata uang apa perusahaan harus membayarkan THR? | Gemini menjawab rupiah dengan sitasi Pasal 6 di halaman 5, seperti pada demo di atas. |
| D | Berapa tunjangan internet bulanan yang diberikan perusahaan? | **Bukti tidak cukup.** Gemini menyatakan “tidak terdapat informasi mengenai besaran tunjangan internet bulanan yang diberikan perusahaan.” Model tidak menebak nominal atau menyimpulkan kebijakan perusahaan. |

Laporan mengikuti urutan eksperimen. [Baseline Top-3](reports/qa/retrieval_top3.md) memuat skor dan kutipan awal. [Evaluasi dengan tetangga](reports/qa/retrieval_neighbors.md) menunjukkan bukti tambahan lintas halaman. [Laporan generation](reports/qa/generation.md) memuat jawaban live A–D, koordinat rumus, uji ulang B, serta pemeriksaan regresi A, C, dan D setelah indeks diperbarui.
