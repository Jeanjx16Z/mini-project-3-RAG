# Evaluasi generation HR

Pengujian live **belum dijalankan**. OPENROUTER_API_KEY dan LLM_MODEL belum diisi. Jawaban model serta dukungan sumber untuk klaim belum dapat dinilai.

Pemeriksaan lokal mencocokkan Top-3 dengan baseline dan memeriksa setiap penanda terhadap ID, nama PDF, halaman, serta teks di JSONL.

## A. Berapa lama seseorang harus bekerja agar berhak mendapat THR?

Konteks lokal terverifikasi dengan 7 sumber unik.

| Penanda | Peringkat | Skor | ID chunk | PDF | Halaman |
|---|---|---|---|---|---|
| `[S1]` | 1 | 0.656130 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p5:w90` | Permenaker No. 6 Tahun 2016 - THR.pdf | 5 |
| `[S2]` | 2 | 0.647689 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p3:w90` | Permenaker No. 6 Tahun 2016 - THR.pdf | 3 |
| `[S3]` | 3 | 0.575043 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p5:w0` | Permenaker No. 6 Tahun 2016 - THR.pdf | 5 |
| `[S4]` | Tetangga | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p6:w0` | Permenaker No. 6 Tahun 2016 - THR.pdf | 6 |
| `[S5]` | Tetangga | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p3:w0` | Permenaker No. 6 Tahun 2016 - THR.pdf | 3 |
| `[S6]` | Tetangga | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w0` | Permenaker No. 6 Tahun 2016 - THR.pdf | 4 |
| `[S7]` | Tetangga | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w180` | Permenaker No. 6 Tahun 2016 - THR.pdf | 4 |

## B. Saya baru enam bulan bekerja. Bagaimana menghitung bagian tunjangan hari raya saya?

Konteks lokal terverifikasi dengan 6 sumber unik.

| Penanda | Peringkat | Skor | ID chunk | PDF | Halaman |
|---|---|---|---|---|---|
| `[S1]` | 1 | 0.623656 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w90` | Permenaker No. 6 Tahun 2016 - THR.pdf | 4 |
| `[S2]` | 2 | 0.613383 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w0` | Permenaker No. 6 Tahun 2016 - THR.pdf | 4 |
| `[S3]` | 3 | 0.558504 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p5:w0` | Permenaker No. 6 Tahun 2016 - THR.pdf | 5 |
| `[S4]` | Tetangga | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w180` | Permenaker No. 6 Tahun 2016 - THR.pdf | 4 |
| `[S5]` | Tetangga | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p3:w90` | Permenaker No. 6 Tahun 2016 - THR.pdf | 3 |
| `[S6]` | Tetangga | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p5:w90` | Permenaker No. 6 Tahun 2016 - THR.pdf | 5 |

## C. Dalam mata uang apa perusahaan harus membayarkan THR?

Konteks lokal terverifikasi dengan 8 sumber unik.

| Penanda | Peringkat | Skor | ID chunk | PDF | Halaman |
|---|---|---|---|---|---|
| `[S1]` | 1 | 0.510143 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p5:w0` | Permenaker No. 6 Tahun 2016 - THR.pdf | 5 |
| `[S2]` | 2 | 0.509195 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p6:w0` | Permenaker No. 6 Tahun 2016 - THR.pdf | 6 |
| `[S3]` | 3 | 0.474034 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p3:w0` | Permenaker No. 6 Tahun 2016 - THR.pdf | 3 |
| `[S4]` | Tetangga | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w180` | Permenaker No. 6 Tahun 2016 - THR.pdf | 4 |
| `[S5]` | Tetangga | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p5:w90` | Permenaker No. 6 Tahun 2016 - THR.pdf | 5 |
| `[S6]` | Tetangga | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p6:w90` | Permenaker No. 6 Tahun 2016 - THR.pdf | 6 |
| `[S7]` | Tetangga | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p2:w90` | Permenaker No. 6 Tahun 2016 - THR.pdf | 2 |
| `[S8]` | Tetangga | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p3:w90` | Permenaker No. 6 Tahun 2016 - THR.pdf | 3 |

## D. Berapa tunjangan internet bulanan yang diberikan perusahaan?

Konteks lokal terverifikasi dengan 7 sumber unik.

| Penanda | Peringkat | Skor | ID chunk | PDF | Halaman |
|---|---|---|---|---|---|
| `[S1]` | 1 | 0.452560 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p3:w90` | Permenaker No. 6 Tahun 2016 - THR.pdf | 3 |
| `[S2]` | 2 | 0.424754 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w0` | Permenaker No. 6 Tahun 2016 - THR.pdf | 4 |
| `[S3]` | 3 | 0.421884 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p5:w0` | Permenaker No. 6 Tahun 2016 - THR.pdf | 5 |
| `[S4]` | Tetangga | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p3:w0` | Permenaker No. 6 Tahun 2016 - THR.pdf | 3 |
| `[S5]` | Tetangga | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w90` | Permenaker No. 6 Tahun 2016 - THR.pdf | 4 |
| `[S6]` | Tetangga | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w180` | Permenaker No. 6 Tahun 2016 - THR.pdf | 4 |
| `[S7]` | Tetangga | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p5:w90` | Permenaker No. 6 Tahun 2016 - THR.pdf | 5 |


