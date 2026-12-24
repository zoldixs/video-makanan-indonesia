#!/usr/bin/env python3
"""Buat contact sheet frame merata dari video episode dengan ffmpeg."""
from __future__ import annotations
import argparse, shutil, subprocess, sys
from pathlib import Path

def durasi(path):
    ffprobe=shutil.which("ffprobe")
    if not ffprobe: return None
    cmd=[ffprobe,"-v","error","-show_entries","format=duration","-of","csv=p=0",str(path)]
    hasil=subprocess.run(cmd,capture_output=True,text=True)
    try: return float(hasil.stdout.strip())
    except ValueError: return None

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video",type=Path)
    parser.add_argument("--keluaran",type=Path,required=True)
    parser.add_argument("--frame",type=int,default=6)
    parser.add_argument("--kolom",type=int,default=3)
    parser.add_argument("--lebar-frame",type=int,default=360)
    args=parser.parse_args()
    if not args.video.is_file():
        print(f"ERROR: video tidak ditemukan: {args.video}",file=sys.stderr); return 2
    if args.frame<1 or args.kolom<1:
        print("ERROR: --frame dan --kolom harus positif",file=sys.stderr); return 2
    ffmpeg=shutil.which("ffmpeg")
    if not ffmpeg:
        print("ERROR: ffmpeg tidak ditemukan di PATH",file=sys.stderr); return 2
    total=durasi(args.video)
    if not total or total<=0:
        print("ERROR: durasi video tidak terbaca",file=sys.stderr); return 2
    baris=(args.frame+args.kolom-1)//args.kolom
    fps=args.frame/total
    vf=f"fps={fps:.8f},scale={args.lebar_frame}:-2,tile={args.kolom}x{baris}"
    args.keluaran.parent.mkdir(parents=True,exist_ok=True)
    cmd=[ffmpeg,"-v","error","-y","-i",str(args.video),"-vf",vf,"-frames:v","1","-q:v","3",str(args.keluaran)]
    hasil=subprocess.run(cmd)
    if hasil.returncode==0: print(f"Selesai: {args.keluaran}")
    return hasil.returncode

if __name__=="__main__":
    sys.exit(main())
