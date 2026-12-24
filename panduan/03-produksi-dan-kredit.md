# Produksi, platform, dan kredit

Dokumen ini membahas kredit generator video. Biaya token agent AI dihitung terpisah dengan `08-biaya-token.md`; jangan mencampur keduanya dalam satu angka.

## Verifikasi sebelum menghasilkan
Pada layanan yang benar-benar dipakai, periksa model/durasi, rasio 9:16 dan resolusi, biaya per klip yang tampil, apakah gratis benar-benar gratis, watermark hasil gratis, antrean/batas percobaan, hak komersial, serta apakah kredit reset dan kapan menurut zona waktu apa. Jangan mengandalkan ingatan harga lama.

## Urutan hemat
1. Selesaikan storyboard dan manifest.
2. Jalankan pemeriksa manifest.
3. Buat satu adegan uji paling khas/berisiko.
4. Tinjau sebelum membuat empat adegan lain.
5. Bila gaya salah, perbaiki prompt uji; jangan habiskan kredit seluruh episode.
6. Produksi sisanya dengan jangkar kontinuitas sama.
7. Unduh sebagai `adegan-01.mp4` sampai `adegan-05.mp4`.
8. Cadangkan storyboard, prompt final, keyframe, manifest, path file akhir, ID proyek generator bila ada, hasil cek audio, catatan QA, dan catatan biaya.

## Gerbang persetujuan
Minta persetujuan eksplisit sebelum membeli kredit, berlangganan/uji coba berbayar, memakai pembayaran, mengunggah wajah/data pribadi, mempublikasikan, atau menghapus unggahan/file sumber. Tampilkan biaya persis, hasil diharapkan, alternatif gratis, risiko watermark/lisensi.

## Bila fitur terkunci
Pilihan sah: tunggu jatah gratis, pakai model gratis terverifikasi lain, kurangi durasi/jumlah tanpa merusak episode, siapkan storyboard sekarang dan produksi nanti, atau berhenti dan laporkan. Jangan membuat akun tambahan untuk mengakali kuota, memakai kredit orang lain, atau mengakali captcha/watermark/batas layanan.

## Struktur proyek

```text
episode-ayam-goreng-sungai/
├── episode.json
├── storyboard.md
├── klip/adegan-01.mp4 ... adegan-05.mp4
├── hasil/episode-final.mp4
└── catatan-produksi.md
```

Catatan berisi tanggal, layanan/model, referensi visual yang dipakai, prompt final, biaya tampil, biaya terpotong, watermark, hasil cek audio, cacat, dan pilihan episode berikutnya. Jangan catat kata sandi, token, API key.

## Referensi visual

Contact sheet dapat dipakai sebagai referensi gaya diam. Bila video referensi lebih panjang daripada batas generator, buat salinan potongan di bawah batas itu dan gunakan hanya untuk gaya visual serta gerakan. Jangan memakai audionya. Periksa hak penggunaan referensi dan jangan meniru karya khas kreator lain secara persis; ambil prinsip kontinuitasnya, lalu buat dunia dan episode sendiri.