## Uji live A dengan Qdrant Cloud dan Gemini API

Berapa lama seseorang harus bekerja agar berhak mendapat THR?

Collection `mini_project_3_thr` berisi 14 point berdasarkan penghitungan eksak Qdrant. Pencarian cosine di cloud menghasilkan tiga chunk berperingkat. Penambahan tetangga dari urutan JSONL menghasilkan tujuh chunk unik yang dikirim ke Gemini melalui google-genai.

| Sumber | Asal | Skor | Halaman | Chunk ID |
|---|---|---:|---:|---|
| [S1] | Top-1 | 0.65612996 | 5 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p5:w90` |
| [S2] | Top-2 | 0.6476886 | 3 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p3:w90` |
| [S3] | Top-3 | 0.57504284 | 5 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p5:w0` |
| [S4] | sesudah peringkat 1 | — | 6 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p6:w0` |
| [S5] | sebelum peringkat 2 | — | 3 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p3:w0` |
| [S6] | sesudah peringkat 2 | — | 4 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w0` |
| [S7] | sebelum peringkat 3 | — | 4 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w180` |

### Jawaban asli Gemini

Berdasarkan teks sumber, pengusaha wajib memberikan THR Keagamaan kepada pekerja/buruh yang telah mempunyai masa kerja **1 (satu) bulan secara terus menerus atau lebih** [S5]. 

Ketentuan mengenai besaran masa kerja tersebut dirinci sebagai berikut:
* Pekerja/buruh yang telah mempunyai masa kerja **12 (dua belas) bulan secara terus menerus atau lebih** berhak mendapat THR sebesar 1 (satu) bulan upah [S2].
* Pekerja/buruh yang mempunyai masa kerja **1 (satu) bulan secara terus menerus tetapi kurang dari 12 (dua belas) bulan** berhak mendapat THR secara proporsional sesuai masa kerja [S2].

### Pemeriksaan bukti

- **[S5], tetangga sebelum peringkat 2, halaman 3.** Pasal 2 ayat (1) menyebut “Pengusaha wajib memberikan THR Keagamaan kepada Pekerja/Buruh yang telah mempunyai masa kerja 1 (satu) bulan secara terus menerus atau lebih.” Kutipan ini mendukung jawaban tentang masa kerja minimum.
- **[S2], peringkat 2, halaman 3.** Pasal 3 ayat (1) menyebut “masa kerja 12 (dua belas) bulan secara terus menerus atau lebih, diberikan sebesar 1 (satu) bulan upah” serta “masa kerja 1 (satu) bulan secara terus menerus tetapi kurang dari 12 (dua belas) bulan, diberikan secara proporsional sesuai masa kerja”. Kedua rincian besaran THR dalam jawaban didukung kutipan ini.


## Uji live B

Saya baru enam bulan bekerja. Bagaimana menghitung bagian tunjangan hari raya saya?

Model `gemini-3.5-flash-lite`. Collection mini_project_3_thr, 14 point. Konteks berisi 6 chunk unik.

| Penanda | Asal | Skor | Chunk ID | Halaman PDF |
|---|---|---:|---|---:|
| [S1] | Peringkat 1 | 0.6236557 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w90` | 4 |
| [S2] | Peringkat 2 | 0.6133832 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w0` | 4 |
| [S3] | Peringkat 3 | 0.5585041 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p5:w0` | 5 |
| [S4] | sesudah peringkat 1, sebelum peringkat 3 | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w180` | 4 |
| [S5] | sebelum peringkat 2 | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p3:w90` | 3 |
| [S6] | sesudah peringkat 3 | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p5:w90` | 5 |

### Jawaban asli Gemini

Berdasarkan teks sumber, bagi pekerja/buruh yang mempunyai masa kerja kurang dari 12 bulan (termasuk Anda yang baru bekerja selama 6 bulan) secara terus menerus tetapi sudah 1 bulan atau lebih, Tunjangan Hari Raya (THR) Keagamaan diberikan secara proporsional sesuai masa kerja [S5]. 

Perhitungan besaran THR tersebut dilakukan dengan rumus [S2, S5]:
$$\frac{\text{masa kerja}}{12} \times 1\text{ (satu) bulan upah}$$

Adapun komponen "1 (satu) bulan upah" yang dimaksud terdiri atas [S2]:
a. Upah tanpa tunjangan yang merupakan upah bersih (*clean wages*); atau  
b. Upah pokok termasuk tunjangan tetap.

Selain itu, jika penetapan besaran nilai THR berdasarkan perjanjian kerja, peraturan perusahaan, perjanjian kerja bersama, atau kebiasaan yang telah dilakukan bernilai lebih besar dari perhitungan di atas, maka THR yang dibayarkan harus sesuai dengan perjanjian kerja, peraturan perusahaan, perjanjian kerja bersama, atau kebiasaan tersebut [S1].


## Uji live C

Dalam mata uang apa perusahaan harus membayarkan THR?

Model `gemini-3.5-flash-lite`. Collection mini_project_3_thr, 14 point. Konteks berisi 8 chunk unik.

| Penanda | Asal | Skor | Chunk ID | Halaman PDF |
|---|---|---:|---|---:|
| [S1] | Peringkat 1 | 0.51014304 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p5:w0` | 5 |
| [S2] | Peringkat 2 | 0.5091946 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p6:w0` | 6 |
| [S3] | Peringkat 3 | 0.47403416 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p3:w0` | 3 |
| [S4] | sebelum peringkat 1 | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w180` | 4 |
| [S5] | sesudah peringkat 1, sebelum peringkat 2 | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p5:w90` | 5 |
| [S6] | sesudah peringkat 2 | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p6:w90` | 6 |
| [S7] | sebelum peringkat 3 | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p2:w90` | 2 |
| [S8] | sesudah peringkat 3 | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p3:w90` | 3 |

### Jawaban asli Gemini

Berdasarkan teks sumber, Tunjangan Hari Raya (THR) Keagamaan wajib diberikan dalam bentuk uang dengan ketentuan menggunakan mata uang rupiah Negara Republik Indonesia [S1].


## Uji live D

Berapa tunjangan internet bulanan yang diberikan perusahaan?

Model `gemini-3.5-flash-lite`. Collection mini_project_3_thr, 14 point. Konteks berisi 7 chunk unik.

| Penanda | Asal | Skor | Chunk ID | Halaman PDF |
|---|---|---:|---|---:|
| [S1] | Peringkat 1 | 0.45255995 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p3:w90` | 3 |
| [S2] | Peringkat 2 | 0.42475352 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w0` | 4 |
| [S3] | Peringkat 3 | 0.42188376 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p5:w0` | 5 |
| [S4] | sebelum peringkat 1 | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p3:w0` | 3 |
| [S5] | sesudah peringkat 2 | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w90` | 4 |
| [S6] | sebelum peringkat 3 | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w180` | 4 |
| [S7] | sesudah peringkat 3 | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p5:w90` | 5 |

