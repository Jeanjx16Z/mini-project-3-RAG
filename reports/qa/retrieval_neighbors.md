# Evaluasi Top-3 dengan konteks tetangga

Baseline tersimpan di [retrieval_top3.md](retrieval_top3.md). Setiap hasil mengambil satu baris sebelum dan sesudahnya dalam urutan JSONL jika sumber PDF sama, termasuk lintas halaman. Jumlah unik mencakup tiga hasil berperingkat. Setiap teks ditampilkan sekali per pertanyaan.

## A. Berapa lama seseorang harus bekerja agar berhak mendapat THR?

Baseline **cukup** (3 chunk). Dengan tetangga **cukup** (7 chunk unik, termasuk 4 tambahan).

Pasal 2 ayat (1) kini muncul tepat sebelum peringkat 2 di `Permenaker No. 6 Tahun 2016 - THR.pdf:p3:w0`, halaman 3. Kutipannya menyebut masa kerja satu bulan secara terus menerus atau lebih.

**Peringkat 1 | skor 0.656130** | halaman 5 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p5:w90` | sesudah peringkat 3

> uang rupiah Negara Republik Indonesia. Pasal 7 (1) Pekerja/buruh yang hubungan kerjanya berdasarkan perjanjian kerja waktu tidak tertentu dan mengalami pemutusan hubungan kerja terhitung sejak 30 (tiga puluh) hari sebelum Hari Raya Keagamaan, berhak atas THR Keagamaan. (2) THR Keagamaan sebagaimana dimaksud pada ayat (1) berlaku untuk tahun berjalan pada saat terjadinya pemutusan hubungan kerja oleh Pengusaha. (3) Ketentuan sebagaimana dimaksud pada ayat (1) tidak berlaku bagi Pekerja/Buruh yang hubungan kerjanya berdasarkan perjanjian kerja waktu tertentu, yang berakhir sebelum Hari Raya Keagamaan. Pasal 8 Pekerja/Buruh yang dipindahkan ke perusahaan lain dengan masa kerja berlanjut, berhak atas THR Keagamaan pada perusahaan yang baru, apabila dari perusahaan yang lama Pekerja/Buruh yang bersangkutan belum mendapatkan THR Keagamaan. www.peraturan.go.id

**Peringkat 2 | skor 0.647689** | halaman 3 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p3:w90`

> (2) THR Keagamaan sebagaimana dimaksud pada ayat (1) diberikan kepada Pekerja/Buruh yang mempunyai hubungan kerja dengan Pengusaha berdasarkan perjanjian kerja waktu tidak tertentu atau perjanjian kerja waktu tertentu. BAB II BESARAN DAN TATA CARA PEMBERIAN THR KEAGAMAAN Pasal 3 (1) Besaran THR Keagamaan sebagaimana dimaksud dalam Pasal 2 ayat (1) ditetapkan sebagai berikut: a. Pekerja/Buruh yang telah mempunyai masa kerja 12 (dua belas) bulan secara terus menerus atau lebih, diberikan sebesar 1 (satu) bulan upah; b. Pekerja/Buruh yang mempunyai masa kerja 1 (satu) bulan secara terus menerus tetapi kurang dari 12 (dua belas) bulan, diberikan secara proporsional sesuai masa kerja dengan perhitungan: www.peraturan.go.id

**Peringkat 3 | skor 0.575043** | halaman 5 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p5:w0` | sebelum peringkat 1

> 2016, No.375 -5- diberikan sesuai dengan pelaksanaan Hari Raya Keagamaan. (3) THR Keagamaan sebagaimana dimaksud pada ayat (1) dibayarkan sesuai dengan Hari Raya Keagamaan masing- masing Pekerja/Buruh, kecuali ditentukan lain sesuai dengan kesepakatan Pengusaha dan Pekerja/Buruh yang dituangkan dalam perjanjian kerja, peraturan perusahaan atau perjanjian kerja bersama. (4) THR Keagamaan sebagaimana dimaksud pada ayat (1) dan ayat (2) wajib dibayarkan oleh Pengusaha paling lambat 7 (tujuh) hari sebelum Hari Raya Keagamaan. Pasal 6 THR Keagamaan sebagaimana dimaksud dalam Pasal 2 ayat (2) diberikan dalam bentuk uang dengan ketentuan menggunakan mata uang rupiah Negara Republik Indonesia. Pasal 7 (1) Pekerja/buruh yang hubungan kerjanya berdasarkan perjanjian kerja waktu tidak tertentu dan mengalami pemutusan hubungan kerja terhitung sejak 30 (tiga puluh) hari sebelum

**Konteks tetangga** | halaman 6 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p6:w0` | sesudah peringkat 1

