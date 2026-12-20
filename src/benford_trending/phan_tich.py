# -*- coding: utf-8 -*-
"""Phan tich Benford: muc nhieu lay mau, xep hang nhom, tra loi cau hoi, mo ta trending.

MTH10605 - Python cho Khoa hoc Du lieu.
"""

from __future__ import annotations

import logging

import numpy as np
import pandas as pd

from .cau_hinh import CauHinh
from .lop_co_so import (
    ChuSoDau, ChuSoThuHai, DuLieuRongError, KiemTraChuSo,
    ThamSoSaiError, ThieuCotError, kiem_tra_cot, kiem_tra_khong_rong,
)

_nhat_ky = logging.getLogger(__name__)
COT_KET_QUA = ["so_video", "mad_dau", "mad_hai", "muc_nigrini", "pv95_nhieu", "ty_so_nhieu"]


class MucNhieu:
    """MAD sinh ra chi do lay mau n so dung Benford, uoc bang mo phong va nho san theo n."""

    SO_SO_MOI_KHOI = 2_000_000

    def __init__(
        self, kiem_tra: KiemTraChuSo, so_lan: int, seed: int,
        phan_vi: float, khoang_log10: tuple[float, float],
    ) -> None:
        self.kiem_tra = kiem_tra
        self.so_lan, self.seed = int(so_lan), int(seed)
        self.muc_phan_vi = float(phan_vi)
        self.khoang_log10 = (float(khoang_log10[0]), float(khoang_log10[1]))
        self._bo_nho: dict[int, np.ndarray] = {}

    def mad_mo_phong(self, n: int) -> np.ndarray:
        """MAD cua so_lan mau, moi mau n so 10^U(a, b); moi n dung lai seed tu dau.

        Tham so:
            n: so luong so trong mot mau, tu 1 tro len.

        Tra ve:
            Mang so_lan gia tri MAD.

        Ngoai le:
            ThamSoSaiError: khi n nho hon 1.
        """
        if n < 1:
            raise ThamSoSaiError(f"co mau n phai tu 1 tro len, nhan {n}")
        if n in self._bo_nho:
            return self._bo_nho[n]
        rng = np.random.default_rng(self.seed)
        buoc = max(1, self.SO_SO_MOI_KHOI // n)
        cac_khoi = [
            self._mad_mot_khoi(rng, min(buoc, self.so_lan - i), n)
            for i in range(0, self.so_lan, buoc)
        ]
        self._bo_nho[n] = np.concatenate(cac_khoi) if cac_khoi else np.empty(0, dtype=float)
        return self._bo_nho[n]

    def _mad_mot_khoi(self, rng: np.random.Generator, so_dong: int, n: int) -> np.ndarray:
        """MAD cua so_dong mau, moi mau n so; dem chu so cua ca khoi bang mot lan bincount."""
        a, b = self.khoang_log10
        chu_so = self.kiem_tra.trich_mang(np.power(10.0, rng.uniform(a, b, size=(so_dong, n))))
        cac_chu_so = self.kiem_tra.cac_chu_so
        k = len(cac_chu_so)
        hang = np.broadcast_to(np.arange(so_dong)[:, None], chu_so.shape)
        hop_le = chu_so >= 0
        chi_so = hang[hop_le] * k + (chu_so[hop_le] - int(cac_chu_so[0]))
        dem = np.bincount(chi_so, minlength=so_dong * k).reshape(so_dong, k)
        tong = dem.sum(axis=1, keepdims=True)
        ty_le_obs = np.divide(dem, tong, out=np.zeros_like(dem, dtype=float), where=tong > 0)
        ky_vong = self.kiem_tra.ty_le_ky_vong.to_numpy(dtype=float)
        return np.mean(np.abs(ty_le_obs - ky_vong), axis=1)

    def phan_vi(self, n: int) -> float:
        """Phan vi muc_phan_vi cua MAD nhieu o co mau n.

        Tham so:
            n: co mau, tu 1 tro len.

        Tra ve:
            Gia tri phan vi, so thuc.

        Ngoai le:
            ThamSoSaiError: khi n nho hon 1.
        """
        return float(np.quantile(self.mad_mo_phong(n), self.muc_phan_vi))

    def trung_vi(self, n: int) -> float:
        """Trung vi cua MAD nhieu o co mau n.

        Tham so:
            n: co mau, tu 1 tro len.

        Tra ve:
            Gia tri trung vi, so thuc.

        Ngoai le:
            ThamSoSaiError: khi n nho hon 1.
        """
        return float(np.median(self.mad_mo_phong(n)))

    def __len__(self) -> int:
        """So co mau n da mo phong va dang nho."""
        return len(self._bo_nho)

    def __repr__(self) -> str:
        """Vi du MucNhieu(ChuSoDau(), so_lan=200, da_nho=12)."""
        return f"MucNhieu({self.kiem_tra!r}, so_lan={self.so_lan}, da_nho={len(self)})"


class KetQuaNhom:
    """Do lech Benford cua mot nhom; hai ket qua so sanh voi nhau theo ty so nhieu."""

    def __init__(
        self, khoa: dict[str, object], so_video: int, mad_dau: float,
        mad_hai: float, pv95_nhieu: float, muc_nigrini: str,
    ) -> None:
        self.khoa = dict(khoa)
        self.so_video = int(so_video)
        self.mad_dau, self.mad_hai = float(mad_dau), float(mad_hai)
        self.pv95_nhieu = float(pv95_nhieu)
        self.muc_nigrini = str(muc_nigrini)

    @property
    def ty_so_nhieu(self) -> float:
        """MAD chu so dau chia phan vi 95 cua MAD nhieu; lon hon 1 la lech vuot nhieu.

        Tham so:
            (khong co)

        Tra ve:
            Ty so; khi phan vi nhieu bang 0 thi la inf neu MAD duong, nguoc lai la 0.

        Ngoai le:
            (khong co)
        """
        if self.pv95_nhieu == 0:
            return float("inf") if self.mad_dau > 0 else 0.0
        return self.mad_dau / self.pv95_nhieu

    def thanh_dong(self) -> dict[str, object]:
        """Mot dong cua bang tong hop: cac cot khoa roi cac cot COT_KET_QUA.

        Tham so:
            (khong co)

        Tra ve:
            Tu dien ten cot -> gia tri.

        Ngoai le:
            (khong co)
        """
        return {
            **self.khoa,
            "so_video": self.so_video, "mad_dau": self.mad_dau, "mad_hai": self.mad_hai,
            "muc_nigrini": self.muc_nigrini, "pv95_nhieu": self.pv95_nhieu,
            "ty_so_nhieu": self.ty_so_nhieu,
        }

    def __lt__(self, khac: object) -> bool:
        """Nho hon khi ty so nhieu nho hon, de sorted() xep hang nhom."""
        if not isinstance(khac, KetQuaNhom):
            return NotImplemented
        return self.ty_so_nhieu < khac.ty_so_nhieu

    def __repr__(self) -> str:
        """Vi du KetQuaNhom(DE/Entertainment, n=10846, ty_so=3.20)."""
        nhan = "/".join(str(v) for v in self.khoa.values())
        return f"KetQuaNhom({nhan}, n={self.so_video}, ty_so={self.ty_so_nhieu:.2f})"


class PhanTichBenford:
    """Chon mot dong moi video, do lech Benford tung nhom so voi muc nhieu, va tra loi cau hoi."""

    def __init__(
        self, cau_hinh: CauHinh,
        chu_so_dau: KiemTraChuSo | None = None, chu_so_hai: KiemTraChuSo | None = None,
    ) -> None:
        self.cau_hinh = cau_hinh
        self.chu_so_dau = chu_so_dau if chu_so_dau is not None else ChuSoDau()
        self.chu_so_hai = chu_so_hai if chu_so_hai is not None else ChuSoThuHai()
        self.cot_so = str(cau_hinh["phan_tich.cot_so"])
        self.khoa_video = list(cau_hinh["phan_tich.khoa_video"])
        self.nguong = [float(x) for x in cau_hinh["phan_tich.nguong_nigrini"]]
        khoang = cau_hinh["phan_tich.khoang_log10_mo_phong"]
        self.nhieu = MucNhieu(
            self.chu_so_dau, int(cau_hinh["phan_tich.so_lan_mo_phong"]), cau_hinh.seed,
            float(cau_hinh["phan_tich.phan_vi_nhieu"]), (float(khoang[0]), float(khoang[1])),
        )

    @staticmethod
    def tinh_mad(quan_sat: pd.Series, ky_vong: pd.Series) -> float:
        """Trung binh tri tuyet doi chenh lech giua ty le quan sat va ty le ky vong.

        Tham so:
            quan_sat: ty le quan sat theo chu so.
            ky_vong: ty le Benford theo chu so, cung chi so.

        Tra ve:
            MAD, so thuc khong am.

        Ngoai le:
            (khong co)
        """
        return float((quan_sat - ky_vong).abs().mean())

    def _mad_tu_chu_so(self, kiem_tra: KiemTraChuSo, chu_so: pd.Series) -> float:
        """Tinh MAD giua ty le quan sat cua chu_so va ty le ky vong cua kiem_tra."""
        return self.tinh_mad(kiem_tra.ty_le_quan_sat(chu_so), kiem_tra.ty_le_ky_vong)

    def muc_nigrini(self, mad: float) -> str:
        """Nhan Nigrini cho MAD chu so dau theo ba nguong trong cau hinh.

        Tham so:
            mad: MAD chu so dau.

        Tra ve:
            Mot trong 'phu hop chat', 'chap nhan duoc', 'bien', 'khong phu hop'.

        Ngoai le:
            (khong co)
        """
        for moc, nhan in zip(self.nguong, ("phu hop chat", "chap nhan duoc", "bien")):
            if mad < moc:
                return nhan
        return "khong phu hop"

    def chon_mot_dong(self, df: pd.DataFrame, cach: str = "dau") -> pd.DataFrame:
        """Moi video giu dong ngay dau ('dau') hoac ngay cuoi ('cuoi') tren trending.

        Tham so:
            df: bang da lam sach, moi dong la mot video trong mot ngay.
            cach: 'dau' hoac 'cuoi'.

        Tra ve:
            Bang moi, moi khoa video mot dong.

        Ngoai le:
            ThamSoSaiError: khi cach khong phai 'dau' hay 'cuoi'.
            ThieuCotError: khi df thieu cot khoa video hoac trending_date.
        """
        if cach not in ("dau", "cuoi"):
            raise ThamSoSaiError(f"cach phai la 'dau' hoac 'cuoi', nhan {cach!r}")
        kiem_tra_cot(df, [*self.khoa_video, "trending_date"], "bang du lieu")
        sap_xep = df.sort_values("trending_date", kind="mergesort")
        giu = "first" if cach == "dau" else "last"
        return sap_xep.drop_duplicates(subset=self.khoa_video, keep=giu)

    def ty_so_nhieu(self, so: pd.Series) -> float:
        """Ty so MAD chu so dau / phan vi nhieu cua mot cot so bat ky.

        Tham so:
            so: cot so, co the chua NaN.

        Tra ve:
            Ty so nhieu; inf khi phan vi nhieu bang 0.

        Ngoai le:
            ThamSoSaiError: khi khong co gia tri nao trich duoc chu so dau.
        """
        chu_so = self.chu_so_dau.trich(so)
        if chu_so.empty:
            raise ThamSoSaiError("khong co gia tri hop le de tinh ty so nhieu")
        mad = self._mad_tu_chu_so(self.chu_so_dau, chu_so)
        pv = self.nhieu.phan_vi(len(chu_so))
        return float(mad / pv) if pv > 0 else float("inf")

    def danh_gia_nhom(self, so: pd.Series, khoa: dict[str, object]) -> KetQuaNhom | None:
        """KetQuaNhom cua mot nhom; None neu nhom co it hon so_video_toi_thieu so dung duoc.

        Tham so:
            so: cot so cua nhom.
            khoa: ten cot nhom -> gia tri cua nhom.

        Tra ve:
            KetQuaNhom, hoac None khi nhom qua nho.

        Ngoai le:
            (khong co)
        """
        chu_so_1 = self.chu_so_dau.trich(so)
        so_video = len(chu_so_1)
        if so_video < self.cau_hinh.so_video_toi_thieu:
            return None
        mad_dau = self._mad_tu_chu_so(self.chu_so_dau, chu_so_1)
        chu_so_2 = self.chu_so_hai.trich(so)
        mad_hai = self._mad_tu_chu_so(self.chu_so_hai, chu_so_2) if len(chu_so_2) > 0 else 0.0
        return KetQuaNhom(
            khoa=khoa, so_video=so_video, mad_dau=mad_dau, mad_hai=mad_hai,
            pv95_nhieu=self.nhieu.phan_vi(so_video), muc_nigrini=self.muc_nigrini(mad_dau),
        )

    def tong_hop(self, df: pd.DataFrame, theo: list[str], cach: str = "dau") -> pd.DataFrame:
        """Bang do lech Benford cua tung nhom, xep tu lech nhat den khop nhat.

        Tham so:
            df: bang da lam sach.
            theo: cac cot dung de nhom.
            cach: lay luot xem ngay 'dau' hay ngay 'cuoi' tren trending.

        Tra ve:
            Bang cac cot theo + COT_KET_QUA; rong neu khong nhom nao du so video toi thieu.

        Ngoai le:
            DuLieuRongError: khi df rong.
            ThieuCotError: khi mot cot trong theo hoac cot so khong co trong df.
        """
        kiem_tra_khong_rong(df, "bang du lieu")
        if cach not in ("dau", "cuoi"):
            raise ThamSoSaiError(f"cach phai la 'dau' hoac 'cuoi', nhan {cach!r}")
        cot_can = list(dict.fromkeys([*theo, self.cot_so, *self.khoa_video, "trending_date"]))
        kiem_tra_cot(df, cot_can, "bang du lieu")
        mot_dong = self.chon_mot_dong(df, cach=cach)
        cac_ket_qua: list[KetQuaNhom] = []
        for khoa_val, nhom in mot_dong.groupby(theo, sort=False):
            khoa_tuple = khoa_val if isinstance(khoa_val, tuple) else (khoa_val,)
            kq = self.danh_gia_nhom(nhom[self.cot_so], dict(zip(theo, khoa_tuple)))
            if kq is not None:
                cac_ket_qua.append(kq)
        cac_ket_qua.sort(reverse=True)
        _nhat_ky.info(
            "tong_hop theo %s (%s): %d nhom du %d video",
            theo, cach, len(cac_ket_qua), self.cau_hinh.so_video_toi_thieu,
        )
        if not cac_ket_qua:
            return pd.DataFrame(columns=[*theo, *COT_KET_QUA])
        return pd.DataFrame([kq.thanh_dong() for kq in cac_ket_qua])

    def tra_loi(self, df: pd.DataFrame) -> dict[str, object]:
        """Cac con so tra loi cau hoi phan tich.

        Tham so:
            df: bang da lam sach.

        Tra ve:
            Tu dien khoa -> so hoac chuoi, dung cho muc ket_qua cua tom_tat.json.

        Ngoai le:
            DuLieuRongError: khi df rong hoac khong nhom nao du so video toi thieu.
            ThieuCotError: khi df thieu cot nhom hoac cot so.
        """
        nhom_theo = list(self.cau_hinh["phan_tich.nhom_theo"])
        bang_dau = self.tong_hop(df, theo=nhom_theo, cach="dau")
        if bang_dau.empty:
            raise DuLieuRongError("khong co nhom nao du so video toi thieu")
        dau_nhat, cuoi_nhat = bang_dau.iloc[0], bang_dau.iloc[-1]
        ty_so_lech, ty_so_khop = float(dau_nhat["ty_so_nhieu"]), float(cuoi_nhat["ty_so_nhieu"])
        mad_col, ts_col, nguong_giua = bang_dau["mad_dau"], bang_dau["ty_so_nhieu"], self.nguong[1]
        bao_dong_gia = int(((mad_col >= nguong_giua) & (ts_col <= 1.0)).sum())
        bo_sot = int(((mad_col < nguong_giua) & (ts_col > 1.0)).sum())
        bang_qg = self.tong_hop(df, theo=["quoc_gia"], cach="dau")
        ty_so_cap_ngoai = {
            str(qg): round(float(ts), 2)
            for qg, ts in zip(bang_qg["quoc_gia"], bang_qg["ty_so_nhieu"])
        }
        bang_cuoi = self.tong_hop(df, theo=nhom_theo, cach="cuoi")
        rho = self.spearman(
            bang_dau.set_index(nhom_theo)["ty_so_nhieu"],
            bang_cuoi.set_index(nhom_theo)["ty_so_nhieu"],
        )
        ty_so_lech_khop = round(ty_so_lech / ty_so_khop, 1) if ty_so_khop > 0 else float("inf")
        return {
            "nhom_lech_nhat": self.nhan_nhom(dau_nhat, nhom_theo),
            "ty_so_lech_nhat": round(ty_so_lech, 2),
            "mad_lech_nhat": round(float(dau_nhat["mad_dau"]), 4),
            "so_video_nhom_lech_nhat": int(dau_nhat["so_video"]),
            "nhom_khop_nhat": self.nhan_nhom(cuoi_nhat, nhom_theo),
            "ty_so_khop_nhat": round(ty_so_khop, 2),
            "ty_so_lech_tren_khop": ty_so_lech_khop,
            "so_nhom": int(len(bang_dau)),
            "so_nhom_vuot_nhieu": int((ts_col > 1.0).sum()),
            "so_bao_dong_gia_nigrini": bao_dong_gia,
            "so_bo_sot_nigrini": bo_sot,
            "ty_so_nhieu_cap_ngoai": ty_so_cap_ngoai,
            "spearman_ngay_dau_cuoi": None if np.isnan(rho) else round(float(rho), 2),
        }

    @staticmethod
    def spearman(a: pd.Series, b: pd.Series) -> float:
        """He so Spearman = Pearson cua thu hang; NaN neu duoi 3 cap (khong can scipy).

        Tham so:
            a: cot so thu nhat.
            b: cot so thu hai, ghep voi a theo chi so.

        Tra ve:
            He so tu -1 den 1, hoac NaN.

        Ngoai le:
            (khong co)
        """
        chung = pd.DataFrame({"a": a, "b": b}).dropna()
        if len(chung) < 3:
            return float("nan")
        return float(chung["a"].rank().corr(chung["b"].rank()))

    @staticmethod
    def nhan_nhom(dong: pd.Series, theo: list[str]) -> str:
        """Nhan doc duoc cua mot nhom, vi du 'Science & Technology (DE)'.

        Tham so:
            dong: mot dong cua bang tong hop.
            theo: cac cot da dung de nhom.

        Tra ve:
            Chuoi nhan cua nhom.

        Ngoai le:
            KeyError: khi dong thieu mot cot trong theo.
        """
        if "quoc_gia" in theo and len(theo) >= 2:
            phan_con_lai = " / ".join(str(dong[c]) for c in theo if c != "quoc_gia")
            return f"{phan_con_lai} ({dong['quoc_gia']})"
        return " / ".join(str(dong[c]) for c in theo)

    def bang_nhieu_nen(self, cac_n: list[int]) -> pd.DataFrame:
        """Trung vi va phan vi nhieu cua MAD chu so dau theo tung co mau n.

        Tham so:
            cac_n: cac co mau can tinh.

        Tra ve:
            Bang ba cot n, trung_vi_mad, pv95_mad.

        Ngoai le:
            ThamSoSaiError: khi mot co mau nho hon 1.
        """
        dong = [
            {"n": int(n), "trung_vi_mad": self.nhieu.trung_vi(int(n)),
             "pv95_mad": self.nhieu.phan_vi(int(n))}
            for n in cac_n
        ]
        return pd.DataFrame(dong, columns=["n", "trung_vi_mad", "pv95_mad"])


class MoTaTrending:
    """Mo ta cau truc danh sach trending tung nuoc, dung mot PhanTichBenford de do do lech."""

    def __init__(self, phan_tich: PhanTichBenford) -> None:
        self.phan_tich = phan_tich
        self.nguong_kenh_quen = phan_tich.cau_hinh["phan_tich"]["nguong_kenh_quen"]

    def cac_quoc_gia(self, df: pd.DataFrame) -> list[str]:
        """Lay cac nuoc co trong bang theo thu tu cau hinh.

        Tham so:
            df: bang da lam sach.

        Tra ve:
            Danh sach quoc gia, nuoc la xep sau theo thu tu xuat hien.

        Ngoai le:
            ThieuCotError: khi df thieu quoc_gia.
        """
        if "quoc_gia" not in df.columns:
            raise ThieuCotError("Bang mo ta thieu cot: quoc_gia")
        cac_quoc_gia = df["quoc_gia"].dropna().unique().tolist()
        thu_tu = self.phan_tich.cau_hinh["nguon"]["quoc_gia"]
        cac_nuoc = [nuoc for nuoc in thu_tu if nuoc in cac_quoc_gia]
        for nuoc in cac_quoc_gia:
            if nuoc not in cac_nuoc:
                cac_nuoc.append(nuoc)
        return cac_nuoc #Đảm bảo các nước có trong cấu hình được xếp theo thứ tự

    def cau_truc_quoc_gia(self, df: pd.DataFrame) -> pd.DataFrame:
        """Tong hop cau truc trending thanh mot dong cho moi quoc gia.

        Tham so:
            df: bang da lam sach, giu lich su cac ngay trending.

        Tra ve:
            Bang b4 theo thu tu quoc gia trong cau hinh.

        Ngoai le:
            ThieuCotError: khi df thieu cot can de tong hop.
            DuLieuRongError: khi df khong co dong nao.
        """
        cot_so = self.phan_tich.cot_so
        cot_can_co = [
            "quoc_gia", "video_id", "trending_date", "publish_time", "channel_title", cot_so,
        ]
        cot_thieu = [cot for cot in cot_can_co if cot not in df.columns]
        if cot_thieu:
            raise ThieuCotError(f"Bang mo ta thieu cot: {cot_thieu}")
        if df.empty:
            raise DuLieuRongError("Bang mo ta khong co dong nao.")

        # df mới, thể hiện lần đầu mỗi video xuất hiện trên trending ở từng quốc gia
        ngay_dau = self.phan_tich.chon_mot_dong(df, cach="dau")
        cac_dong = []
        for nuoc in self.cac_quoc_gia(df):
            lich_su = df.loc[df["quoc_gia"] == nuoc]
            bang = ngay_dau.loc[ngay_dau["quoc_gia"] == nuoc]
            so_ngay = lich_su.groupby("video_id").size() #Số ngày lên trending theo từng video
            so_video = len(bang)

            # số video khác nhau trong mỗi channel
            video_theo_kenh = bang.groupby("channel_title")["video_id"].nunique()
            kenh_quen = video_theo_kenh[video_theo_kenh >= self.nguong_kenh_quen].index
            thuoc_kenh_quen = bang["channel_title"].isin(kenh_quen) #Series các kênh quen
            khoang_cach = bang["trending_date"] - bang["publish_time"]

            luot_xem = bang[cot_so]
            bo_kenh_quen = bang.loc[~thuoc_kenh_quen, cot_so]
            ty_so = np.nan #tỷ số nhiễu tính từ lượt xem của tất cả video trong nước.
            ty_so_sau_bo = np.nan #tỷ số nhiễu tính sau khi loại video thuộc các kênh quen.
            if (luot_xem > 0).any():
                ty_so = self.phan_tich.ty_so_nhieu(luot_xem) #kết quả là số thực
            if (bo_kenh_quen > 0).any():
                ty_so_sau_bo = self.phan_tich.ty_so_nhieu(bo_kenh_quen) #số thực

            cac_dong.append({
                "quoc_gia": nuoc,
                "so_video": so_video,
                "so_ngay_trung_vi": float(so_ngay.median()),
                "ty_le_len_trong_1_ngay": round(
                    float((khoang_cach <= pd.Timedelta(days=1)).mean()), 3,
                ),
                "so_kenh_quen": len(kenh_quen),
                "ty_le_video_kenh_quen": round(float(thuoc_kenh_quen.mean()), 3),
                "ty_so_nhieu": ty_so,
                "ty_so_bo_kenh_quen": ty_so_sau_bo,
            })
        return pd.DataFrame(cac_dong)

    def chu_so_1_theo_thang(self, df: pd.DataFrame) -> pd.DataFrame:
        """Tinh phan tram video co chu so dau la 1 theo thang va quoc gia.

        Tham so:
            df: bang da lam sach, giu lich su cac ngay trending.

        Tra ve:
            Bang co chi so thang YYYY-MM va moi quoc gia mot cot phan tram.

        Ngoai le:
            ThieuCotError: khi df thieu cot can de tong hop.
            DuLieuRongError: khi df khong co dong nao.
        """
        cot_so = self.phan_tich.cot_so
        cot_can_co = ["quoc_gia", "video_id", "trending_date", cot_so]
        cot_thieu = [cot for cot in cot_can_co if cot not in df.columns]
        if cot_thieu:
            raise ThieuCotError(f"Bang mo ta thieu cot: {cot_thieu}")
        if df.empty:
            raise DuLieuRongError("Bang mo ta khong co dong nao.")

        ngay_dau = self.phan_tich.chon_mot_dong(df, cach="dau")
        # Chuyển ngày thành chuỗi theo dịnh dạng
        ngay_dau["thang"] = ngay_dau["trending_date"].dt.strftime("%Y-%m")
        # Series chứa chữ số đầu của cot_so
        chu_so = self.phan_tich.chu_so_dau.trich(ngay_dau[cot_so])
        ngay_dau["chu_so_1"] = (chu_so == 1).astype(float)

        # Tính trung bình theo từng quốc gia trong tháng
        bang = ngay_dau.groupby(["thang", "quoc_gia"])["chu_so_1"].mean().unstack()
        bang = bang.reindex(columns=self.cac_quoc_gia(df)).sort_index() * 100
        bang.columns.name = None #Xóa tên chung của trục cột
        return bang


def tong_hop(df: pd.DataFrame, theo: list[str]) -> pd.DataFrame:
    """Tong hop do lech Benford cua luot xem theo cac cot duoc chi dinh.

    Tham so:
        df: bang du lieu da lam sach.
        theo: danh sach ten cot dung de nhom.

    Tra ve:
        Bang moi, moi dong la mot nhom du so video toi thieu, kem so video, MAD,
        nhan Nigrini, muc nhieu va ty so nhieu; xep tu lech nhat.

    Ngoai le:
        ThieuCotError: khi mot ten cot trong `theo` khong co trong df.
        DuLieuRongError: khi df rong.
    """
    return PhanTichBenford(CauHinh.tu_tep()).tong_hop(df, theo)


def tra_loi_cau_hoi(df: pd.DataFrame) -> dict[str, object]:
    """Tra loi cau hoi phan tich bang cac con so.

    Tham so:
        df: bang du lieu da lam sach.

    Tra ve:
        Tu dien tu ba khoa tro len, moi khoa la mot so hoac mot chuoi.

    Ngoai le:
        DuLieuRongError: khi df rong hoac khong nhom nao du so video toi thieu.
        ThieuCotError: khi df thieu cot nhom hoac cot luot xem.
    """
    return PhanTichBenford(CauHinh.tu_tep()).tra_loi(df)