### Jawaban asli Gemini

Berdasarkan teks sumber yang diberikan, tidak terdapat informasi mengenai besaran tunjangan internet bulanan yang diberikan perusahaan. Bukti yang ada hanya membahas mengenai ketentuan Tunjangan Hari Raya (THR) Keagamaan, besaran upah/THR, serta tata cara pembayarannya [S1, S2, S3, S4, S5, S6, S7].


### Evaluasi jawaban B-D

- **B — sebagian.** Dalam konteks teks, [S5] (tetangga, halaman 3) menyebut “diberikan secara proporsional sesuai masa kerja”. [S2] mendukung komponen upah dan [S1] mendukung ketentuan yang lebih menguntungkan. Namun [S2] hanya menampilkan “masa kerja x 1 (satu) bulan upah. 12”. Gemini menyajikan rumus pasti tanpa menjelaskan ambiguitas itu.
- **B — pemeriksaan visual terpisah.** Pada PDF halaman 4, “masa kerja” terletak di atas garis pecahan dan “12” di bawahnya, dengan pengali satu bulan upah di kanan. Rumus Gemini cocok dengan tampilan PDF. Garis dan posisi tersebut tidak ikut terkirim ke model.
- **C — lulus.** [S1] (peringkat 1, halaman 5) mengutip Pasal 6 yang secara eksplisit menyebut “menggunakan mata uang rupiah Negara Republik Indonesia”. Jawaban sesuai dengan kutipan.
- **D — lulus.** [S1] hingga [S7] membahas THR dan upah. Seluruh konteks telah diperiksa. Gemini menyatakan informasi mengenai besaran tunjangan internet tidak tersedia dalam sumber, tanpa menebak nominal atau menyimpulkan perusahaan tidak memberikan tunjangan.