> 2016, No.375 -6- BAB III PENGAWASAN Pasal 9 Pengawasan pelaksanaan Peraturan Menteri ini dilakukan oleh pengawas ketenagakerjaan. BAB IV DENDA DAN SANKSI ADMINISTRATIF Pasal 10 (1) Pengusaha yang terlambat membayar THR Keagamaan kepada Pekerja/Buruh sebagaimana dimaksud dalam Pasal 5 ayat (4) dikenai denda sebesar 5% (lima persen) dari total THR Keagamaan yang harus dibayar sejak berakhirnya batas waktu kewajiban Pengusaha untuk membayar. (2) Pengenaan denda sebagaimana dimaksud pada ayat (1) tidak menghilangkan kewajiban Pengusaha untuk tetap membayar THR Keagamaan kepada Pekerja/Buruh. (3) Denda sebagaimana dimaksud pada ayat (1) dikelola dan dipergunakan untuk kesejahteraan Pekerja/Buruh yang diatur dalam peraturan perusahaan atau perjanjian kerja bersama. Pasal 11 (1) Pengusaha yang tidak membayar THR Keagamaan kepada Pekerja/Buruh sebagaimana dimaksud dalam Pasal 5 dikenai

**Konteks tetangga** | halaman 3 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p3:w0` | sebelum peringkat 2

> 2016, No.375 -3- hukum yang menjalankan suatu perusahaan milik sendiri; b. orang perseorangan, persekutuan, atau badan hukum yang secara berdiri sendiri menjalankan perusahaan bukan miliknya; c. orang perseorangan, persekutuan, atau badan hukum yang berada di Indonesia mewakili perusahaan sebagaimana dimaksud dalam huruf a dan huruf b yang berkedudukan di luar wilayah Indonesia. 4. Pekerja/Buruh adalah setiap orang yang bekerja dengan menerima upah atau imbalan dalam bentuk lain. Pasal 2 (1) Pengusaha wajib memberikan THR Keagamaan kepada Pekerja/Buruh yang telah mempunyai masa kerja 1 (satu) bulan secara terus menerus atau lebih. (2) THR Keagamaan sebagaimana dimaksud pada ayat (1) diberikan kepada Pekerja/Buruh yang mempunyai hubungan kerja dengan Pengusaha berdasarkan perjanjian kerja waktu tidak tertentu atau perjanjian kerja waktu tertentu. BAB II

**Konteks tetangga** | halaman 4 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w0` | sesudah peringkat 2

> 2016, No.375 -4- masa kerja x 1 (satu) bulan upah. 12 (2) Upah 1 (satu) bulan sebagaimana dimaksud pada ayat (1) terdiri atas komponen upah: a. upah tanpa tunjangan yang merupakan upah bersih (clean wages); atau b. upah pokok termasuk tunjangan tetap. (3) Bagi Pekerja/Buruh yang bekerja berdasarkan perjanjian kerja harian lepas, upah 1 (satu) bulan sebagaimana dimaksud pada ayat (1) dihitung sebagai berikut: a. Pekerja/Buruh yang telah mempunyai masa kerja 12 (dua belas) bulan atau lebih, upah 1 (satu) bulan dihitung berdasarkan rata-rata upah yang diterima dalam 12 (dua belas) bulan terakhir sebelum Hari Raya Keagamaan; b. Pekerja/Buruh yang mempunyai masa kerja kurang dari 12 (dua belas) bulan, upah 1 (satu) bulan dihitung berdasarkan rata-rata upah yang diterima tiap

