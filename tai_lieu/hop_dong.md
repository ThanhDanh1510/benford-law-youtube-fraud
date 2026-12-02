# Hợp đồng giao diện

Mọi chữ ký dưới đây khớp với code khung trong `src/benford_trending/` và `chay.py`. Khi tự viết thân hàm, giữ nguyên tên, thứ tự tham số, kiểu trả về và loại ngoại lệ. Chỉ phát ngoại lệ thuộc `LoiDoAn` (xem [quy_uoc.md](quy_uoc.md)).

## Sáu hàm công khai

`src/benford_trending/__init__.py` xuất đúng sáu hàm theo thứ tự `nap_du_lieu`, `lam_sach`, `thong_ke_lam_sach`, `tong_hop`, `tra_loi_cau_hoi`, `ve_bieu_do`. Mỗi hàm là lớp vỏ: đọc `cau_hinh.yaml` ở gốc kho bằng `CauHinh.tu_tep()` (không theo `--cau-hinh`), tạo đối tượng lớp tương ứng rồi gọi một phương thức. Cấu hình hỏng thì mọi hàm ném `CauHinhError` hoặc `KhongTimThayTepError`.

| Hàm | Chữ ký | Trả về | Ngoại lệ |
|---|---|---|---|
| `nap_du_lieu` | `(duong_dan: str \| Path) -> pd.DataFrame` | Bảng ghép, 14 cột theo lược đồ bên dưới, số dòng bằng tổng số dòng các CSV | `KhongTimThayTepError`: thư mục không tồn tại, không có CSV khớp mẫu, thiếu JSON của một nước. `ThieuCotError`: CSV thiếu cột trong `nguon.cot_bat_buoc`, JSON thiếu `items`, `id` hoặc `snippet.title` |
| `lam_sach` | `(df: pd.DataFrame) -> pd.DataFrame` | Bảng sạch, giữ chỉ số dòng của `df` | `DuLieuRongError`: `df` rỗng, một cột trong `lam_sach.cot_khong_duoc_thieu` toàn NaN, hoặc không còn dòng nào. `ThieuCotError`: thiếu cột trong `BoLamSach.cot_can_co` |
| `thong_ke_lam_sach` | `(truoc: pd.DataFrame, sau: pd.DataFrame) -> dict[str, int]` | Đúng 4 khoá `gia_tri_thieu`, `ban_ghi_trung`, `kieu_sai`, `danh_muc_chuan_hoa` | `ThieuCotError`: `truoc` thiếu `danh_muc` hoặc `trending_date`, `sau` thiếu `danh_muc` |
| `tong_hop` | `(df: pd.DataFrame, theo: list[str]) -> pd.DataFrame` | Cột `theo` + `COT_KET_QUA`, xếp giảm theo `ty_so_nhieu`; rỗng nhưng đủ cột nếu không nhóm nào đủ `so_video_toi_thieu` | `DuLieuRongError`: `df` rỗng. `ThieuCotError`: thiếu cột trong `theo`, cột `views`, hoặc `quoc_gia`, `video_id`, `trending_date` |
| `tra_loi_cau_hoi` | `(df: pd.DataFrame) -> dict[str, object]` | 13 khoá của mục `ket_qua` trong `tom_tat.json` | `DuLieuRongError`: `df` rỗng hoặc không nhóm nào đủ video. `ThieuCotError`: thiếu cột nhóm hoặc `views` |
| `ve_bieu_do` | `(df: pd.DataFrame, thu_muc_ra: str \| Path) -> list[Path]` | 5 đường dẫn PNG theo thứ tự `h1` đến `h5` | `DuLieuRongError`: `df` rỗng hoặc không nhóm nào đủ video. `ThieuCotError`: thiếu `quoc_gia`, `trending_date` hoặc `views` |

Ràng buộc chung:

- Chỉ `ve_bieu_do` ghi tệp, và chỉ ghi vào `thu_muc_ra` (tạo thư mục nếu chưa có). Bảng rỗng hoặc thiếu cột bị chặn trước khi tạo thư mục; trường hợp không nhóm nào đủ video thì thư mục đã được tạo nhưng không có hình.
- `lam_sach` không sửa `df`: mọi bước làm trên bản sao. Gọi hai lần trên cùng `df` cho hai bảng bằng nhau theo `pd.testing.assert_frame_equal`.
- `thong_ke_lam_sach` giả định `sau = lam_sach(truoc)`, tức chỉ số của `sau` nằm trong chỉ số của `truoc`. Mỗi giá trị là `int` Python, không phải `numpy.int64`.
- `tong_hop` và `tra_loi_cau_hoi` dùng lượt xem ngày đầu (`cach="dau"`). Cùng `df` và cùng seed cho cùng từng con số.
- Không viết cố định tên tệp, số dòng, ngưỡng trong thân hàm; mọi giá trị lấy từ `cau_hinh.yaml` hoặc từ dữ liệu.

