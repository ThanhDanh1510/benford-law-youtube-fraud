# Lời thuyết trình TV3 — Lưu Thành Danh

**MSSV:** 24280055. **Phần trình bày của bạn:** trang 5–6 trong [SLIDE.pdf](SLIDE.pdf).

Bản này bám theo code và slide tại commit `56464f6` trên `main`. Lời nói chỉ dành cho **slide 5–6**, dự kiến khoảng **3 phút**: slide 5 khoảng 1 phút 15 giây, slide 6 khoảng 1 phút 45 giây. Phần code và toán được lồng vào để giải thích vai trò các lớp; kết quả chi tiết để người trình bày slide sau tiếp tục. Thời gian thực tế tùy nhịp nói, nên bấm giờ khi luyện. Các dòng in nghiêng trong ngoặc là thao tác, không đọc thành lời. Phần từ “Tờ nhắc nhanh” trở xuống chỉ dùng để chuẩn bị.

**Lưu ý phân công:** trên slide hiện tại, trang 5 vẫn ghi người trình bày là Lê Nguyễn Thanh Phong. Tài liệu này thêm lời nói để bạn sử dụng; file slide chưa được sửa phân công.

## Trang 5 — Sơ đồ quan hệ giữa các lớp

*(Chỉ ChuongTrinh ở trên, rồi lần lượt chỉ bốn bộ xử lý từ trái sang phải.)*

Sau phần làm sạch, đây là cách các lớp trong chương trình phối hợp với nhau.

Ở trên cùng là `ChuongTrinh`, phụ trách gọi lần lượt các bước nạp dữ liệu, làm sạch, phân tích và vẽ biểu đồ. Còn việc xử lý cụ thể được giao cho các lớp ở bên dưới.

*(Chỉ BoNapDuLieu và hai loại nguồn.)*

Đầu tiên, `BoNapDuLieu` đọc CSV chứa thông tin video và JSON chứa tên danh mục, rồi ghép thành một bảng. Hai loại nguồn này cùng kế thừa `NguonDuLieu`.

*(Chỉ BoLamSach và ThongKeLamSach.)*

Bảng ghép được đưa vào `BoLamSach` để xử lý dữ liệu. Còn `ThongKeLamSach` so sánh bảng trước và sau để thống kê các thay đổi.

*(Dừng lâu hơn ở PhanTichBenford, MucNhieu và hai lớp chữ số.)*

Tiếp theo là phần phân tích em phụ trách. Trong code, hàm `tong_hop` của `PhanTichBenford` chọn ngày đầu của mỗi video, chia nhóm theo quốc gia và danh mục, rồi gọi `danh_gia_nhom` để tính kết quả.

Ở bước này, các lớp chữ số cung cấp tỷ lệ quan sát và tỷ lệ kỳ vọng. `MucNhieu` cung cấp mốc nhiễu theo cỡ mẫu. Phần phân tích kết hợp chúng để xếp hạng các nhóm.

*(Chỉ BoVeBieuDo và MoTaTrending.)*

Cuối cùng, `BoVeBieuDo` sử dụng phần phân tích và `MoTaTrending` để tạo các hình kết quả.

Em sẽ lấy chính nhánh phân tích này để giải thích rõ hơn hai quan hệ trên sơ đồ.

## Trang 6 — Khi nào kế thừa, khi nào chứa

*(Chỉ sang hai lớp kiểm tra chữ số ở cột trái.)*

Với kế thừa, `ChuSoDau` và `ChuSoThuHai` đều là một loại kiểm tra chữ số. Chúng dùng chung cách đếm tỷ lệ, nhưng mỗi lớp có cách lấy chữ số và tỷ lệ kỳ vọng riêng.

Ví dụ, với 1.250 lượt xem, chữ số đầu là một, chữ số thứ hai là hai. Sau khi trích chữ số của cả nhóm, chương trình đếm xem mỗi chữ số chiếm bao nhiêu phần trăm rồi so với tỷ lệ Benford. Chẳng hạn, tỷ lệ kỳ vọng của chữ số đầu là một vào khoảng 30,1%.

Hàm `tinh_mad` lấy độ chênh tuyệt đối ở từng chữ số rồi tính trung bình. Như vậy, MAD mô tả độ lệch của phân phối chữ số trong cả nhóm.

*(Chỉ sang cột phải.)*

