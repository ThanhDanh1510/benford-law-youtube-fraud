# Dấu vân tay Benford trên YouTube Trending

Đồ án cuối kỳ MTH10605 (Python cho Khoa học Dữ liệu), nhóm 00. Tài liệu chi tiết nằm trong [`tai_lieu/`](tai_lieu/): [kiến trúc](tai_lieu/kien_truc.md), [hợp đồng giao diện](tai_lieu/hop_dong.md), [từ điển dữ liệu](tai_lieu/tu_dien_du_lieu.md), [kiểm thử](tai_lieu/kiem_thu.md), [quy ước](tai_lieu/quy_uoc.md), [chia việc](tai_lieu/chia_viec.md), [số liệu tham chiếu](tai_lieu/baseline.md).

## Cau hoi phan tich

Trong YouTube Trending của Mỹ, Canada, Đức và Pháp (11/2017 đến 06/2018), sau khi trừ phần lệch do lấy mẫu, danh mục nào mất dấu vân tay Benford của lượt xem rõ nhất, lệch gấp bao nhiêu lần danh mục khớp nhất, và ngưỡng Nigrini kết luận sai bao nhiêu nhóm?

Mỗi video lấy lượt xem ở ngày đầu tiên lên trending. Nhóm là một cặp (quốc gia, danh mục) có từ 300 video trở lên. Với mỗi nhóm, chương trình tính MAD chữ số đầu (trung bình độ lệch tuyệt đối giữa tỷ lệ chữ số quan sát và tỷ lệ Benford), rồi chia cho phân vị 95 của MAD mà 1000 mẫu mô phỏng cùng cỡ, toàn số tuân Benford, sinh ra. Thương số này gọi là tỷ số nhiễu. Tỷ số lớn hơn 1 nghĩa là nhóm lệch nhiều hơn mức lấy mẫu ngẫu nhiên có thể tạo ra. Ngưỡng Nigrini (0,006; 0,012; 0,015) không phụ thuộc cỡ mẫu, nên chương trình đếm số nhóm mà ngưỡng 0,012 báo động giả hoặc bỏ sót so với tỷ số nhiễu.

## Nguon du lieu