## Giao diện từng lớp

Thuộc tính và phương thức có dấu gạch dưới đầu là nội bộ, không thuộc hợp đồng.

### `lop_co_so.py`

| Thành phần | Chữ ký | Trả về | Ngoại lệ |
|---|---|---|---|
| `kiem_tra_cot` | `(df: pd.DataFrame, cot: list[str], ten_bang: str) -> None` | | `ThieuCotError` liệt kê mọi cột thiếu |
| `kiem_tra_khong_rong` | `(df: pd.DataFrame, ten_bang: str) -> None` | | `DuLieuRongError` |
| `NguonDuLieu.__init__` | `(duong_dan: str \| Path, quoc_gia: str)` | | |
| `NguonDuLieu.doc` (trừu tượng) | `() -> pd.DataFrame` | Bảng có cột `quoc_gia` | `KhongTimThayTepError`, `ThieuCotError` |
| `NguonDuLieu.mo_ta` | `() -> dict[str, str]` | `{"ten": "<QG> <loai>", "loai": ..., "duong_dan": ...}` | |
| `KiemTraChuSo.cac_chu_so` (property trừu tượng) | `-> np.ndarray` | Chữ số hợp lệ, tăng dần | |
| `KiemTraChuSo.ty_le_ky_vong` (property trừu tượng) | `-> pd.Series` | Tỷ lệ Benford, chỉ số là chữ số, tổng bằng 1 | |
| `KiemTraChuSo.trich_mang` (trừu tượng) | `(mang: np.ndarray) -> np.ndarray` | Chữ số từng phần tử, -1 nếu không có | |
| `KiemTraChuSo.trich` | `(so: pd.Series) -> pd.Series` | Chữ số, đã bỏ NaN và -1, giữ chỉ số | |
| `KiemTraChuSo.ty_le_quan_sat` | `(chu_so: pd.Series) -> pd.Series` | Tỷ lệ theo `cac_chu_so`, chữ số vắng là 0 | |
| `ChuSoDau` | `ten = "chu_so_dau"` | Chữ số 1 đến 9, chỉ xét số từ 1, P(d) = log10(1 + 1/d) | |
| `ChuSoThuHai` | `ten = "chu_so_thu_hai"` | Chữ số 0 đến 9, chỉ xét số từ 10, P2(d) = tổng theo k từ 1 đến 9 của log10(1 + 1/(10k + d)) | |

### `cau_hinh.py`

| Thành phần | Chữ ký | Trả về | Ngoại lệ |
|---|---|---|---|
| `CauHinh.__init__` | `(du_lieu: dict, goc: str \| Path)` | Kiểm tra ngay khi tạo | `CauHinhError`: thiếu khoá trong `KHOA_BAT_BUOC`, `seed` không nguyên, `so_video_toi_thieu` không nguyên dương, `phan_vi_nhieu` ngoài (0, 1), `dpi` dưới 150 |
| `CauHinh.tu_tep` (classmethod) | `(duong_dan: str \| Path \| None = None) -> CauHinh` | `goc` là thư mục chứa tệp | `KhongTimThayTepError`, `CauHinhError` |
| `CauHinh.tep_mac_dinh` (staticmethod) | `() -> Path` | `cau_hinh.yaml` ở gốc kho | |
| `CauHinh.__getitem__` | `(khoa: str) -> object` | Giá trị theo khoá nối bằng dấu chấm, ví dụ `"phan_tich.so_lan_mo_phong"` | `CauHinhError` |
| `CauHinh.duong_dan` | `(khoa: str) -> Path` | `goc / duong_dan.<khoa>` | `CauHinhError` |
| `CauHinh.tuong_doi` | `(duong: str \| Path) -> str` | Đường dẫn tương đối từ gốc, dấu `/` | |
| `seed`, `quoc_gia`, `so_video_toi_thieu` (property) | | `int`, `list[str]`, `int` | |

### `nap.py`

