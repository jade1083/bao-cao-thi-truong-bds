# Hướng dẫn cho Claude khi làm việc trong kho này

Kho **công khai**. Không đưa vào: mật khẩu, thông tin khách hàng, hợp đồng, tài liệu nội bộ. Trả lời người phụ trách bằng tiếng Việt, ngắn, ít thuật ngữ, xưng "em".

Đọc hết `quy-trinh/` trước khi làm báo cáo.

## Cấu trúc

- `bao-cao/<ha-noi|tp-hcm>/<năm-tháng>/`: `thong-tin.json`, `bao-cao.md` (bản chữ), `so-lieu.csv`, `nhat-ky.md`, `trang/*.html` (trang chiếu). `index.html`, `nhat-ky.html` ở đây là máy dựng ra.
- `du-lieu/du-an/`: giá, chính sách, 11 mục dự án.
- Máy dựng ra, không sửa tay: `index.html`, `cach-lam.html`, `llms.txt`, `khu-vuc/`, `bao-cao/danh-muc.json`.

## Làm báo cáo tháng mới

1. Kỳ là tháng hiện tại theo giờ Việt Nam. Đã có đủ hai thư mục của kỳ và `python cong-cu/dung.py` không lỗi thì không làm lại, không ghi đè: người phụ trách có thể đã sửa.
2. Với từng khu vực, chép thư mục kỳ gần nhất của khu vực đó làm mẫu (chưa có thì chép của khu vực kia), bỏ `bao-cao.pdf`. Mọi con số, mốc thời gian và câu nhận định cũ phải được thay hoặc kiểm tra lại.
3. Tìm và mở nguồn theo `quy-trinh/2-nguon-va-so-lieu.md`. Ghi `so-lieu.csv` trước, viết trang sau.
4. Viết các trang, rồi `bao-cao.md` khớp với trang. `trang_thai` là `nhap`.
5. Ghi `nhat-ky.md`: nguồn đã mở, nguồn không vào được, số đã chọn và lý do, điều cần người phụ trách xem.
6. Chạy `python cong-cu/dung.py`; lỗi thì sửa tới khi hết. Nếu có playwright, chạy `python cong-cu/kiem-hinh.py ha-noi/<kỳ> --anh /tmp/anh --pdf`, xem ảnh các trang rồi sửa chỗ tràn, chồng chữ.
7. Đối chiếu lần cuối: mọi số trên trang có trong `so-lieu.csv` hoặc `du-lieu/du-an/`; tìm chữ của kỳ cũ còn sót.
8. Commit và đẩy thẳng lên `main`. Kiểm tra `main` trên GitHub đã có commit đó.

Một khu vực bị kẹt thì vẫn đưa khu vực còn lại lên, ghi lý do vào báo cáo cuối phiên. Không đưa lên báo cáo có số không nguồn chỉ để kịp hạn.

## Sửa theo góp ý

Sửa `trang/`, `bao-cao.md`, `so-lieu.csv` cho khớp nhau, đổi `cap_nhat`, thêm một dòng vào `nhat-ky.md`, dựng lại, xuất lại PDF, đẩy lên `main`. Chỉ đổi `trang_thai` thành `chot` khi người phụ trách nói đã duyệt.
