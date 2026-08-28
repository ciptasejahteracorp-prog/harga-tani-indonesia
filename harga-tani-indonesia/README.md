# Harga Tani Indonesia

Dashboard kecil untuk memantau harga pangan/komoditas pertanian Indonesia per provinsi.

## Fitur
- Harga harian dari PIHPS Bank Indonesia.
- 21 komoditas strategis.
- Filter komoditas, provinsi, pasar, dan pencarian.
- Ringkasan KPI.
- Tabel harga terbaru.
- Riwayat data tersimpan sampai ±75 hari.
- Refresh endpoint server-side.
- GitHub Actions otomatis 09:00 dan 17:00 WIB.
- Siap deploy ke Vercel.
- Tidak membutuhkan database untuk versi ini.

## Cara deploy ke Vercel
1. Buat repository GitHub baru.
2. Upload seluruh isi folder ini.
3. Di Vercel pilih **Import Project** → repository tersebut.
4. Framework otomatis Next.js. Klik Deploy.
5. Setelah deploy, buka tab **Actions** di GitHub → workflow **Update Harga Pangan Harian** → **Run workflow** untuk pengambilan data pertama.
6. Workflow selanjutnya berjalan otomatis 2x sehari.

## Catatan sumber
Endpoint scraper menggunakan layanan web PIHPS Bank Indonesia yang dipakai untuk data harga pangan harian. Data dapat memiliki keterlambatan atau tidak lengkap pada wilayah tertentu.

## Refresh manual
Tombol "Perbarui data" memanggil `/api/refresh` dan mengambil data 3 hari terakhir dari pasar tradisional. Jika `REFRESH_SECRET` diisi, endpoint membutuhkan `?token=...`.