| Thành phần | Chữ ký | Trả về | Ngoại lệ |
|---|---|---|---|
| `NguonCsvTrending.__init__` | `(duong_dan, quoc_gia, cot_bat_buoc: list[str], cot_bo: list[str], ma_hoa: str = "utf-8")` | `loai = "csv"` | |
| `NguonCsvTrending.doc` | `() -> pd.DataFrame` | CSV đã bỏ `cot_bo`, `quoc_gia` ở cột đầu | `KhongTimThayTepError`, `ThieuCotError` |
| `NguonJsonDanhMuc.doc` | `() -> pd.DataFrame` | Cột `quoc_gia`, `category_id` (int), `danh_muc`; `loai = "json"` | `KhongTimThayTepError`, `ThieuCotError` |
| `BoNapDuLieu.__init__` | `(nguon_csv: list[NguonCsvTrending], nguon_json: list[NguonJsonDanhMuc])` | | |
| `BoNapDuLieu.tu_thu_muc` (classmethod) | `(thu_muc: str \| Path, cau_hinh: CauHinh, chi_quoc_gia: list[str] \| None = None) -> BoNapDuLieu` | Một cặp nguồn cho mỗi CSV khớp `nguon.mau_tep_csv`, theo thứ tự tên tệp | `KhongTimThayTepError` |
| `BoNapDuLieu.nap` | `() -> pd.DataFrame` | Ghép trái theo `KHOA_GHEP = ["quoc_gia", "category_id"]`, `validate="many_to_one"`; ghi cảnh báo từng khoá không khớp | `KhongTimThayTepError`, `ThieuCotError` |
| `BoNapDuLieu.mo_ta_nguon` | `() -> list[dict[str, str]]` | Mô tả các nguồn, CSV trước JSON | |
| `__len__`, `__iter__`, `__repr__` | | Số nguồn; duyệt CSV rồi JSON; `BoNapDuLieu(4 csv, 4 json)` | |

### `lam_sach.py`

| Thành phần | Chữ ký | Trả về | Ngoại lệ |
|---|---|---|---|
| `BoLamSach.__init__` | `(cau_hinh: CauHinh)` | | |
| `BoLamSach.cot_can_co` (property) | `-> list[str]` | `quoc_gia, video_id, trending_date, views, likes, dislikes, comment_count, ratings_disabled, comments_disabled, category_id, danh_muc` | |
| `BoLamSach.lam_sach` | `(df: pd.DataFrame) -> pd.DataFrame` | Thứ tự bước: bỏ trùng, ép kiểu, đổi số 0 giả, chuẩn hoá danh mục, bỏ dòng hỏng | `DuLieuRongError`, `ThieuCotError` |
| `ThongKeLamSach.__init__` | `(truoc: pd.DataFrame, sau: pd.DataFrame, cau_hinh: CauHinh)` | | |
| `gia_tri_thieu`, `ban_ghi_trung`, `kieu_sai`, `danh_muc_chuan_hoa` (property) | `-> int` | Cách đếm trong [tu_dien_du_lieu.md](tu_dien_du_lieu.md) | |
| `ThongKeLamSach.thanh_tu_dien` | `() -> dict[str, int]` | Đúng 4 khoá theo `KHOA` | |

### `phan_tich.py`

`COT_KET_QUA = ["so_video", "mad_dau", "mad_hai", "muc_nigrini", "pv95_nhieu", "ty_so_nhieu"]`.

