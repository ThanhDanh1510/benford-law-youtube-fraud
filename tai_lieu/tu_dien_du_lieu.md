# Từ điển dữ liệu

Các số và miền giá trị dưới đây thuộc lần chạy tham chiếu ([baseline.md](baseline.md)); cần đối chiếu lại khi chạy tích hợp hiện tại. Kiểu dữ liệu là kiểu pandas sau khi đọc tệp `.pkl`; lược đồ trước và sau làm sạch có trong [hop_dong.md](hop_dong.md).

## Bảng sạch `data/processed/bang_sach.pkl`

163.346 dòng, 14 cột. Mỗi dòng là một video trong một ngày có mặt trên trending của một nước (US 40.901; CA 40.881; DE 40.840; FR 40.724).

| Cột | Ý nghĩa | Kiểu | Đơn vị | Miền giá trị |
|---|---|---|---|---|
| `quoc_gia` | Nước của danh sách trending, lấy từ tên tệp CSV | `str` | | `US`, `CA`, `DE`, `FR` |
| `video_id` | Mã video YouTube | `str` | | 77.648 mã; 90.986 cặp (`quoc_gia`, `video_id`) |
| `trending_date` | Ngày video có mặt trên trending | `datetime64[us]` | ngày | 14/11/2017 đến 14/06/2018, 205 ngày |
| `channel_title` | Tên công khai của kênh đăng video | `str` | | 16.015 kênh |
| `category_id` | Mã danh mục YouTube | `Int64` | | 18 mã: 1, 2, 10, 15, 17, 19, 20, 22 đến 30, 43, 44 |
| `publish_time` | Thời điểm đăng video | `datetime64[us]` | giờ UTC | 23/07/2006 08:24:11 đến 14/06/2018 02:25:38 |
| `views` | Lượt xem tính đến ngày ghi nhận | `float64` | lượt | 223 đến 225.211.923; không NaN |
| `likes` | Lượt thích | `float64` | lượt | 0 đến 5.613.827; NaN ở 1.824 dòng có `ratings_disabled` |
| `dislikes` | Lượt không thích | `float64` | lượt | 0 đến 1.674.420; NaN ở 1.824 dòng có `ratings_disabled` |
| `comment_count` | Số bình luận | `float64` | bình luận | 0 đến 1.361.580; NaN ở 3.148 dòng có `comments_disabled` |
| `comments_disabled` | Video tắt bình luận | `bool` | | True ở 3.148 dòng |
| `ratings_disabled` | Video tắt thích và không thích | `bool` | | True ở 1.824 dòng |
| `video_error_or_removed` | Video lỗi hoặc đã bị gỡ tại thời điểm thu thập | `bool` | | True ở 86 dòng |
| `danh_muc` | Tên danh mục (tiếng Anh) tra từ JSON hoặc từ `ma_bo_sung` | `str` | | 18 tên; nhiều nhất Entertainment (48.506 dòng), ít nhất Trailers (3 dòng); nhãn `Khong xac dinh` khi không tra được (0 dòng) |

`likes`, `dislikes`, `comment_count` có giá trị 0 thật khi chức năng đang bật. Phép thử Benford chỉ dùng `views`.

## Cách đếm `thong_ke_lam_sach`

| Khoá | Đơn vị đếm | Cách đếm | Giá trị |
|---|---|---|---|
| `gia_tri_thieu` | ô | Trên bảng ghép đã bỏ trùng: số ô NaN ở `lam_sach.cot_khong_duoc_thieu`, cộng số ô bằng 0 ở cột bị tắt theo `lam_sach.so_khong_gia` | 6.796 |
| `ban_ghi_trung` | dòng | Số dòng bảng ghép trừ số dòng sau `drop_duplicates()` | 48 |
| `kieu_sai` | dòng | Trên bảng ghép đã bỏ trùng: số dòng có ít nhất một ô phải ép kiểu, gồm `trending_date` còn là chuỗi, hoặc ô ở `lam_sach.cot_so` khác NaN mà không đọc được thành số | 163.346 |
| `danh_muc_chuan_hoa` | dòng | Số dòng của bảng sạch có `danh_muc` khác giá trị ở bảng ghép (điền mã thiếu hoặc đổi tên) | 444 |

Mỗi dòng sai kiểu chỉ được đếm một lần. Trong bản tham chiếu, mọi dòng không trùng đều có ngày dạng chuỗi và không dòng nào bị loại vì hỏng.

## Bảng b1 và b2: độ lệch theo nhóm

`b1_do_lech_theo_nhom_ngay_dau.csv` dùng lượt xem ngày đầu, `b2_do_lech_theo_nhom_ngay_cuoi.csv` dùng lượt xem ngày cuối trên trending. Mỗi bảng 44 dòng, xếp giảm theo `ty_so_nhieu`.