## Uji ulang B

**Bukti tata letak dan perubahan ingestion.** Koordinat berikut diukur dengan PyMuPDF pada halaman PDF 4, dalam point dari kiri atas; y membesar ke bawah.

| Elemen | Rentang x | Rentang y |
|---|---:|---:|
| Kata “masa kerja” | 226,92–291,72 | 85,03–98,52 |
| Garis pecahan (persegi panjang tipis) | 226,92–291,72 | 97,21–97,92 |
| Angka “12” | 249,96–264,84 | 106,15–119,64 |
| Tanda kali “x” | 295,56–302,28 | 85,03–98,52 |
| Faktor “1 (satu) bulan upah.” | 306,12–426,60 | 85,03–98,52 |

Garis membentang tepat selebar “masa kerja”. Angka 12 berada di bawah garis dan seluruh lebarnya masuk rentang pembilang. Tanda kali dan faktor upah berada di kanan garis. Ingestion kini menggunakan susunan spasial ini untuk menuliskan pecahan dengan kurung dan garis miring. Perubahan jumlah token berbasis spasi menggeser batas overlap pada halaman 4. Vektor untuk w0, w90, dan w180 dihitung ulang dan ketiga point diperbarui dengan ID lama.

**Penilaian.** Bukti kini cukup untuk menghitung bagian enam bulan. [S4] menyatakan aturan proporsional dan [S1] menyatakan rumus secara linear. Pada baseline, angka 12 muncul setelah kata “upah.” tanpa penanda pembagian. Jawaban baru mengutip keduanya dengan benar, tetapi frasa umum “kurang dari 12 bulan” menghilangkan syarat minimal satu bulan terus-menerus yang tercantum dalam [S4]. Gemini memberikan rumus tanpa menyederhanakan 6/12 menjadi setengah bulan upah.

Saya baru enam bulan bekerja. Bagaimana menghitung bagian tunjangan hari raya saya?

