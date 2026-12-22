# 20 câu hỏi vấn đáp thầy có thể hỏi về phần code của TV3

> Bám sát mã nguồn mới nhất (`main` tại `56464f6`):
> - [lop_co_so.py](../src/benford_trending/lop_co_so.py): `KiemTraChuSo`, `ChuSoDau`, `ChuSoThuHai`
> - [phan_tich.py](../src/benford_trending/phan_tich.py): `MucNhieu`, `KetQuaNhom`, `PhanTichBenford`, `tong_hop`, `tra_loi_cau_hoi`
> - [test_phan_tich.py](../tests/test_phan_tich.py): 9 ca kiểm thử

---

## Nhóm 1: Thiết kế OOP & Lớp chữ số (`lop_co_so.py`)

### Câu 1: Vì sao `KiemTraChuSo` phải là lớp trừu tượng (`ABC`) mà không viết 2 lớp `ChuSoDau`, `ChuSoThuHai` riêng lẻ?
- **Gợi ý trả lời:** Vì cả hai đều là *"một phép thử Benford ở một vị trí chữ số"*, dùng chung y hệt cách lọc `NaN`/`-1` (`trich`) và cách đếm tỷ lệ (`ty_le_quan_sat`). Gom vào lớp cha `KiemTraChuSo` giúp không lặp code và ép mọi lớp con mới bắt buộc phải cài đủ `cac_chu_so`, `ty_le_ky_vong`, `trich_mang`.

### Câu 2: Nếu thầy yêu cầu thêm phép thử **2 chữ số đầu tiên (`10..99`)** ngay tại chỗ thì bạn sửa những đâu?
- **Gợi ý trả lời:** Tạo thêm 1 lớp con kế thừa `KiemTraChuSo`, cài đúng 3 thứ: `cac_chu_so = np.arange(10, 100)`, `ty_le_ky_vong = log10(1 + 1/d)`, và `trich_mang` (chỉ nhận `mang >= 10`, tính `floor(x / 10**(mu - 1))`). `PhanTichBenford`, `MucNhieu`, `trich()`, `ty_le_quan_sat()` **không phải sửa dòng nào** vì đã nhận `KiemTraChuSo` tổng quát.

### Câu 3: Vì sao `ChuSoThuHai` và `mad_hai` có trong code nhưng không dùng để xếp hạng hay vẽ hình?
- **Gợi ý trả lời:** Hai lý do: (1) lưu sẵn số liệu tham chiếu chữ số thứ hai trong bảng `b1`, `b2` để đối chiếu thêm; (2) thể hiện rõ tính kế thừa và đa hình của `KiemTraChuSo` — đồng thời dễ mở rộng sau này (ví dụ truyền `MucNhieu(ChuSoThuHai(), ...)`).

### Câu 4: Tại sao `PhanTichBenford.__init__` cho phép truyền `chu_so_dau: KiemTraChuSo | None = None` thay vì gán cứng `self.chu_so_dau = ChuSoDau()`?
- **Gợi ý trả lời:** Để hỗ trợ **tiêm phụ thuộc (dependency injection)**: mặc định dùng `ChuSoDau()`, nhưng khi kiểm thử hoặc mở rộng sang phép thử chữ số khác chỉ cần truyền đối tượng con tương ứng vào mà không sửa thân class `PhanTichBenford`.

### Câu 5: Vì sao `cac_chu_so` và `ty_le_ky_vong` dùng `@property` mà không gán sẵn thành thuộc tính trong `__init__`?
- **Gợi ý trả lời:** Đây là thuộc tính **chỉ đọc (read-only)** mô tả quy luật toán học cố định của từng lớp con (không bị code bên ngoài vô tình ghi đè), và khai báo `@property @abstractmethod` buộc lớp con phải cung cấp chúng đúng giao diện.

---

## Nhóm 2: Tách chữ số & Đếm tỷ lệ (`trich`, `trich_mang`, `_so_mu`)

### Câu 6: `trich` khác gì `trich_mang`? Sao không gộp làm 1 hàm?
- **Gợi ý trả lời:** `trich_mang` làm toán thô trên mảng NumPy (1D hoặc 2D), giữ nguyên `shape`, điền `-1` ở chỗ không hợp lệ. `trich` là lớp bọc pandas dùng chung cho mọi lớp con: bỏ `NaN` → gọi `trich_mang` → bỏ `-1` và giữ nguyên `index` dòng gốc. Tách ra để lớp con chỉ lo công thức toán, không phải lặp lại code xử lý pandas `Series`.