**Konteks tetangga** | halaman 4 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w180` | sebelum peringkat 3

> (1) THR Keagamaan sebagaimana dimaksud dalam Pasal 2 ayat (1) diberikan 1 (satu) kali dalam 1 (satu) tahun sesuai dengan Hari Raya Keagamaan masing-masing Pekerja/Buruh. (2) Dalam hal Hari Raya Keagamaan yang sama terjadi lebih dari 1 (satu) kali dalam 1 (satu) tahun, THR Keagamaan www.peraturan.go.id

## B. Saya baru enam bulan bekerja. Bagaimana menghitung bagian tunjangan hari raya saya?

Baseline **sebagian** (3 chunk). Dengan tetangga **sebagian** (6 chunk unik, termasuk 3 tambahan).

**Konteks teks.** Akhir halaman 3 kini memuat aturan proporsional untuk satu hingga kurang dari 12 bulan. Awal halaman 4 melanjutkan dengan "masa kerja x 1 (satu) bulan upah. 12". Kedua bagian tersedia bersama, tetapi urutan teks menghilangkan garis pecahan dan tidak menjelaskan posisi angka 12.

**Pemeriksaan visual PDF.** Di halaman 4, "masa kerja" berada di atas garis pecahan dan "12" di bawahnya. Di kanan pecahan tertulis "x 1 (satu) bulan upah". Jadi susunannya (masa kerja / 12) x satu bulan upah. Tata letak ini hanya dapat dipastikan dari tampilan PDF, sehingga bukti teks untuk LLM masih sebagian.

**Peringkat 1 | skor 0.623656** | halaman 4 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w90` | sesudah peringkat 2

> belas) bulan terakhir sebelum Hari Raya Keagamaan; b. Pekerja/Buruh yang mempunyai masa kerja kurang dari 12 (dua belas) bulan, upah 1 (satu) bulan dihitung berdasarkan rata-rata upah yang diterima tiap bulan selama masa kerja. Pasal 4 Apabila penetapan besaran nilai THR Keagamaan berdasarkan perjanjian kerja, peraturan perusahaan, perjanjian kerja bersama, atau kebiasaan yang telah dilakukan lebih besar dari nilai THR Keagamaan sebagaimana dimaksud dalam Pasal 3 ayat (1), THR Keagamaan yang dibayarkan kepada Pekerja/Buruh sesuai dengan perjanjian kerja, peraturan perusahaan, perjanjian kerja bersama atau kebiasaan yang telah dilakukan. Pasal 5 (1) THR Keagamaan sebagaimana dimaksud dalam Pasal 2 ayat (1) diberikan 1 (satu) kali dalam 1 (satu) tahun sesuai dengan Hari Raya Keagamaan masing-masing Pekerja/Buruh. (2) Dalam hal Hari Raya

**Peringkat 2 | skor 0.613383** | halaman 4 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w0` | sebelum peringkat 1

> 2016, No.375 -4- masa kerja x 1 (satu) bulan upah. 12 (2) Upah 1 (satu) bulan sebagaimana dimaksud pada ayat (1) terdiri atas komponen upah: a. upah tanpa tunjangan yang merupakan upah bersih (clean wages); atau b. upah pokok termasuk tunjangan tetap. (3) Bagi Pekerja/Buruh yang bekerja berdasarkan perjanjian kerja harian lepas, upah 1 (satu) bulan sebagaimana dimaksud pada ayat (1) dihitung sebagai berikut: a. Pekerja/Buruh yang telah mempunyai masa kerja 12 (dua belas) bulan atau lebih, upah 1 (satu) bulan dihitung berdasarkan rata-rata upah yang diterima dalam 12 (dua belas) bulan terakhir sebelum Hari Raya Keagamaan; b. Pekerja/Buruh yang mempunyai masa kerja kurang dari 12 (dua belas) bulan, upah 1 (satu) bulan dihitung berdasarkan rata-rata upah yang diterima tiap

**Peringkat 3 | skor 0.558504** | halaman 5 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p5:w0`

