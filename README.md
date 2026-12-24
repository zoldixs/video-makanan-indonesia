# video-makanan-indonesia

Skill untuk agent AI membuat episode video pendek **animasi 2D makanan Indonesia** yang syahdu: konsep, storyboard lima adegan, prompt generator video, pengelolaan kredit, pemeriksaan klip, penggabungan MP4 vertikal, dan caption publikasi.

Format bakunya 9:16, lima adegan, sekitar 25–40 detik, hook terbaca dalam tiga detik pertama, puncak perubahan visual yang jelas, sentuhan segar sebelum penyajian, sound design baru tanpa musik/narasi, dan selalu ditutup sudut pandang orang pertama saat makan.

## Demo: Bakso malam hujan

[![Poster demo bakso malam hujan](docs/poster-bakso-malam-hujan.jpg)](docs/demo-bakso-malam-hujan.mp4)

**[Tonton demo bakso malam hujan](docs/demo-bakso-malam-hujan.mp4)** — episode lengkap 48 detik, enam adegan, gerobak bakso di gang Jakarta saat hujan, ditutup POV makan. Versi demo dikompres ke 540×960 agar repo ringan; episode aslinya 720×1280.

![Enam bingkai demo bakso](docs/demo-bakso-contact-sheet.jpg)

Demo kedua menunjukkan suasana alam yang lebih cerah:

**[Tonton demo udang bakar di tepi sungai](docs/demo-udang-bakar-sungai.mp4)** — episode lengkap 48 detik, enam adegan, dari membersihkan udang sampai penyajian.

![Enam bingkai demo udang](docs/demo-udang-contact-sheet.jpg)

Kedua demo dibuat sebelum format baku skill dikunci menjadi lima adegan, jadi keduanya memakai enam adegan. Demo bakso juga memperlihatkan pelajaran kualitas yang kini dicegah skill ini: aksara asing acak pada papan latar. Karena itu panduan prompt melarang tulisan yang harus terbaca pada papan, kemasan, dan spanduk.

Semua gambar dan video demo adalah ilustrasi AI. Hak penggunaan media demo mengikuti ketentuan layanan generator yang dipakai dan tidak otomatis tercakup lisensi MIT untuk kode serta dokumen skill ini.

## Yang dikerjakan skill ini

| Bagian | Hasil |
|---|---|
| Konsep | Makanan, lokasi Indonesia, waktu, cuaca, momen visual utama |
| Kontinuitas | Bible lokasi, pakaian/lengan, alat, wadah, bahan, cahaya |
| Storyboard | Lima adegan dari bahan sampai POV makan |
| Prompt | Prompt bahasa Inggris siap pakai untuk generator video |
| Produksi | Uji satu adegan, verifikasi biaya/kredit/watermark |
| Biaya token | Estimator token agent terpisah dari kredit generator, mode hemat/standar/mendalam |
| Pemeriksaan | Gaya, tangan, logika makanan, teks acak, audio, rasio |
| Perakitan | Normalisasi dan penggabungan klip menjadi MP4 |
| Publikasi | Caption dan pengungkapan AI sesuai kebijakan platform |

## Memasang

Nama folder skill harus `video-makanan-indonesia`.

**Claude Code**

```bash
git clone https://github.com/zoldixs/video-makanan-indonesia ~/.claude/skills/video-makanan-indonesia
```

**Muse**

```bash
git clone https://github.com/zoldixs/video-makanan-indonesia ~/.agents/skills/video-makanan-indonesia
```

**OpenAI Codex**

```bash
git clone https://github.com/zoldixs/video-makanan-indonesia ~/.codex/skills/video-makanan-indonesia
```

Cara lain: salin ke `<proyek>/.agents/skills/video-makanan-indonesia`, unggah ZIP release ke layanan yang menerima skill, atau tempel `OBROLAN.md` ke asisten obrolan tanpa terminal.

## Butuh

