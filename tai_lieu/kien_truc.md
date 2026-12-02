# Kiến trúc

## Luồng dữ liệu

Dữ liệu chảy một chiều raw → interim → processed → ket_qua. Mỗi giai đoạn của `chay.py` là một phương thức `ChuongTrinh.giai_doan_*`, đọc tệp do giai đoạn trước ghi. Đường dẫn lấy từ mục `duong_dan` của `cau_hinh.yaml`, tính từ thư mục chứa tệp cấu hình.

| Giai đoạn | Đọc | Ghi (khoá `duong_dan`) | Lớp làm việc chính |
|---|---|---|---|
| `nap` | `data/raw/{QG}videos.csv`, `data/raw/{QG}_category_id.json` | `data/interim/bang_ghep.pkl` (`bang_ghep`) | `BoNapDuLieu`, `NguonCsvTrending`, `NguonJsonDanhMuc` |
| `lam-sach` | `bang_ghep.pkl` | `data/processed/bang_sach.pkl` (`bang_sach`), `data/interim/thong_ke_lam_sach.json` (`thong_ke_lam_sach`) | `BoLamSach`, `ThongKeLamSach` |
| `phan-tich` | `bang_sach.pkl` | `ket_qua/bang/b1..b5*.csv` (`bang`), `data/interim/ket_qua_phan_tich.json` (`ket_qua_phan_tich`), `ket_qua/tom_tat.json` (`tom_tat`) | `PhanTichBenford`, `MucNhieu`, `MoTaTrending` |
| `bieu-do` | `bang_sach.pkl` | `ket_qua/hinh/h1..h5*.png` (`hinh`), ghi lại `tom_tat.json` | `BoVeBieuDo` |

Mọi giai đoạn ghi nhật ký vào `ket_qua/nhat_ky.log` (khoá `nhat_ky`, ghi đè mỗi lần chạy). `tom_tat.json` được ghép từ hai tệp JSON trung gian, danh sách nguồn trong `data/raw` và danh sách tệp có sẵn trong `ket_qua/hinh`, `ket_qua/bang`, nên chạy riêng `bieu-do` sau `phan-tich` vẫn cho `tom_tat.json` đủ khoá. `data/external` chưa dùng. Lược đồ từng tệp có trong [hop_dong.md](hop_dong.md).

## Sơ đồ lớp

```mermaid
classDiagram
    class Exception
    class LoiDoAn
    class KhongTimThayTepError
    class ThieuCotError
    class DuLieuRongError
    class CauHinhError
    class ThamSoSaiError
    Exception <|-- LoiDoAn
    LoiDoAn <|-- KhongTimThayTepError
    LoiDoAn <|-- ThieuCotError
    LoiDoAn <|-- DuLieuRongError
    LoiDoAn <|-- CauHinhError
    LoiDoAn <|-- ThamSoSaiError

    class NguonDuLieu {
        <<abstract>>
        +duong_dan: Path
        +quoc_gia: str
        +doc() DataFrame*
        +mo_ta() dict
    }
    class NguonCsvTrending {
        +doc() DataFrame
    }
    class NguonJsonDanhMuc {
        +doc() DataFrame
    }
    NguonDuLieu <|-- NguonCsvTrending
    NguonDuLieu <|-- NguonJsonDanhMuc

    class KiemTraChuSo {
        <<abstract>>
        +cac_chu_so ndarray
        +ty_le_ky_vong Series
        +trich_mang(mang)* ndarray
        +trich(so) Series
        +ty_le_quan_sat(chu_so) Series
    }
    KiemTraChuSo <|-- ChuSoDau
    KiemTraChuSo <|-- ChuSoThuHai

    class CauHinh {
        +tu_tep(duong_dan)$ CauHinh
        +__getitem__(khoa) object
        +duong_dan(khoa) Path
    }
    class BoNapDuLieu {
        +tu_thu_muc(thu_muc, cau_hinh)$ BoNapDuLieu
        +nap() DataFrame
        +__len__() int
        +__iter__()
    }
    class BoLamSach {
        +lam_sach(df) DataFrame
    }
    class ThongKeLamSach {
        +thanh_tu_dien() dict
    }
    class MucNhieu {
        +mad_mo_phong(n) ndarray
        +phan_vi(n) float
    }
    class KetQuaNhom {
        +ty_so_nhieu float
        +__lt__(khac) bool
    }
    class PhanTichBenford {
        +tong_hop(df, theo, cach) DataFrame
        +tra_loi(df) dict
    }
    class MoTaTrending {
        +cau_truc_quoc_gia(df) DataFrame
        +chu_so_1_theo_thang(df) DataFrame
    }
    class BoVeBieuDo {
        +ve_tat_ca(df, thu_muc_ra) list
    }
    class ChuongTrinh {
        +chay(giai_doan)
    }

    BoNapDuLieu o-- "1..*" NguonDuLieu : nguon_csv, nguon_json
    BoLamSach o-- CauHinh
    ThongKeLamSach o-- CauHinh
    MucNhieu o-- KiemTraChuSo : kiem_tra
    PhanTichBenford o-- CauHinh
    PhanTichBenford o-- "2" KiemTraChuSo : chu_so_dau, chu_so_hai
    PhanTichBenford *-- MucNhieu : nhieu
    PhanTichBenford ..> KetQuaNhom : tạo và xếp hạng
    MoTaTrending o-- PhanTichBenford : phan_tich
    BoVeBieuDo o-- PhanTichBenford : phan_tich
    BoVeBieuDo o-- MoTaTrending : mo_ta
    ChuongTrinh o-- CauHinh : cau_hinh
    ChuongTrinh *-- PhanTichBenford : phan_tich
    ChuongTrinh *-- MoTaTrending : mo_ta
    ChuongTrinh ..> BoNapDuLieu
    ChuongTrinh ..> BoLamSach
    ChuongTrinh ..> ThongKeLamSach
    ChuongTrinh ..> BoVeBieuDo
```

