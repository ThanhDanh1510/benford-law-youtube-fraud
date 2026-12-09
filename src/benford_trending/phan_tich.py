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
    ChuSoDau,
    ChuSoThuHai,
    DuLieuRongError,
    KiemTraChuSo,
    ThamSoSaiError,
    kiem_tra_cot,
    kiem_tra_khong_rong,
)

_nhat_ky = logging.getLogger(__name__)
COT_KET_QUA = ["so_video", "mad_dau", "mad_hai", "muc_nigrini", "pv95_nhieu", "ty_so_nhieu"]


class MucNhieu:
    """MAD sinh ra chi do lay mau n so dung Benford, uoc bang mo phong va nho san theo n."""

    SO_SO_MOI_KHOI = 2_000_000

    def __init__(
        self,
        kiem_tra: KiemTraChuSo,
        so_lan: int,
        seed: int,
        phan_vi: float,
        khoang_log10: tuple[float, float],
    ) -> None:
        self.kiem_tra = kiem_tra
        self.so_lan = int(so_lan)
        self.seed = int(seed)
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
        if n not in self._bo_nho:
            rng = np.random.default_rng(self.seed)
            so_dong_moi_khoi = max(1, self.SO_SO_MOI_KHOI // n)
            cac_khoi: list[np.ndarray] = []
            con_lai = self.so_lan
            while con_lai > 0:
                so_dong = min(con_lai, so_dong_moi_khoi)
                cac_khoi.append(self._mad_mot_khoi(rng, so_dong, n))
                con_lai -= so_dong
            self._bo_nho[n] = (
                np.concatenate(cac_khoi)
                if len(cac_khoi) > 1
                else (cac_khoi[0] if cac_khoi else np.empty(0, dtype=float))
            )
        return self._bo_nho[n]

    def _mad_mot_khoi(self, rng: np.random.Generator, so_dong: int, n: int) -> np.ndarray:
        """MAD cua so_dong mau, moi mau n so; dem chu so cua ca khoi bang mot lan bincount."""
        a, b = self.khoang_log10
        mang = np.power(10.0, rng.uniform(a, b, size=(so_dong, n)))
        chu_so = self.kiem_tra.trich_mang(mang)

        cac_chu_so = self.kiem_tra.cac_chu_so
        k = len(cac_chu_so)
        chu_so_nho_nhat = int(cac_chu_so[0])

        hang = np.broadcast_to(np.arange(so_dong)[:, None], chu_so.shape)
        hop_le = chu_so >= 0
        chi_so = hang[hop_le] * k + (chu_so[hop_le] - chu_so_nho_nhat)
        dem = np.bincount(chi_so, minlength=so_dong * k).reshape(so_dong, k)

        tong = dem.sum(axis=1, keepdims=True)
        ty_le_obs = np.where(tong > 0, dem / np.where(tong > 0, tong, 1), 0.0)
        ky_vong = self.kiem_tra.ty_le_ky_vong.to_numpy(dtype=float)
        return np.mean(np.abs(ty_le_obs - ky_vong), axis=1)

    def phan_vi(self, n: int) -> float:
        """Phan vi muc_phan_vi cua MAD nhieu o co mau n."""
        return float(np.quantile(self.mad_mo_phong(n), self.muc_phan_vi))

    def trung_vi(self, n: int) -> float:
        """Trung vi cua MAD nhieu o co mau n."""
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
        self,
        khoa: dict[str, object],
        so_video: int,
        mad_dau: float,
        mad_hai: float,
        pv95_nhieu: float,
        muc_nigrini: str,
    ) -> None:
        self.khoa = dict(khoa)
        self.so_video = int(so_video)
        self.mad_dau = float(mad_dau)
        self.mad_hai = float(mad_hai)
        self.pv95_nhieu = float(pv95_nhieu)
        self.muc_nigrini = str(muc_nigrini)

    @property
    def ty_so_nhieu(self) -> float:
        """MAD chu so dau chia phan vi 95 cua MAD nhieu; lon hon 1 la lech vuot nhieu."""
        if self.pv95_nhieu == 0:
            return float("inf") if self.mad_dau > 0 else 0.0
        return self.mad_dau / self.pv95_nhieu

    def thanh_dong(self) -> dict[str, object]:
        """Mot dong cua bang tong hop: cac cot khoa roi cac cot COT_KET_QUA."""
        dong = dict(self.khoa)
        dong.update(
            {
                "so_video": self.so_video,
                "mad_dau": self.mad_dau,
                "mad_hai": self.mad_hai,
                "muc_nigrini": self.muc_nigrini,
                "pv95_nhieu": self.pv95_nhieu,
                "ty_so_nhieu": self.ty_so_nhieu,
            }
        )
        return dong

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
        self,
        cau_hinh: CauHinh,
        chu_so_dau: KiemTraChuSo | None = None,
        chu_so_hai: KiemTraChuSo | None = None,
    ) -> None:
        # TODO(TV3): gan thuoc tinh cau_hinh, chu_so_dau, chu_so_hai, nhieu, cot_so, khoa_video, nguong
        pass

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
        # TODO(TV3): tu viet than ham
        return mad

    def muc_nigrini(self, mad: float) -> str:
        """Nhan Nigrini cho MAD chu so dau theo ba nguong trong cau hinh."""
        # TODO(TV3): tu viet than ham
        return muc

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
        # TODO(TV3): tu viet than ham
        return mot_dong

    def ty_so_nhieu(self, so: pd.Series) -> float:
        """Ty so MAD chu so dau / phan vi nhieu cua mot cot so bat ky."""
        # TODO(TV3): tu viet than ham
        return ty_so

    def danh_gia_nhom(self, so: pd.Series, khoa: dict[str, object]) -> KetQuaNhom | None:
        """KetQuaNhom cua mot nhom; None neu nhom co it hon so_video_toi_thieu so dung duoc."""
        # TODO(TV3): tu viet than ham
        return ket_qua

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
        # TODO(TV3): tu viet than ham
        return bang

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
        # TODO(TV3): tu viet than ham
        return ket_qua

    @staticmethod
    def spearman(a: pd.Series, b: pd.Series) -> float:
        """He so Spearman = Pearson cua thu hang; NaN neu duoi 3 cap (khong can scipy)."""
        # TODO(TV3): tu viet than ham
        return he_so

    @staticmethod
    def nhan_nhom(dong: pd.Series, theo: list[str]) -> str:
        """Nhan doc duoc cua mot nhom, vi du 'Science & Technology (DE)'."""
        # TODO(TV3): tu viet than ham
        return nhan

    def bang_nhieu_nen(self, cac_n: list[int]) -> pd.DataFrame:
        """Trung vi va phan vi nhieu cua MAD chu so dau theo tung co mau n."""
        # TODO(TV3): tu viet than ham
        return bang


class MoTaTrending:
    """Mo ta cau truc danh sach trending tung nuoc, dung mot PhanTichBenford de do do lech."""

    def __init__(self, phan_tich: PhanTichBenford) -> None:
        # TODO(TV2): gan thuoc tinh phan_tich, nguong_kenh_quen
        pass

    def cac_quoc_gia(self, df: pd.DataFrame) -> list[str]:
        """Quoc gia co trong df, theo thu tu cua cau hinh roi den nuoc la."""
        # TODO(TV2): tu viet than ham
        return cac_nuoc

    def cau_truc_quoc_gia(self, df: pd.DataFrame) -> pd.DataFrame:
        """Moi nuoc: so video, so ngay tren trending, ty le len nhanh, kenh quen, ty so nhieu."""
        # TODO(TV2): tu viet than ham
        return bang

    def chu_so_1_theo_thang(self, df: pd.DataFrame) -> pd.DataFrame:
        """Phan tram video co chu so dau la 1, dong la thang, cot la quoc gia."""
        # TODO(TV2): tu viet than ham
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
    # TODO(TV3): tu viet than ham
    return phan_tich.tong_hop(df, theo)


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
    # TODO(TV3): tu viet than ham
    return phan_tich.tra_loi(df)