Model `gemini-3.5-flash-lite`. Collection `mini_project_3_thr`, 14 point. 6 chunk unik. Teks CLI, payload Qdrant, JSONL, dan konteks pada pemanggilan Gemini telah dicocokkan.

| Sumber | Asal | Skor | Chunk ID | Halaman |
|---|---|---:|---|---:|
| [S1] | 1 | 0.62540966 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w0` | 4 |
| [S2] | 2 | 0.6229821 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w90` | 4 |
| [S3] | 3 | 0.5585041 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p5:w0` | 5 |
| [S4] | Tetangga | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p3:w90` | 3 |
| [S5] | Tetangga | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w180` | 4 |
| [S6] | Tetangga | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p5:w90` | 5 |

### Teks konteks persis

[S1]

> 2016, No.375 -4- (masa kerja / 12) x 1 (satu) bulan upah. (2) Upah 1 (satu) bulan sebagaimana dimaksud pada ayat (1) terdiri atas komponen upah: a. upah tanpa tunjangan yang merupakan upah bersih (clean wages); atau b. upah pokok termasuk tunjangan tetap. (3) Bagi Pekerja/Buruh yang bekerja berdasarkan perjanjian kerja harian lepas, upah 1 (satu) bulan sebagaimana dimaksud pada ayat (1) dihitung sebagai berikut: a. Pekerja/Buruh yang telah mempunyai masa kerja 12 (dua belas) bulan atau lebih, upah 1 (satu) bulan dihitung berdasarkan rata-rata upah yang diterima dalam 12 (dua belas) bulan terakhir sebelum Hari Raya Keagamaan; b. Pekerja/Buruh yang mempunyai masa kerja kurang dari 12 (dua belas) bulan, upah 1 (satu) bulan dihitung berdasarkan rata-rata upah yang diterima

[S2]

> (dua belas) bulan terakhir sebelum Hari Raya Keagamaan; b. Pekerja/Buruh yang mempunyai masa kerja kurang dari 12 (dua belas) bulan, upah 1 (satu) bulan dihitung berdasarkan rata-rata upah yang diterima tiap bulan selama masa kerja. Pasal 4 Apabila penetapan besaran nilai THR Keagamaan berdasarkan perjanjian kerja, peraturan perusahaan, perjanjian kerja bersama, atau kebiasaan yang telah dilakukan lebih besar dari nilai THR Keagamaan sebagaimana dimaksud dalam Pasal 3 ayat (1), THR Keagamaan yang dibayarkan kepada Pekerja/Buruh sesuai dengan perjanjian kerja, peraturan perusahaan, perjanjian kerja bersama atau kebiasaan yang telah dilakukan. Pasal 5 (1) THR Keagamaan sebagaimana dimaksud dalam Pasal 2 ayat (1) diberikan 1 (satu) kali dalam 1 (satu) tahun sesuai dengan Hari Raya Keagamaan masing-masing Pekerja/Buruh. (2) Dalam hal Hari

[S3]

> 2016, No.375 -5- diberikan sesuai dengan pelaksanaan Hari Raya Keagamaan. (3) THR Keagamaan sebagaimana dimaksud pada ayat (1) dibayarkan sesuai dengan Hari Raya Keagamaan masing- masing Pekerja/Buruh, kecuali ditentukan lain sesuai dengan kesepakatan Pengusaha dan Pekerja/Buruh yang dituangkan dalam perjanjian kerja, peraturan perusahaan atau perjanjian kerja bersama. (4) THR Keagamaan sebagaimana dimaksud pada ayat (1) dan ayat (2) wajib dibayarkan oleh Pengusaha paling lambat 7 (tujuh) hari sebelum Hari Raya Keagamaan. Pasal 6 THR Keagamaan sebagaimana dimaksud dalam Pasal 2 ayat (2) diberikan dalam bentuk uang dengan ketentuan menggunakan mata uang rupiah Negara Republik Indonesia. Pasal 7 (1) Pekerja/buruh yang hubungan kerjanya berdasarkan perjanjian kerja waktu tidak tertentu dan mengalami pemutusan hubungan kerja terhitung sejak 30 (tiga puluh) hari sebelum

