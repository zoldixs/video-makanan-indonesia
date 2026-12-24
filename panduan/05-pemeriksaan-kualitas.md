# Pemeriksaan kualitas

Tonton setiap klip penuh, lalu episode gabungan tanpa berhenti. Periksa frame awal, tengah, akhir.

## Wajib lulus
- [ ] Hook terbaca dalam 0–3 detik pertama.
- [ ] Sumber bahan, pembersihan/persiapan, bumbu, puncak perubahan visual, sentuhan segar, penyajian, dan POV makan semuanya ada.
- [ ] Audio adalah sound design baru yang sinkron dengan adegan; bukan audio referensi, tanpa musik/narasi kecuali diminta.
- [ ] Animasi 2D konsisten; tidak menjadi 3D/live action.
- [ ] Makanan utama terbaca dan matangnya masuk akal.
- [ ] Lokasi, alat, wadah, warna lengan konsisten.
- [ ] Tangan/jari tidak menyatu mencolok dengan alat/makanan.
- [ ] Tidak ada aksara acak, logo asing, papan rusak menarik perhatian.
- [ ] Kamera pelan, tidak membuat pusing.
- [ ] Satu tindakan utama selesai terbaca.
- [ ] Audio pelan, tanpa dialog acak.
- [ ] Vertikal dan subjek aman dari tepi.
- [ ] Watermark diketahui dan diterima sebelum publikasi.
- [ ] Adegan terakhir POV orang pertama saat makan.
- [ ] Episode lengkap tanpa penjelasan tambahan.

## Biasanya buat ulang
Makanan berubah hidangan lain; tangan ekstra/alat menembus; orang baru muncul; lokasi berubah total; teks acak besar; gaya berubah; penutup bukan POV; audio manusia/keramaian merusak; watermark menutupi makanan/tidak sesuai rencana.

## Mungkin diterima
Uap/api sedikit tidak alami, detail latar berubah kecil, latar sangat pelan, transisi sederhana, jumlah pendamping berubah kecil.

Tetapkan batas percobaan per adegan sebelum produksi. Jangan mengejar kesempurnaan dengan kredit tanpa batas.

## Teknis

```bash
python3 scripts/cek_episode.py episode.json --cek-berkas
python3 scripts/buat_contact_sheet.py hasil/episode-final.mp4 --keluaran hasil/contact-sheet.jpg
ffprobe -hide_banner hasil/episode-final.mp4
```

Contact sheet dipakai untuk memeriksa hook, kontinuitas, puncak visual, sentuhan segar, dan POV penutup dalam sekali lihat; tetap tonton video penuh untuk gerakan dan audio.

Periksa durasi, lebar, tinggi, codec, dan file dapat diputar awal sampai akhir.