### Câu 7: Tại sao tách chữ số bằng toán học (`log10` và `_so_mu`) mà không đổi sang chuỗi `str(x)[0]`?
- **Gợi ý trả lời:** Đổi từng số sang chuỗi phải chạy vòng lặp Python, chậm hơn nhiều khi xử lý gần trăm nghìn dòng. Tính bằng NumPy (`np.log10`, `np.power`, `np.floor`) chạy vectorized trực tiếp ở tầng C trên cả mảng cùng lúc, và không bị lỗi với dạng ký hiệu khoa học như `1.2e+06` hay số thực `0.5`.

### Câu 8: Hai dòng sửa biên trong `_so_mu` (`mang >= 10**(mu+1)` và `mang < 10**mu`) dùng để làm gì? Bỏ đi có sao không?
- **Gợi ý trả lời:** Để sửa **sai số dấu phẩy động IEEE-754** của `np.log10`. Ví dụ `np.log10(1000.0)` có thể trả `2.9999999999999996`, khiến `floor` ra `2` thay vì `3`. Bỏ 2 dòng đó thì các số đúng bằng lũy thừa của 10 (`100`, `1000`, `10000`…) có thể bị sai bậc mũ $\mu$ và trích nhầm chữ số.

### Câu 9: Vì sao dùng `-1` để đánh dấu số không trích được trong `trich_mang`, và sao `trich` lọc `chu_so >= 0` chứ không phải `chu_so > 0`?
- **Gợi ý trả lời:** Vì **`0` là chữ số hợp lệ** ở vị trí thứ hai (ví dụ số `100` có chữ số thứ hai là `0`). Nếu dùng `0` làm sentinel hoặc lọc `> 0` thì toàn bộ các video có chữ số thứ hai bằng `0` trong `ChuSoThuHai` sẽ bị xóa nhầm.

### Câu 10: Trong `ty_le_quan_sat`, vì sao phải có `.reindex(self.cac_chu_so, fill_value=0)` và `if tong == 0`?
- **Gợi ý trả lời:** Nếu một mẫu thiếu hẳn một chữ số (ví dụ nhóm nhỏ không có video bắt đầu bằng `9`), `value_counts()` sẽ không có dòng `9` → khi trừ `ky_vong` sẽ sinh `NaN` và làm sai mẫu số của `MAD`. `.reindex(..., fill_value=0)` đảm bảo luôn đủ đúng 9 ô (`1..9`) hoặc 10 ô (`0..9`). Kiểm tra `tong == 0` để tránh chia cho `0` khi mảng rỗng.

---

## Nhóm 3: Mô phỏng nhiễu `MucNhieu` (`phan_tich.py`)

### Câu 11: Vì sao `MucNhieu` đổi từ sinh `10**U(2, 8)` sang `rng.multinomial(n, ky_vong, size=self.so_lan)`? Hai cách có tương đương không?
- **Gợi ý trả lời:** Tương đương hoàn toàn về xác suất: mỗi số $10^U$ ($U$ đều trên đoạn có độ dài nguyên) rơi độc lập vào 9 ô chữ số theo đúng xác suất Benford $P(d)$, nên vector đếm 9 ô tuân đúng $\text{Multinomial}(n, P)$. Cách cũ *"sinh 10,8 triệu số thực rồi đếm"*, còn `multinomial` *"đếm thẳng luôn ra 9 ô"* nên bỏ qua chia khối bộ nhớ và giảm thời gian chạy toàn bộ pipeline xuống chỉ còn **~6 giây**.

### Câu 12: Hàm `rng.multinomial` có tính giai thừa `n!` trong công thức đa thức không? Sao chạy nhanh thế?
- **Gợi ý trả lời:** Không. Công thức $\frac{n!}{c_1!\cdots c_k!} \prod p_i^{c_i}$ chỉ là hàm xác suất trên giấy. Khi sinh mẫu, NumPy phân rã thành chuỗi **`k - 1 = 8` lần lấy mẫu Nhị thức (Binomial)** liên tiếp (ô cuối là phần dư), và mỗi bước Nhị thức lớn dùng thuật toán BTPE có chi phí gần $O(1)$ theo $n$, nên không phụ thuộc `n` lớn hay nhỏ.

### Câu 13: Trong `rng.multinomial(n, ky_vong, size=1000)`, `n` và `1000` khác gì nhau? Có bị nhầm khi mỗi nhóm có số video khác nhau không?
- **Gợi ý trả lời:** `n` là **số video hợp lệ thật của nhóm đang xét** (tổng 9 ô trên mỗi dòng luôn cộng lại đúng bằng `n`). `1000` (`so_lan`) chỉ là **số lượt mô phỏng lặp lại** để dựng được 1.000 giá trị `MAD` rồi tính phân vị 95%.

### Câu 14: Vì sao `mad_mo_phong(n)` lại khởi tạo lại `rng = np.random.default_rng(self.seed)` cho **mỗi `n`** thay vì tạo 1 lần trong `__init__`?
- **Gợi ý trả lời:** Để kết quả của một cỡ mẫu `n` **chỉ phụ thuộc vào chính `n` và `seed`**, không phụ thuộc thứ tự duyệt các nhóm trong DataFrame. Đảo thứ tự dòng hay gọi `phan_vi(647)` trước hay sau `phan_vi(595)` đều cho ra đúng một con số `pv95(647)`.

