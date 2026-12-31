#!/usr/bin/env python3
"""Dựng toàn bộ trang web từ dữ liệu trong kho. Chỉ dùng thư viện có sẵn của Python 3.
Chạy ở thư mục gốc của kho:  python cong-cu/dung.py
Có lỗi thì in ra và thoát với mã 1; không được đưa lên web khi còn lỗi."""
import csv, html, json, pathlib, re, sys
GOC = pathlib.Path(__file__).resolve().parent.parent
WEB = "https://jade1083.github.io/bao-cao-thi-truong-bds/"
KHU = {"ha-noi": ("Hà Nội và vùng lân cận", "Hà Nội, Hưng Yên, Bắc Ninh và các tỉnh giáp ranh"),
       "tp-hcm": ("TP.HCM và vùng lân cận", "TP.HCM, Đồng Nai, Tây Ninh và các tỉnh giáp ranh")}
TRANG_THAI = {"nhap": "Bản nháp", "chot": "Bản chốt"}
FONT = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap">'
loi = []
doc = lambda p: p.read_text(encoding="utf-8")
def ghi(p, s): p.parent.mkdir(parents=True, exist_ok=True); p.write_text(s, encoding="utf-8", newline="\n")
e = html.escape

def chu(s):
    s = e(s, quote=False)
    s = re.sub(r"\]\((?:\.\./)+([^)\s]+\.md)\)", r"](https://github.com/jade1083/bao-cao-thi-truong-bds/blob/main/\1)", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: f'<a href="{m[2]}">{m[1]}</a>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", s)

def md(t):
    """Markdown gọn: tiêu đề, đoạn, danh sách, bảng, trích dẫn, khối mã."""
    ra, dong, i = [], t.replace("\r", "").split("\n"), 0
    while i < len(dong):
        d = dong[i]
        if not d.strip(): i += 1; continue
        if d.startswith("```"):
            k = []; i += 1
            while i < len(dong) and not dong[i].startswith("```"): k.append(dong[i]); i += 1
            i += 1; ra.append("<pre>" + e("\n".join(k)) + "</pre>"); continue
        m = re.match(r"(#{1,4}) (.+)", d)
        if m: n = len(m[1]); ra.append(f"<h{n}>{chu(m[2])}</h{n}>"); i += 1; continue
        if d.startswith("|"):
            b = []
            while i < len(dong) and dong[i].startswith("|"):
                b.append([c.strip() for c in dong[i].strip().strip("|").split("|")]); i += 1
            than = [r for r in b[1:] if not all(re.fullmatch(r":?-+:?", c) for c in r)]
            ra.append('<div class="bang"><table><tr>' + "".join(f"<th>{chu(c)}</th>" for c in b[0]) + "</tr>" +
                      "".join("<tr>" + "".join(f"<td>{chu(c)}</td>" for c in r) + "</tr>" for r in than) + "</table></div>"); continue
        m = re.match(r"([-*]|\d+\.) ", d)
        if m:
            the, k = ("ol" if m[1][0].isdigit() else "ul"), []
            while i < len(dong) and re.match(r"([-*]|\d+\.) ", dong[i]):
                k.append("<li>" + chu(re.sub(r"^([-*]|\d+\.) ", "", dong[i])) + "</li>"); i += 1
            ra.append(f"<{the}>" + "".join(k) + f"</{the}>"); continue
        k = []
        while i < len(dong) and dong[i].strip() and not re.match(r"#{1,4} |\||```|[-*] |\d+\. ", dong[i]): k.append(dong[i]); i += 1
        if not k: k = [d]; i += 1
        s = " ".join(k)
        ra.append(f"<blockquote>{chu(s[1:].strip())}</blockquote>" if s.startswith(">") else f"<p>{chu(s)}</p>")
    return "\n".join(ra)

def khung(goc, tieu_de, than, mo_ta="", lop=""):
    return f"""<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(tieu_de)}</title><meta name="description" content="{e(mo_ta or tieu_de)}">
{FONT}<link rel="stylesheet" href="{goc}tai-san/web.css"></head><body class="{lop}">
<header class="dau"><a class="hieu" href="{goc}index.html"><img src="{goc}tai-san/anh/torii.png" alt="Torii"><span>Báo cáo thị trường bất động sản</span></a>
<nav><a href="{goc}khu-vuc/ha-noi/index.html">Hà Nội</a><a href="{goc}khu-vuc/tp-hcm/index.html">TP.HCM</a><a href="{goc}cach-lam.html">Cách làm</a></nav></header>
<main>{than}</main>
<footer>Torii biên soạn. Thông tin để tham khảo, không cam kết về giá; giá và chính sách dự án cần xác nhận lại trước khi tư vấn.</footer>
</body></html>
"""

def ten_thang(t): n, m = t.split("-"); return f"Tháng {int(m)}/{n}"
def nhan(tt): return f'<span class="nhan {tt}">{TRANG_THAI[tt]}</span>'

BIEU_TUONG = {}
for p in (GOC / "tai-san/bieu-tuong").glob("*.svg"): BIEU_TUONG[p.stem] = doc(p).strip()

def dung_bao_cao(khu, d):
    noi = f"{khu}/{d.name}"
    can = ["thong-tin.json", "bao-cao.md", "so-lieu.csv", "nhat-ky.md"]
    thieu = [f for f in can if not (d / f).exists()]
    if thieu: loi.append(f"{noi}: thiếu {', '.join(thieu)}"); return None
    tt = json.loads(doc(d / "thong-tin.json"))
    for k in ("tieu_de", "tom_tat", "trang_thai", "so_lieu_den", "cap_nhat", "trang"):
        if k not in tt: loi.append(f"{noi}: thong-tin.json thiếu {k}"); return None
    if tt["trang_thai"] not in TRANG_THAI: loi.append(f"{noi}: trang_thai phải là nhap hoặc chot"); return None
    with open(d / "so-lieu.csv", encoding="utf-8", newline="") as f: so = list(csv.DictReader(f))
    if not so: loi.append(f"{noi}: so-lieu.csv trống")
    for n, r in enumerate(so, 2):
        for k in ("chi_tieu", "gia_tri", "pham_vi", "ky", "nguon"):
            if not (r.get(k) or "").strip(): loi.append(f"{noi}: so-lieu.csv dòng {n} thiếu {k}")
        if None in r: loi.append(f"{noi}: so-lieu.csv dòng {n} thừa cột, kiểm tra dấu phẩy và dấu ngoặc kép")
    goc, trang = "../../../", ""
    for ten in tt["trang"]:
        p = d / "trang" / f"{ten}.html"
        if not p.exists(): loi.append(f"{noi}: thiếu trang {ten}"); continue
        h = re.sub(r"<aside>.*?</aside>", "", doc(p), flags=re.S)
        if len(re.findall(r"<section\b", h)) != 1: loi.append(f"{noi}: trang {ten} phải có đúng một <section>")
        for a in re.findall(r'(?:src|href)="/(tai-san/[^"]+)"', h):
            if not (GOC / a).exists(): loi.append(f"{noi}: trang {ten} thiếu ảnh {a}")
        def bt(m):
            if m[1] not in BIEU_TUONG: loi.append(f"{noi}: trang {ten} dùng biểu tượng chưa có: {m[1]}"); return ""
            return BIEU_TUONG[m[1]].replace("<svg ", f'<svg style="{m[2]};flex:none" ', 1)
        h = re.sub(r'<x-icon name="(\w+)" style="([^"]*)"></x-icon>', bt, h)
        trang += f'<div class="o"><div class="kho">{h.replace(chr(34) + "/tai-san/", chr(34) + goc + "tai-san/")}</div></div>\n'
    pdf = '<a class="nut" href="bao-cao.pdf">Tải PDF</a>' if (d / "bao-cao.pdf").exists() else ""
    than = f"""<div class="mo"><p class="duong"><a href="{goc}khu-vuc/{khu}/index.html">{KHU[khu][0]}</a> · {ten_thang(d.name)} {nhan(tt['trang_thai'])}</p>
<h1>{e(tt['tieu_de'])}</h1><p class="phu">{e(tt['tom_tat'])}</p><p class="nho">Số liệu cập nhật đến {e(tt['so_lieu_den'])}. Sửa lần cuối {e(tt['cap_nhat'])}.</p>
<div class="hang"><div class="chon" role="group" aria-label="Cách xem"><button type="button" data-x="chieu">Trang chiếu</button><button type="button" data-x="chu">Bản đọc</button></div>{pdf}
<a class="nut phu2" href="so-lieu.csv">Bảng số liệu</a><a class="nut phu2" href="nhat-ky.html">Nhật ký làm</a></div></div>
<div id="chieu">{trang}</div><article id="chu" class="bai">{md(doc(d / 'bao-cao.md'))}</article>
<script src="{goc}tai-san/web.js"></script>"""
    h = khung(goc, tt["tieu_de"], than, tt["tom_tat"], "bao-cao")
    ghi(d / "index.html", h.replace("</head>", f'<link rel="stylesheet" href="{goc}tai-san/trang-chieu.css"></head>'))
    ghi(d / "nhat-ky.html", khung(goc, "Nhật ký: " + tt["tieu_de"], f'<p class="duong"><a href="index.html">Về báo cáo</a></p><article class="bai">{md(doc(d / "nhat-ky.md"))}</article>'))
    return {"khu": khu, "thang": d.name, "so_dong": len(so), "pdf": bool(pdf), **tt}

def the(goc, b):
    return f"""<a class="the" href="{goc}bao-cao/{b['khu']}/{b['thang']}/index.html"><span class="thang">{ten_thang(b['thang'])} {nhan(b['trang_thai'])}</span>
<b>{e(b['tieu_de'])}</b><span>{e(b['tom_tat'])}</span><span class="nho">Số liệu đến {e(b['so_lieu_den'])}</span></a>"""

def main():
    ds = {k: [] for k in KHU}
    for k in KHU:
        for d in sorted((GOC / "bao-cao" / k).glob("20??-??"), reverse=True):
            b = dung_bao_cao(k, d)
            if b: ds[k].append(b)
    khoi = ""
    for k, (ten, gom) in KHU.items():
        moi = the("", ds[k][0]) if ds[k] else '<p class="trong">Chưa có báo cáo. Kỳ đầu dự kiến tháng 1/2027.</p>'
        khoi += f'<section class="khu"><h2>{ten}</h2><p class="nho">{gom}</p>{moi}<a class="them" href="khu-vuc/{k}/index.html">Xem tất cả các tháng ({len(ds[k])})</a></section>'
        cu = "".join(the("../../", b) for b in ds[k]) or '<p class="trong">Chưa có báo cáo. Kỳ đầu dự kiến tháng 1/2027.</p>'
        ghi(GOC / "khu-vuc" / k / "index.html", khung("../../", f"Báo cáo bất động sản {ten}", f'<div class="mo"><h1>{ten}</h1><p class="phu">{gom}. Tháng mới nhất ở trên cùng.</p></div><div class="luoi">{cu}</div>'))
    ghi(GOC / "index.html", khung("", "Báo cáo thị trường bất động sản hàng tháng | Torii", f"""<div class="mo"><h1>Báo cáo thị trường bất động sản hàng tháng</h1>
<p class="phu">Dành cho cán bộ và lãnh đạo ngân hàng. Bản nháp có vào ngày 1, bản chốt vào ngày 3 mỗi tháng.</p></div><div class="hai">{khoi}</div>
<section class="ai"><h2>Dành cho AI và người muốn xem cách làm</h2><p>Quy trình, nguồn, số liệu và nhật ký từng kỳ đều nằm trong <a href="https://github.com/jade1083/bao-cao-thi-truong-bds">kho GitHub</a>. Bắt đầu từ <a href="llms.txt">llms.txt</a> hoặc <a href="cach-lam.html">trang Cách làm</a>.</p></section>""",
        "Báo cáo thị trường bất động sản Hà Nội và TP.HCM do Torii biên soạn hàng tháng cho ngân hàng."))
    qt = "".join(f'<article class="bai muc">{md(doc(p))}</article>' for p in sorted((GOC / "quy-trinh").glob("*.md")))
    ghi(GOC / "cach-lam.html", khung("", "Cách làm báo cáo", f'<div class="mo"><h1>Cách làm báo cáo</h1></div>{qt}'))
    tat = [b for k in KHU for b in ds[k]]
    ghi(GOC / "bao-cao/danh-muc.json", json.dumps([{"khu_vuc": b["khu"], "thang": b["thang"], "tieu_de": b["tieu_de"], "trang_thai": b["trang_thai"], "so_lieu_den": b["so_lieu_den"], "thu_muc": f"bao-cao/{b['khu']}/{b['thang']}/"} for b in tat], ensure_ascii=False, indent=2) + "\n")
    RAW = "https://raw.githubusercontent.com/jade1083/bao-cao-thi-truong-bds/main/"
    ghi(GOC / "llms.txt", "# Báo cáo thị trường bất động sản hàng tháng (Torii)\n\n> Báo cáo tháng cho hai khu vực Hà Nội và TP.HCM, viết cho cán bộ và lãnh đạo ngân hàng. Mỗi kỳ có bản chữ, bảng số liệu kèm nguồn và nhật ký làm.\n\n## Quy trình\n"
        + "".join(f"- [{doc(p).splitlines()[0].lstrip('# ')}]({RAW}quy-trinh/{p.name})\n" for p in sorted((GOC / "quy-trinh").glob("*.md")))
        + "\n## Báo cáo\n" + "".join(f"- {b['tieu_de']} ({TRANG_THAI[b['trang_thai']]}): [bản chữ]({RAW}bao-cao/{b['khu']}/{b['thang']}/bao-cao.md), [số liệu]({RAW}bao-cao/{b['khu']}/{b['thang']}/so-lieu.csv), [nhật ký]({RAW}bao-cao/{b['khu']}/{b['thang']}/nhat-ky.md), [trang web]({WEB}bao-cao/{b['khu']}/{b['thang']}/)\n" for b in tat)
        + "\n## Dữ liệu dự án\n" + "".join(f"- [{doc(p).splitlines()[0].lstrip('# ')}]({RAW}du-lieu/du-an/{p.name})\n" for p in sorted((GOC / "du-lieu/du-an").glob("*.md"))))
    if loi: print("CÓ LỖI:"); [print(" -", x) for x in loi]; sys.exit(1)
    print("Đã dựng xong:", ", ".join(f"{b['khu']}/{b['thang']} ({len(b['trang'])} trang, {b['so_dong']} số liệu)" for b in tat))
if __name__ == "__main__": main()
