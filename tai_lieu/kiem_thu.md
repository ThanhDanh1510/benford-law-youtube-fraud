# Kiểm thử

Chạy `pytest -q` từ gốc kho (`pytest.ini` đặt `pythonpath = src`, `testpaths = tests`). Bản tham chiếu có 23 ca, qua hết trong khoảng 10 giây, không cần mạng và không cần `data/`. Trong code khung, mỗi ca mới có tên, docstring và `pytest.fail("chua viet kiem thu")`; người phụ trách thay bằng thân kiểm thử theo docstring.

## Danh sách ca

| # | Tên hàm | Tệp | Tình huống | Kỳ vọng | Loại |
|---|---|---|---|---|---|
| 1 | `test_nap_du_lieu_thu_muc_hai_nuoc` | `test_nap.py` | Nạp `du_lieu_mau/trending` (US và DE) | `quoc_gia` là {US, DE}; có `danh_muc`; không còn `title`; số dòng bằng tổng số dòng hai CSV (1.123) | thường |
| 2 | `test_nap_du_lieu_khoa_khong_khop_giu_dong` | `test_nap.py` | `mau_nho` có mã 29 và 99 không có trong JSON | Đủ 8 dòng; `danh_muc` là NaN ở các dòng mã 29, 99 | biên |
| 3 | `test_nap_du_lieu_thu_muc_khong_ton_tai` | `test_nap.py` | Thư mục không tồn tại | `KhongTimThayTepError` | biên |
| 4 | `test_nap_du_lieu_thieu_cot_bat_buoc` | `test_nap.py` | Chép `mau_nho` vào `tmp_path`, bỏ cột `views` | `ThieuCotError` | biên bắt buộc |
| 5 | `test_lam_sach_mau_nho` | `test_lam_sach.py` | Làm sạch `mau_nho` | 5 dòng; `trending_date` kiểu ngày; `likes`, `dislikes` của `a2` là NaN; `danh_muc` là {Entertainment, Music, Nonprofits & Activism, Khong xac dinh} | thường |
| 6 | `test_lam_sach_khong_sua_dau_vao` | `test_lam_sach.py` | Gọi `lam_sach` hai lần trên cùng bảng | Hai kết quả bằng nhau; bảng gốc không đổi | thường |
| 7 | `test_lam_sach_bang_rong` | `test_lam_sach.py` | `bang_nho.iloc[0:0]` | `DuLieuRongError` | biên bắt buộc |
| 8 | `test_lam_sach_thieu_cot_bat_buoc` | `test_lam_sach.py` | Bỏ cột `views` | `ThieuCotError` | biên bắt buộc |
| 9 | `test_lam_sach_cot_toan_gia_tri_thieu` | `test_lam_sach.py` | Gán `views = NaN` cho mọi dòng | `DuLieuRongError` | biên bắt buộc |
| 10 | `test_thong_ke_lam_sach_bat_bien` | `test_lam_sach.py` | So với số tính tay trên `mau_nho` | `{"gia_tri_thieu": 3, "ban_ghi_trung": 1, "kieu_sai": 7, "danh_muc_chuan_hoa": 2}` | bất biến |
| 11 | `test_thong_ke_lam_sach_bang_da_sach` | `test_lam_sach.py` | Làm sạch lần hai trên bảng đã sạch | `ban_ghi_trung`, `kieu_sai`, `danh_muc_chuan_hoa` đều bằng 0 | biên |
| 12 | `test_chu_so_dau_bo_so_nho_hon_mot` | `test_phan_tich.py` | `ChuSoDau().trich([0, 7, 1234, 98765])` | `[7, 1, 9]`, số 0 bị bỏ | biên |
| 13 | `test_chu_so_thu_hai_bo_so_nho_hon_muoi` | `test_phan_tich.py` | `ChuSoThuHai().trich([5, 12, 1234, 1000])` | `[2, 2, 0]`, số 5 bị bỏ | biên |
| 14 | `test_ty_le_ky_vong_tong_bang_mot` | `test_phan_tich.py` | Tỷ lệ Benford kỳ vọng | Tổng bằng 1; P(1) = 0,30103; P2(0) = 0,11968 (sai số 1e-5) | thường |
| 15 | `test_tong_hop_theo_quoc_gia` | `test_phan_tich.py` | `tong_hop(bang_sach, ["quoc_gia"])` | Hai dòng US, DE; `ty_so_nhieu` giảm dần và dương | thường |
| 16 | `test_tong_hop_thieu_cot_theo` | `test_phan_tich.py` | `theo` chứa cột không tồn tại | `ThieuCotError` | biên bắt buộc |
| 17 | `test_tong_hop_nhom_nho_bi_loai` | `test_phan_tich.py` | 50 dòng đầu, mọi nhóm dưới 300 video | Bảng rỗng nhưng có cột `ty_so_nhieu` | biên |
| 18 | `test_tra_loi_cau_hoi_du_khoa` | `test_phan_tich.py` | Trả lời câu hỏi trên mẫu `trending` | Từ 3 khoá; `ty_so_lech_nhat` không nhỏ hơn `ty_so_khop_nhat`; `so_nhom` = 2 | thường |
| 19 | `test_tra_loi_cau_hoi_bang_rong` | `test_phan_tich.py` | Bảng rỗng | `DuLieuRongError` | biên bắt buộc |
| 20 | `test_tra_loi_cau_hoi_tai_lap` | `test_phan_tich.py` | Gọi hai lần | Hai từ điển bằng nhau từng số (seed cố định) | thường |
| 21 | `test_ve_bieu_do_nam_tep_png` | `test_bieu_do.py` | Vẽ vào `tmp_path / "hinh"` | 5 tệp `.png` khác rỗng; thư mục chỉ chứa đúng 5 tệp đó | thường |
| 22 | `test_ve_bieu_do_bang_rong` | `test_bieu_do.py` | Bảng rỗng | `DuLieuRongError`; `tmp_path` vẫn trống | biên bắt buộc |
| 23 | `test_ve_bieu_do_thieu_cot` | `test_bieu_do.py` | Bỏ cột `views` | `ThieuCotError` | biên bắt buộc |