| Thành phần | Chữ ký | Trả về | Ngoại lệ |
|---|---|---|---|
| `MucNhieu.__init__` | `(kiem_tra: KiemTraChuSo, so_lan: int, seed: int, phan_vi: float, khoang_log10: tuple[float, float])` | Lưu mức phân vị ở thuộc tính `muc_phan_vi` | |
| `MucNhieu.mad_mo_phong` | `(n: int) -> np.ndarray` | `so_lan` giá trị MAD, nhớ theo n, mỗi n khởi tạo lại seed | `ThamSoSaiError` khi n < 1 |
| `MucNhieu.phan_vi`, `trung_vi` | `(n: int) -> float` | Phân vị `muc_phan_vi`, trung vị | `ThamSoSaiError` |
| `KetQuaNhom.__init__` | `(khoa: dict[str, object], so_video: int, mad_dau: float, mad_hai: float, pv95_nhieu: float, muc_nigrini: str)` | | |
| `KetQuaNhom.ty_so_nhieu` (property) | `-> float` | `mad_dau / pv95_nhieu` | |
| `KetQuaNhom.thanh_dong` | `() -> dict[str, object]` | Cột khoá rồi `COT_KET_QUA` | |
| `KetQuaNhom.__lt__` | `(khac: object) -> bool` | So theo `ty_so_nhieu`; khác lớp trả `NotImplemented` | |
| `PhanTichBenford.__init__` | `(cau_hinh: CauHinh, chu_so_dau: KiemTraChuSo \| None = None, chu_so_hai: KiemTraChuSo \| None = None)` | Mặc định `ChuSoDau()`, `ChuSoThuHai()`; tạo `MucNhieu` cho chữ số đầu | |
| `tinh_mad` (staticmethod) | `(quan_sat: pd.Series, ky_vong: pd.Series) -> float` | | |
| `muc_nigrini` | `(mad: float) -> str` | `phu hop chat` (< 0.006), `chap nhan duoc` (< 0.012), `bien` (< 0.015), `khong phu hop` | |
| `chon_mot_dong` | `(df: pd.DataFrame, cach: str = "dau") -> pd.DataFrame` | Mỗi (`quoc_gia`, `video_id`) một dòng, sắp ổn định theo `trending_date` | `ThamSoSaiError`, `ThieuCotError` |
| `ty_so_nhieu` | `(so: pd.Series) -> float` | Tỷ số nhiễu của một cột số bất kỳ | `ThamSoSaiError` nếu không còn số nào |
| `danh_gia_nhom` | `(so: pd.Series, khoa: dict[str, object]) -> KetQuaNhom \| None` | `None` nếu dưới `so_video_toi_thieu` số dùng được | |
| `tong_hop` | `(df: pd.DataFrame, theo: list[str], cach: str = "dau") -> pd.DataFrame` | Như hàm công khai, thêm lựa chọn `cach` | `DuLieuRongError`, `ThieuCotError`, `ThamSoSaiError` |
| `tra_loi` | `(df: pd.DataFrame) -> dict[str, object]` | 13 khoá `ket_qua` | `DuLieuRongError`, `ThieuCotError` |
| `spearman` (staticmethod) | `(a: pd.Series, b: pd.Series) -> float` | Pearson của thứ hạng; NaN nếu dưới 3 cặp | |
| `nhan_nhom` (staticmethod) | `(dong: pd.Series, theo: list[str]) -> str` | Ví dụ `Science & Technology (DE)` | |
| `bang_nhieu_nen` | `(cac_n: list[int]) -> pd.DataFrame` | Cột `n`, `trung_vi_mad`, `pv95_mad` | |
| `MoTaTrending.__init__` | `(phan_tich: PhanTichBenford)` | Đọc `phan_tich.nguong_kenh_quen` | |
| `MoTaTrending.cac_quoc_gia` | `(df: pd.DataFrame) -> list[str]` | Nước có trong `df`, theo thứ tự cấu hình, nước lạ xếp sau | |
| `MoTaTrending.cau_truc_quoc_gia` | `(df: pd.DataFrame) -> pd.DataFrame` | Bảng b4 | |
| `MoTaTrending.chu_so_1_theo_thang` | `(df: pd.DataFrame) -> pd.DataFrame` | Chỉ số `thang`, mỗi nước một cột (bảng b5 trước `reset_index`) | |

### `bieu_do.py`

| Thành phần | Chữ ký | Trả về | Ngoại lệ |
|---|---|---|---|
| `BoVeBieuDo.__init__` | `(phan_tich: PhanTichBenford, mo_ta: MoTaTrending, dpi: int)` | | |
| `BoVeBieuDo.ve_tat_ca` | `(df: pd.DataFrame, thu_muc_ra: str \| Path) -> list[Path]` | Tên tệp theo `TEN_HINH` | `DuLieuRongError`, `ThieuCotError` |
| `ve_chu_so_tong_the`, `ve_chu_so_1_theo_thang` | `(df: pd.DataFrame) -> Figure` | Hình h1, h2 | |
| `ve_bay_nhieu` | `(bang: pd.DataFrame) -> Figure` | Hình h3 từ b1 | |
| `ve_ban_do_nhiet` | `(bang: pd.DataFrame, theo: list[str]) -> Figure` | Hình h4 từ b1 | |
| `ve_dau_cuoi` | `(bang_dau: pd.DataFrame, bang_cuoi: pd.DataFrame, theo: list[str]) -> Figure` | Hình h5 từ b1 và b2 | |

### `chay.py`

