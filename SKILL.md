---
name: video-makanan-indonesia
description: Membuat episode video pendek animasi 2D tentang makanan Indonesia di alam atau ruang kuliner Indonesia yang syahdu, termasuk konsep, storyboard lima adegan, prompt generator video, pengelolaan kredit, pemeriksaan klip, penggabungan MP4 vertikal, caption, dan kesiapan publikasi. Gunakan saat pengguna meminta video makanan Indonesia, anime memasak, episode kuliner, prompt adegan makanan, atau melanjutkan seri video makanan. Jangan gunakan untuk video fotorealistik, iklan produk, atau resep tertulis tanpa produksi video.
---

# Video Makanan Indonesia

Buat satu episode lengkap yang terasa seperti kenangan kuliner Indonesia: animasi 2D, cahaya hangat lembut, kamera lambat, suara alam dan masakan yang pelan, tanpa dialog kecuali diminta.

## Hasil baku

- Vertikal 9:16, target 720×1280.
- Lima adegan, masing-masing sekitar 5–8 detik.
- Durasi akhir sekitar 25–40 detik.
- Adegan pertama mempunyai hook visual yang terbaca dalam 0–3 detik.
- Episode mempunyai satu puncak perubahan visual yang jelas, misalnya warna, tekstur, uap, atau kilap makanan saat matang.
- Ada sentuhan segar sebelum penyajian, misalnya sambal, jeruk, herba, bawang goreng, kelapa parut, atau madu.
- Adegan terakhir selalu sudut pandang orang pertama saat makan.
- Audio baku adalah sound design baru yang mengikuti adegan, tanpa musik dan tanpa narasi. Musik hanya bila pengguna eksplisit meminta.
- Satu video adalah satu episode lengkap; jangan mempublikasikan versi sebagian lalu mengunggah ulang versi penuh berisi adegan yang sama.
- Pratinjau adegan boleh ditunjukkan selama produksi, tetapi publikasi hanya untuk episode selesai.

## Alur wajib

1. **Kunci konsep.** Tentukan makanan, daerah/karakter rasa, lokasi, waktu, cuaca, dan satu momen visual terkuat. Bila pengguna belum memilih, tawarkan maksimal tiga konsep yang benar-benar berbeda.
2. **Buat bible kontinuitas.** Catat lokasi, penanda latar, warna pakaian/lengan, alat masak, wadah, bahan, urutan perubahan makanan, cahaya, dan cuaca. Gunakan catatan yang sama di semua prompt.
3. **Tulis storyboard lima adegan.** Petakan hook/ambil bahan → bersih/bumbui → masak/puncak visual → sentuhan segar/sajikan → POV makan. Ikuti `panduan/01-konsep-dan-storyboard.md` dan simpan rencana dalam format `templat/episode.json`.
4. **Periksa rencana.** Jalankan `python3 scripts/cek_episode.py <episode.json>` sebelum memakai kredit generator.
5. **Siapkan referensi/keyframe bila berguna.** Contact sheet atau potongan video referensi boleh memandu gaya dan gerakan, tetapi audionya tidak boleh disalin. Satu keyframe hook dapat menjadi pratinjau/cover; maksimal tiga keyframe bila pengguna memilih konsep yang berbeda warna/mood. Tetap verifikasi biaya sebelum membuatnya.
6. **Uji satu adegan.** Buat adegan paling berisiko atau paling khas terlebih dahulu. Periksa gaya, tangan, makanan, teks acak, watermark, rasio, durasi, dan audio sebelum membuat sisanya.
7. **Jaga biaya.** Pisahkan biaya token agent dari kredit generator. Beri estimasi token menurut mode hemat/standar/mendalam di `panduan/08-biaya-token.md`; bila tarif atau usage tidak tersedia, sampaikan rentang token saja dan jangan mengarang biaya uangnya. Baca biaya generator yang benar-benar tampil sebelum menekan tombol hasilkan. Jangan membeli, berlangganan, memakai kredit berbayar, atau mengaktifkan uji coba tanpa persetujuan eksplisit pengguna. Jangan menganggap kredit gratis pasti reset harian; verifikasi di akun/layar pengguna.
8. **Produksi adegan lain.** Pertahankan bible kontinuitas. Bila hasil menyimpang jauh, perbaiki prompt satu variabel utama setiap percobaan dan catat penyebabnya.
9. **Periksa semua klip.** Gunakan `panduan/05-pemeriksaan-kualitas.md`. Jangan menutupi cacat penting dengan penggabungan.
10. **Gabungkan episode.** Bila semua klip siap, gunakan `scripts/gabung_episode.py` atau editor lain untuk menormalisasi ukuran, fps, dan audio.
11. **Serahkan dan arsipkan.** Tampilkan file akhir, durasi, resolusi, adegan yang dipakai, estimasi/aktual biaya token agent, kredit generator yang benar-benar terpotong, watermark, dan cacat yang masih ada. Simpan storyboard, prompt final, keyframe, path file akhir, ID proyek generator bila ada, hasil cek audio, dan catatan QA. Minta persetujuan sebelum publikasi.