> 2016, No.375 -5- diberikan sesuai dengan pelaksanaan Hari Raya Keagamaan. (3) THR Keagamaan sebagaimana dimaksud pada ayat (1) dibayarkan sesuai dengan Hari Raya Keagamaan masing- masing Pekerja/Buruh, kecuali ditentukan lain sesuai dengan kesepakatan Pengusaha dan Pekerja/Buruh yang dituangkan dalam perjanjian kerja, peraturan perusahaan atau perjanjian kerja bersama. (4) THR Keagamaan sebagaimana dimaksud pada ayat (1) dan ayat (2) wajib dibayarkan oleh Pengusaha paling lambat 7 (tujuh) hari sebelum Hari Raya Keagamaan. Pasal 6 THR Keagamaan sebagaimana dimaksud dalam Pasal 2 ayat (2) diberikan dalam bentuk uang dengan ketentuan menggunakan mata uang rupiah Negara Republik Indonesia. Pasal 7 (1) Pekerja/buruh yang hubungan kerjanya berdasarkan perjanjian kerja waktu tidak tertentu dan mengalami pemutusan hubungan kerja terhitung sejak 30 (tiga puluh) hari sebelum

**Konteks tetangga** | halaman 4 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w180` | sesudah peringkat 1, sebelum peringkat 3

> (1) THR Keagamaan sebagaimana dimaksud dalam Pasal 2 ayat (1) diberikan 1 (satu) kali dalam 1 (satu) tahun sesuai dengan Hari Raya Keagamaan masing-masing Pekerja/Buruh. (2) Dalam hal Hari Raya Keagamaan yang sama terjadi lebih dari 1 (satu) kali dalam 1 (satu) tahun, THR Keagamaan www.peraturan.go.id

**Konteks tetangga** | halaman 3 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p3:w90` | sebelum peringkat 2

> (2) THR Keagamaan sebagaimana dimaksud pada ayat (1) diberikan kepada Pekerja/Buruh yang mempunyai hubungan kerja dengan Pengusaha berdasarkan perjanjian kerja waktu tidak tertentu atau perjanjian kerja waktu tertentu. BAB II BESARAN DAN TATA CARA PEMBERIAN THR KEAGAMAAN Pasal 3 (1) Besaran THR Keagamaan sebagaimana dimaksud dalam Pasal 2 ayat (1) ditetapkan sebagai berikut: a. Pekerja/Buruh yang telah mempunyai masa kerja 12 (dua belas) bulan secara terus menerus atau lebih, diberikan sebesar 1 (satu) bulan upah; b. Pekerja/Buruh yang mempunyai masa kerja 1 (satu) bulan secara terus menerus tetapi kurang dari 12 (dua belas) bulan, diberikan secara proporsional sesuai masa kerja dengan perhitungan: www.peraturan.go.id

**Konteks tetangga** | halaman 5 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p5:w90` | sesudah peringkat 3

> uang rupiah Negara Republik Indonesia. Pasal 7 (1) Pekerja/buruh yang hubungan kerjanya berdasarkan perjanjian kerja waktu tidak tertentu dan mengalami pemutusan hubungan kerja terhitung sejak 30 (tiga puluh) hari sebelum Hari Raya Keagamaan, berhak atas THR Keagamaan. (2) THR Keagamaan sebagaimana dimaksud pada ayat (1) berlaku untuk tahun berjalan pada saat terjadinya pemutusan hubungan kerja oleh Pengusaha. (3) Ketentuan sebagaimana dimaksud pada ayat (1) tidak berlaku bagi Pekerja/Buruh yang hubungan kerjanya berdasarkan perjanjian kerja waktu tertentu, yang berakhir sebelum Hari Raya Keagamaan. Pasal 8 Pekerja/Buruh yang dipindahkan ke perusahaan lain dengan masa kerja berlanjut, berhak atas THR Keagamaan pada perusahaan yang baru, apabila dari perusahaan yang lama Pekerja/Buruh yang bersangkutan belum mendapatkan THR Keagamaan. www.peraturan.go.id

## C. Dalam mata uang apa perusahaan harus membayarkan THR?

Baseline **cukup** (3 chunk). Dengan tetangga **cukup** (8 chunk unik, termasuk 5 tambahan).

Peringkat 1 di halaman 5 tetap memuat Pasal 6 dengan frasa "mata uang rupiah Negara Republik Indonesia".

**Peringkat 1 | skor 0.510143** | halaman 5 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p5:w0`

