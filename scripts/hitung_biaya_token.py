#!/usr/bin/env python3
"""Hitung estimasi/aktual biaya token agent dari angka usage dan tarif per 1 juta token."""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path

KATEGORI=("input","cache_read","cache_write","output")

def angka(nilai, nama):
    if nilai is None: return 0.0
    try: hasil=float(nilai)
    except (TypeError,ValueError):
        raise ValueError(f"{nama} bukan angka: {nilai!r}")
    if hasil<0: raise ValueError(f"{nama} tidak boleh negatif")
    return hasil

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--dari-manifest",type=Path)
    p.add_argument("--aktual",action="store_true",help="pakai field aktual, bukan estimasi")
    for nama in KATEGORI:
        p.add_argument(f"--{nama.replace('_','-')}",type=float)
        p.add_argument(f"--harga-{nama.replace('_','-')}",type=float,help="tarif per 1 juta token")
    p.add_argument("--mata-uang",default="USD")
    p.add_argument("--kurs",type=float,help="pengali konversi ke mata uang tujuan")
    p.add_argument("--mata-uang-tujuan",default="IDR")
    args=p.parse_args()

    token={}; tarif={}; mata_uang=args.mata_uang; label="manual"
    if args.dari_manifest:
        try:
            data=json.loads(args.dari_manifest.read_text(encoding="utf-8"))
        except Exception as e:
            print(f"ERROR: manifest tidak terbaca: {e}",file=sys.stderr); return 2
        biaya=data.get("biaya_token") if isinstance(data.get("biaya_token"),dict) else {}
        sumber=biaya.get("aktual" if args.aktual else "estimasi") or {}
        token={k:sumber.get(k) for k in KATEGORI}
        tarif=biaya.get("tarif_per_1jt") or {}
        mata_uang=biaya.get("mata_uang") or mata_uang
        label="aktual" if args.aktual else "estimasi"
        if biaya.get("model"): print(f"Model: {biaya['model']}")
        if biaya.get("tanggal_tarif"): print(f"Tanggal tarif: {biaya['tanggal_tarif']}")
    for k in KATEGORI:
        nilai=getattr(args,k)
        if nilai is not None: token[k]=nilai
        harga=getattr(args,f"harga_{k}")
        if harga is not None: tarif[k]=harga

    try:
        t={k:angka(token.get(k),k) for k in KATEGORI}
        h={k:(None if tarif.get(k) is None else angka(tarif.get(k),f"tarif {k}")) for k in KATEGORI}
    except ValueError as e:
        print(f"ERROR: {e}",file=sys.stderr); return 2
    if t["cache_read"]>t["input"]:
        print("ERROR: cache_read tidak boleh lebih besar dari total input",file=sys.stderr); return 2

    print(f"Dasar hitungan: {label}")
    print(f"Total input: {t['input']:,.0f} token (cache read {t['cache_read']:,.0f}, tanpa cache {t['input']-t['cache_read']:,.0f})")
    print(f"Cache write: {t['cache_write']:,.0f} token")
    print(f"Output: {t['output']:,.0f} token")
    if h["input"] is None or h["output"] is None:
        print("Tarif input/output belum diisi; biaya uang tidak dihitung. Isi tarif per 1 juta token dari platform yang dipakai.")
        return 0
    rincian={
        "input tanpa cache":(t["input"]-t["cache_read"])*h["input"]/1_000_000,
        "cache read":t["cache_read"]*(h["cache_read"] or 0)/1_000_000,
        "cache write":t["cache_write"]*(h["cache_write"] or 0)/1_000_000,
        "output":t["output"]*h["output"]/1_000_000,
    }
    for nama,nilai in rincian.items():
        print(f"- {nama}: {mata_uang} {nilai:,.6f}")
    total=sum(rincian.values())
    print(f"TOTAL {label.upper()}: {mata_uang} {total:,.6f}")
    if args.kurs:
        print(f"Konversi kasar: {args.mata_uang_tujuan} {total*args.kurs:,.2f} (kurs {args.kurs:,.2f})")
    if label!="aktual":
        print("Catatan: ini estimasi, bukan tagihan. Aktual hanya dari laporan usage platform.")
    return 0

if __name__=="__main__":
    sys.exit(main())
