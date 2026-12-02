# Chia việc

Mỗi hàm trong code khung có thẻ `# TODO(TVx)` chỉ người viết thân hàm. Tìm phần của mình bằng `grep -rn "TODO(TV1)" src chay.py tests`. Chữ ký, docstring và tên ca kiểm thử đã cố định theo [hop_dong.md](hop_dong.md); không đổi khi chưa báo cả nhóm.

## Phân công

| Thành viên | Code | Kiểm thử | Tài liệu và sản phẩm khác |
|---|---|---|---|
| TV1 | `cau_hinh.py` (`CauHinh`); `nap.py` (`NguonCsvTrending`, `NguonJsonDanhMuc`, `BoNapDuLieu`, `nap_du_lieu`); trong `lop_co_so.py`: 6 lớp ngoại lệ, `kiem_tra_cot`, `kiem_tra_khong_rong`, `NguonDuLieu`; `chay.py` (`ChuongTrinh`, `main`) | `tests/test_nap.py` (4 ca) | `cau_hinh.yaml`, `requirements.txt`, `data/raw/CACH_LAY_DU_LIEU.md` |
| TV2 | `lam_sach.py` (`BoLamSach`, `ThongKeLamSach`, `lam_sach`, `thong_ke_lam_sach`); trong `phan_tich.py`: `MoTaTrending` | `tests/test_lam_sach.py` (7 ca) | `notebooks/1.0-khao-sat-ban-dau.ipynb`, `tai_lieu/tu_dien_du_lieu.md`, mục Quyet dinh lam sach du lieu của README |
| TV3 | trong `lop_co_so.py`: `KiemTraChuSo`, `ChuSoDau`, `ChuSoThuHai`; `phan_tich.py` (`MucNhieu`, `KetQuaNhom`, `PhanTichBenford`, `tong_hop`, `tra_loi_cau_hoi`) | `tests/test_phan_tich.py` (9 ca) | Không có tài liệu riêng; trình bày slide trang 2, 6, 10 |
| TV4 | `bieu_do.py` (`BoVeBieuDo`, `ve_bieu_do`) | `tests/test_bieu_do.py` (3 ca) | `tai_lieu/BAO_CAO.pdf`, `tai_lieu/SLIDE.pdf`, mục Ket qua chinh của README, diễn giải 5 hình |

## Thứ tự phụ thuộc

```mermaid
flowchart LR
    A[TV1: ngoại lệ, kiem_tra_cot, CauHinh] --> B[TV1: NguonDuLieu, hai nguồn, BoNapDuLieu]
    A --> C[TV3: KiemTraChuSo, ChuSoDau, ChuSoThuHai]
    B --> D[TV2: BoLamSach, ThongKeLamSach]
    C --> E[TV3: MucNhieu, KetQuaNhom, PhanTichBenford]
    D --> E
    E --> F[TV2: MoTaTrending]
    E --> G[TV4: BoVeBieuDo]
    F --> G
    B --> H[TV1: ChuongTrinh, main]
    D --> H
    G --> H
```

Ngoại lệ, `kiem_tra_cot`, `kiem_tra_khong_rong` và `CauHinh` của TV1 cần xong trong 2 đến 3 ngày đầu tuần 12, vì mọi lớp khác dùng chúng. TV3 làm `KiemTraChuSo` và hai lớp con trước `PhanTichBenford`. `MoTaTrending` của TV2 gọi `chon_mot_dong`, `ty_so_nhieu`, `chu_so_dau` của `PhanTichBenford`. `BoVeBieuDo` của TV4 cần cả `PhanTichBenford` (`tong_hop`, `nhieu`, `nguong`) và `MoTaTrending` (`cac_quoc_gia`, `chu_so_1_theo_thang`).

Cách làm song song khi phần của người khác chưa xong:

- Viết kiểm thử trước, đúng theo docstring của ca có sẵn. Ca sẽ đỏ cho tới khi code xong, nhưng kỳ vọng đã chốt.
- TV2 tự dựng bảng ghép nhỏ bằng `pd.read_csv` trên `tests/du_lieu_mau/mau_nho/USvideos.csv`, thêm cột `quoc_gia` và `danh_muc` bằng tay, để viết `BoLamSach` trước khi có `nap_du_lieu`.
- TV3 thử `ChuSoDau`, `MucNhieu` trên số sinh bằng `10 ** rng.uniform(2, 8, n)`, không cần dữ liệu; thử `tong_hop` trên một DataFrame tự tạo có đủ `quoc_gia`, `video_id`, `trending_date`, `danh_muc`, `views`.
- TV4 tạo bảng b1 giả có đúng các cột trong [hop_dong.md](hop_dong.md) để vẽ `h3`, `h4`, `h5` trước khi `tong_hop` chạy được.
- Khi `nap_du_lieu` và `lam_sach` chạy được, mỗi người tự sinh `bang_ghep.pkl` và `bang_sach.pkl` trên máy mình (`data/` không vào Git).