> 2016, No.375 -5- diberikan sesuai dengan pelaksanaan Hari Raya Keagamaan. (3) THR Keagamaan sebagaimana dimaksud pada ayat (1) dibayarkan sesuai dengan Hari Raya Keagamaan masing- masing Pekerja/Buruh, kecuali ditentukan lain sesuai dengan kesepakatan Pengusaha dan Pekerja/Buruh yang dituangkan dalam perjanjian kerja, peraturan perusahaan atau perjanjian kerja bersama. (4) THR Keagamaan sebagaimana dimaksud pada ayat (1) dan ayat (2) wajib dibayarkan oleh Pengusaha paling lambat 7 (tujuh) hari sebelum Hari Raya Keagamaan. Pasal 6 THR Keagamaan sebagaimana dimaksud dalam Pasal 2 ayat (2) diberikan dalam bentuk uang dengan ketentuan menggunakan mata uang rupiah Negara Republik Indonesia. Pasal 7 (1) Pekerja/buruh yang hubungan kerjanya berdasarkan perjanjian kerja waktu tidak tertentu dan mengalami pemutusan hubungan kerja terhitung sejak 30 (tiga puluh) hari sebelum

**Peringkat 2 | skor 0.509195** | halaman 6 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p6:w0`

> 2016, No.375 -6- BAB III PENGAWASAN Pasal 9 Pengawasan pelaksanaan Peraturan Menteri ini dilakukan oleh pengawas ketenagakerjaan. BAB IV DENDA DAN SANKSI ADMINISTRATIF Pasal 10 (1) Pengusaha yang terlambat membayar THR Keagamaan kepada Pekerja/Buruh sebagaimana dimaksud dalam Pasal 5 ayat (4) dikenai denda sebesar 5% (lima persen) dari total THR Keagamaan yang harus dibayar sejak berakhirnya batas waktu kewajiban Pengusaha untuk membayar. (2) Pengenaan denda sebagaimana dimaksud pada ayat (1) tidak menghilangkan kewajiban Pengusaha untuk tetap membayar THR Keagamaan kepada Pekerja/Buruh. (3) Denda sebagaimana dimaksud pada ayat (1) dikelola dan dipergunakan untuk kesejahteraan Pekerja/Buruh yang diatur dalam peraturan perusahaan atau perjanjian kerja bersama. Pasal 11 (1) Pengusaha yang tidak membayar THR Keagamaan kepada Pekerja/Buruh sebagaimana dimaksud dalam Pasal 5 dikenai

**Peringkat 3 | skor 0.474034** | halaman 3 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p3:w0`

> 2016, No.375 -3- hukum yang menjalankan suatu perusahaan milik sendiri; b. orang perseorangan, persekutuan, atau badan hukum yang secara berdiri sendiri menjalankan perusahaan bukan miliknya; c. orang perseorangan, persekutuan, atau badan hukum yang berada di Indonesia mewakili perusahaan sebagaimana dimaksud dalam huruf a dan huruf b yang berkedudukan di luar wilayah Indonesia. 4. Pekerja/Buruh adalah setiap orang yang bekerja dengan menerima upah atau imbalan dalam bentuk lain. Pasal 2 (1) Pengusaha wajib memberikan THR Keagamaan kepada Pekerja/Buruh yang telah mempunyai masa kerja 1 (satu) bulan secara terus menerus atau lebih. (2) THR Keagamaan sebagaimana dimaksud pada ayat (1) diberikan kepada Pekerja/Buruh yang mempunyai hubungan kerja dengan Pengusaha berdasarkan perjanjian kerja waktu tidak tertentu atau perjanjian kerja waktu tertentu. BAB II

**Konteks tetangga** | halaman 4 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w180` | sebelum peringkat 1

> (1) THR Keagamaan sebagaimana dimaksud dalam Pasal 2 ayat (1) diberikan 1 (satu) kali dalam 1 (satu) tahun sesuai dengan Hari Raya Keagamaan masing-masing Pekerja/Buruh. (2) Dalam hal Hari Raya Keagamaan yang sama terjadi lebih dari 1 (satu) kali dalam 1 (satu) tahun, THR Keagamaan www.peraturan.go.id

**Konteks tetangga** | halaman 5 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p5:w90` | sesudah peringkat 1, sebelum peringkat 2