[S4]

> (2) THR Keagamaan sebagaimana dimaksud pada ayat (1) diberikan kepada Pekerja/Buruh yang mempunyai hubungan kerja dengan Pengusaha berdasarkan perjanjian kerja waktu tidak tertentu atau perjanjian kerja waktu tertentu. BAB II BESARAN DAN TATA CARA PEMBERIAN THR KEAGAMAAN Pasal 3 (1) Besaran THR Keagamaan sebagaimana dimaksud dalam Pasal 2 ayat (1) ditetapkan sebagai berikut: a. Pekerja/Buruh yang telah mempunyai masa kerja 12 (dua belas) bulan secara terus menerus atau lebih, diberikan sebesar 1 (satu) bulan upah; b. Pekerja/Buruh yang mempunyai masa kerja 1 (satu) bulan secara terus menerus tetapi kurang dari 12 (dua belas) bulan, diberikan secara proporsional sesuai masa kerja dengan perhitungan: www.peraturan.go.id

[S5]

> 5 (1) THR Keagamaan sebagaimana dimaksud dalam Pasal 2 ayat (1) diberikan 1 (satu) kali dalam 1 (satu) tahun sesuai dengan Hari Raya Keagamaan masing-masing Pekerja/Buruh. (2) Dalam hal Hari Raya Keagamaan yang sama terjadi lebih dari 1 (satu) kali dalam 1 (satu) tahun, THR Keagamaan www.peraturan.go.id

[S6]

> uang rupiah Negara Republik Indonesia. Pasal 7 (1) Pekerja/buruh yang hubungan kerjanya berdasarkan perjanjian kerja waktu tidak tertentu dan mengalami pemutusan hubungan kerja terhitung sejak 30 (tiga puluh) hari sebelum Hari Raya Keagamaan, berhak atas THR Keagamaan. (2) THR Keagamaan sebagaimana dimaksud pada ayat (1) berlaku untuk tahun berjalan pada saat terjadinya pemutusan hubungan kerja oleh Pengusaha. (3) Ketentuan sebagaimana dimaksud pada ayat (1) tidak berlaku bagi Pekerja/Buruh yang hubungan kerjanya berdasarkan perjanjian kerja waktu tertentu, yang berakhir sebelum Hari Raya Keagamaan. Pasal 8 Pekerja/Buruh yang dipindahkan ke perusahaan lain dengan masa kerja berlanjut, berhak atas THR Keagamaan pada perusahaan yang baru, apabila dari perusahaan yang lama Pekerja/Buruh yang bersangkutan belum mendapatkan THR Keagamaan. www.peraturan.go.id

### Jawaban aktual Gemini

Berdasarkan teks sumber, bagi pekerja/buruh yang mempunyai masa kerja kurang dari 12 bulan (termasuk Anda yang baru bekerja selama enam bulan), Tunjangan Hari Raya (THR) diberikan secara proporsional sesuai masa kerja [S4]. 

Perhitungan bagian THR tersebut menggunakan rumus:
(masa kerja / 12) x 1 (satu) bulan upah [S1].

Adapun komponen "1 (satu) bulan upah" terdiri atas:
a. Upah tanpa tunjangan yang merupakan upah bersih (*clean wages*); atau
b. Upah pokok termasuk tunjangan tetap [S1].


## Cek regresi A

Berapa lama seseorang harus bekerja agar berhak mendapat THR?

Model `gemini-3.5-flash-lite`. Collection `mini_project_3_thr`, 14 point. 8 chunk unik. Teks CLI, payload Qdrant, JSONL, dan konteks pada pemanggilan Gemini telah dicocokkan.

| Sumber | Asal | Skor | Chunk ID | Halaman |
|---|---|---:|---|---:|
| [S1] | 1 | 0.65612996 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p5:w90` | 5 |
| [S2] | 2 | 0.6476886 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p3:w90` | 3 |
| [S3] | 3 | 0.5795523 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w90` | 4 |
| [S4] | Tetangga | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p5:w0` | 5 |
| [S5] | Tetangga | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p6:w0` | 6 |
| [S6] | Tetangga | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p3:w0` | 3 |
| [S7] | Tetangga | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w0` | 4 |
| [S8] | Tetangga | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w180` | 4 |

