# Phần đặt hàng chuẩn MONNA (từ 16/12/2026)

Trang mẫu: **Mẫu MONNA - kiểm tra skill** `6b225fb81df92bfc1419c051`.
Section cần copy sang trang mới: SECTION2 (ảnh + đồng hồ + tên/giá, dải chữ ✔️, thanh còn hàng),
SECTION6 (form FORM2), SECTION3 (khung Perhatian), SECTION4 (2 dòng tin cậy), SECTION56 (thanh ghim).

- `order-code-template.html`: code đang chạy trên trang mẫu (ID của trang mẫu). Không sửa tay;
  sinh code cho trang mới bằng `python3 tools/make_form_snippet.py config.json > out.html`.
- Lấy `ids` trên trang mới bằng `tools/detect_form_ids.js`. Mẫu config: `tools/standard-config.json`.
- Sheet (Lưu Data) không nằm trong code. Copy section form là giữ chuyển hướng sau khi gửi
  (https://www.lureher.website/thankyou). Sheet người dùng tự đặt bằng tay.

| Tab | Tên dữ liệu | Nội dung | Cột sheet |
|---|---|---|---|
| 1 | name | Nama (bắt buộc) | B |
| 2 | phone | No. telefon (bắt buộc) | C |
| 3 | note | Gói: `<n> <unit> <SP>\|<n> <unit>: RMxx + RM5 Shipping fee` / `+ Free shipping` (bắt buộc) | D |
| 4 | address | Alamat penghantaran, ô chữ (bắt buộc) | E |
| 5 | ô địa chỉ Malaysia | bang (bắt buộc), thành phố (bắt buộc), phường, Malaysia | F, G, H, I |
| 6 | note_1 | Màu (ẩn, chip chọn ghi vào) | J |
| 7 | Tên SP | Tên sản phẩm (ẩn, giá trị mặc định) | K |
| 8 | note_2 | Nota (không bắt buộc) | L |
| 9 | form_item1425 | Poskod (không bắt buộc) | M |

Không có ô ẩn để trống (kosong). Sau cột M là các cột tự động: N = URL trang, O–S = UTM (5 cột), T = IP, U = mã form.
Bố cục này lấy theo sheet Bút kẻ mắt (đơn 30 ngày gần nhất, Quang chọn ngày 16/12/2026). Sản phẩm có size: hỏi người dùng ghi vào cột nào.
