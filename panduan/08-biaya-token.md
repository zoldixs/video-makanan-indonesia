# Biaya token agent

Biaya episode mempunyai dua ember yang berbeda dan tidak boleh dicampur:

1. **Token agent AI** — membaca skill, berdiskusi, menulis storyboard/prompt, memakai tool, memeriksa gambar, dan merevisi.
2. **Kredit generator video** — membuat keyframe dan klip, misalnya kredit Flow atau Dreamina.

Langganan flat adalah ember ketiga: biaya marginal per episode dapat terasa nol, tetapi kuota tetap terpakai. Laporkan ketiganya terpisah.

## Kenapa tidak ada angka tetap

Skill yang sama dapat menghabiskan token sangat berbeda karena model, tarif, panjang percakapan, jumlah file yang dimuat, cache, tool, gambar yang diperiksa, dan jumlah revisi berbeda. Karena itu skill ini memberi estimator dan format pencatatan, bukan harga pasti per episode.

Pada API, konteks biasanya dikirim lagi pada setiap panggilan model. Jadi total token input bukan hanya ukuran file skill; kurang lebih:

```text
total input ≈ jumlah panggilan × konteks rata-rata per panggilan
```

Cache dapat menurunkan biaya input yang berulang secara besar, tergantung platform.

## Rumus

Gunakan tarif per 1 juta token dari platform/model yang benar-benar dipakai, beserta tanggal tarifnya:

```text
input tanpa cache = total input - cache read

biaya = (input tanpa cache × tarif input
       + cache read × tarif cache read
       + cache write × tarif cache write
       + output × tarif output) / 1.000.000
```

- Token reasoning dihitung mengikuti aturan platform; pada banyak API ia termasuk output yang ditagih.
- Token gambar/audio/tool ditambahkan menurut kategori tarif platform bila dilaporkan terpisah.
- Bila tarif cache write tidak ada, isi 0.
- Jangan memakai tarif dari ingatan lama. Catat sumber dan tanggal tarif di manifest.

Contoh hitungan dengan tarif ilustrasi saja — input 1, cache read 0,1, output 5 per 1 juta token; total input 100.000, cache read 80.000, output 6.000:

```text
input tanpa cache: 20.000 × 1   / 1.000.000 = 0,020
cache read:        80.000 × 0,1 / 1.000.000 = 0,008
output:             6.000 × 5   / 1.000.000 = 0,030
total ilustrasi                              = 0,058
```

Angka di atas bukan tarif platform mana pun.

## Mode kerja dan rentang perencanaan

Rentang berikut hanya untuk perencanaan awal, bukan janji. `SKILL.md` sendiri sekitar 1,8 ribu token; panduan konsep dan prompt menambah sekitar 1,9 ribu token sebelum percakapan, tool, dan hasil pemeriksaan ikut masuk konteks.

| Mode | File yang dimuat | Panggilan model | Konteks rata-rata | Estimasi total input | Estimasi output |
| --- | --- | ---: | ---: | ---: | ---: |
| Hemat | `SKILL.md` + panduan 01–02 | 3–5 | 6–10 ribu | 18–50 ribu | 2–4 ribu |
| Standar | SKILL + panduan relevan + manifest | 6–10 | 10–18 ribu | 60–180 ribu | 4–8 ribu |
| Mendalam | Banyak panduan, QA visual, revisi berulang | 12–25 | 18–35 ribu | 216–875 ribu | 8–20 ribu |

Mode mendalam dapat melewati rentang itu bila agent memeriksa banyak frame, menjalankan banyak tool, atau percakapan sudah sangat panjang. Sebaliknya cache dapat membuat biayanya jauh lebih murah daripada total input mentah.

Cara hemat yang tidak menurunkan kualitas episode:

- muat hanya panduan yang relevan dengan tahap saat ini;
- simpan keputusan di manifest agar tidak dibahas ulang;
- batasi revisi prompt dan tetapkan batas percobaan per adegan;
- periksa contact sheet dulu sebelum membuka banyak frame terpisah;
- mulai sesi baru untuk episode baru bila konteks lama tidak lagi dibutuhkan.

## Estimasi sebelum produksi

Sebelum memakai kredit generator, agent menyampaikan:

```text
Mode: standar
Estimasi token agent: input ±100 ribu (sebagian mungkin cache), output ±6 ribu
Tarif yang dipakai: [platform/model, tanggal, sumber]
Estimasi biaya token: [hasil script] — estimasi, bukan tagihan
Kredit generator: [biaya tampil per klip × jumlah klip]
```

Bila tarif atau usage tidak tersedia, katakan terus terang dan berikan rentang token saja. Jangan mengarang biaya uangnya.

## Aktual sesudah produksi

Isi token aktual hanya dari laporan usage platform/API. Bila platform langganan tidak menampilkan usage, tulis `tidak tersedia`, jangan menggantinya dengan tebakan. Laporan akhir memisahkan:

```text
Biaya token agent: estimasi … / aktual … / tidak tersedia
Kredit generator terpotong: …
Watermark dan cacat: …
```

## Script

Hitung langsung:

```bash
python3 scripts/hitung_biaya_token.py   --input 100000 --cache-read 80000 --output 6000   --harga-input 1 --harga-cache-read 0.1 --harga-output 5   --mata-uang USD
```

Atau dari field `biaya_token` di manifest:

```bash
python3 scripts/hitung_biaya_token.py --dari-manifest episode.json
python3 scripts/hitung_biaya_token.py --dari-manifest episode.json --aktual
```

Tambahkan `--kurs 16000 --mata-uang-tujuan IDR` untuk konversi kasar dengan kurs yang pengguna tentukan sendiri; script tidak mengambil kurs dari internet.
