#!/usr/bin/env python3
"""Gabungkan klip episode menjadi MP4 vertikal dengan ffmpeg."""
from __future__ import annotations
import argparse, json, shlex, shutil, subprocess, sys
from pathlib import Path

def punya_audio(path):
    ffprobe=shutil.which("ffprobe")
    if not ffprobe or not path.is_file(): return False
    cmd=[ffprobe,"-v","error","-select_streams","a:0","-show_entries","stream=index","-of","csv=p=0",str(path)]
    hasil=subprocess.run(cmd,capture_output=True,text=True)
    return bool(hasil.stdout.strip())

def durasi_media(path):
    ffprobe=shutil.which("ffprobe")
    if not ffprobe or not path.is_file(): return None
    cmd=[ffprobe,"-v","error","-show_entries","format=duration","-of","csv=p=0",str(path)]
    hasil=subprocess.run(cmd,capture_output=True,text=True)
    try: return float(hasil.stdout.strip())
    except ValueError: return None

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest",type=Path)
    parser.add_argument("--keluaran",type=Path,required=True)
    parser.add_argument("--lebar",type=int,default=720)
    parser.add_argument("--tinggi",type=int,default=1280)
    parser.add_argument("--fps",type=int,default=30)
    parser.add_argument("--dry-run",action="store_true",help="tampilkan perintah ffmpeg tanpa menjalankan")
    args=parser.parse_args()
    try:
        data=json.loads(args.manifest.read_text(encoding="utf-8"))
    except (FileNotFoundError,json.JSONDecodeError) as exc:
        print(f"ERROR: manifest tidak dapat dibaca: {exc}",file=sys.stderr); return 2
    adegan=data.get("adegan")
    if not isinstance(adegan,list) or not adegan:
        print("ERROR: manifest tidak mempunyai daftar adegan",file=sys.stderr); return 2

    klip=[]
    for item in adegan:
        berkas=item.get("berkas") if isinstance(item,dict) else None
        if not isinstance(berkas,str) or not berkas:
            print("ERROR: setiap adegan wajib mempunyai field berkas",file=sys.stderr); return 2
        klip.append(args.manifest.parent/berkas)

    hilang=[str(p) for p in klip if not p.is_file()]
    if hilang and not args.dry_run:
        print("ERROR: berkas klip tidak ditemukan:",file=sys.stderr)
        for p in hilang: print(f"- {p}",file=sys.stderr)
        return 2
    if hilang:
        print("PERINGATAN dry-run: berkas belum ada:",file=sys.stderr)
        for p in hilang: print(f"- {p}",file=sys.stderr)

    ffmpeg=shutil.which("ffmpeg") or "ffmpeg"
    cmd=[ffmpeg,"-y"]
    for p in klip: cmd+=["-i",str(p)]

    status_audio=[punya_audio(p) for p in klip]
    indeks_senyap={}; indeks_input=len(klip)
    for i,ada in enumerate(status_audio):
        if not ada:
            durasi=durasi_media(klip[i]) or (adegan[i].get("durasi_detik",8) if isinstance(adegan[i],dict) else 8)
            cmd+=["-f","lavfi","-t",str(durasi),"-i","anullsrc=channel_layout=stereo:sample_rate=48000"]
            indeks_senyap[i]=indeks_input; indeks_input+=1

    parts=[]; concat=[]
    for i in range(len(klip)):
        parts.append(f"[{i}:v]scale={args.lebar}:{args.tinggi}:force_original_aspect_ratio=increase,crop={args.lebar}:{args.tinggi},fps={args.fps},format=yuv420p[v{i}]")
        sumber=i if status_audio[i] else indeks_senyap[i]
        # aresample + pan stereo; untuk sumber mono, c1 dapat tidak ada, jadi gunakan aformat+aresample saja bila perlu.
        parts.append(f"[{sumber}:a]aresample=48000:async=1:first_pts=0,aformat=sample_fmts=fltp:channel_layouts=stereo[a{i}]")
        concat.append(f"[v{i}][a{i}]")
    parts.append("".join(concat)+f"concat=n={len(klip)}:v=1:a=1[vout][aout]")
    cmd+=["-filter_complex",";".join(parts),"-map","[vout]","-map","[aout]",
          "-c:v","libx264","-preset","medium","-crf","18",
          "-c:a","aac","-b:a","160k","-movflags","+faststart",str(args.keluaran)]

    if args.dry_run:
        print(shlex.join(cmd)); return 0
    if not shutil.which("ffmpeg"):
        print("ERROR: ffmpeg tidak ditemukan di PATH",file=sys.stderr); return 2
    args.keluaran.parent.mkdir(parents=True,exist_ok=True)
    hasil=subprocess.run(cmd)
    if hasil.returncode==0: print(f"Selesai: {args.keluaran}")
    return hasil.returncode

if __name__=="__main__":
    sys.exit(main())