- Agent yang dapat membaca `SKILL.md`.
- Akses ke generator video pilihan pengguna.
- Python 3 untuk script pemeriksa dan penggabung.
- `ffmpeg` dan `ffprobe` untuk memeriksa serta menggabungkan file lokal.
- Akun/kredit generator dikendalikan sendiri oleh pengguna. Skill ini tidak membawa API key dan agent dilarang mencetak rahasia.

## Memakai

```text
Buatkan episode video makanan Indonesia: ayam goreng, tempe, sambal terasi,
dan nasi bakul di tepi sungai saat fajar. Lima adegan, animasi 2D syahdu,
penutup POV makan. Uji satu adegan dulu dan jangan pakai kredit berbayar.
```

```text
Buatkan konsep mie tek-tek gerobak malam saat hujan gerimis. Hook wajan
berapi, bunyi spatula mengikuti ritme, tanpa dialog, vertikal 9:16.
```

Agent harus menunjukkan storyboard, memperkirakan token agent dengan mode hemat/standar/mendalam, memperkirakan kebutuhan klip/kredit generator dari informasi terverifikasi, menguji satu adegan, dan menunggu persetujuan sebelum biaya berbayar atau publikasi.

## Struktur episode

1. Pembuka — lokasi, bahan, momen sensorik.
2. Persiapan — mengulek, memotong, membumbui, menyiapkan api.
3. Transformasi — menggoreng, membakar, menumis, merebus, mengukus.
4. Penyajian — makanan selesai, uap, pendamping, tempat makan.
5. POV makan — suapan pertama dari sudut pandang orang pertama.

## Script

```bash
python3 scripts/cek_episode.py contoh/ayam-goreng-tepi-sungai/episode.json
python3 scripts/cek_episode.py episode.json --cek-berkas
python3 scripts/gabung_episode.py episode.json --keluaran episode-final.mp4 --dry-run
python3 scripts/gabung_episode.py episode.json --keluaran episode-final.mp4
python3 scripts/buat_contact_sheet.py episode-final.mp4 --keluaran contact-sheet.jpg
python3 scripts/hitung_biaya_token.py --dari-manifest episode.json
```

## Contoh

- `contoh/ayam-goreng-tepi-sungai/` — contoh lengkap lima adegan beserta prompt.
- `contoh/mie-tektek-gerobak-malam/` — varian hook ritmis di gerobak malam.
- `templat/episode.json` — manifest untuk episode baru.

Contoh tidak menyertakan media hasil generator. Pengguna membuat klip dengan layanan dan hak penggunaan masing-masing.

## Status uji

- Alur lima adegan, gaya syahdu, dan penutup POV makan berasal dari episode yang benar-benar diproduksi dan ditinjau. Dua demo enam adegan di `docs/` adalah episode awal sebelum format lima adegan dikunci.
- Script pemeriksa dan penggabung diuji secara lokal.
- Paket ini belum tentu teruji di semua agent, generator, sistem operasi, atau kebijakan kredit. Harga, kredit gratis, watermark, dan hak komersial berubah menurut layanan; selalu verifikasi sebelum produksi.

## Aturan

- Animasi 2D, bukan fotorealistik.
- Satu video adalah satu episode lengkap.
- Uji satu adegan sebelum menghabiskan kredit untuk semuanya.
- Tidak ada pembelian/langganan/publikasi tanpa persetujuan pengguna.
- Tidak memakai media atau musik orang lain tanpa izin.
- Hasil adalah ilustrasi AI dan harus diungkapkan mengikuti kebijakan platform.

## Lisensi

Kode dan dokumen skill ini berlisensi MIT; lihat `LICENSE`. Media demo tidak otomatis tercakup lisensi tersebut.

## Isi repo

`SKILL.md` instruksi utama · `AGENTS.md` pintu masuk agent lain · `OBROLAN.md` versi tempel · `panduan/` referensi produksi termasuk referensi visual/keyframe · `scripts/` pemeriksa, penggabung, dan pembuat contact sheet · `templat/` manifest dan storyboard · `contoh/` episode contoh · `docs/` tempat demo publik.