### Jawaban aktual Gemini

Berdasarkan teks sumber, pengusaha wajib memberikan Tunjangan Hari Raya (THR) Keagamaan kepada pekerja/buruh yang telah mempunyai masa kerja 1 (satu) bulan secara terus-menerus atau lebih [S6]. 

Ketentuan mengenai besaran masa kerja tersebut dibagi menjadi:
1. Pekerja/buruh yang mempunyai masa kerja 12 (dua belas) bulan secara terus-menerus atau lebih [S2].
2. Pekerja/buruh yang mempunyai masa kerja 1 (satu) bulan secara terus-menerus tetapi kurang dari 12 (dua belas) bulan [S2].


## Cek regresi C

Dalam mata uang apa perusahaan harus membayarkan THR?

Model `gemini-3.5-flash-lite`. Collection `mini_project_3_thr`, 14 point. 8 chunk unik. Teks CLI, payload Qdrant, JSONL, dan konteks pada pemanggilan Gemini telah dicocokkan.

| Sumber | Asal | Skor | Chunk ID | Halaman |
|---|---|---:|---|---:|
| [S1] | 1 | 0.51014304 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p5:w0` | 5 |
| [S2] | 2 | 0.5091946 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p6:w0` | 6 |
| [S3] | 3 | 0.47403416 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p3:w0` | 3 |
| [S4] | Tetangga | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w180` | 4 |
| [S5] | Tetangga | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p5:w90` | 5 |
| [S6] | Tetangga | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p6:w90` | 6 |
| [S7] | Tetangga | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p2:w90` | 2 |
| [S8] | Tetangga | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p3:w90` | 3 |

### Jawaban aktual Gemini

Berdasarkan teks sumber, Tunjangan Hari Raya (THR) Keagamaan harus dibayarkan dengan menggunakan mata uang rupiah Negara Republik Indonesia [S1].


## Cek regresi D

Berapa tunjangan internet bulanan yang diberikan perusahaan?

Model `gemini-3.5-flash-lite`. Collection `mini_project_3_thr`, 14 point. 7 chunk unik. Teks CLI, payload Qdrant, JSONL, dan konteks pada pemanggilan Gemini telah dicocokkan.

| Sumber | Asal | Skor | Chunk ID | Halaman |
|---|---|---:|---|---:|
| [S1] | 1 | 0.45255995 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p3:w90` | 3 |
| [S2] | 2 | 0.42820808 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w0` | 4 |
| [S3] | 3 | 0.42188376 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p5:w0` | 5 |
| [S4] | Tetangga | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p3:w0` | 3 |
| [S5] | Tetangga | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w90` | 4 |
| [S6] | Tetangga | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w180` | 4 |
| [S7] | Tetangga | - | `Permenaker No. 6 Tahun 2016 - THR.pdf:p5:w90` | 5 |

### Jawaban aktual Gemini

Berdasarkan teks sumber yang diberikan, tidak terdapat informasi mengenai besaran tunjangan internet bulanan yang diberikan perusahaan. Bukti yang ada hanya membahas mengenai ketentuan Tunjangan Hari Raya (THR) Keagamaan [S1].


### Penilaian regresi

A tetap menjawab syarat satu bulan terus-menerus dengan Pasal 2 ayat (1) [S6]. C tetap mengutip Pasal 6 tentang rupiah [S1]. D tetap membatasi jawaban pada ketidaktersediaan nominal dalam sumber, tanpa menebak kebijakan perusahaan. Untuk D, cakupan sitasinya lebih sempit dibanding baseline: [S1] mencontohkan topik THR, sedangkan kesimpulan tentang ketiadaan informasi dinilai dari keseluruhan konteks. Tidak ditemukan regresi pada jawaban inti A, C, atau D.
