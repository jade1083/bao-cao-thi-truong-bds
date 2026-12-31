#!/usr/bin/env python3
"""Kiểm tra hình và xuất PDF một báo cáo. Cần playwright và Chrome hoặc Chromium.
python cong-cu/kiem-hinh.py ha-noi/2027-01 [--pdf] [--anh thu-muc]"""
import argparse, pathlib, sys
from playwright.sync_api import sync_playwright
G = pathlib.Path(__file__).resolve().parent.parent
a = argparse.ArgumentParser(); a.add_argument("ky"); a.add_argument("--pdf", action="store_true"); a.add_argument("--anh"); a = a.parse_args()
d = G / "bao-cao" / a.ky; xau = []
with sync_playwright() as p:
    b = None
    for k in ({}, {"channel": "chrome"}):
        try: b = p.chromium.launch(**k); break
        except Exception as x: cuoi = x
    if not b: sys.exit(f"Không mở được trình duyệt: {cuoi}")
    g = b.new_page(viewport={"width": 1920, "height": 1080})
    g.goto((d / "index.html").as_uri() + "?in=1", wait_until="networkidle"); g.evaluate("document.fonts.ready.then(()=>1)")
    phong = g.evaluate("[...document.fonts].some(f=>f.family.includes('Be Vietnam')&&f.status=='loaded')")
    if not phong: xau.append("Chưa tải được phông Be Vietnam Pro")
    xau += g.evaluate("""()=>{const o=[];document.querySelectorAll('#chieu img').forEach(i=>{if(!i.naturalWidth)o.push('Ảnh hỏng: '+i.getAttribute('src'))});
document.querySelectorAll('#chieu section').forEach(s=>{const t=s.getBoundingClientRect(),day=getComputedStyle(s).paddingBottom!='0px'?952:1080;s.querySelectorAll('*').forEach(x=>{const r=x.getBoundingClientRect();if(!r.width||x.closest('.src,.logo,svg'))return;
if(r.bottom-t.top>day+2)o.push(s.id+': '+x.tagName+' xuống tới '+Math.round(r.bottom-t.top)+', mức cho phép '+day);if(r.right-t.left>1922)o.push(s.id+': '+x.tagName+' tràn bên phải')})});return [...new Set(o)].slice(0,30)}""")
    if a.anh:
        t = pathlib.Path(a.anh); t.mkdir(parents=True, exist_ok=True)
        for n, s in enumerate(g.query_selector_all("#chieu section"), 1): s.screenshot(path=str(t / f"{n:02d}.png"))
    if a.pdf and phong: g.pdf(path=str(d / "bao-cao.pdf"), width="1920px", height="1080px", print_background=True); print("Đã xuất PDF")
    b.close()
print("\n".join(xau) or "Hình ổn, không trang nào tràn"); sys.exit(1 if xau else 0)
