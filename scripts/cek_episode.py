#!/usr/bin/env python3
"""Periksa manifest episode video makanan Indonesia."""
from __future__ import annotations
import argparse, json, re, shutil, subprocess, sys
from pathlib import Path

def teks(nilai):
    return nilai if isinstance(nilai, str) else ""

def probe(path):
    ffprobe=shutil.which("ffprobe")
    if not ffprobe:
        return {}
    cmd=[ffprobe,"-v","error","-show_entries","format=duration:stream=codec_type,width,height","-of","json",str(path)]
    try:
        hasil=subprocess.run(cmd,check=True,capture_output=True,text=True)
        return json.loads(hasil.stdout)
    except (subprocess.CalledProcessError,json.JSONDecodeError):
        return {}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest",type=Path)
    parser.add_argument("--cek-berkas",action="store_true",help="periksa file klip dan metadata ffprobe")
    parser.add_argument("--izinkan-jumlah-lain",action="store_true",help="izinkan jumlah adegan selain lima")
    args=parser.parse_args()
    try:
        data=json.loads(args.manifest.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print(f"ERROR: manifest tidak ditemukan: {args.manifest}"); return 2
    except json.JSONDecodeError as exc:
        print(f"ERROR: JSON tidak valid: {exc}"); return 2

    errors=[]; warnings=[]
    for field in ("judul","lokasi","makanan","adegan"):
        if not data.get(field): errors.append(f"field wajib kosong: {field}")
    adegan=data.get("adegan") if isinstance(data.get("adegan"),list) else []
    if len(adegan)!=5 and not args.izinkan_jumlah_lain:
        errors.append(f"jumlah adegan {len(adegan)}, baku skill ini 5")

    total=0.0
    for indeks,item in enumerate(adegan,start=1):
        if not isinstance(item,dict):
            errors.append(f"adegan {indeks} bukan objek JSON"); continue
        if item.get("nomor")!=indeks:
            errors.append(f"nomor adegan tidak berurutan pada posisi {indeks}")
        for field in ("nama","tujuan","visual","kamera","audio","prompt","berkas"):
            if not teks(item.get(field)).strip():
                errors.append(f"adegan {indeks}: field kosong: {field}")
        try: durasi=float(item.get("durasi_detik",0))
        except (TypeError,ValueError): durasi=0
        if durasi<=0: errors.append(f"adegan {indeks}: durasi_detik harus positif")
        elif durasi<3 or durasi>12: warnings.append(f"adegan {indeks}: durasi {durasi:g} detik di luar rentang lazim 3-12")
        total+=max(durasi,0)

        prompt=teks(item.get("prompt")).lower()
        if "2d anime" not in prompt and "animasi 2d" not in prompt:
            warnings.append(f"adegan {indeks}: prompt belum menyebut 2D anime/animasi 2D")
        if re.search(r"(?<!no )(?<!not )(?<!tanpa )photorealistic|fotorealistik",prompt):
            warnings.append(f"adegan {indeks}: prompt menyebut fotorealistik; pastikan itu larangan, bukan gaya")
        if "sound design" not in prompt and "desain suara" not in prompt:
            warnings.append(f"adegan {indeks}: prompt belum meminta sound design baru per adegan")
        if "no music" not in prompt and "tanpa musik" not in prompt:
            warnings.append(f"adegan {indeks}: prompt belum menegaskan tanpa musik")
        if any(k in prompt for k in ("readable sign","shop sign text","menu text","label text")):
            warnings.append(f"adegan {indeks}: teks terbaca berisiko menjadi aksara acak")

        if args.cek_berkas:
            berkas=args.manifest.parent/teks(item.get("berkas"))
            if not berkas.is_file():
                errors.append(f"adegan {indeks}: berkas tidak ditemukan: {berkas}")
            else:
                info=probe(berkas); streams=info.get("streams",[]) if isinstance(info,dict) else []
                video=next((s for s in streams if s.get("codec_type")=="video"),None)
                audio=next((s for s in streams if s.get("codec_type")=="audio"),None)
                if not video: errors.append(f"adegan {indeks}: stream video tidak terbaca")
                elif video.get("width") and video.get("height"):
                    if abs(video["width"]/video["height"]-9/16)>0.03:
                        warnings.append(f"adegan {indeks}: rasio {video['width']}x{video['height']} bukan 9:16")
                if not audio: warnings.append(f"adegan {indeks}: tidak ada stream audio")

    if adegan:
        terakhir=adegan[-1] if isinstance(adegan[-1],dict) else {}
        gabungan=" ".join(teks(terakhir.get(f)).lower() for f in ("nama","tujuan","visual","kamera","prompt"))
        if not any(k in gabungan for k in ("pov","first-person","first person","orang pertama")):
            errors.append("adegan terakhir belum menyebut POV/orang pertama")
        if not any(k in gabungan for k in ("makan","suapan","eat","eating","bite")):
            errors.append("adegan terakhir belum menyebut makan/suapan")

    for field in ("hook","puncak_visual","sentuhan_segar"):
        if not teks(data.get(field)).strip():
            warnings.append(f"manifest belum mengisi {field}")
    referensi=data.get("referensi") if isinstance(data.get("referensi"),dict) else {}
    if referensi.get("audio_referensi_dipakai") is True:
        errors.append("audio referensi tidak boleh dipakai; buat sound design baru per adegan")

    biaya=data.get("biaya_token") if isinstance(data.get("biaya_token"),dict) else None
    if biaya is None:
        warnings.append("manifest belum mempunyai field biaya_token untuk estimasi token agent")
    else:
        for tahap in ("estimasi","aktual"):
            nilai=biaya.get(tahap) if isinstance(biaya.get(tahap),dict) else {}
            inp=nilai.get("input"); cache=nilai.get("cache_read")
            if isinstance(inp,(int,float)) and isinstance(cache,(int,float)) and cache>inp:
                errors.append(f"biaya_token.{tahap}.cache_read lebih besar dari total input")
        aktual=biaya.get("aktual") if isinstance(biaya.get("aktual"),dict) else {}
        if any(v is not None for v in aktual.values()) and not (teks(biaya.get("model")).strip() and teks(biaya.get("tanggal_tarif")).strip()):
            warnings.append("biaya_token.aktual terisi tetapi model/tanggal_tarif belum dicatat")

    fmt=data.get("format") if isinstance(data.get("format"),dict) else {}
    target=fmt.get("durasi_target_detik")
    if isinstance(target,(int,float)) and total and abs(total-target)>5:
        warnings.append(f"total durasi rencana {total:g} detik, target {target:g} detik")

    print(f"Episode: {data.get('judul','(tanpa judul)')}")
    print(f"Adegan: {len(adegan)} | total rencana: {total:g} detik")
    for pesan in warnings: print(f"PERINGATAN: {pesan}")
    for pesan in errors: print(f"ERROR: {pesan}")
    if errors:
        print(f"HASIL: GAGAL ({len(errors)} error, {len(warnings)} peringatan)"); return 1
    print(f"HASIL: LULUS ({len(warnings)} peringatan)"); return 0

if __name__=="__main__":
    sys.exit(main())