## Lịch theo tuần

Số trong ngoặc là số commit dự kiến. Hạn nộp là một tuần trước ngày bảo vệ, nên commit tuần 15 không được tính; tổng mỗi người từ 11 đến 12 commit.

| Tuần | Mốc của đề | TV1 | TV2 | TV3 | TV4 |
|---|---|---|---|---|---|
| 12 | Kho đủ cấu trúc, `data/raw` có dữ liệu, `nap_du_lieu` đọc được mọi nguồn | Ngoại lệ và hàm kiểm tra; `CauHinh`; hai lớp nguồn; `BoNapDuLieu`, `nap_du_lieu`; 4 ca `test_nap` (5) | Notebook khảo sát khuyết tật; viết trước 7 ca `test_lam_sach`; khung `tu_dien_du_lieu.md` (3) | `KiemTraChuSo`, `ChuSoDau`, `ChuSoThuHai`; 3 ca chữ số; `MucNhieu` (4) | Thử `ve_bay_nhieu`, `ve_ban_do_nhiet` trên b1 giả; dàn ý báo cáo và slide (4) |
| 13 | Làm sạch chạy được, có kiểm thử, `tu_dien_du_lieu.md` đủ cột | `ChuongTrinh` giai đoạn `nap`, `lam-sach`; `cai_nhat_ky`, `main`, mã thoát (4) | `BoLamSach` từng bước; `ThongKeLamSach`; ca bất biến; từ điển dữ liệu (5) | `KetQuaNhom`; `chon_mot_dong`, `danh_gia_nhom`, `tong_hop`; 3 ca `tong_hop` (4) | `ve_chu_so_tong_the`, `ve_dau_cuoi`; 3 ca `test_bieu_do` viết trước (3) |
| 14 | Phân tích và biểu đồ chạy được, `tat-ca` sinh đủ `ket_qua/`, README hoàn chỉnh | Giai đoạn `phan-tich`, `bieu-do`, `ghi_tom_tat`; chạy `tat-ca` trên môi trường ảo mới (3) | `MoTaTrending`; mục Quyet dinh lam sach du lieu (3) | `tra_loi`, `spearman`, `nhan_nhom`, `bang_nhieu_nen`; 3 ca `tra_loi_cau_hoi` (3) | `ve_chu_so_1_theo_thang`, `ve_tat_ca`, `ve_bieu_do`; mục Ket qua chinh; BAO_CAO.pdf, SLIDE.pdf (4) |
| 15 | Bảo vệ | Tập thuyết trình và vấn đáp, không commit | | | |

Đề yêu cầu commit rải đều 4 tuần kể từ khi dùng Git ở tuần 11; nếu kho đã tạo ở tuần 11, mỗi người nên có 1 đến 2 commit ngay tuần đó (khung thư mục, `cau_hinh.yaml`, notebook). Cuối tuần 14, cả nhóm chạy `tat-ca` trên một môi trường ảo mới và đối chiếu với [baseline.md](baseline.md).

## Trình bày slide

`SLIDE.pdf` 11 trang theo mục 6.3 của đề, khoảng 55 giây mỗi trang. Trang bìa ghi rõ ai trình bày trang nào.

| Trang | Nội dung | Người trình bày |
|---|---|---|
| 1 | Bìa: tên đề tài, mã lớp, nhóm, họ tên, MSSV, phân trang trình bày | TV1 |
| 2 | Câu hỏi phân tích, nguyên một câu | TV3 |
| 3 | Dữ liệu: nguồn, 163.394 dòng, 14 cột, 14/11/2017 đến 14/06/2018, vài dòng thô | TV1 |
| 4 | Bốn khuyết tật với số trước và sau (6.796; 48; 163.346; 444) | TV2 |
| 5 | Sơ đồ lớp, một hình cả trang | TV1 |
| 6 | Chỗ dùng kế thừa (`NguonDuLieu`, `KiemTraChuSo`) và quan hệ chứa, kèm lý do | TV3 |
| 7 | Hình h4: Science & Technology (DE) lệch 3,8 lần mức nhiễu, 24 trên 44 nhóm vượt nhiễu | TV4 |
| 8 | Hình h3: ngưỡng Nigrini sai 13 trên 44 nhóm (5 báo động giả, 8 bỏ sót) | TV4 |
| 9 | Hình h2: tỷ lệ chữ số 1 của DE dưới 30,1% cả 8 tháng | TV2 |
| 10 | Trả lời câu hỏi bằng các số trong `tom_tat.json` | TV3 |
| 11 | Giới hạn: lệch Benford không chứng minh gian lận; bỏ kênh quen chỉ hạ DE từ 5,66 xuống 4,97; các nhóm US đều nhỏ | TV4 |