## Aturan visual

- Selalu animasi 2D bergaya gambar tangan; bukan live action dan bukan fotorealistik.
- Suasana syahdu: cahaya hangat lembut, kabut/embun tipis bila cocok, gerakan kamera perlahan, ruang napas visual, nostalgia tenang.
- Makanan harus terbaca jelas: bahan, proses, uap, tekstur, dan hasil akhir.
- Tangan dan alat harus masuk akal. Hindari terlalu banyak tangan, jari, orang, atau tindakan bersamaan.
- Hindari tulisan yang harus terbaca pada papan, kemasan, dan spanduk; generator sering menghasilkan aksara acak. Gunakan bentuk, warna, dan ikon sederhana tanpa teks.
- Lokasi Indonesia ditunjukkan lewat bahan, alat, arsitektur, tumbuhan, lanskap, dan bunyi—bukan stereotip berlebihan.
- Adegan memasak boleh close-up tangan. Penutup harus POV orang pertama: tangan mengambil makanan dan membawanya mendekat ke kamera seolah akan dimakan.

## Aturan prompt

Tulis prompt generator dalam bahasa Inggris kecuali pengguna meminta lain, tetapi jelaskan rencana kepada pengguna dalam bahasa mereka. Setiap prompt memuat gaya 2D dan suasana; lokasi serta penanda kontinuitas; satu tindakan utama; makanan dan keadaannya; gerakan kamera; cahaya/cuaca; audio ambient/memasak; larangan ringkas tanpa teks terbaca, watermark tambahan, perubahan gaya, dan orang ekstra.

```text
Hand-drawn 2D anime, serene nostalgic Indonesian riverside at dawn, soft warm light,
thin mist over calm water. Close-up of hands in deep maroon sleeves grinding red
chilies and shallots in a dark stone mortar beside a woven rice basket. Slow gentle
push-in, steam and river sounds, quiet mortar rhythm, no dialogue, no readable text,
no extra people, consistent character design and props.
```

Setiap prompt wajib memuat instruksi audio eksplisit, misalnya: `Fresh scene-matched sound design: river water, mortar rhythm, gentle sizzle; do not reuse reference audio; no music; no narration.` Sesuaikan bunyinya dengan adegan.

Baca `panduan/02-prompt-adegan.md` dan `panduan/07-referensi-visual.md` sebelum menulis prompt lengkap.

## Batas dan kejujuran

- Jangan mengklaim kredit, model, watermark, atau hak komersial sebelum memverifikasinya pada layanan yang dipakai.
- Jangan memakai foto, video, musik, logo, atau karakter milik orang lain tanpa izin/lisensi yang jelas.
- Hasil adalah ilustrasi AI. Ikuti kebijakan label AI platform tujuan dan cantumkan pengungkapan yang diwajibkan; hashtag saja tidak menggantikan label bila platform mewajibkannya.
- Jangan mempublikasikan, menghapus, atau mengubah unggahan tanpa persetujuan pengguna.
- Bila generator menolak, antre, atau mengunci fitur di balik langganan, berhenti dan laporkan pilihan gratis yang terverifikasi. Jangan mengakali batas layanan.

## Referensi

- Konsep dan struktur: `panduan/01-konsep-dan-storyboard.md`
- Prompt: `panduan/02-prompt-adegan.md`
- Platform dan kredit: `panduan/03-produksi-dan-kredit.md`
- Audio: `panduan/04-audio.md`
- Pemeriksaan: `panduan/05-pemeriksaan-kualitas.md`
- Publikasi: `panduan/06-publikasi.md`
- Referensi visual dan keyframe: `panduan/07-referensi-visual.md`
- Estimator biaya token agent: `panduan/08-biaya-token.md` dan `scripts/hitung_biaya_token.py`
- Contoh lengkap: `contoh/ayam-goreng-tepi-sungai/`