| Thành phần | Chữ ký | Trả về | Ngoại lệ |
|---|---|---|---|
| `ChuongTrinh.__init__` | `(cau_hinh: CauHinh)` | Tạo một `PhanTichBenford` và một `MoTaTrending` dùng chung cho mọi giai đoạn | |
| `ChuongTrinh.chay` | `(giai_doan: str) -> None` | In `[xong] <buoc>` sau mỗi bước | `LoiDoAn` |
| `giai_doan_nap`, `giai_doan_lam_sach`, `giai_doan_phan_tich`, `giai_doan_bieu_do`, `ghi_tom_tat` | `() -> None` | Đọc và ghi tệp theo [kien_truc.md](kien_truc.md) | `KhongTimThayTepError` khi thiếu tệp của giai đoạn trước |
| `tao_bo_doc_tham_so` | `() -> argparse.ArgumentParser` | | |
| `cai_nhat_ky` | `(tep: Path) -> None` | | |
| `main` | `(argv: list[str] \| None = None) -> int` | Mã thoát | |

## Lược đồ bảng ghép và bảng sạch

Kiểu đo trên dữ liệu thật với pandas 3.1.2 (`str` là kiểu chuỗi mặc định của pandas 3). Ý nghĩa và miền giá trị trong [tu_dien_du_lieu.md](tu_dien_du_lieu.md).

| Cột | Sau `nap_du_lieu` | Sau `lam_sach` |
|---|---|---|
| `quoc_gia` | `str` | `str` |
| `video_id` | `str` | `str` |
| `trending_date` | `str`, dạng `17.14.11` | `datetime64[us]` |
| `channel_title` | `str` | `str` |
| `category_id` | `int64` | `Int64` |
| `publish_time` | `str`, dạng `2017-11-13T17:00:00.000Z` | `datetime64[us]`, giờ UTC không múi giờ |
| `views` | `int64` | `float64` |
| `likes`, `dislikes`, `comment_count` | `int64` | `float64`, có NaN |
| `comments_disabled`, `ratings_disabled`, `video_error_or_removed` | `bool` | `bool` |
| `danh_muc` | `str`, NaN khi khoá không khớp | `str`, không NaN |

Bảng ghép có `RangeIndex`; bảng sạch giữ chỉ số của bảng ghép (có khoảng trống ở các dòng bị loại). Với dữ liệu khác cùng lược đồ, cột số có giá trị không phải số sẽ được pandas đọc thành chuỗi ở bảng ghép; `lam_sach` vẫn ép được.

## Tệp trung gian

| Tệp | Nội dung |
|---|---|
| `data/interim/bang_ghep.pkl` | DataFrame bảng ghép, `to_pickle` |
| `data/processed/bang_sach.pkl` | DataFrame bảng sạch, `to_pickle` |
| `data/interim/thong_ke_lam_sach.json` | `{"so_dong_tho": int, "so_dong_sach": int, "thong_ke_lam_sach": {4 khoá: int}}` |
| `data/interim/ket_qua_phan_tich.json` | Từ điển do `PhanTichBenford.tra_loi` trả về |

JSON ghi UTF-8, `ensure_ascii=False`, thụt 2 khoảng trắng.

## Bảng kết quả

CSV mã hoá UTF-8, phân cách bằng dấu phẩy, có tiêu đề, không ghi chỉ số, số thực làm tròn 6 chữ số (`round(6)`).

| Tệp | Cột | Dòng |
|---|---|---|
| `b1_do_lech_theo_nhom_ngay_dau.csv` | `quoc_gia, danh_muc, so_video, mad_dau, mad_hai, muc_nigrini, pv95_nhieu, ty_so_nhieu` | Mỗi nhóm đủ video một dòng, xếp giảm theo `ty_so_nhieu`, lượt xem ngày đầu |
| `b2_do_lech_theo_nhom_ngay_cuoi.csv` | Như b1 | Như b1, lượt xem ngày cuối |
| `b3_muc_nhieu_theo_co_mau.csv` | `n, trung_vi_mad, pv95_mad` | Mỗi giá trị trong `phan_tich.cac_n_bang_nhieu` một dòng |
| `b4_cau_truc_quoc_gia.csv` | `quoc_gia, so_video, so_ngay_trung_vi, ty_le_len_trong_1_ngay, so_kenh_quen, ty_le_video_kenh_quen, ty_so_nhieu, ty_so_bo_kenh_quen` | Mỗi nước một dòng, theo thứ tự cấu hình |
| `b5_chu_so_1_theo_thang.csv` | `thang`, rồi một cột mỗi nước | Mỗi tháng `YYYY-MM` một dòng |

