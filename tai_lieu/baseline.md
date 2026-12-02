# Số liệu tham chiếu

Các con số dưới đây lấy từ một lần chạy `python chay.py --giai-doan tat-ca` của bản đầy đủ, cùng `cau_hinh.yaml` và cùng dữ liệu thô với kho này. Khi tự code xong một giai đoạn, chạy lại giai đoạn đó và so với bảng tương ứng. Số phải trùng tuyệt đối, trừ thời gian chạy.

## Phạm vi đã chốt

| Mục | Giá trị | Khoá trong `cau_hinh.yaml` |
|---|---|---|
| Câu hỏi | Danh mục nào mất dấu vân tay Benford của lượt xem rõ nhất sau khi trừ nhiễu lấy mẫu, lệch gấp bao nhiêu lần nhóm khớp nhất, ngưỡng Nigrini sai bao nhiêu nhóm | `cau_hoi` |
| Quốc gia | US, CA, DE, FR | `nguon.quoc_gia` |
| Nguồn | Kaggle `datasnaek/youtube-new`, CC0-1.0; 4 CSV và 4 JSON | `nguon.mau_tep_csv`, `nguon.mau_tep_json` |
| Cột phân tích | `views`, lấy dòng ngày đầu lên trending của mỗi (`quoc_gia`, `video_id`) | `phan_tich.cot_so`, `phan_tich.khoa_video` |
| Nhóm | (`quoc_gia`, `danh_muc`), từ 300 video | `phan_tich.nhom_theo`, `phan_tich.so_video_toi_thieu` |
| Ngưỡng Nigrini | 0.006; 0.012; 0.015 (đếm sai theo mốc 0.012) | `phan_tich.nguong_nigrini` |
| Mức nhiễu | phân vị 0.95 của 1000 MAD mô phỏng, mỗi số là 10^U(2, 8) | `phan_tich.so_lan_mo_phong`, `phan_vi_nhieu`, `khoang_log10_mo_phong` |
| Seed | 2018 | `seed` |

## Số dòng qua từng giai đoạn

Lấy từ `ket_qua/nhat_ky.log`.

| Giai đoạn | Bước | Số liệu |
|---|---|---|
| nap | Đọc CSV (13 cột sau khi bỏ cột văn bản và thêm `quoc_gia`) | CA 40.881; DE 40.840; FR 40.724; US 40.949 |
| nap | Đọc JSON | CA 31; DE 31; FR 31; US 32 danh mục |
| nap | Khoá không khớp (cảnh báo) | DE mã 29: 256 dòng; FR mã 29: 114; CA mã 29: 74 |
| nap | Ghép 8 nguồn | 163.394 dòng vào, 163.394 dòng ra, 444 dòng không khớp, 14 cột |
| lam-sach | Bỏ bản ghi trùng | 163.394 vào, 163.346 ra |
| lam-sach | Chuẩn hoá danh mục | 444 dòng thiếu danh mục, 444 dòng điền từ mã bổ sung |
| lam-sach | Bỏ dòng hỏng | 0 dòng thiếu giá trị bắt buộc, 0 dòng có số âm |
| phan-tich | Một dòng mỗi video | 90.986 video; 44 nhóm đủ 300 video (cả ngày đầu và ngày cuối) |
| phan-tich | Ghi bảng | b1 44 dòng; b2 44; b3 7; b4 4; b5 8 |
| bieu-do | Ghi hình | 5 hình |

## Thống kê làm sạch

| Khoá | Giá trị |
|---|---|
| `so_dong_tho` | 163394 |
| `so_dong_sach` | 163346 |
| `gia_tri_thieu` | 6796 (likes 1824, dislikes 1824, comment_count 3148) |
| `ban_ghi_trung` | 48 |
| `kieu_sai` | 163346 |
| `danh_muc_chuan_hoa` | 444 |

## Khoá `ket_qua`

| Khoá | Giá trị |
|---|---|
| `nhom_lech_nhat` | `Science & Technology (DE)` |
| `ty_so_lech_nhat` | `3.8` |
| `mad_lech_nhat` | `0.0521` |
| `so_video_nhom_lech_nhat` | `647` |
| `nhom_khop_nhat` | `Howto & Style (US)` |
| `ty_so_khop_nhat` | `0.41` |
| `ty_so_lech_tren_khop` | `9.3` |
| `so_nhom` | `44` |
| `so_nhom_vuot_nhieu` | `24` |
| `so_bao_dong_gia_nigrini` | `5` |
| `so_bo_sot_nigrini` | `8` |
| `ty_so_nhieu_cap_ngoai` | `{"DE": 5.66, "FR": 2.47, "CA": 0.91, "US": 0.65}` |
| `spearman_ngay_dau_cuoi` | `0.83` |

## Bảng b4: cấu trúc quốc gia