Mũi tên rỗng là kế thừa, hình thoi rỗng là nhận đối tượng qua `__init__`, hình thoi đặc là lớp tự tạo đối tượng con trong `__init__`, nét đứt là tạo hoặc dùng trong một phương thức. Sáu hàm công khai là lớp vỏ: mỗi hàm tạo `CauHinh.tu_tep()` rồi tạo đối tượng lớp tương ứng và gọi một phương thức.

## Đáp ứng mục 5.1 của đề

| Yêu cầu | Đáp ứng | Chỗ dùng thật |
|---|---|---|
| Từ 4 lớp, mỗi lớp một trách nhiệm | 16 lớp nghiệp vụ và 6 lớp ngoại lệ | Bảng Danh sach lop trong [README](../README.md) |
| Lớp trừu tượng `abc.ABC`, `@abstractmethod`, từ 2 lớp con | `NguonDuLieu.doc()` có `NguonCsvTrending`, `NguonJsonDanhMuc`; `KiemTraChuSo` (`cac_chu_so`, `ty_le_ky_vong`, `trich_mang`) có `ChuSoDau`, `ChuSoThuHai` | `BoNapDuLieu.nap()` gọi `n.doc()` không cần biết loại tệp; `PhanTichBenford` và `MucNhieu` gọi `trich`, `ty_le_ky_vong` qua giao diện chung |
| Từ 2 phương thức đặc biệt dùng có mục đích | `CauHinh.__getitem__`; `KetQuaNhom.__lt__`; `BoNapDuLieu.__len__`, `__iter__`, `__repr__`; `ThongKeLamSach.__repr__` | `cau_hinh["phan_tich.so_lan_mo_phong"]` và mọi chỗ đọc tham số; `sorted(cac_ket_qua, reverse=True)` trong `PhanTichBenford.tong_hop`; `len(self)` trong nhật ký của `nap`; `for n in self` trong `mo_ta_nguon`; `%r` trong nhật ký giai đoạn `nap` và `lam-sach` của `ChuongTrinh` |
| Quan hệ chứa | `BoNapDuLieu` chứa các `NguonDuLieu`; `PhanTichBenford` chứa `KiemTraChuSo` và `MucNhieu`; `MoTaTrending` chứa `PhanTichBenford`; `BoVeBieuDo` chứa `PhanTichBenford` và `MoTaTrending`; `ChuongTrinh` chứa `CauHinh` | Xem sơ đồ |
| `@staticmethod` hoặc `@classmethod` | `CauHinh.tu_tep`, `BoNapDuLieu.tu_thu_muc` (classmethod); `CauHinh.tep_mac_dinh`, `KiemTraChuSo._so_mu`, `PhanTichBenford.tinh_mad`, `spearman`, `nhan_nhom` (staticmethod) | Hàm công khai và `main` tạo cấu hình bằng `CauHinh.tu_tep` |
| `@property` | `CauHinh.seed`, `quoc_gia`, `so_video_toi_thieu`; `KiemTraChuSo.cac_chu_so`, `ty_le_ky_vong`; `BoLamSach.cot_can_co`; bốn thuộc tính đếm của `ThongKeLamSach`; `KetQuaNhom.ty_so_nhieu` | `ThongKeLamSach.thanh_tu_dien` đọc bốn property bằng `getattr` |
| Ngoại lệ riêng kế thừa `Exception` | `LoiDoAn` và 5 lớp con | `main` bắt `LoiDoAn`, in `[loi] ...`, trả mã 1 |

