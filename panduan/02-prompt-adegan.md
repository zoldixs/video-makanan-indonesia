# Prompt adegan

## Prinsip
Satu prompt = satu adegan = satu tindakan utama. Prompt terlalu ramai membuat tangan, alat, dan makanan menyatu tidak masuk akal. Pisahkan tindakan berurutan ke adegan berbeda.

## Rumus

```text
[style + mood], [location + continuity anchors], [subject and food state],
[one main action], [camera movement], [light and weather], [ambient/cooking audio],
[short negative constraints]
```

```text
Hand-drawn 2D anime, serene nostalgic Indonesian riverbank at dawn, soft warm light
and thin mist. Close-up of hands in deep maroon sleeves grinding red chilies,
shallots, and shrimp paste in a dark volcanic stone mortar beside a woven bamboo
rice basket. Slow gentle push-in, quiet river ambience and soft rhythmic mortar
sounds, no dialogue, no readable text, no extra people, consistent props and
character design.
```

## Jangkar gaya
Pilih satu paket dan jangan menggantinya di tengah episode: `hand-drawn 2D anime`, `serene nostalgic Indonesian atmosphere`, `soft warm light`, `slow gentle camera movement`, `quiet ambient nature and cooking sounds`, `consistent character design, clothing, props, and location`. Tambahkan palet bila perlu.

## Kamera aman
Slow push-in, gentle pan, handheld sway sangat halus, static close-up dengan uap/api bergerak, slow tilt bahan ke makanan matang, POV untuk penutup. Hindari putaran cepat, zoom mendadak, drone berputar, perubahan sudut ekstrem.

## Tangan dan alat
Sebut warna lengan; batasi dua tangan dan satu alat utama; jelaskan hubungan sederhana seperti memegang gagang wajan, menekan ulekan, mengangkat sutil. Hindari memotong sangat cepat, melempar banyak bahan, atau beberapa orang memasak bersamaan kecuali siap mengulang.

## Teks
Hindari nama warung terbaca, label kemasan, menu, spanduk, tulisan gerobak. Gunakan papan kosong, pola kain, warna, lampu, bentuk alat. Bila teks penting, tambahkan sebagai overlay saat edit, bukan hasil model.

## Audio
Setiap prompt wajib menyebut sound design baru yang mengikuti adegan dan melarang pemakaian audio referensi. Pola kalimatnya:

```text
Fresh scene-matched sound design: river water, mortar rhythm, gentle sizzle;
do not reuse reference audio; no music; no narration.
```

Ganti daftar bunyi sesuai tindakan yang terlihat. Musik hanya ditambahkan bila pengguna eksplisit meminta untuk episode itu; audio referensi tetap tidak boleh disalin.

Minta bunyi spesifik: sungai/burung jauh, ulekan, desis minyak, arang, hujan seng, spatula mengetuk wajan, kuah bergolak, kerupuk diremukkan. Tulis `no dialogue` bila tanpa suara manusia. Musik lebih aman ditambahkan saat edit dari sumber berlisensi jelas/dibuat sendiri.

## Negative prompt

```text
live action, photorealistic, 3D render, changing art style, extra people,
extra hands, deformed hands, unreadable text, random letters, logo, watermark,
fast camera movement, cluttered composition
```

Jangan melarang unsur yang memang dibutuhkan, misalnya asap pada sate bakar.

## Memperbaiki hasil
Ubah satu variabel utama per percobaan:

| Masalah | Perbaikan pertama |
|---|---|
| Gaya berubah | Ulangi jangkar gaya persis, kurangi detail baru |
| Tangan rusak | Perlebar shot, sederhanakan tindakan, kurangi alat |
| Makanan tidak terbaca | Close-up; sebut warna, tekstur, keadaan matang |
| Lokasi berubah | Ulangi dua penanda lokasi dan posisi alat |
| Aksara acak | Hilangkan papan/kemasan/menu |
| Terlalu ramai | Hapus orang/bahan/tindakan sekunder |
| Kamera liar | Static shot atau slow push-in saja |
| Audio berisik | Sebut dua bunyi saja, `quiet`, `soft`, `no dialogue` |

Catat prompt berhasil sebagai pola seri, tetapi jangan menyalin karya/prompt khas kreator lain.

## Keyframe hook/cover

Bila pengguna membutuhkan pratinjau atau cover, buat satu keyframe vertikal dari hook atau hidangan akhir sebelum video. Keyframe memakai bible kontinuitas yang sama, tanpa teks di dalam gambar; teks cover ditambahkan saat pengeditan. Bila pengguna memilih konsep yang berbeda warna/mood, maksimal tiga keyframe pratinjau dan verifikasi biayanya terlebih dahulu.