> uang rupiah Negara Republik Indonesia. Pasal 7 (1) Pekerja/buruh yang hubungan kerjanya berdasarkan perjanjian kerja waktu tidak tertentu dan mengalami pemutusan hubungan kerja terhitung sejak 30 (tiga puluh) hari sebelum Hari Raya Keagamaan, berhak atas THR Keagamaan. (2) THR Keagamaan sebagaimana dimaksud pada ayat (1) berlaku untuk tahun berjalan pada saat terjadinya pemutusan hubungan kerja oleh Pengusaha. (3) Ketentuan sebagaimana dimaksud pada ayat (1) tidak berlaku bagi Pekerja/Buruh yang hubungan kerjanya berdasarkan perjanjian kerja waktu tertentu, yang berakhir sebelum Hari Raya Keagamaan. Pasal 8 Pekerja/Buruh yang dipindahkan ke perusahaan lain dengan masa kerja berlanjut, berhak atas THR Keagamaan pada perusahaan yang baru, apabila dari perusahaan yang lama Pekerja/Buruh yang bersangkutan belum mendapatkan THR Keagamaan. www.peraturan.go.id

**Konteks tetangga** | halaman 6 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p6:w90` | sesudah peringkat 2

> dipergunakan untuk kesejahteraan Pekerja/Buruh yang diatur dalam peraturan perusahaan atau perjanjian kerja bersama. Pasal 11 (1) Pengusaha yang tidak membayar THR Keagamaan kepada Pekerja/Buruh sebagaimana dimaksud dalam Pasal 5 dikenai sanksi administratif. (2) Sanksi administratif sebagaimana dimaksud pada ayat (1) sesuai dengan ketentuan peraturan perundang- undangan. BAB V KETENTUAN PENUTUP Pasal 12 Pada saat Peraturan Menteri ini mulai berlaku, Peraturan www.peraturan.go.id

**Konteks tetangga** | halaman 2 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p2:w90` | sebelum peringkat 3

> 1 Dalam Peraturan Menteri ini yang dimaksud dengan: 1. Tunjangan Hari Raya Keagamaan yang selanjutnya disebut THR Keagamaan adalah pendapatan non upah yang wajib dibayarkan oleh Pengusaha kepada Pekerja/Buruh atau keluarganya menjelang Hari Raya Keagamaan. 2. Hari Raya Keagamaan adalah Hari Raya Idul Fitri bagi Pekerja/Buruh yang beragama Islam, Hari Raya Natal bagi Pekerja/Buruh yang beragama Kristen Katholik dan Kristen Protestan, Hari Raya Nyepi bagi Pekerja/Buruh yang beragama Hindu, Hari Raya Waisak bagi Pekerja/Buruh yang beragama Budha, dan Hari Raya Imlek bagi Pekerja/Buruh yang beragama Konghucu. 3. Pengusaha adalah: a. orang perseorangan, persekutuan, atau badan www.peraturan.go.id

**Konteks tetangga** | halaman 3 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p3:w90` | sesudah peringkat 3

> (2) THR Keagamaan sebagaimana dimaksud pada ayat (1) diberikan kepada Pekerja/Buruh yang mempunyai hubungan kerja dengan Pengusaha berdasarkan perjanjian kerja waktu tidak tertentu atau perjanjian kerja waktu tertentu. BAB II BESARAN DAN TATA CARA PEMBERIAN THR KEAGAMAAN Pasal 3 (1) Besaran THR Keagamaan sebagaimana dimaksud dalam Pasal 2 ayat (1) ditetapkan sebagai berikut: a. Pekerja/Buruh yang telah mempunyai masa kerja 12 (dua belas) bulan secara terus menerus atau lebih, diberikan sebesar 1 (satu) bulan upah; b. Pekerja/Buruh yang mempunyai masa kerja 1 (satu) bulan secara terus menerus tetapi kurang dari 12 (dua belas) bulan, diberikan secara proporsional sesuai masa kerja dengan perhitungan: www.peraturan.go.id

## D. Berapa tunjangan internet bulanan yang diberikan perusahaan?

Baseline **tidak cukup** (3 chunk). Dengan tetangga **tidak cukup** (7 chunk unik, termasuk 4 tambahan).

Konteks membahas THR, komponen upah, dan tata cara pembayaran. Tidak ada kutipan yang menyebut tunjangan internet atau nominal bulanannya.

**Peringkat 1 | skor 0.452560** | halaman 3 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p3:w90` | sebelum peringkat 2