Còn quan hệ chứa thể hiện ở việc `PhanTichBenford` có một `MucNhieu`. Lý do cần lớp này là nhóm ít video vẫn có thể lệch khá nhiều chỉ do lấy mẫu.

Trong code mới, em dùng `multinomial` để mô phỏng trực tiếp số lượng của chín chữ số theo xác suất Benford. Với mỗi cỡ mẫu, chương trình mô phỏng 1.000 lần, tính MAD từng lần và lấy phân vị 95 làm mốc P95. Kết quả được lưu theo cỡ mẫu để dùng lại.

Sau đó, chương trình tính R bằng MAD quan sát chia cho P95. R lớn hơn một nghĩa là độ lệch đã vượt mốc nhiễu này. Đây cũng là cách hai lớp phối hợp: một bên đánh giá dữ liệu, một bên cung cấp mốc so sánh.

*(Chuyển trang.)*

Từ cách tính đó, phần tiếp theo sẽ cho thấy các nhóm video thực tế lệch đến đâu.

## Tờ nhắc nhanh khi luyện nói

Không cần học thuộc từng chữ. Chỉ cần nhớ thứ tự các ý dưới đây, rồi diễn đạt lại bằng cách nói quen thuộc của mình.

| Trang | Mạch cần nhớ | Số cần nhớ |
|---|---|---|
| 5 | ChuongTrinh điều phối → các bước có lớp phụ trách → nhánh phân tích dùng mức nhiễu và kiểm tra chữ số | Chỉ theo luồng chính, không đọc hết các ô và ký hiệu |
| 6 | Kế thừa: hai phép kiểm tra → ví dụ 1.250 → tỷ lệ và MAD → quan hệ chứa với MucNhieu → mô phỏng và P95 → R | P(đầu là 1) ≈ 30,1%; 1.000 lần; R = MAD/P95 |

Ở trang 5, nói tên `tong_hop` và `danh_gia_nhom` một lần để nối sơ đồ với code. Không cần đọc từng phương thức của mọi lớp. Ở trang 6, chỉ vào cặp lớp chữ số khi giải thích tỷ lệ/MAD, rồi sang `MucNhieu` khi nói mô phỏng/P95. Phần toán là ví dụ giải thích trách nhiệm lớp, không cần đọc toàn bộ công thức ký hiệu thành lời.

Canh khoảng 1 phút 15 giây cho trang 5 và 1 phút 45 giây cho trang 6. Đây là mốc luyện nói, không phải thời lượng đã đo. Nếu bị giới hạn chặt, rút câu về xác suất 30,1% hoặc tên hàm `danh_gia_nhom`, giữ mạch trích chữ số → MAD → mô phỏng → P95 → R.

### Công thức để hiểu khi nói, không cần thêm vào slide

Với chữ số đầu d từ 1 đến 9:

```text
p_d = log10(1 + 1/d)             # xác suất Benford kỳ vọng
f_d = số lần xuất hiện d / n     # tỷ lệ quan sát trong nhóm
MAD = sum(abs(f_d - p_d)) / 9
P95 = phân vị 95% của 1.000 MAD mô phỏng cùng cỡ mẫu n
R   = MAD / P95
```

Trong code: `ty_le_ky_vong` cung cấp p, `ty_le_quan_sat` cung cấp f, `tinh_mad` tính độ lệch, `MucNhieu.phan_vi(n)` cung cấp P95, `KetQuaNhom.ty_so_nhieu` tính R. Với chữ số thứ hai, có 10 chữ số và công thức kỳ vọng khác; R hiện tại dùng MAD chữ số đầu.

## Hiểu kỹ sơ đồ trang 5 — phần chuẩn bị, không đọc hết khi nói

### 1. Sơ đồ lớp và luồng dữ liệu có liên quan nhưng khác cách đọc

Sơ đồ trên slide mô tả **quan hệ giữa các lớp**. Một đường nối có thể biểu diễn kế thừa, giữ một đối tượng hoặc gọi phương thức; không phải đường nào cũng có nghĩa “bảng dữ liệu đi qua đây”. Vị trí một ô nằm dưới ô khác cũng không tự động có nghĩa là lớp con.

Luồng dữ liệu chính có thể đọc riêng như sau:

