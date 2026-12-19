# Quy ước

## Viết mã

| Mục | Quy ước |
|---|---|
| Phong cách | PEP 8, thụt lề 4 khoảng trắng, dòng không quá 100 ký tự |
| Đặt tên | Tiếng Việt không dấu trong toàn kho. Lớp `CamelCase` (`BoNapDuLieu`), hàm và biến `chu_thuong_gach_duoi` (`chon_mot_dong`), hằng số `CHU_HOA` (`COT_KET_QUA`), lớp ngoại lệ kết thúc bằng `Error` trừ lớp gốc `LoiDoAn`. Phương thức nội bộ bắt đầu bằng `_` |
| Đầu tệp | `# -*- coding: utf-8 -*-`, docstring mô-đun một câu và dòng `MTH10605 - Python cho Khoa hoc Du lieu.`; các mô-đun trong `src/` (trừ `__init__.py`) và `chay.py` thêm `from __future__ import annotations` |
| Chú thích kiểu | Mọi tham số và giá trị trả về của hàm, phương thức công khai, kể cả `__init__` (`-> None`) và phương thức đặc biệt |
| Docstring | Mọi lớp, mọi phương thức công khai và sáu hàm công khai theo khuôn bên dưới, viết không dấu |
| Ngưỡng và đường dẫn | Lấy từ `cau_hinh.yaml` qua `CauHinh`. Không viết số `300`, `0.012`, `2018`, tên tệp hay đường dẫn trong thân hàm. Hằng số kỹ thuật không phụ thuộc dữ liệu (như `SO_SO_MOI_KHOI`) đặt ở đầu lớp |
| Đường dẫn | Tương đối từ gốc kho, dùng `pathlib.Path`; không có `D:\...` hay `/home/...` ở bất kỳ tệp nào |
| Ngoại lệ | Chỉ phát lớp con của `LoiDoAn`; thông báo nêu rõ tệp, cột hoặc khoá. Bọc lỗi thư viện bằng `raise ... from loi` khi cần (xem `NguonJsonDanhMuc.doc`). Không có `except` rỗng |
| Nhật ký | `logging.getLogger(__name__)` ở mỗi mô-đun; không `print` để dò lỗi. `print` chỉ có ở `chay.py` cho dòng `[xong]` và `[loi]` |
| Tác dụng phụ | Không có mã chạy ở mức mô-đun ngoài `if __name__ == "__main__":`; nhập mô-đun không ghi tệp, không đọc dữ liệu |
| Tính tái lập | Mọi yếu tố ngẫu nhiên dùng `np.random.default_rng(seed)` với `seed` từ cấu hình. Biểu đồ dùng `matplotlib.figure.Figure`, không gọi `plt.show()`, `dpi` từ cấu hình |
| Mã chết | Không để hàm không ai gọi, biến gán rồi không dùng, `import` thừa |

Khuôn docstring (mục 5.6 của đề):

```python
def tong_hop(df: pd.DataFrame, theo: list[str]) -> pd.DataFrame:
    """Tong hop do lech Benford cua luot xem theo cac cot duoc chi dinh.

    Tham so:
        df: bang du lieu da lam sach.
        theo: danh sach ten cot dung de nhom.

    Tra ve:
        Bang moi, moi dong la mot nhom, kem so video, MAD va ty so nhieu.

    Ngoai le:
        ThieuCotError: khi mot ten cot trong `theo` khong co trong df.
    """
```

Phần không có nội dung ghi `(khong co)`. Code khung còn một số phương thức công khai chỉ có docstring một dòng (ví dụ `MucNhieu.phan_vi`, `PhanTichBenford.muc_nigrini`, các `BoVeBieuDo.ve_*`, `ChuongTrinh.giai_doan_*`); khi tự viết thân hàm, bổ sung đủ ba phần để khớp yêu cầu của đề.

Kiểm tra trước khi đẩy mã:

```bash
python -m pytest -q
python chay.py --giai-doan tat-ca
```

## Quy trình Git

| Mục | Quy ước |
|---|---|
| Nhánh chính | `main` luôn chạy được `pytest -q`; không commit thẳng lên `main` |
| Nhánh làm việc | `tv<số>/<việc>`, ví dụ `tv1/nap-csv`, `tv1/cau-hinh`, `tv2/lam-sach`, `tv3/muc-nhieu`, `tv4/bieu-do-h3` |
| Thông điệp commit | Tiếng Việt không dấu, bắt đầu bằng động từ, nói việc đã làm: `Them lop NguonCsvTrending va kiem thu thieu cot`, `Ep trending_date theo dinh dang trong cau hinh`, `Ve hinh h3 bay nhieu lay mau`. Không dùng `update`, `fix`, `commit lan 3` |
| Cỡ commit | Mỗi commit một việc trọn vẹn: một lớp, một phương thức kèm kiểm thử, một mục tài liệu |
| Số commit | Mỗi người từ 10 commit, rải đều 4 tuần; lịch dự kiến trong [chia_viec.md](chia_viec.md) |
| Gộp nhánh | Đẩy nhánh, mở pull request, một thành viên khác đọc và chạy `pytest -q`, rồi gộp về `main`. Kéo `main` mới về trước khi tạo nhánh tiếp |
| Không commit | `data/interim/`, `data/processed/`, `.venv/`, `__pycache__/`, `.pytest_cache/`, tệp tạm của trình soạn thảo; `.gitignore` đã chặn sẵn. `data/raw/` và `ket_qua/` của lần chạy cuối có trong kho theo thông báo nộp bài |
| Đứng tên | Ai viết phần nào thì commit phần đó bằng tài khoản của mình; `PHAN_CONG.md` phải khớp `git shortlog -sn main` |
| Hạn | Commit sau hạn nộp (một tuần trước ngày bảo vệ) không được tính |

Một vòng làm việc mẫu:

```bash
git switch main
git pull
git switch -c tv1/nap-csv
# viet ma va kiem thu
python -m pytest -q tests/test_nap.py
git add src/benford_trending/nap.py tests/test_nap.py
git commit -m "Them lop NguonCsvTrending va kiem thu thieu cot"
git push -u origin tv1/nap-csv
# mo pull request tren GitHub, nho mot thanh vien khac duyet roi gop ve main
```