> (2) THR Keagamaan sebagaimana dimaksud pada ayat (1) diberikan kepada Pekerja/Buruh yang mempunyai hubungan kerja dengan Pengusaha berdasarkan perjanjian kerja waktu tidak tertentu atau perjanjian kerja waktu tertentu. BAB II BESARAN DAN TATA CARA PEMBERIAN THR KEAGAMAAN Pasal 3 (1) Besaran THR Keagamaan sebagaimana dimaksud dalam Pasal 2 ayat (1) ditetapkan sebagai berikut: a. Pekerja/Buruh yang telah mempunyai masa kerja 12 (dua belas) bulan secara terus menerus atau lebih, diberikan sebesar 1 (satu) bulan upah; b. Pekerja/Buruh yang mempunyai masa kerja 1 (satu) bulan secara terus menerus tetapi kurang dari 12 (dua belas) bulan, diberikan secara proporsional sesuai masa kerja dengan perhitungan: www.peraturan.go.id

**Peringkat 2 | skor 0.424754** | halaman 4 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w0` | sesudah peringkat 1

> 2016, No.375 -4- masa kerja x 1 (satu) bulan upah. 12 (2) Upah 1 (satu) bulan sebagaimana dimaksud pada ayat (1) terdiri atas komponen upah: a. upah tanpa tunjangan yang merupakan upah bersih (clean wages); atau b. upah pokok termasuk tunjangan tetap. (3) Bagi Pekerja/Buruh yang bekerja berdasarkan perjanjian kerja harian lepas, upah 1 (satu) bulan sebagaimana dimaksud pada ayat (1) dihitung sebagai berikut: a. Pekerja/Buruh yang telah mempunyai masa kerja 12 (dua belas) bulan atau lebih, upah 1 (satu) bulan dihitung berdasarkan rata-rata upah yang diterima dalam 12 (dua belas) bulan terakhir sebelum Hari Raya Keagamaan; b. Pekerja/Buruh yang mempunyai masa kerja kurang dari 12 (dua belas) bulan, upah 1 (satu) bulan dihitung berdasarkan rata-rata upah yang diterima tiap

**Peringkat 3 | skor 0.421884** | halaman 5 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p5:w0`

> 2016, No.375 -5- diberikan sesuai dengan pelaksanaan Hari Raya Keagamaan. (3) THR Keagamaan sebagaimana dimaksud pada ayat (1) dibayarkan sesuai dengan Hari Raya Keagamaan masing- masing Pekerja/Buruh, kecuali ditentukan lain sesuai dengan kesepakatan Pengusaha dan Pekerja/Buruh yang dituangkan dalam perjanjian kerja, peraturan perusahaan atau perjanjian kerja bersama. (4) THR Keagamaan sebagaimana dimaksud pada ayat (1) dan ayat (2) wajib dibayarkan oleh Pengusaha paling lambat 7 (tujuh) hari sebelum Hari Raya Keagamaan. Pasal 6 THR Keagamaan sebagaimana dimaksud dalam Pasal 2 ayat (2) diberikan dalam bentuk uang dengan ketentuan menggunakan mata uang rupiah Negara Republik Indonesia. Pasal 7 (1) Pekerja/buruh yang hubungan kerjanya berdasarkan perjanjian kerja waktu tidak tertentu dan mengalami pemutusan hubungan kerja terhitung sejak 30 (tiga puluh) hari sebelum