```text
CSV video + JSON danh mục
        ↓ BoNapDuLieu.nap()
Bảng ghép
        ↓ BoLamSach.lam_sach()
Bảng sạch ──→ ThongKeLamSach đối chiếu với bảng ghép
        ↓ PhanTichBenford: chọn ngày → chia nhóm → đánh giá
Bảng độ lệch + kết quả trả lời câu hỏi
        ↓ BoVeBieuDo dùng lại phần phân tích và MoTaTrending
Các hình kết quả
```

Trong chương trình thật, `ChuongTrinh` còn đọc/ghi các tệp trung gian giữa các bước. Không nên hiểu là đối tượng bộ nạp tự gọi bộ làm sạch, rồi bộ làm sạch tự gọi bộ phân tích.

### 2. Cách hiểu các ký hiệu trong chú giải của slide

| Ký hiệu | Cách hiểu khi giải thích | Ví dụ trong code |
|---|---|---|
| Ô xanh, chữ nghiêng | Lớp trừu tượng: quy định giao diện và có thể cung cấp xử lý chung; không tạo trực tiếp khi còn phương thức trừu tượng | `NguonDuLieu`, `KiemTraChuSo` |
| Tam giác rỗng | Kế thừa; đầu tam giác chỉ về lớp cha | `ChuSoDau` và `ChuSoThuHai` kế thừa `KiemTraChuSo` |
| Thoi rỗng | Theo quy ước của slide: lớp nhận đối tượng có sẵn qua `__init__` và giữ để sử dụng | `BoVeBieuDo(phan_tich, mo_ta, dpi)` |
| Thoi đặc | Theo quy ước của slide: lớp tự tạo thành phần trong `__init__` | `PhanTichBenford` tự tạo `self.nhieu = MucNhieu(...)` |
| Nét đứt | Quan hệ sử dụng/gọi trong quá trình chạy | `ChuongTrinh.giai_doan_lam_sach()` tạo và gọi `BoLamSach` |

Hình thoi nằm ở phía đối tượng giữ thành phần. Đây là cách ký hiệu thiết kế trong slide; Python không tự buộc vòng đời hay cấm chia sẻ đối tượng chỉ vì sơ đồ vẽ hình thoi đặc.

### 3. Vai trò và tương tác của từng nhánh

**Nhánh nạp.** `NguonCsvTrending` đọc dữ liệu video; `NguonJsonDanhMuc` đọc danh mục. Cả hai thực hiện `doc()` nhưng mỗi loại trả bảng có nội dung khác nhau. `BoNapDuLieu` giữ danh sách nguồn, đọc và ghép các bảng. Giao diện chung giúp bộ nạp gọi nguồn theo cùng một cách; nó không có nghĩa CSV và JSON phải có cùng lược đồ.

**Nhánh làm sạch.** `BoLamSach` nhận bảng ghép và trả bảng sạch. `ThongKeLamSach` nhận cả `truoc` và `sau` để tính số ô thiếu, dòng trùng, sai kiểu và danh mục chuẩn hóa. Hai lớp này không kế thừa nhau; chúng thực hiện hai nhiệm vụ phối hợp trong cùng giai đoạn.

**Nhánh phân tích.** `PhanTichBenford` có ba thành phần chính: `chu_so_dau`, `chu_so_hai`, `nhieu`. Hai đối tượng đầu trích chữ số và cung cấp tỷ lệ kỳ vọng. `MucNhieu` nhận đối tượng kiểm tra chữ số đầu để lấy xác suất Benford, mô phỏng bộ đếm bằng `multinomial`, rồi tính P95. Vì vậy, `MucNhieu` không cần biết video thuộc kênh hay quốc gia nào; nó cần cỡ mẫu và phân phối chữ số kỳ vọng.

`PhanTichBenford` ghép MAD quan sát với P95, tạo `KetQuaNhom`, sau đó sắp giảm theo tỷ số R. `KetQuaNhom` có trong code TV3 nhưng không được vẽ trên slide 5; nếu thầy hỏi thì giải thích đây là lớp giữ kết quả của một nhóm và hỗ trợ so sánh/xuất dòng bảng.

**Nhánh mô tả và biểu đồ.** `MoTaTrending` giữ đối tượng `PhanTichBenford` để dùng lại các thao tác chọn video, trích chữ số và tính tỷ số nhiễu. `BoVeBieuDo` nhận cả đối tượng phân tích lẫn mô tả để tạo các hình. `MoTaTrending` không phải lớp con của `BoVeBieuDo`, dù nằm gần hoặc bên dưới nó trên slide.