Số ca theo hàm công khai: `nap_du_lieu` 4, `lam_sach` 5, `thong_ke_lam_sach` 2, `tong_hop` 3, `tra_loi_cau_hoi` 3, `ve_bieu_do` 3, cộng 3 ca cho `ChuSoDau` và `ChuSoThuHai`. Mỗi hàm có ít nhất một ca thường và một ca biên như mục 5.5 của đề.

## Ba ca biên bắt buộc

| Ca biên | Ngoại lệ | Ca kiểm |
|---|---|---|
| Bảng rỗng | `DuLieuRongError` | 7, 19, 22 |
| Bảng thiếu một cột bắt buộc | `ThieuCotError` | 4, 8, 16, 23 |
| Cột toàn giá trị thiếu | `DuLieuRongError` | 9 |

Mọi ca biên dùng `pytest.raises` với đúng lớp ngoại lệ, không dùng `Exception` chung.

## Kiểm thử bất biến trên `mau_nho`

`tests/du_lieu_mau/mau_nho/USvideos.csv` có 8 dòng; `US_category_id.json` chỉ có mã 24 (Entertainment) và 10 (Music).

| Dòng | `video_id` | `trending_date` | `category_id` | `views` | Điểm đặc biệt | Kết cục |
|---|---|---|---|---|---|---|
| 1 | a1 | 17.14.11 | 24 | 1200 | | giữ |
| 2 | a1 | 17.15.11 | 24 | 2500 | cùng video, ngày khác | giữ |
| 3 | a2 | 17.14.11 | 10 | 34000 | `ratings_disabled` True, `likes` 0, `dislikes` 0 | giữ, 2 ô thành NaN |
| 4 | a3 | 17.14.11 | 29 | 560 | `comments_disabled` True, `comment_count` 0; mã 29 thiếu trong JSON | giữ, 1 ô thành NaN, danh mục điền Nonprofits & Activism |
| 5 | a4 | 17.16.11 | 99 | 78 | mã 99 không có ở đâu | giữ, danh mục `Khong xac dinh` |
| 6 | a5 | 17.32.13 | 24 | 910 | ngày 32 tháng 13 không hợp lệ | bị loại khi bỏ dòng hỏng |
| 7 | a6 | 17.16.11 | 24 | abc | lượt xem không phải số | bị loại khi bỏ dòng hỏng |
| 8 | a2 | 17.14.11 | 10 | 34000 | trùng hoàn toàn dòng 3 | bị bỏ ở bước bỏ trùng |

Tính tay:

- `ban_ghi_trung` = 8 dòng trừ 7 dòng không trùng = 1.
- `gia_tri_thieu` = 0 ô NaN ở 4 cột bắt buộc (chữ `abc` chưa phải NaN trước khi ép kiểu) + 2 ô của dòng 3 + 1 ô của dòng 4 = 3.
- `kieu_sai` = 7, vì cả 7 dòng không trùng đều có `trending_date` dạng chuỗi; dòng 7 còn sai kiểu ở `views` nhưng chỉ đếm một lần.
- `danh_muc_chuan_hoa` = 2: trong 5 dòng còn lại, dòng 4 và dòng 5 có `danh_muc` khác bảng ghép (NaN thành tên).
- Còn 5 dòng sạch: dòng 1 đến 5.

Ca 11 kiểm điều ngược lại: chạy `lam_sach` lần hai trên 5 dòng sạch thì không còn dòng trùng, không còn ô phải ép kiểu, không còn danh mục phải sửa. Trên bản tham chiếu, `gia_tri_thieu` ở lần hai cũng bằng 0 (số 0 giả đã thành NaN, cột bắt buộc không còn NaN), dù ca này không kiểm khoá đó.

## Dữ liệu mẫu `tests/du_lieu_mau/`

| Thư mục | Tệp | Nội dung | Dùng ở |
|---|---|---|---|
| `mau_nho/` | `USvideos.csv` (806 byte), `US_category_id.json` | 8 dòng tự soạn, đủ 16 cột của Kaggle, cột văn bản để trống; JSON 2 danh mục | `test_nap.py`, `test_lam_sach.py` |
| `trending/` | `USvideos.csv` (70 KB), `DEvideos.csv` (50 KB), `US_category_id.json`, `DE_category_id.json` | Trích từ dữ liệu thật: US 653 dòng, 362 video, từ 14/11 đến 11/12/2017; DE 470 dòng, 366 video, từ 14/11 đến 22/11/2017, có 6 dòng mã 29. Mỗi nước 2 dòng trùng. Sau làm sạch, mỗi nước có đúng một nhóm đủ 300 video: Entertainment, 330 video | `test_nap.py`, `test_phan_tich.py`, `test_bieu_do.py` |

Mỗi tệp dưới 100 KB theo yêu cầu của đề. Fixture `bang_nho` (phạm vi hàm) nạp `mau_nho`; fixture `bang_sach` (phạm vi mô-đun) nạp và làm sạch `trending` một lần cho cả tệp kiểm thử. Khi viết kiểm thử trước khi có code của người khác, xem cách làm trong [chia_viec.md](chia_viec.md).