Bộ [Trending YouTube Video Statistics](https://www.kaggle.com/datasets/datasnaek/youtube-new) trên Kaggle (tác giả datasnaek, giấy phép CC0-1.0), danh sách trending hằng ngày từ 14/11/2017 đến 14/06/2018.

| Nguồn | Tệp | Định dạng | Vai trò |
|---|---|---|---|
| Danh sách trending | `USvideos.csv`, `CAvideos.csv`, `DEvideos.csv`, `FRvideos.csv` | CSV, 16 cột, 50 đến 63 MB mỗi tệp | Mỗi dòng là một video trong một ngày trending; cột `views` là đối tượng phân tích |
| Danh mục video | `US_category_id.json`, `CA_category_id.json`, `DE_category_id.json`, `FR_category_id.json` | JSON lồng (`items[].id`, `items[].snippet.title`) | Đổi `category_id` thành tên danh mục |

Hai nguồn ghép theo khoá (`quoc_gia`, `category_id`), vì mã danh mục chỉ có nghĩa trong từng nước. Sau khi ghép có 163.394 dòng (US 40.949; CA 40.881; DE 40.840; FR 40.724). Bốn cột văn bản `title`, `tags`, `description`, `thumbnail_link` bị bỏ ngay khi nạp; dữ liệu không chứa thông tin người xem.

Tám tệp (khoảng 241 MB) nằm sẵn trong `data/raw/` của kho. [`data/raw/CACH_LAY_DU_LIEU.md`](data/raw/CACH_LAY_DU_LIEU.md) ghi nguồn, lệnh tải, kích thước và mã băm SHA-256 của từng tệp.

## Cach chay

Cần Python 3.12. Dữ liệu thô đã có trong `data/raw/`. Chạy từ thư mục gốc kho, không cần mạng sau khi đã cài thư viện.

Windows PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python chay.py --giai-doan tat-ca
pytest -q
```

Nếu PowerShell chặn `Activate.ps1`, chạy trước `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`.

Git Bash:

```bash
py -3.12 -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements.txt
python chay.py --giai-doan tat-ca
pytest -q
```

Lệnh `tat-ca` in lần lượt `[xong] nap`, `[xong] lam-sach`, `[xong] phan-tich`, `[xong] bieu-do` và mất khoảng 75 giây trên máy phát triển. Có thể chạy từng giai đoạn bằng `--giai-doan nap|lam-sach|phan-tich|bieu-do`, mỗi giai đoạn đọc kết quả trung gian của giai đoạn trước. Tệp cấu hình khác truyền qua `--cau-hinh <tep.yaml>`. `pytest -q` chỉ dùng dữ liệu nhỏ trong `tests/du_lieu_mau/`, không cần `data/`.

Hai notebook trong `notebooks/` đã lưu sẵn kết quả: `1.0` khảo sát dữ liệu thô trước khi làm sạch, `2.0` khám phá dữ liệu sau khi làm sạch. Muốn chạy lại, cài thêm `jupyter`; notebook `2.0` cần chạy lệnh `tat-ca` trước.

## Cau truc thu muc

```
nhom00_benford_trending/
|-- README.md, PHAN_CONG.md, requirements.txt, cau_hinh.yaml, pytest.ini, .gitignore, .gitattributes
|-- chay.py                      # diem vao duy nhat, lop ChuongTrinh
|-- data/
|   |-- raw/                     # 8 tep tho, chi doc; CACH_LAY_DU_LIEU.md
|   |-- external/                # chua dung
|   |-- interim/                 # bang_ghep.pkl, thong_ke_lam_sach.json, ket_qua_phan_tich.json
|   `-- processed/               # bang_sach.pkl
|-- src/benford_trending/
|   |-- __init__.py              # xuat sau ham cong khai
|   |-- cau_hinh.py              # CauHinh
|   |-- lop_co_so.py             # ngoai le, NguonDuLieu, KiemTraChuSo va hai lop con
|   |-- nap.py                   # NguonCsvTrending, NguonJsonDanhMuc, BoNapDuLieu
|   |-- lam_sach.py              # BoLamSach, ThongKeLamSach
|   |-- phan_tich.py             # MucNhieu, KetQuaNhom, PhanTichBenford, MoTaTrending
|   `-- bieu_do.py               # BoVeBieuDo
|-- tests/                       # 4 tep test_*.py, du_lieu_mau/mau_nho, du_lieu_mau/trending
|-- notebooks/
|   |-- 1.0-khao-sat-ban-dau.ipynb       # EDA truoc khi lam sach
|   `-- 2.0-kham-pha-sau-lam-sach.ipynb  # EDA sau khi lam sach
|-- ket_qua/                     # hinh/ (5 png), bang/ (5 csv), tom_tat.json, nhat_ky.log
`-- tai_lieu/                    # BAO_CAO.pdf, SLIDE.pdf, tu_dien_du_lieu.md va tai lieu nhom
```

`data/interim`, `data/processed` và `ket_qua` đều sinh ra từ mã; xoá ba thư mục này rồi chạy `tat-ca` sẽ tạo lại đủ. Luồng dữ liệu giữa các giai đoạn có trong [`tai_lieu/kien_truc.md`](tai_lieu/kien_truc.md).

## Danh sach lop

| Lớp | Tệp | Trách nhiệm |
|---|---|---|
| `LoiDoAn` | `lop_co_so.py` | Lớp gốc của mọi ngoại lệ chương trình chủ động phát ra. |
| `KhongTimThayTepError` | `lop_co_so.py` | Báo tệp hoặc thư mục dữ liệu không tồn tại. |
| `ThieuCotError` | `lop_co_so.py` | Báo bảng hoặc tệp thiếu cột, thiếu khoá bắt buộc. |
| `DuLieuRongError` | `lop_co_so.py` | Báo bảng rỗng hoặc không còn dòng nào dùng được. |
| `CauHinhError` | `lop_co_so.py` | Báo giá trị trong `cau_hinh.yaml` thiếu hoặc sai miền. |
| `ThamSoSaiError` | `lop_co_so.py` | Báo tham số truyền vào phương thức nằm ngoài miền cho phép. |
| `NguonDuLieu` | `lop_co_so.py` | Lớp trừu tượng cho một tệp dữ liệu của một nước, giao diện chung `doc()`. |
| `KiemTraChuSo` | `lop_co_so.py` | Lớp trừu tượng cho phép thử Benford ở một vị trí chữ số. |
| `ChuSoDau` | `lop_co_so.py` | Trích chữ số đầu (1 đến 9) và cho tỷ lệ Benford tương ứng. |
| `ChuSoThuHai` | `lop_co_so.py` | Trích chữ số thứ hai (0 đến 9) và cho tỷ lệ Benford tương ứng. |
| `CauHinh` | `cau_hinh.py` | Đọc, kiểm tra `cau_hinh.yaml` và trả tham số theo khoá. |
| `NguonCsvTrending` | `nap.py` | Đọc CSV trending của một nước, kiểm tra cột, bỏ cột văn bản. |
| `NguonJsonDanhMuc` | `nap.py` | Làm phẳng JSON danh mục của một nước thành bảng mã và tên. |
| `BoNapDuLieu` | `nap.py` | Tìm cặp tệp của từng nước, nạp mọi nguồn và ghép thành một bảng. |
| `BoLamSach` | `lam_sach.py` | Áp các quy tắc làm sạch trong cấu hình lên bản sao của bảng ghép. |
| `ThongKeLamSach` | `lam_sach.py` | Đếm số ô hoặc số dòng đã xử lý cho từng loại khuyết tật. |
| `MucNhieu` | `phan_tich.py` | Ước lượng MAD do lấy mẫu ở cỡ mẫu n bằng mô phỏng và nhớ kết quả theo n. |
| `KetQuaNhom` | `phan_tich.py` | Giữ độ lệch Benford của một nhóm và so sánh hai nhóm theo tỷ số nhiễu. |
| `PhanTichBenford` | `phan_tich.py` | Đo độ lệch từng nhóm so với mức nhiễu và tính các con số trả lời câu hỏi. |
| `MoTaTrending` | `phan_tich.py` | Mô tả cấu trúc danh sách trending từng nước và tỷ lệ chữ số 1 theo tháng. |
| `BoVeBieuDo` | `bieu_do.py` | Vẽ năm hình kết quả và ghi PNG vào thư mục chỉ định. |
| `ChuongTrinh` | `chay.py` | Chạy từng giai đoạn, ghi tệp trung gian và `tom_tat.json`. |

Sơ đồ quan hệ và bảng đối chiếu yêu cầu thiết kế lớp có trong [`tai_lieu/kien_truc.md`](tai_lieu/kien_truc.md).

## Quyet dinh lam sach du lieu

Số trong cột đầu là giá trị `thong_ke_lam_sach` của `ket_qua/tom_tat.json`. Làm sạch đưa 163.394 dòng thô về 163.346 dòng sạch; chỉ 48 dòng trùng bị loại, không dòng nào bị loại vì hỏng.

| Khuyết tật | Cách xử lý | Lý do và hệ quả nếu làm cách khác |
|---|---|---|
| Giá trị thiếu, `gia_tri_thieu` = 6.796 ô: `likes` và `dislikes` ghi 0 khi `ratings_disabled` là True (1.824 + 1.824 ô), `comment_count` ghi 0 khi `comments_disabled` là True (3.148 ô); 4 cột bắt buộc không thiếu ô nào | Đổi các số 0 đó thành NaN theo bảng `lam_sach.so_khong_gia`; bỏ dòng thiếu `quoc_gia`, `video_id`, `trending_date` hoặc `views` (0 dòng) | Chức năng bị tắt thì 0 là không có số liệu. Giữ 0 sẽ kéo trung bình tương tác xuống; xoá cả dòng thì mất lượt xem hợp lệ của các video đó. Phép thử Benford chỉ dùng `views` nên quyết định này không đổi kết quả chính |
| Bản ghi trùng, `ban_ghi_trung` = 48 dòng, đều ở US | `drop_duplicates()` trên mọi cột | Cùng video, cùng ngày, cùng số liệu là lỗi thu thập. Bỏ trùng theo `video_id` thì sai, vì một video nằm trên trending nhiều ngày là thật; việc giữ một dòng mỗi video làm ở khâu phân tích (`chon_mot_dong`) |
| Kiểu dữ liệu sai, `kieu_sai` = 163.346 dòng: `trending_date` lưu chuỗi `yy.dd.mm` ở mọi dòng; `publish_time` là chuỗi ISO 8601; `id` trong JSON là chuỗi còn `category_id` trong CSV là số | Ép ngày bằng định dạng `%y.%d.%m` trong cấu hình, `publish_time` về UTC bỏ múi giờ, cột số qua `pd.to_numeric`, `category_id` sang `Int64`; ép `id` JSON sang `int` trước khi ghép. Ô ép hỏng thành NaN rồi bị bỏ (0 dòng) | Để pandas tự đoán, `17.14.11` bị đọc sai hoặc lỗi vì thứ tự ngày tháng lạ. Không ép `id` thì ghép chuỗi với số làm mọi dòng mất danh mục |
| Danh mục chưa chuẩn hoá, `danh_muc_chuan_hoa` = 444 dòng: mã 29 có trong CSV của DE (256), FR (114), CA (74) nhưng không có trong JSON của nước đó | Ghép trái và ghi cảnh báo khoá không khớp vào nhật ký; điền tên từ `lam_sach.danh_muc.ma_bo_sung` (29 là Nonprofits & Activism, theo JSON của US); mã lạ khác nhận nhãn `Khong xac dinh` | Ghép trong sẽ âm thầm mất 444 dòng. Gán thẳng `Khong xac dinh` thì mất một danh mục có thật. Trên dữ liệu thật không còn dòng nào mang nhãn `Khong xac dinh` |

Bảng sạch vẫn giữ mỗi video nhiều dòng (một dòng mỗi ngày). Khâu phân tích chọn dòng ngày đầu của mỗi cặp (`quoc_gia`, `video_id`), còn 90.986 video; nếu không, một video nằm 30 ngày trên trending sẽ bị đếm 30 lần.

## Ket qua chinh

Các số dưới đây là khoá `ket_qua` trong [`ket_qua/tom_tat.json`](ket_qua/tom_tat.json) (seed 2018, 1000 lần mô phỏng). Diễn giải đầy đủ nằm trong [`tai_lieu/BAO_CAO.pdf`](tai_lieu/BAO_CAO.pdf).

| Khoá | Giá trị | Ý nghĩa |
|---|---|---|
| `nhom_lech_nhat` | `Science & Technology (DE)` | Nhóm có tỷ số nhiễu lớn nhất |
| `ty_so_lech_nhat` | `3.8` | MAD của nhóm đó gấp 3,8 lần phân vị 95 của nhiễu |
| `mad_lech_nhat` | `0.0521` | MAD chữ số đầu của nhóm lệch nhất |
| `so_video_nhom_lech_nhat` | `647` | Số video của nhóm lệch nhất |
| `nhom_khop_nhat` | `Howto & Style (US)` | Nhóm có tỷ số nhiễu nhỏ nhất |
| `ty_so_khop_nhat` | `0.41` | Tỷ số nhiễu của nhóm khớp nhất |
| `ty_so_lech_tren_khop` | `9.3` | Nhóm lệch nhất lệch gấp 9,3 lần nhóm khớp nhất |
| `so_nhom` | `44` | Số nhóm (quốc gia, danh mục) đủ 300 video |
| `so_nhom_vuot_nhieu` | `24` | Số nhóm có tỷ số nhiễu lớn hơn 1 |
| `so_bao_dong_gia_nigrini` | `5` | Nhóm có MAD từ 0,012 trở lên nhưng nằm trong nhiễu (đều ở US) |
| `so_bo_sot_nigrini` | `8` | Nhóm có MAD dưới 0,012 nhưng lệch vượt nhiễu, gồm Entertainment của DE với 10.846 video |
| `ty_so_nhieu_cap_ngoai` | `DE 5.66, FR 2.47, CA 0.91, US 0.65` | Tỷ số nhiễu khi gộp cả nước |
| `spearman_ngay_dau_cuoi` | `0.83` | Tương quan thứ hạng tỷ số nhiễu giữa lượt xem ngày đầu và ngày cuối trên 44 nhóm |

Cộng báo động giả và bỏ sót, ngưỡng Nigrini kết luận sai 13 trên 44 nhóm. Năm hình trong `ket_qua/hinh/`: `h1` tỷ lệ chữ số đầu của từng nước so với đường Benford; `h2` tỷ lệ video có chữ số đầu 1 theo tháng (DE thấp hơn mức Benford 30,1% cả 8 tháng); `h3` MAD từng nhóm theo số video, vùng nhiễu và hai ngưỡng Nigrini; `h4` bản đồ nhiệt tỷ số nhiễu theo danh mục và quốc gia; `h5` tỷ số nhiễu ngày đầu so với ngày cuối.

## Moi truong

| Mục | Giá trị |
|---|---|
| Hệ điều hành đã chạy thử | Windows 11 (64 bit) |
| Python | 3.12.10 |
| Thư viện chính | pandas 3.1.2, numpy 2.5.5, matplotlib 3.11.2, PyYAML 6.0.4, pytest 9.2.0 (đủ danh sách ghim trong `requirements.txt`) |
| Thời gian `tat-ca` | khoảng 75 giây (xem `thoi_gian_chay_giay` trong `tom_tat.json`) |
| `pytest -q` | 23 ca qua hết trong khoảng 10 giây |
| Tái lập | Chạy hai lần cho bảng và hình giống nhau từng byte; `data/raw` giữ nguyên mã băm |