### 4. Một nhóm thật đi qua nhánh TV3 như thế nào?

Lấy nhóm **Science & Technology của Đức** làm ví dụ:

1. Sau khi có bảng sạch, `chon_mot_dong(..., cach="dau")` giữ ngày đầu của mỗi cặp quốc gia–video. `tong_hop` chia theo quốc gia và danh mục, thu được nhóm 647 video dùng được.
2. `ChuSoDau.trich()` lấy chữ số đầu của lượt xem; `ty_le_quan_sat()` đếm và chuẩn hóa thành chín tỷ lệ. So với `ty_le_ky_vong`, nhóm có MAD khoảng **0,052103**.
3. `MucNhieu.phan_vi(647)` lấy hoặc mô phỏng 1.000 bộ đếm theo xác suất Benford, mỗi bộ có tổng 647. Nó trả P95 khoảng **0,014058**. Đây là số mô phỏng tham chiếu, không thay thế lượt xem thật.
4. `KetQuaNhom` giữ khóa nhóm, số video, hai MAD, P95 và nhãn Nigrini. Property `ty_so_nhieu` chia MAD đầu cho P95, được khoảng **3,71**.
5. `PhanTichBenford` xếp nhóm theo R và xuất bảng. Bộ vẽ dùng phần tính toán này để đưa R vào ô Science & Technology × DE ở slide 8.

Như vậy, một ý có thể nối xuyên suốt ba trang: **slide 5 cho biết lớp nào tạo ra số liệu; slide 7 giải thích mốc so sánh; slide 8 trình bày kết quả so sánh**.

### 5. Những câu dễ bị hỏi ngay trên sơ đồ

- **“Ai gọi ai?”** `ChuongTrinh` điều phối các giai đoạn. Trong giai đoạn phân tích, `PhanTichBenford` dùng các đối tượng kiểm tra chữ số và `MucNhieu`. Bộ vẽ dùng lại đối tượng phân tích và mô tả.
- **“Vì sao không cho tất cả vào ChuongTrinh?”** Mỗi lớp phụ trách một phần để dễ đọc, thay đổi và kiểm thử; `ChuongTrinh` tập trung vào thứ tự chạy và đọc/ghi kết quả.
- **“Có phải mọi lớp trên sơ đồ đều được tạo khi khởi động?”** Không. Constructor của `ChuongTrinh` tạo đối tượng phân tích và mô tả; bộ nạp, bộ làm sạch, thống kê và bộ vẽ được tạo ở các giai đoạn tương ứng.
- **“Bảng với hình dùng chung dữ liệu có nghĩa chỉ tính một lần không?”** Chúng dùng chung đối tượng/phương thức phân tích, nhưng một số bảng có thể được tính lại. Riêng mô phỏng MAD được cache theo cỡ mẫu nên có thể dùng lại.
- **“Sơ đồ đã liệt kê hết code chưa?”** Chưa. Đây là sơ đồ các quan hệ chính; cấu hình, ngoại lệ, `KetQuaNhom` và các hàm vỏ không được thể hiện hết.

## Chuẩn bị khi thầy hỏi về code

### Mô phỏng hiện tại hoạt động thế nào?

Code mới dùng `rng.multinomial`, tức sinh trực tiếp số lượng của từng chữ số theo xác suất Benford. Ví dụ, với nhóm 647 video, mỗi lần mô phỏng sinh ra chín số đếm có tổng bằng 647. Chia chúng cho 647 được tỷ lệ, từ đó tính một MAD. Làm 1.000 lần sẽ có 1.000 MAD để lấy phân vị 95.

Không cần sinh từng lượt xem vì phép tính này chỉ sử dụng số lần xuất hiện của các chữ số. Cách sinh số đếm trực tiếp cho đúng phân phối bộ đếm dưới giả định các chữ số được lấy độc lập theo xác suất Benford.

**Lưu ý về phiên bản:** không mô tả thuật toán hiện tại là sinh `10**uniform(2,8)` hay chia thành từng khối số. Đó là cách làm cũ. Tham số `khoang_log10` vẫn còn trong chữ ký và cấu hình, nhưng `mad_mo_phong` hiện tại không sử dụng nó để sinh mẫu.

### Vì sao phải xét cỡ mẫu?