## Chuẩn bị vấn đáp

| Thành viên | Câu hỏi có thể gặp | Yêu cầu sửa tại chỗ có thể gặp |
|---|---|---|
| TV1 | Vì sao `NguonDuLieu` là lớp trừu tượng, thêm nguồn Excel thì sửa những đâu? Vì sao ghép trái với `validate="many_to_one"` và khoá phải có `quoc_gia`? Vì sao `main` bắt `LoiDoAn` tách với `Exception`, mã thoát 2 từ đâu ra? | Thêm điều kiện trong `CauHinh._kiem_tra` (ví dụ `so_lan_mo_phong` phải từ 100), viết ca kiểm thử cho `CauHinhError` |
| TV2 | Vì sao số 0 ở `likes` khi `ratings_disabled` là giá trị thiếu? Làm sao `lam_sach` không sửa `df`, bỏ `copy()` thì hỏng ở đâu? Vì sao `kieu_sai` bằng đúng 163.346? | Thêm quy tắc vào `lam_sach.danh_muc.doi_ten` hoặc bỏ dòng có `video_error_or_removed`, rồi cập nhật ca bất biến và số trong README |
| TV3 | Tỷ số nhiễu tính thế nào, vì sao ngưỡng Nigrini cố định sai ở nhóm nhỏ và nhóm lớn? Vì sao khởi tạo lại seed cho mỗi n? Vì sao lấy lượt xem ngày đầu? | Thêm lớp con `KiemTraChuSo` mới (ví dụ hai chữ số đầu, 10 đến 99) hoặc đổi `phan_vi_nhieu` thành 0.99 và giải thích số nhóm vượt nhiễu thay đổi |
| TV4 | Vì sao dùng `Figure` thay `pyplot`? Trục tung h2 không bắt đầu từ 0 thì ghi rõ ở đâu? Điểm nằm trên ngưỡng Nigrini ở h3 vì sao vẫn là nhiễu? | Thêm đường tham chiếu tỷ số bằng 1 vào h5, hoặc đưa `vmax` của bản đồ nhiệt h4 vào `cau_hinh.yaml` |

Mỗi người phải giải thích được từng dòng mình đứng tên; thành viên không giải thích được thì phần đó không được tính.

## Kiểm trước khi nộp

Rút gọn từ phụ lục A của đề, kiểm trên môi trường ảo mới.

- [ ] Cây thư mục đúng mục 4; README có đúng 8 tiêu đề cấp hai; `PHAN_CONG.md` một bảng 4 cột, số commit khớp `git shortlog -sn main`
- [ ] `tai_lieu/` có `BAO_CAO.pdf`, `SLIDE.pdf`, `tu_dien_du_lieu.md`; `.gitignore` loại `data/`, `.venv/`, `__pycache__/`, `ket_qua/`; kho dưới 50 MB
- [ ] Bảng Danh sach lop khớp tên lớp trong mã; mọi lớp và phương thức công khai có docstring đủ khuôn và chú thích kiểu
- [ ] Không còn `print` dò lỗi, hàm không ai gọi, `import` thừa, đường dẫn tuyệt đối, thẻ `TODO`, `pytest.fail`
- [ ] `pip install -r requirements.txt` không lỗi; `pytest -q` qua hết 23 ca không cần `data/`
- [ ] `python chay.py --giai-doan tat-ca` thoát mã 0, dưới 5 phút; chạy lần hai ra bảng và hình giống hệt
- [ ] Xoá `data/interim`, `data/processed`, `ket_qua` rồi chạy lại: tạo đủ tệp; `data/raw` không đổi mã băm
- [ ] `tom_tat.json` đủ khoá mục 5.4; `nhat_ky.log` có số dòng vào, ra, bị loại; số khớp [baseline.md](baseline.md)
- [ ] Số trong `tom_tat.json`, `BAO_CAO.pdf`, `SLIDE.pdf`, README trùng nhau; mọi hình có nhãn trục, đơn vị, chú giải
- [ ] Tệp nén `MTH10605_<ma lop>_Nhom00.zip` gồm kho kèm `.git`, `data/raw/CACH_LAY_DU_LIEU.md`, `ket_qua/` lần chạy cuối, `DUONG_DAN_KHO.txt`
