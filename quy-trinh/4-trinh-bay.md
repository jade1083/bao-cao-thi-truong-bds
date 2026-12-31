# 4. Bố cục và cách viết

## Thứ tự trang

Bìa; ba con số cần nhớ; kinh tế; lãi vay; hạ tầng, quy hoạch; giá nhà; nhận định 6 tháng và 1 đến 3 năm; dự án của khu vực; mỗi dự án chính một trang đủ 11 mục; kịch bản tư vấn khách hàng; kết nối với Torii; nguồn số liệu; 42 trang web; cảm ơn. Khoảng 14 đến 16 trang.

## Cách viết

- Ngắn, gần gũi, vào thẳng lợi ích. Tiêu đề mỗi trang là một kết luận, không phải tên chủ đề.
- Mỗi trang một ý chính, một con số hoặc một hình nổi bật.
- Tránh từ chuyên môn; nếu phải dùng thì giải thích ngay. Không viết "RM", "sales", "chuyên gia bất động sản".
- Nhận định phải tách khỏi số liệu, ghi rõ là nhận định, nêu cả rủi ro và điều kiện. Không cam kết giá tăng.
- Không ghi quà tặng, hoa hồng hay ưu đãi khi chưa có tài liệu.
- Liên hệ: Phạm Quang Ninh, Giám đốc Dự án, 0976.238.193. Hotline Torii 0899.500.600.

## Kỹ thuật trang

- Mỗi trang là một file trong `trang/`, có đúng một `<section id="ten-trang" lang="vi">` khổ 1920 × 1080. Lấy trang cùng tên của kỳ trước làm mẫu rồi thay nội dung.
- Kiểu chữ và khung có sẵn trong `tai-san/trang-chieu.css`. Chữ nhỏ nhất 24px. Nội dung không xuống quá 952px; dòng nguồn nằm ở chân trang.
- Cột biểu đồ vẽ theo đúng tỷ lệ con số, trục bắt đầu từ 0.
- Ảnh để trong `tai-san/anh/`, chỉ dùng ảnh có sẵn trong kho hoặc do người phụ trách gửi, kèm ngày chụp. Đường dẫn viết `/tai-san/anh/ten.jpg`.
- Biểu tượng: `<x-icon name="Home" style="color:#0E7074;width:56px;height:56px"></x-icon>`, tên theo file trong `tai-san/bieu-tuong/`.
- Lời thuyết trình để trong `<aside>` cuối trang, không hiện trên web.