Vì nhóm ít video thường có tỷ lệ chữ số dao động mạnh hơn. Nếu áp cùng một ngưỡng MAD cho mọi nhóm, nhóm nhỏ có thể bị báo lệch do dao động lấy mẫu, còn nhóm lớn có thể có độ lệch đáng chú ý nhưng vẫn dưới ngưỡng cố định.

### Vì sao mỗi video chỉ giữ một dòng?

Vì một video có thể xuất hiện trên Trending nhiều ngày. Giữ mọi ngày sẽ khiến video đó được đếm nhiều lần. Phân tích chính chọn ngày đầu theo khóa quốc gia và video; ngày cuối được dùng để kiểm tra độ ổn định của thứ hạng.

### Chữ số thứ hai có tham gia xếp hạng không?

Code tính cả MAD chữ số đầu và MAD chữ số thứ hai. Tuy nhiên, tỷ số R và bảng xếp hạng hiện tại dùng MAD chữ số đầu; MAD chữ số thứ hai là kết quả bổ sung.

### Vì sao dùng cache và seed?

Cache lưu mảng MAD theo cỡ mẫu `n`. Các nhóm cùng cỡ mẫu dùng lại kết quả thay vì mô phỏng lại. Seed 2018 giúp tái lập kết quả với cùng môi trường và thuật toán. Mỗi cỡ mẫu khởi tạo lại RNG theo seed, nên kết quả không phụ thuộc thứ tự gọi các cỡ mẫu.

### R nhỏ hơn một có chứng minh dữ liệu đúng Benford không?

Chưa thể kết luận như vậy. Nó chỉ cho biết MAD chưa vượt mốc mô phỏng được chọn. Điều này cũng phụ thuộc cỡ mẫu và khả năng phát hiện độ lệch của phương pháp.

### “Ngưỡng Nigrini sai 13 nhóm” nghĩa là gì?

Nghĩa là có 13 nhóm mà cách phân loại tại ngưỡng MAD 0,012 khác với cách phân loại theo R lớn hơn một. Đây không phải 13 trường hợp đã xác minh có hoặc không có gian lận. Mốc P95 cũng có sai số mô phỏng và không phải chuẩn đúng tuyệt đối.

### Vì sao chọn ngưỡng tối thiểu 300 video?

Đây là ngưỡng phân tích nhóm đã chốt trong cấu hình dự án để hạn chế các nhóm quá nhỏ. Nó không phải quy tắc đảm bảo rằng cứ đủ 300 video là có thể kết luận chắc chắn. Chương trình vẫn tính mốc nhiễu riêng theo cỡ mẫu thực tế.

## Số liệu để đối chiếu, không cần đọc hết khi trình bày

| Chỉ số | Giá trị ở bản hiện tại |
|---|---|
| Science & Technology, Đức | 647 video |
| MAD chữ số đầu của nhóm này | 0,052103 |
| P95 của nhóm này | 0,014058 |
| Tỷ số R của nhóm này | 3,706202, làm tròn thành 3,71 |
| Nhóm khớp nhất theo R | Howto & Style, Mỹ |
| R của nhóm khớp nhất | 0,404899, xấp xỉ 0,405 |
| Tỷ số giữa R lớn nhất và nhỏ nhất | Khoảng 9,2 lần, dùng giá trị chưa làm tròn để chia |
| Spearman thứ hạng ngày đầu–ngày cuối | 0,82 |

Không dùng lại các số 3,80; 9,3 hay 0,83 của phiên bản mô phỏng cũ khi trình bày slide hiện tại.

## Nguồn đối chiếu

- [Slide trang 5–8](SLIDE.pdf): nội dung trình bày và phân công trên trang bìa.
- [Code phân tích](../src/benford_trending/phan_tich.py): `MucNhieu`, `KetQuaNhom`, `PhanTichBenford`.
- [Code kiểm tra chữ số](../src/benford_trending/lop_co_so.py): `KiemTraChuSo`, `ChuSoDau`, `ChuSoThuHai`.
- [Bảng kết quả ngày đầu](../ket_qua/bang/b1_do_lech_theo_nhom_ngay_dau.csv): MAD, P95, R và số video.
- [Tóm tắt kết quả](../ket_qua/tom_tat.json): số nhóm vượt mốc, báo động giả, bỏ sót và Spearman.