| quoc_gia | so_video | so_ngay_trung_vi | ty_le_len_trong_1_ngay | so_kenh_quen | ty_le_video_kenh_quen | ty_so_nhieu | ty_so_bo_kenh_quen |
|---|---|---|---|---|---|---|---|
| US | 6351 | 6.0 | 0.45 | 43 | 0.235 | 0.651058 | 0.551257 |
| CA | 24427 | 1.0 | 0.869 | 267 | 0.492 | 0.910988 | 0.764977 |
| DE | 29627 | 1.0 | 0.875 | 316 | 0.45 | 5.662096 | 4.973459 |
| FR | 30581 | 1.0 | 0.899 | 299 | 0.413 | 2.466612 | 2.873137 |

## Bảng b1: năm nhóm lệch nhất và ba nhóm khớp nhất

| Thứ hạng | quoc_gia | danh_muc | so_video | mad_dau | muc_nigrini | pv95_nhieu | ty_so_nhieu |
|---|---|---|---|---|---|---|---|
| 1 | DE | Science & Technology | 647 | 0.052103 | khong phu hop | 0.013697 | 3.803852 |
| 2 | DE | Autos & Vehicles | 674 | 0.047669 | khong phu hop | 0.013686 | 3.483061 |
| 3 | DE | Entertainment | 10846 | 0.010877 | chap nhan duoc | 0.003425 | 3.176068 |
| 4 | DE | Education | 662 | 0.040654 | khong phu hop | 0.013089 | 3.105951 |
| 5 | CA | News & Politics | 2941 | 0.017538 | khong phu hop | 0.006265 | 2.799216 |
| 42 | US | Science & Technology | 380 | 0.009299 | chap nhan duoc | 0.017928 | 0.518691 |
| 43 | CA | Music | 1564 | 0.003847 | phu hop chat | 0.008764 | 0.43901 |
| 44 | US | Howto & Style | 595 | 0.005992 | phu hop chat | 0.014602 | 0.410338 |

## Thời gian chạy

Mốc lấy từ `nhat_ky.log`; tổng ghi trong `tom_tat.json` là `thoi_gian_chay_giay` = 140.0. Các lần đo khác trên cùng máy cho khoảng 2 phút 12 giây.

| Giai đoạn | Thời gian | Ghi chú |
|---|---|---|
| nap | khoảng 2,5 giây | |
| lam-sach | khoảng 2 giây | |
| phan-tich | khoảng 111 giây | phần lớn là mô phỏng nhiễu ở lần đầu gặp mỗi cỡ mẫu n |
| bieu-do | khoảng 24 giây | |
| `pytest -q` | khoảng 10 giây | 23 ca qua hết |

## Tệp đầu ra

| Thư mục | Tệp |
|---|---|
| `data/interim/` | `bang_ghep.pkl`, `thong_ke_lam_sach.json`, `ket_qua_phan_tich.json` |
| `data/processed/` | `bang_sach.pkl` |
| `ket_qua/bang/` | `b1_do_lech_theo_nhom_ngay_dau.csv`, `b2_do_lech_theo_nhom_ngay_cuoi.csv`, `b3_muc_nhieu_theo_co_mau.csv`, `b4_cau_truc_quoc_gia.csv`, `b5_chu_so_1_theo_thang.csv` |
| `ket_qua/hinh/` | `h1_chu_so_dau_tong_the.png`, `h2_chu_so_1_theo_thang.png`, `h3_bay_nhieu_lay_mau.png`, `h4_ty_so_nhieu_quoc_gia_danh_muc.png`, `h5_ngay_dau_ngay_cuoi.png` |
| `ket_qua/` | `tom_tat.json`, `nhat_ky.log` |

Chạy hai lần liên tiếp cho bảng CSV và hình PNG giống nhau từng byte; `tom_tat.json` chỉ khác ở `thoi_gian_chay_giay`. Mã băm của `data/raw` không đổi sau khi chạy.

## Độ nhạy theo số lần mô phỏng

Kết quả phụ thuộc `so_lan_mo_phong`. Với 200 lần, phân vị 95 của nhiễu dao động đủ để nhóm lệch nhất đổi qua lại giữa Science & Technology và Autos & Vehicles của DE tuỳ seed (hai nhóm có cỡ mẫu gần nhau, 647 và 674, và tỷ số 3,80 với 3,48 chỉ cách nhau khoảng 9%). Với 1000 lần, nhóm lệch nhất ổn định là Science & Technology (DE). Không giảm `so_lan_mo_phong` để chạy nhanh hơn khi đối chiếu; nếu cần chạy nhanh lúc phát triển, dùng dữ liệu mẫu trong `tests/du_lieu_mau/`.

## Cách đối chiếu

1. Chạy `python chay.py --giai-doan <giai đoạn>` rồi xem `ket_qua/nhat_ky.log`: số dòng vào, ra, bị loại phải khớp bảng "Số dòng qua từng giai đoạn".
2. Sau `lam-sach`, mở `data/interim/thong_ke_lam_sach.json` và so với bảng thống kê làm sạch.
3. Sau `phan-tich`, so `data/interim/ket_qua_phan_tich.json` với bảng khoá `ket_qua`, rồi so `ket_qua/bang/b1...csv` và `b4...csv` với hai bảng trên (CSV làm tròn 6 chữ số thập phân).
4. Lệch ở giai đoạn nào thì sửa giai đoạn đó trước; các giai đoạn sau đọc tệp trung gian nên sẽ lệch theo.
