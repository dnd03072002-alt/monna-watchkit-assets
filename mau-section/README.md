# Cách dựng LadiPage chia section (bản thử cho skill mới, 21/12/2026)

Trang mẫu: "Mẫu chia section – Lọc than bể cá (skill mới)", id 6b2978c079b20ea152e063a8, nháp, chưa xuất bản.
Editor: https://app.ladipage.com/editor/6b2978c079b20ea152e063a8

## Thứ tự section trên trang
| # | Section | Loại | Nội dung |
|---|---|---|---|
| 1 | SECTION25 | Mã HTML (HTML_CODE13) | Hero |
| 2 | SECTION24 | Mã HTML (HTML_CODE12) | Vấn đề (Masalah) |
| 3 | SECTION23 | Mã HTML (HTML_CODE11) | Giải pháp (Penyelesaian) |
| 4 | SECTION22 | Mã HTML (HTML_CODE10) | Cách hoạt động + 3 bước |
| 5 | SECTION21 | Mã HTML (HTML_CODE9) | Chi tiết sản phẩm |
| 6 | SECTION19 | Mã HTML (HTML_CODE7) | Thông số |
| 7 | SECTION20 | Mã HTML (HTML_CODE8) | Feedback (đang là 4 ô chờ ảnh thật) |
| 8 | SECTION9 | cố định MONNA | Ảnh + đồng hồ (ẩn), tên, giá |
| 9 | SECTION10 | cố định MONNA | Form FORM2 (cột B–U) |
| 10 | SECTION11 | cố định MONNA | Khung Perhatian |
| 11 | SECTION12 | cố định MONNA | 2 dòng COD / Periksa |
| 12 | SECTION13 | cố định MONNA | Thanh ghim (dock) |
| 13 | SECTION8 | cố định MONNA | Chân trang |

## Quy trình đã chạy (dùng lại cho skill)
1. Viết nội dung từng section thành file riêng (body có chú thích `<!-- N. TÊN -->`), chạy `nguon/build_sections.py` -> `khoi/khoi-N-ten.html`.
   Mỗi khối tự chứa: CSS chung bó trong `.mnsec`, `<div id="mn-sN" class="mnsec">`, ảnh WebP base64 (720px, q70), JS tự đặt chiều cao phần tử + section và nút `data-mn-go` cuộn tới SECTION9/FORM2.
2. Đẩy khối lên repo (nhánh lp-mau-section, thư mục mau-section/), ghim theo SHA để tải bằng fetch trong editor.
3. Nhân bản trang có sẵn khối đặt hàng chuẩn (Landing Pages -> ... -> Nhân bản): không tốn lượt tạo trang. Trang này nhân bản từ "Lọc bể cá".
4. Trong editor: đo chiều cao từng khối bằng iframe ẩn rộng 420px (cộng 6 khối = 6057, khớp khối code cũ).
5. Chọn section có sẵn một phần tử Mã HTML (Layer -> SECTIONx), copy bằng keydown Cmd+C giả lập -> `localStorage.ELEMENT_COPY` có {SECTIONx, HTML_CODEy}.
   Code của phần tử nằm ở `ELEMENT_COPY.HTML_CODEy.element.g.ct`; chiều cao phần tử `aR.aw.as`, chiều cao section `SECTIONx.element.aR.aw.as`.
6. Với mỗi khối: sửa ELEMENT_COPY (ct + 2 chiều cao) rồi dispatch `ClipboardEvent('paste')` -> LadiPage tạo section mới với ID mới.
   LƯU Ý: mỗi lần dán đều chèn NGAY SAU section đang chọn lúc đầu (không phải section vừa dán). Muốn đúng thứ tự thì dán NGƯỢC (khối cuối trước, hero sau cùng).
7. Xoá section khối code cũ (chọn trong Layer, keydown Delete). Kiểm tra mã trang (Trước </body>) không trỏ tới section đã xoá.
8. Lưu (không xuất bản), tải lại editor, Xem trước: kiểm tra từng section có đúng `mn-sN`, ảnh tải hết, chiều cao khối = phần tử = section, form 16–404 thẳng lề nội dung.

## Kết quả kiểm tra sau khi tải lại (19:12 UTC)
- 7 khối đúng nội dung (mn-s1…mn-s7), 9/9 ảnh tải, chiều cao khớp: 875/680/1253/1291/1431/527/624.
- FORM2, BOX1, Perhatian, dòng COD, nút: L16 R404 (W388) bằng bảng thông số, ảnh, lưới feedback.
- Nút hero còn trỏ tới form. Không gửi đơn thử.

## Còn phải chỉnh tay / chờ quyết
- Feedback: trang mẫu MONNA gốc không có section feedback. Đang là khối Mã HTML với 4 ô chờ (chữ tiếng Việt để không lẫn với nội dung thật). Cần ảnh feedback thật; nếu Quang muốn tự thay ảnh trong editor thì làm section gốc LadiPage thay cho khối code.
- Khối đặt hàng (SECTION9–13) mang sẵn giá/tên lọc than từ trang gốc: sản phẩm mới phải đổi giá trị gói (FORM_ITEM2), ô Tên SP, chữ thẻ giá và mã trang (make_form_snippet.py) như skill cũ.
- Các khối lặp CSS chung (~17 KB/khối) để section nào cũng tự đứng được khi xoá/đổi chỗ.