## Khuôn `tom_tat.json`

| Khoá | Kiểu | Nguồn |
|---|---|---|
| `nhom` | chuỗi | `nhom` trong cấu hình |
| `thanh_vien` | danh sách chuỗi | `thanh_vien` |
| `cau_hoi` | chuỗi | `cau_hoi` |
| `nguon_du_lieu` | danh sách `{ten, loai, duong_dan}` | `BoNapDuLieu.mo_ta_nguon()`, đường dẫn tương đối |
| `so_dong_tho`, `so_dong_sach` | số nguyên | `thong_ke_lam_sach.json` |
| `thong_ke_lam_sach` | từ điển 4 khoá | `thong_ke_lam_sach.json` |
| `ket_qua` | từ điển 13 khoá | `ket_qua_phan_tich.json` |
| `hinh`, `bang` | danh sách đường dẫn tương đối, sắp theo tên | Tệp `*.png`, `*.csv` có trong `ket_qua/hinh`, `ket_qua/bang` |
| `seed` | số nguyên | `seed` |
| `phien_ban_python` | chuỗi | `platform.python_version()` |
| `thoi_gian_chay_giay` | số thực, 1 chữ số thập phân | Từ lúc tạo `ChuongTrinh` đến lúc ghi |

Khoá `ket_qua`: `nhom_lech_nhat` (chuỗi), `ty_so_lech_nhat` (làm tròn 2), `mad_lech_nhat` (làm tròn 4), `so_video_nhom_lech_nhat` (nguyên), `nhom_khop_nhat` (chuỗi), `ty_so_khop_nhat` (làm tròn 2), `ty_so_lech_tren_khop` (làm tròn 1), `so_nhom`, `so_nhom_vuot_nhieu`, `so_bao_dong_gia_nigrini` (MAD từ `nguong_nigrini[1]` trở lên và tỷ số nhiễu từ 1 trở xuống), `so_bo_sot_nigrini` (MAD dưới `nguong_nigrini[1]` và tỷ số nhiễu trên 1), `ty_so_nhieu_cap_ngoai` (từ điển nước sang tỷ số, làm tròn 2), `spearman_ngay_dau_cuoi` (làm tròn 2, hoặc `null` nếu dưới 3 nhóm).

## Dòng lệnh `chay.py`

```
python chay.py --giai-doan {nap,lam-sach,phan-tich,bieu-do,tat-ca} [--cau-hinh TEP_YAML]
```

| Mục | Hợp đồng |
|---|---|
| `--giai-doan` | Bắt buộc. `tat-ca` chạy lần lượt `nap`, `lam-sach`, `phan-tich`, `bieu-do` |
| `--cau-hinh` | Mặc định `cau_hinh.yaml` cạnh `chay.py`. Đường dẫn trong cấu hình tính từ thư mục chứa tệp YAML |
| stdout | Đúng một dòng `[xong] <giai đoạn>` sau mỗi giai đoạn xong; `tat-ca` in 4 dòng, không in `[xong] tat-ca` |
| stderr | Lỗi `LoiDoAn`: `[loi] <thông báo nêu tệp hoặc cột>`. Lỗi khác: `[loi] <TenLoi>: <thông báo> (chi tiet trong ket_qua/nhat_ky.log)`. Không in truy vết ra màn hình |
| Mã thoát | 0 thành công; 1 có lỗi trong khi chạy; 2 do `argparse` khi thiếu `--giai-doan` hoặc giá trị không hợp lệ |
| Nhật ký | `ket_qua/nhat_ky.log`, ghi đè mỗi lần chạy, mức INFO, khuôn `%(asctime)s %(levelname)s %(name)s: %(message)s`. Mỗi giai đoạn ghi `bat dau giai doan <ten>`, số dòng vào, ra, bị loại và lý do; truy vết lỗi ngoài dự kiến chỉ nằm ở đây |
| Thiếu giai đoạn trước | Ví dụ chạy `lam-sach` khi chưa có `bang_ghep.pkl`: `[loi] chua co data/interim/bang_ghep.pkl: chay --giai-doan nap truoc`, mã 1 |

Nếu chính tệp cấu hình hỏng thì nhật ký chưa được mở, lỗi chỉ xuất hiện trên stderr.