| Cột | Ý nghĩa | Kiểu | Đơn vị | Miền b1 | Miền b2 |
|---|---|---|---|---|---|
| `quoc_gia` | Nước của nhóm | chuỗi | | 4 nước | 4 nước |
| `danh_muc` | Danh mục của nhóm | chuỗi | | 12 danh mục | 12 danh mục |
| `so_video` | Số video của nhóm có lượt xem từ 1 | nguyên | video | 318 đến 10.846 | 320 đến 10.844 |
| `mad_dau` | MAD chữ số đầu: trung bình trị tuyệt đối chênh lệch giữa tỷ lệ quan sát và tỷ lệ Benford của 9 chữ số | thực | tỷ lệ, không đơn vị | 0,003566 đến 0,052103 | 0,002974 đến 0,045759 |
| `mad_hai` | MAD chữ số thứ hai, chỉ xét lượt xem từ 10, trên 10 chữ số | thực | tỷ lệ | 0,001729 đến 0,016707 | 0,002059 đến 0,014852 |
| `muc_nigrini` | Nhãn Nigrini của `mad_dau`: `phu hop chat` dưới 0,006; `chap nhan duoc` dưới 0,012; `bien` dưới 0,015; `khong phu hop` từ 0,015 | chuỗi | | 4 nhãn | 4 nhãn |
| `pv95_nhieu` | Phân vị 95 của MAD mô phỏng ở cỡ mẫu `so_video` | thực | tỷ lệ | 0,003425 đến 0,019632 | 0,003401 đến 0,019702 |
| `ty_so_nhieu` | `mad_dau / pv95_nhieu`; lớn hơn 1 là lệch vượt nhiễu | thực | lần | 0,410338 đến 3,803852 | 0,308844 đến 3,422264 |

## Bảng b3: mức nhiễu theo cỡ mẫu

`b3_muc_nhieu_theo_co_mau.csv`, 7 dòng, một dòng cho mỗi giá trị trong `phan_tich.cac_n_bang_nhieu`.

| Cột | Ý nghĩa | Kiểu | Đơn vị | Miền giá trị |
|---|---|---|---|---|
| `n` | Số con số trong một mẫu mô phỏng | nguyên | số | 300, 500, 1000, 2000, 3000, 5000, 10000 |
| `trung_vi_mad` | Trung vị của 1000 MAD mô phỏng | thực | tỷ lệ | 0,002321 (n = 10000) đến 0,013104 (n = 300) |
| `pv95_mad` | Phân vị 95 của 1000 MAD mô phỏng | thực | tỷ lệ | 0,003559 (n = 10000) đến 0,019987 (n = 300) |

## Bảng b4: cấu trúc quốc gia

`b4_cau_truc_quoc_gia.csv`, 4 dòng theo thứ tự US, CA, DE, FR. Mọi cột trừ `so_ngay_trung_vi` tính trên bảng một dòng mỗi video (ngày đầu).

| Cột | Ý nghĩa | Kiểu | Đơn vị | Miền giá trị |
|---|---|---|---|---|
| `quoc_gia` | Nước | chuỗi | | US, CA, DE, FR |
| `so_video` | Số video khác nhau lên trending | nguyên | video | 6.351 (US) đến 30.581 (FR) |
| `so_ngay_trung_vi` | Trung vị số ngày (số dòng) một video có mặt trên trending, tính trên bảng sạch | thực | ngày | 1,0 (CA, DE, FR) và 6,0 (US) |
| `ty_le_len_trong_1_ngay` | Tỷ lệ video có ngày đầu lên trending cách ngày đăng (UTC) không quá 1 ngày, làm tròn 3 | thực | tỷ lệ 0 đến 1 | 0,45 (US) đến 0,899 (FR) |
| `so_kenh_quen` | Số kênh có từ `nguong_kenh_quen` = 20 video khác nhau trên trending của nước | nguyên | kênh | 43 (US) đến 316 (DE) |
| `ty_le_video_kenh_quen` | Tỷ lệ video thuộc các kênh quen, làm tròn 3 | thực | tỷ lệ 0 đến 1 | 0,235 (US) đến 0,492 (CA) |
| `ty_so_nhieu` | Tỷ số nhiễu của cả nước | thực | lần | 0,651058 (US) đến 5,662096 (DE) |
| `ty_so_bo_kenh_quen` | Tỷ số nhiễu sau khi bỏ video của kênh quen | thực | lần | 0,551257 (US) đến 4,973459 (DE) |

## Bảng b5: chữ số 1 theo tháng

`b5_chu_so_1_theo_thang.csv`, 8 dòng theo tham chiếu. Mỗi ô là phần trăm video có chữ số đầu là 1 trên số video có lượt xem hợp lệ từ 1 trở lên; không có lượt xem hợp lệ thì để NaN. Mức Benford của chữ số 1 khoảng 30,1%.

| Cột | Ý nghĩa | Kiểu | Đơn vị | Miền giá trị |
|---|---|---|---|---|
| `thang` | Tháng của ngày đầu lên trending, dạng `YYYY-MM` | chuỗi | tháng | 2017-11 đến 2018-06 |
| `US` | Phần trăm video của US trong tháng có chữ số đầu của lượt xem là 1 | thực | % | 23,49 đến 31,31 |
| `CA` | Như trên, cho CA | thực | % | 27,96 đến 32,62 |
| `DE` | Như trên, cho DE | thực | % | 25,24 đến 28,54 |
| `FR` | Như trên, cho FR | thực | % | 26,15 đến 29,29 |