Lưu ý khi tự code: `KetQuaNhom.__repr__`, `MucNhieu.__repr__`, `MucNhieu.__len__`, `NguonDuLieu.__repr__`, `KiemTraChuSo.__repr__` hiện không được gọi ở luồng chính. Không tính chúng vào yêu cầu "dùng thật"; nếu giữ, nên ghi chúng vào nhật ký ở một chỗ có ích (ví dụ khi `tong_hop` xong).

## Quyết định thiết kế

| Quyết định | Lý do |
|---|---|
| Mô phỏng nhiễu vector hoá theo khối | Mỗi cỡ mẫu n cần 1000 mẫu, mỗi mẫu n số; với DE gộp cả nước n = 29.627 là gần 30 triệu số. `MucNhieu._mad_mot_khoi` sinh ma trận (số mẫu, n), trích chữ số cho cả ma trận và đếm bằng một lần `np.bincount`, nhanh hơn vòng lặp Python nhiều bậc. Khối giới hạn ở `SO_SO_MOI_KHOI` = 2.000.000 số (khoảng 16 MB float64) để không cấp phát quá RAM |
| Bộ nhớ đệm theo n | Cùng một n xuất hiện nhiều lần: b1, b2, `tra_loi`, ba lần `tong_hop` trong `tra_loi` và năm hình. `MucNhieu` nhớ mảng MAD theo n và khởi tạo lại `default_rng(seed)` cho mỗi n, nên kết quả của một n không phụ thuộc thứ tự gọi. Nhờ vậy chạy riêng từng giai đoạn hay chạy `tat-ca` đều cho cùng con số |
| Spearman tự tính bằng thứ hạng | Spearman là hệ số Pearson của thứ hạng; `a.rank().corr(b.rank())` cho đúng giá trị, kể cả khi có hạng hoà. Thêm `scipy` vào `requirements.txt` chỉ để lấy một hệ số là thư viện thừa, và đề xếp kiểm định thống kê ngoài phạm vi nên không cần giá trị p |
| `matplotlib.figure.Figure` thay `pyplot` | `Figure` không giữ trạng thái toàn cục, không cần giao diện đồ hoạ và không có `show()`, nên chạy được trong `pytest` trên máy không màn hình và không rò bộ nhớ khi vẽ nhiều hình. Mỗi phương thức `ve_*` trả một `Figure`, chỉ `_luu` ghi tệp |
| Pickle cho tệp trung gian | Giữ nguyên kiểu cột giữa các giai đoạn (`datetime64`, `Int64`, `bool`, NaN). Ghi CSV sẽ mất kiểu, giai đoạn sau phải ép lại và có thể lệch. Pickle phụ thuộc phiên bản pandas, nên tệp trung gian chỉ dùng trong một môi trường và luôn sinh lại từ mã |
| Chọn dòng ngày đầu ở khâu phân tích | Bảng sạch giữ mọi ngày để `MoTaTrending` tính được số ngày trên trending; `PhanTichBenford.chon_mot_dong` chọn ngày đầu hoặc ngày cuối tuỳ tham số `cach`, nên b2 và Spearman dùng lại cùng mã |