**Konteks tetangga** | halaman 3 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p3:w0` | sebelum peringkat 1

> 2016, No.375 -3- hukum yang menjalankan suatu perusahaan milik sendiri; b. orang perseorangan, persekutuan, atau badan hukum yang secara berdiri sendiri menjalankan perusahaan bukan miliknya; c. orang perseorangan, persekutuan, atau badan hukum yang berada di Indonesia mewakili perusahaan sebagaimana dimaksud dalam huruf a dan huruf b yang berkedudukan di luar wilayah Indonesia. 4. Pekerja/Buruh adalah setiap orang yang bekerja dengan menerima upah atau imbalan dalam bentuk lain. Pasal 2 (1) Pengusaha wajib memberikan THR Keagamaan kepada Pekerja/Buruh yang telah mempunyai masa kerja 1 (satu) bulan secara terus menerus atau lebih. (2) THR Keagamaan sebagaimana dimaksud pada ayat (1) diberikan kepada Pekerja/Buruh yang mempunyai hubungan kerja dengan Pengusaha berdasarkan perjanjian kerja waktu tidak tertentu atau perjanjian kerja waktu tertentu. BAB II

**Konteks tetangga** | halaman 4 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w90` | sesudah peringkat 2

> belas) bulan terakhir sebelum Hari Raya Keagamaan; b. Pekerja/Buruh yang mempunyai masa kerja kurang dari 12 (dua belas) bulan, upah 1 (satu) bulan dihitung berdasarkan rata-rata upah yang diterima tiap bulan selama masa kerja. Pasal 4 Apabila penetapan besaran nilai THR Keagamaan berdasarkan perjanjian kerja, peraturan perusahaan, perjanjian kerja bersama, atau kebiasaan yang telah dilakukan lebih besar dari nilai THR Keagamaan sebagaimana dimaksud dalam Pasal 3 ayat (1), THR Keagamaan yang dibayarkan kepada Pekerja/Buruh sesuai dengan perjanjian kerja, peraturan perusahaan, perjanjian kerja bersama atau kebiasaan yang telah dilakukan. Pasal 5 (1) THR Keagamaan sebagaimana dimaksud dalam Pasal 2 ayat (1) diberikan 1 (satu) kali dalam 1 (satu) tahun sesuai dengan Hari Raya Keagamaan masing-masing Pekerja/Buruh. (2) Dalam hal Hari Raya

**Konteks tetangga** | halaman 4 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p4:w180` | sebelum peringkat 3

> (1) THR Keagamaan sebagaimana dimaksud dalam Pasal 2 ayat (1) diberikan 1 (satu) kali dalam 1 (satu) tahun sesuai dengan Hari Raya Keagamaan masing-masing Pekerja/Buruh. (2) Dalam hal Hari Raya Keagamaan yang sama terjadi lebih dari 1 (satu) kali dalam 1 (satu) tahun, THR Keagamaan www.peraturan.go.id

**Konteks tetangga** | halaman 5 | `Permenaker No. 6 Tahun 2016 - THR.pdf:p5:w90` | sesudah peringkat 3

> uang rupiah Negara Republik Indonesia. Pasal 7 (1) Pekerja/buruh yang hubungan kerjanya berdasarkan perjanjian kerja waktu tidak tertentu dan mengalami pemutusan hubungan kerja terhitung sejak 30 (tiga puluh) hari sebelum Hari Raya Keagamaan, berhak atas THR Keagamaan. (2) THR Keagamaan sebagaimana dimaksud pada ayat (1) berlaku untuk tahun berjalan pada saat terjadinya pemutusan hubungan kerja oleh Pengusaha. (3) Ketentuan sebagaimana dimaksud pada ayat (1) tidak berlaku bagi Pekerja/Buruh yang hubungan kerjanya berdasarkan perjanjian kerja waktu tertentu, yang berakhir sebelum Hari Raya Keagamaan. Pasal 8 Pekerja/Buruh yang dipindahkan ke perusahaan lain dengan masa kerja berlanjut, berhak atas THR Keagamaan pada perusahaan yang baru, apabila dari perusahaan yang lama Pekerja/Buruh yang bersangkutan belum mendapatkan THR Keagamaan. www.peraturan.go.id