### Câu 15: `_bo_nho` (cache) dùng để làm gì? Vì sao không lưu cache theo tên nhóm `(quoc_gia, danh_muc)` mà lưu theo `n`?
- **Gợi ý trả lời:** Vì khi mô phỏng dưới giả thuyết không $H_0$, cả 44 nhóm dùng chung đúng một bộ `ky_vong` Benford — thứ duy nhất khác nhau là `n`. Lưu cache theo `n` giúp 2 nhóm khác tên nhưng cùng cỡ `n` (hoặc lần chạy lại `cach="cuoi"`, hoặc `bang_nhieu_nen`) dùng lại ngay mảng 1.000 `MAD`, vừa nhanh vừa đảm bảo nhất quán.

---

## Nhóm 4: `KetQuaNhom`, `PhanTichBenford`, Kiểm thử & Mở rộng

### Câu 16: Tại sao phải tách riêng lớp `KetQuaNhom` và định nghĩa `__lt__`?
- **Gợi ý trả lời:** `KetQuaNhom` đóng gói kết quả của một nhóm (`so_video`, `mad_dau`, `mad_hai`, `pv95_nhieu`, `muc_nigrini`, property `ty_so_nhieu`). Định nghĩa `__lt__` so sánh theo `ty_so_nhieu` giúp `tong_hop` chỉ cần gọi `cac_ket_qua.sort(reverse=True)` chuẩn của Python để xếp hạng từ lệch nhất đến khớp nhất.

### Câu 17: Vì sao trong `chon_mot_dong` lại dùng `kind="mergesort"` và `keep="first"/"last"` theo cặp `(quoc_gia, video_id)`?
- **Gợi ý trả lời:** `mergesort` là thuật toán sắp xếp **ổn định** (*stable sort*): nếu hai dòng có cùng `trending_date`, thứ tự gốc được giữ nguyên → kết quả hoàn toàn xác định giữa các lần chạy. Khoá phải gồm `quoc_gia` vì cùng một `video_id` có thể lên trending ở cả Mỹ và Đức — mỗi nước cần giữ riêng 1 dòng.

### Câu 18: Trong `tra_loi`, vì sao tính `spearman` bằng `chung["a"].rank().corr(chung["b"].rank())` mà không dùng `scipy`? Sao lại có điều kiện `len(chung) < 3`?
- **Gợi ý trả lời:** Theo định nghĩa, tương quan thứ hạng Spearman chính là tương quan Pearson tính trên thứ hạng — dùng sẵn `.rank().corr()` của pandas giúp **không phải thêm phụ thuộc `scipy`**. Khi dưới 3 cặp điểm, tương quan của 2 điểm phân biệt luôn chỉ là `+1` hoặc `-1` nên không có ý nghĩa thống kê → trả `NaN` (và đổi thành `None` / `null` khi xuất JSON).

### Câu 19: Vì sao hàm công khai `tong_hop(df, theo)` và `tra_loi_cau_hoi(df)` lại gọi `PhanTichBenford(CauHinh.tu_tep())` mỗi lần thay vì dùng biến toàn cục?
- **Gợi ý trả lời:** Đúng quy ước không để tác dụng phụ / trạng thái toàn cục khi import mô-đun; mỗi hàm vỏ tự đọc cấu hình mặc định rồi uỷ quyền cho lớp `PhanTichBenford`. Trong khi đó CLI `chay.py` tạo **1 đối tượng `PhanTichBenford` duy nhất** dùng chung cho cả `b1`, `b2`, `b3`, `JSON`, `b4`, `b5` và vẽ biểu đồ để tận dụng cache `_bo_nho`.

### Câu 20: Vì sao bộ kiểm thử `test_phan_tich.py` phải kiểm tra cả ca *"nhóm nhỏ bị loại nhưng bảng rỗng vẫn đủ cột"* và *"chạy 2 lần cho cùng kết quả"*?
- **Gợi ý trả lời:**
  - **Nhóm nhỏ bị loại (`head(50)`):** phân biệt rõ *dữ liệu hợp lệ nhưng chưa đủ 300 video* (trả DataFrame rỗng vẫn giữ đủ schema cột `COT_KET_QUA` để code phía sau không bị `KeyError`) với *thiếu cột bắt buộc* (phải báo `ThieuCotError`) và *bảng đầu vào rỗng* (phải báo `DuLieuRongError`).
  - **Tính tái lập (`kq1 == kq2`):** xác minh cơ chế cố định `seed = 2018` hoạt động đúng, đảm bảo không có tính ngẫu nhiên không kiểm soát trong chương trình.
