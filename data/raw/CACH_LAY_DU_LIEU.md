# Cách lấy dữ liệu thô

Tám tệp dữ liệu thô (khoảng 241 MB) đã nằm sẵn trong thư mục này, tải kho về là dùng được. Phần dưới ghi lại nguồn và mã băm để kiểm tra, hoặc để tải lại khi cần. Nguồn là bộ [Trending YouTube Video Statistics](https://www.kaggle.com/datasets/datasnaek/youtube-new) (Kaggle, tác giả datasnaek, giấy phép CC0-1.0). Không mở các tệp này bằng Excel rồi lưu lại.

```
kaggle datasets download datasnaek/youtube-new -f USvideos.csv -p data/raw
```

Lặp lại lệnh cho từng tệp, giải nén nếu Kaggle trả về `.zip`, rồi đối chiếu mã băm bằng `sha256sum data/raw/*` (Git Bash) hoặc `Get-FileHash -Algorithm SHA256` (PowerShell).

| Tệp | Kích thước (byte) | SHA-256 |
|---|---|---|
| `USvideos.csv` | 62756152 | `09b4eb71295752705e472ebefeac9d2afab4177b7a818af795dea62744a48eb2` |
| `CAvideos.csv` | 64067991 | `e7ff7f574d1e3d685e5a9406cde3ed2aa0b83d8f07d6d989e03c36d815f430b3` |
| `DEvideos.csv` | 63040138 | `d0685b5281a295bdb5cf114a278696a681c7feac1172ad523c31461beb1980ea` |
| `FRvideos.csv` | 51424708 | `cd318029a4b6d4ddd5f8ec644a790587e4fe692317e4f4adc7be503de7fbbb17` |
| `US_category_id.json` | 8496 | `2e892c5a5e48d284e40fd37de0313912264041aef8833e5323bd2b2fd08c7e25` |
| `CA_category_id.json` | 7911 | `b84afd7b659df4d7fa74ae7fbdfceb83fbacaafe8d857c7cc358fefed0b73205` |
| `DE_category_id.json` | 7911 | `b84afd7b659df4d7fa74ae7fbdfceb83fbacaafe8d857c7cc358fefed0b73205` |
| `FR_category_id.json` | 7911 | `b84afd7b659df4d7fa74ae7fbdfceb83fbacaafe8d857c7cc358fefed0b73205` |
