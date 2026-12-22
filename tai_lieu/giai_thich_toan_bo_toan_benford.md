# Toàn bộ phần toán trong dự án Benford YouTube Trending

> Đối chiếu trực tiếp với mã nguồn mới nhất trên nhánh `main` (commit `56464f6`):
> - [lop_co_so.py](../src/benford_trending/lop_co_so.py)
> - [phan_tich.py](../src/benford_trending/phan_tich.py)
> - [ket_qua/tom_tat.json](../ket_qua/tom_tat.json)

---

## 1. Định luật Benford cho chữ số đầu tiên (`ChuSoDau.ty_le_ky_vong`)

### Công thức trong code
Với $d \in \{1, 2, \dots, 9\}$:

$$P(d) = \log_{10}\!\left(1 + \frac{1}{d}\right)$$

Trong [lop_co_so.py](../src/benford_trending/lop_co_so.py#L252-L266):
```python
chu_so = self.cac_chu_so   # np.arange(1, 10)
return pd.Series(np.log10(1 + 1 / chu_so), index=chu_so)
```

### Chứng minh vì sao có công thức này
1. Xét một số dương $x$ bất kỳ. Tách $\log_{10}(x)$ thành phần nguyên $m$ và phần lẻ (mantissa) $f$:
   $$\log_{10}(x) = m + f, \quad m \in \mathbb{Z},\quad f \in [0, 1)$$
   Khi đó $x = 10^m \times 10^f$.
2. Vì $10^m$ chỉ dịch dấu phẩy thập phân, **chữ số đầu của $x$ chính là chữ số đầu của $10^f$** (một số nằm trong $[1, 10)$).
3. Chữ số đầu bằng $d$ khi và chỉ khi:
   $$d \le 10^f < d + 1 \iff \log_{10}(d) \le f < \log_{10}(d + 1)$$
4. Với nhiều tập dữ liệu tự nhiên trải rộng qua nhiều bậc thập phân (hoặc tăng trưởng theo tỷ lệ phần trăm), phần lẻ $f = \log_{10}(x) \bmod 1$ phân bố **đều trên đoạn $[0, 1)$**. Do đó xác suất bằng đúng độ dài đoạn:
   $$P(d) = \log_{10}(d + 1) - \log_{10}(d) = \log_{10}\!\left(\frac{d + 1}{d}\right) = \log_{10}\!\left(1 + \frac{1}{d}\right)$$

### Chứng minh tổng xác suất luôn bằng 1 (tổng lồng nhau / telescoping)
$$\sum_{d=1}^{9} P(d) = \sum_{d=1}^{9} \big(\log_{10}(d + 1) - \log_{10}(d)\big) = \log_{10}(10) - \log_{10}(1) = 1 - 0 = 1$$

### Ví dụ cụ thể
- $d = 1$: $\log_{10}(2) \approx 0{,}30103$ (`30,10%`)
- $d = 2$: $\log_{10}(3/2) \approx 0{,}17609$ (`17,61%`)
- $d = 9$: $\log_{10}(10/9) \approx 0{,}04576$ (`4,58%`)

> **Vì sao dùng?** Trên dữ liệu tăng trưởng theo tỷ lệ (như lượt xem video YouTube đi từ hàng trăm đến hàng trăm triệu), đi từ `1.000 → 2.000` phải tăng **+100%**, còn `9.000 → 10.000` chỉ tăng **+11%**, nên số liệu nằm lại ở chữ số đầu `1` lâu hơn hẳn chữ số đầu `9`.

---

## 2. Định luật Benford cho chữ số thứ hai (`ChuSoThuHai.ty_le_ky_vong`)

### Công thức trong code
Với $d \in \{0, 1, \dots, 9\}$:

$$P_2(d) = \sum_{k=1}^{9} \log_{10}\!\left(1 + \frac{1}{10k + d}\right)$$

Trong [lop_co_so.py](../src/benford_trending/lop_co_so.py#L310-L325):
```python
k = np.arange(1, 10)[:, None]       # shape (9, 1): chữ số đầu k = 1..9
d = self.cac_chu_so[None, :]        # shape (1, 10): chữ số thứ hai d = 0..9
ty_le = np.log10(1 + 1 / (10 * k + d)).sum(axis=0)  # broadcasting (9, 10) -> sum theo k
return pd.Series(ty_le, index=self.cac_chu_so)
```

### Chứng minh vì sao có công thức này
1. Hai chữ số đầu tiên của một số $x \ge 10$ tạo thành số có 2 chữ số $t = 10k + d$, với $k \in \{1, \dots, 9\}$ (chữ số đầu) và $d \in \{0, \dots, 9\}$ (chữ số thứ hai).
2. Cũng với cùng lập luận phần lẻ $f \sim \text{Uniform}(0, 1)$:
   $$10k + d \le 10 \cdot 10^f < 10k + d + 1 \iff \log_{10}(10k + d) - 1 \le f < \log_{10}(10k + d + 1) - 1$$
   Nên xác suất của cặp hai chữ số đầu $(k, d)$ là:
   $$P(k, d) = \log_{10}(10k + d + 1) - \log_{10}(10k + d) = \log_{10}\!\left(1 + \frac{1}{10k + d}\right)$$
3. Để tìm xác suất chữ số thứ hai bằng $d$ bất kể chữ số đầu $k$ là gì, ta áp dụng **quy tắc cộng xác suất toàn phần** trên $k = 1, \dots, 9$:
   $$P_2(d) = \sum_{k=1}^{9} P(k, d) = \sum_{k=1}^{9} \log_{10}\!\left(1 + \frac{1}{10k + d}\right)$$

### Chứng minh tổng xác suất luôn bằng 1
$$\sum_{d=0}^{9} P_2(d) = \sum_{t=10}^{99} \big(\log_{10}(t + 1) - \log_{10}(t)\big) = \log_{10}(100) - \log_{10}(10) = 2 - 1 = 1$$

### Ví dụ cụ thể
- $d = 0$: $P_2(0) \approx 0{,}11968$ (`11,97%`)
- $d = 9$: $P_2(9) \approx 0{,}08500$ (`8,50%`)

> **Vì sao dùng?** Phân phối chữ số thứ hai bớt dốc hơn chữ số đầu nhưng vẫn nghiêng về số nhỏ (`11,97%` cho `0` so với `8,50%` cho `9`). Mã nguồn tính thêm `mad_hai` để đối chiếu bổ sung bên cạnh `mad_dau`.

---

## 3. Tìm bậc mũ thập phân và tách chữ số (`_so_mu`, `trich_mang`)

### Công thức trong code ([lop_co_so.py](../src/benford_trending/lop_co_so.py#L220-L345))
- **Bậc mũ thập phân** $\mu$ sao cho $10^\mu \le x < 10^{\mu+1}$:
  ```python
  mu = np.floor(np.log10(mang)).astype(int)
  mu[mang >= np.power(10.0, mu + 1)] += 1
  mu[mang < np.power(10.0, mu)] -= 1
  ```
- **Chữ số đầu** ($x \ge 1$):
  $$d_1(x) = \left\lfloor \frac{x}{10^\mu} \right\rfloor \in \{1, \dots, 9\}$$
- **Chữ số thứ hai** ($x \ge 10$):
  $$d_2(x) = \left\lfloor \frac{x}{10^{\mu - 1}} \right\rfloor \bmod 10 \in \{0, \dots, 9\}$$

### Chứng minh đúng đắn
- Do $10^\mu \le x < 10^{\mu + 1}$, chia cả ba vế cho $10^\mu > 0$ được $1 \le \frac{x}{10^\mu} < 10$ → phần nguyên $\lfloor x / 10^\mu \rfloor$ đúng bằng **chữ số đầu tiên** ($1\dots 9$).
- Chia cả ba vế cho $10^{\mu - 1} > 0$ được $10 \le \frac{x}{10^{\mu - 1}} < 100$ → phần nguyên là số có 2 chữ số $\overline{d_1 d_2}$, lấy $\bmod\ 10$ sẽ cô lập đúng **chữ số thứ hai** $d_2$ ($0\dots 9$).

### Ví dụ với $x = 91.280$
- $\log_{10}(91280) \approx 4{,}960376 \Rightarrow \mu = 4$.
- Chữ số đầu: $\lfloor 91280 / 10^4 \rfloor = \lfloor 9{,}128 \rfloor = \mathbf{9}$.
- Chữ số thứ hai: $\lfloor 91280 / 10^3 \rfloor \bmod 10 = \lfloor 91{,}28 \rfloor \bmod 10 = 91 \bmod 10 = \mathbf{1}$.

### Vì sao phải có 2 dòng sửa sai số dấu phẩy động trong `_so_mu`?
Trên máy tính chuẩn IEEE-754, `np.log10(1000.0)` có thể cho ra `2.9999999999999996` (hụt một chút so với `3.0`). Khi đó `floor` sẽ ra sai là `2` thay vì `3`. Hai dòng:
- `mu[mang >= 10**(mu + 1)] += 1` (sửa trường hợp bị làm tròn xuống sai)
- `mu[mang < 10**mu] -= 1` (sửa trường hợp bị làm tròn lên sai)

đảm bảo bất đẳng thức $10^\mu \le x < 10^{\mu + 1}$ luôn đúng tuyệt đối ở các mốc lũy thừa của $10$.

### Vì sao dùng giá trị đánh dấu (sentinel) `-1`?
Vì số `0` là một **chữ số hợp lệ** ở vị trí thứ hai (ví dụ `100` có `d_2 = 0`). Nếu dùng `0` để đánh dấu *"không trích được"*, các số có chữ số thứ hai bằng `0` sẽ bị lọc nhầm mất. Dùng `-1` rồi lọc `chu_so >= 0` giúp loại đúng phần tử không hợp lệ mà vẫn giữ nguyên chữ số `0`.

---

## 4. Tỷ lệ quan sát và Độ lệch tuyệt đối trung bình (`MAD`)

### Công thức trong code
- **Tỷ lệ quan sát** ([lop_co_so.py](../src/benford_trending/lop_co_so.py#L201-L217)):
  $$p(d) = \frac{c_d}{n}, \quad n = \sum_{d \in D} c_d$$
  với $c_d$ là số lần chữ số $d$ xuất hiện; nếu $n = 0$ trả về vector `0.0`.
- **MAD** ([phan_tich.py](../src/benford_trending/phan_tich.py#L176-L190)):
  $$\text{MAD} = \frac{1}{|D|} \sum_{d \in D} \big|p(d) - P(d)\big|$$
  - Với chữ số đầu: $D = \{1, \dots, 9\} \Rightarrow |D| = 9$.
  - Với chữ số thứ hai: $D = \{0, \dots, 9\} \Rightarrow |D| = 10$.

### Tính chất & lý do dùng
1. **Không âm và bằng 0 khi khớp hoàn toàn:** $\text{MAD} \ge 0$, và $\text{MAD} = 0 \iff p(d) = P(d)\ \forall d$.
2. **Dễ diễn giải:** giá trị $\text{MAD} = 0{,}012$ nghĩa là trung bình mỗi chữ số lệch **1,2 điểm phần trăm** so với chuẩn Benford.
3. **Không bị triệt tiêu dấu:** lấy trị tuyệt đối $|\cdot|$ để phần thiếu chữ số `1` và phần thừa chữ số `4` đều cộng dồn vào độ lệch thay vì tự bù trừ cho nhau.
4. **Luôn chia cho $|D|$ (`9` hoặc `10`), không chia cho $n$:** vì MAD là trung bình độ lệch trên **các ô chữ số**, không phải trên từng video.
5. **Bốn ngưỡng Nigrini cố định** trong `cau_hinh.yaml` (`[0.006, 0.012, 0.015]`):
   - `< 0.006`: `phu hop chat`
   - `[0.006, 0.012)`: `chap nhan duoc`
   - `[0.012, 0.015)`: `bien`
   - `>= 0.015`: `khong phu hop`

> **Vì sao chọn MAD thay vì kiểm định $\chi^2$?** Thống kê $\chi^2 = n \sum \frac{(p(d) - P(d))^2}{P(d)}$ nhân trực tiếp với $n$, nên khi $n$ rất lớn (hàng nghìn đến chục nghìn video), chỉ cần lệch rất nhỏ cũng cho p-value cực bé. Ngược lại, MAD không tự phình lên theo $n$, nhưng vẫn cần tính đến **nhiễu lấy mẫu khi $n$ nhỏ** (mục 5 bên dưới).

---

## 5. Mô phỏng nhiễu lấy mẫu bằng phân phối đa thức (`MucNhieu.mad_mo_phong`)

### Công thức trong code mới nhất ([phan_tich.py](../src/benford_trending/phan_tich.py#L37-L57))
```python
rng = np.random.default_rng(self.seed)
ky_vong = self.kiem_tra.ty_le_ky_vong.to_numpy(dtype=float)
dem = rng.multinomial(n, ky_vong, size=self.so_lan)   # shape: (1000, 9)
self._bo_nho[n] = np.mean(np.abs(dem / n - ky_vong), axis=1)  # shape: (1000,)
```

Với mỗi cỡ mẫu $n$:
- Lặp lại $M = 1.000$ lần độc lập dưới **giả thuyết không $H_0$** (*"dữ liệu tuân đúng định luật Benford"*).
- Mỗi lần sinh một vector đếm:
  $$(C_1, \dots, C_9) \sim \text{Multinomial}\big(n,\ (P(1), \dots, P(9))\big)$$
- Tính MAD của lần thứ $j$:
  $$\text{MAD}^{(j)} = \frac{1}{9} \sum_{d=1}^{9} \left|\frac{C_d^{(j)}}{n} - P(d)\right|$$
- Tính **trung vị** (`np.median`) và **phân vị 95%** (`np.quantile(..., 0.95)` — nội suy tuyến tính tại vị trí $0{,}95 \times (M - 1) = 949{,}05$ trên mảng đã sắp tăng dần).

### Chứng minh vì sao `Multinomial(n, P)` tương đương `10^U(a, b)` (bản cũ)
Trước PR #12, `MucNhieu` sinh ma trận $n$ số thực $10^{U(2, 8)}$ rồi trích chữ số và đếm bằng `bincount`. Xét về xác suất:
1. Mỗi số $x_i = 10^{U_i}$ với $U_i \sim \text{Uniform}(2, 8)$ rơi vào **đúng 1 trong 9 ô** chữ số $\{1, \dots, 9\}$.
2. Theo chứng minh ở mục 1, xác suất rơi vào ô $d$ của mọi $x_i$ đều giống nhau và bằng đúng $P(d)$.
3. $n$ biến $x_1, \dots, x_n$ được sinh **độc lập**.

Theo đúng định nghĩa của **phân phối đa thức**, vector đếm $(C_1, \dots, C_9)$ của $n$ phép thử độc lập cùng xác suất $(P(1), \dots, P(9))$ tuân đúng phân phối $\text{Multinomial}(n, P)$.

**Lợi ích khi chuyển sang `rng.multinomial`:**
- Không phải sinh ma trận `(1000, n)` hàng triệu số thực và chia khối bộ nhớ (`SO_SO_MOI_KHOI`).
- Thời gian chạy toàn bộ pipeline `tat-ca` giảm xuống chỉ còn **~6 giây** (trong [tom_tat.json](../ket_qua/tom_tat.json)).

### Vì sao độ rộng nhiễu giảm tỉ lệ nghịch với $\sqrt{n}$?
Với mỗi chữ số $d$, số đếm $C_d \sim \text{Binomial}(n, P(d))$, nên tỷ lệ quan sát $p(d) = C_d / n$ có độ lệch chuẩn:

$$\sigma\big(p(d)\big) = \sqrt{\frac{P(d)\,(1 - P(d))}{n}} \propto \frac{1}{\sqrt{n}}$$

Khi $n$ tăng gấp **4 lần**, biên độ dao động ngẫu nhiên của MAD giảm khoảng **2 lần**. Vì vậy dùng một ngưỡng cứng `0.012` cho cả nhóm `n = 318` lẫn nhóm `n = 10.846` sẽ sai ở cả hai đầu (báo động giả ở nhóm nhỏ, bỏ sót ở nhóm lớn).

### Vai trò của `seed = 2018`
Mỗi cỡ mẫu $n$ đều khởi tạo lại `np.random.default_rng(self.seed)` rồi lưu kết quả vào `_bo_nho[n]`. Nhờ đó:
- Kết quả của một nhóm chỉ phụ thuộc $n$, **không phụ thuộc thứ tự duyệt nhóm**.
- Chạy lại chương trình luôn tái lập chính xác **từng byte**.

---

## 6. Tỷ số nhiễu $R$ và so sánh với ngưỡng Nigrini

### Công thức trong code ([phan_tich.py](../src/benford_trending/phan_tich.py#L109-L125))
$$R = \frac{\text{MAD}_{\text{quan sát}}}{P_{95}(n)}$$

Xử lý trường hợp biên: nếu $P_{95}(n) = 0$ thì trả về $+\infty$ khi $\text{MAD} > 0$, và trả về `0.0` khi $\text{MAD} = 0$.

### Cách diễn giải
- **$R > 1$:** độ lệch quan sát lớn hơn mức mà $95\%$ mẫu chuẩn Benford cùng cỡ $n$ có thể tạo ra → **vượt ngưỡng nhiễu**.
- **$R \le 1$:** chưa vượt quá mức dao động ngẫu nhiên có thể xảy ra ở cỡ mẫu $n$.

### Đếm sai lệch của ngưỡng Nigrini mốc giữa (`nguong[1] = 0.012`)
Trong `PhanTichBenford.tra_loi`:
- **Báo động giả (`so_bao_dong_gia_nigrini`):** $\text{MAD} \ge 0{,}012 \ \text{và}\ R \le 1$ → trên dữ liệu thật có **5 nhóm** (đều ở US, cỡ mẫu nhỏ).
- **Bỏ sót (`so_bo_sot_nigrini`):** $\text{MAD} < 0{,}012 \ \text{và}\ R > 1$ → trên dữ liệu thật có **8 nhóm** (như `Entertainment (DE)` có `n = 10.846`, MAD chỉ `0.0109` nhưng $R > 3$).

### So sánh nhóm lệch nhất và khớp nhất (số liệu `main` tại `56464f6`)
- Nhóm lệch nhất: `Science & Technology (DE)`, $n = 647$, $\text{MAD} = 0{,}0521$, $R = 3{,}71$.
- Nhóm khớp nhất: `Howto & Style (US)`, $n = 595$, $R = 0{,}405$ (làm tròn 2 chữ số là `0.40`).
- Tỷ số lệch trên khớp (tính từ giá trị gốc trước khi làm tròn): `3.71 / 0.405 ≈ 9.2` lần.

---

## 7. Hệ số tương quan thứ hạng Spearman (`PhanTichBenford.spearman`)

### Công thức trong code ([phan_tich.py](../src/benford_trending/phan_tich.py#L364-L380))
```python
chung = pd.DataFrame({"a": a, "b": b}).dropna()
if len(chung) < 3:
    return float("nan")
return float(chung["a"].rank().corr(chung["b"].rank()))
```

Gọi $r_i = \text{rank}(a_i)$ và $s_i = \text{rank}(b_i)$ là thứ hạng của nhóm thứ $i$ ở ngày đầu và ngày cuối (trên $m$ nhóm chung sau khi `dropna()`):

$$\rho = \text{Pearson}(r, s) = \frac{\sum_{i=1}^{m} (r_i - \bar{r})(s_i - \bar{s})}{\sqrt{\sum_{i=1}^{m} (r_i - \bar{r})^2}\;\sqrt{\sum_{i=1}^{m} (s_i - \bar{s})^2}}$$

*(Khi không có hai nhóm nào đồng hạng, công thức này rút gọn thành dạng quen thuộc $\rho = 1 - \frac{6\sum_{i=1}^{m} (r_i - s_i)^2}{m(m^2 - 1)}$.)*

### Lý do dùng
1. **Không cần cài thêm `scipy`:** tính trực tiếp bằng `.rank().corr()` có sẵn của `pandas`.
2. **Đo độ ổn định thứ tự, ít nhạy với ngoại lai:** khi kiểm tra lại bằng lượt xem ngày cuối, điều ta quan tâm là *"nhóm đứng đầu ngày đầu có còn đứng đầu ngày cuối không"* ($\rho \in [-1, 1]$).
3. **Điều kiện `len(chung) < 3`:** với 2 điểm khác nhau bất kỳ, tương quan luôn chỉ là `+1` hoặc `-1` nên không có ý nghĩa đo lường.
4. **Kết quả thực tế:** $\rho = \mathbf{0{,}82}$ giữa ngày đầu và ngày cuối trên 44 nhóm (thứ hạng khá ổn định).

---

## 8. Bảng tóm tắt đối chiếu Công thức ↔ Mã nguồn

| Khái niệm | Công thức | Vị trí trong code |
|---|---|---|
| Benford chữ số đầu | $P(d) = \log_{10}(1 + 1/d),\ d=1..9$ | `lop_co_so.py` — `ChuSoDau.ty_le_ky_vong` |
| Benford chữ số thứ hai | $P_2(d) = \sum_{k=1}^{9} \log_{10}(1 + 1/(10k+d)),\ d=0..9$ | `lop_co_so.py` — `ChuSoThuHai.ty_le_ky_vong` |
| Bậc mũ thập phân | $10^\mu \le x < 10^{\mu+1}$ (kèm sửa sai số `log10`) | `lop_co_so.py` — `KiemTraChuSo._so_mu` |
| Tách chữ số đầu / hai | $\lfloor x / 10^\mu \rfloor$ và $\lfloor x / 10^{\mu-1} \rfloor \bmod 10$ | `lop_co_so.py` — `ChuSoDau.trich_mang`, `ChuSoThuHai.trich_mang` |
| Tỷ lệ quan sát | $p(d) = c_d / n$ | `lop_co_so.py` — `KiemTraChuSo.ty_le_quan_sat` |
| MAD | $\frac{1}{\|D\|} \sum_{d \in D} \|p(d) - P(d)\|$ | `phan_tich.py` — `PhanTichBenford.tinh_mad` |
| Mô phỏng nhiễu $H_0$ | $C \sim \text{Multinomial}(n, P)$ lặp 1.000 lần | `phan_tich.py` — `MucNhieu.mad_mo_phong` |
| Trung vị & $P_{95}(n)$ | `median(MADs)`, `quantile(MADs, 0.95)` | `phan_tich.py` — `MucNhieu.trung_vi`, `MucNhieu.phan_vi` |
| Tỷ số nhiễu | $R = \text{MAD}_{\text{obs}} / P_{95}(n)$ | `phan_tich.py` — `KetQuaNhom.ty_so_nhieu`, `PhanTichBenford.ty_so_nhieu` |
| Tương quan thứ hạng | $\rho = \text{Pearson}(\text{rank}(a), \text{rank}(b))$ | `phan_tich.py` — `PhanTichBenford.spearman` |
