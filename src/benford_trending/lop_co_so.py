# -*- coding: utf-8 -*-
"""Lop dung chung: ngoai le rieng, lop truu tuong NguonDuLieu va KiemTraChuSo.

MTH10605 - Python cho Khoa hoc Du lieu.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

import numpy as np
import pandas as pd


# ===================================================== ngoai le
class LoiDoAn(Exception):
    """Goc cua moi ngoai le do chuong trinh chu dong phat ra."""


class KhongTimThayTepError(LoiDoAn):
    """Tep hoac thu muc du lieu khong ton tai."""


class ThieuCotError(LoiDoAn):
    """Bang thieu mot cot bat buoc."""


class DuLieuRongError(LoiDoAn):
    """Bang rong, hoac khong con dong nao dung duoc."""


class CauHinhError(LoiDoAn):
    """Gia tri trong cau_hinh.yaml thieu hoac sai."""


class ThamSoSaiError(LoiDoAn):
    """Tham so truyen vao mot phuong thuc nam ngoai mien cho phep."""


# ===================================================== kiem tra bang
def kiem_tra_cot(df: pd.DataFrame, cot: list[str], ten_bang: str) -> None:
    """Bao loi neu df thieu mot trong cac cot yeu cau.

    Tham so:
        df: bang can kiem tra.
        cot: danh sach ten cot bat buoc.
        ten_bang: ten bang hoac ten tep, dung trong thong bao loi.

    Tra ve:
        None.

    Ngoai le:
        ThieuCotError: khi co it nhat mot cot khong nam trong df.
    """
    thieu = [c for c in cot if c not in df.columns]
    if thieu:
        raise ThieuCotError(f"{ten_bang}: thieu cot {', '.join(thieu)}")


def kiem_tra_khong_rong(df: pd.DataFrame, ten_bang: str) -> None:
    """Bao loi neu df khong co dong nao.

    Tham so:
        df: bang can kiem tra.
        ten_bang: ten bang, dung trong thong bao loi.

    Tra ve:
        None.

    Ngoai le:
        DuLieuRongError: khi df rong.
    """
    if df.empty:
        raise DuLieuRongError(f"{ten_bang}: bang rong")


# ===================================================== nguon du lieu
class NguonDuLieu(ABC):
    """Mot tep du lieu cua mot quoc gia; moi dinh dang tep la mot lop con cung giao dien doc()."""

    loai = ""

    def __init__(self, duong_dan: str | Path, quoc_gia: str) -> None:
        self.duong_dan = Path(duong_dan)
        self.quoc_gia = quoc_gia

    @abstractmethod
    def doc(self) -> pd.DataFrame:
        """Doc tep thanh DataFrame da co cot quoc_gia.

        Tham so:
            (khong co)

        Tra ve:
            Bang du lieu cua nguon nay.

        Ngoai le:
            KhongTimThayTepError: khi tep khong ton tai.
            ThieuCotError: khi tep thieu cot hoac thieu khoa bat buoc.
        """

    def mo_ta(self) -> dict[str, str]:
        """Mo ta nguon cho tom_tat.json.

        Tham so:
            (khong co)

        Tra ve:
            Tu dien co ba khoa ten, loai, duong_dan.

        Ngoai le:
            (khong co)
        """
        thong_tin = {
            "ten": f"{self.quoc_gia} {self.loai}",
            "loai": self.duong_dan.suffix.strip("."),
            "duong_dan": self.duong_dan.as_posix(),
        }
        return thong_tin

    def _kiem_tra_ton_tai(self) -> None:
        """Bao KhongTimThayTepError neu tep cua nguon khong co tren dia."""
        if not self.duong_dan.is_file():
            raise KhongTimThayTepError(f"{self.duong_dan.as_posix()}: tep khong ton tai")

    def __repr__(self) -> str:
        """Chuoi ngan de ghi nhat ky, vi du NguonCsvTrending('USvideos.csv')."""
        chuoi = f"{self.__class__.__name__}('{self.duong_dan.name}')"
        return chuoi


# ===================================================== phep thu chu so
class KiemTraChuSo(ABC):
    """Mot phep thu Benford tren mot vi tri chu so cua cac so duong."""

    ten = ""

    @property
    @abstractmethod
    def cac_chu_so(self) -> np.ndarray:
        """Cac chu so co the xuat hien o vi tri nay, theo thu tu tang dan.

        Tham so:
            (khong co)

        Tra ve:
            Mang so nguyen tang dan.

        Ngoai le:
            (khong co)
        """

    @property
    @abstractmethod
    def ty_le_ky_vong(self) -> pd.Series:
        """Ty le Benford ky vong, chi so la chu so.

        Tham so:
            (khong co)

        Tra ve:
            Series ty le, chi so la cac_chu_so.

        Ngoai le:
            (khong co)
        """

    @abstractmethod
    def trich_mang(self, mang: np.ndarray) -> np.ndarray:
        """Chu so o vi tri nay cua tung phan tu; -1 neu phan tu khong co chu so do.

        Tham so:
            mang: mang so thuc, moi phan tu la mot gia tri.

        Tra ve:
            Mang so nguyen cung hinh dang voi mang.

        Ngoai le:
            (khong co)
        """

    def trich(self, so: pd.Series) -> pd.Series:
        """Chu so o vi tri nay cua mot cot so, bo NaN va gia tri khong co chu so do.

        Tham so:
            so: cot so, co the chua NaN.

        Tra ve:
            Series so nguyen, giu chi so cua cac dong con lai.

        Ngoai le:
            (khong co)
        """
        hop_le = so.dropna()
        chu_so = self.trich_mang(hop_le.to_numpy(dtype=float))
        mat_na = chu_so >= 0
        ket_qua = pd.Series(chu_so[mat_na], index=hop_le.index[mat_na], dtype=int)
        return ket_qua

    def ty_le_quan_sat(self, chu_so: pd.Series) -> pd.Series:
        """Ty le xuat hien cua tung chu so, du chu so ca khi dem bang 0.

        Tham so:
            chu_so: ket qua cua trich().

        Tra ve:
            Series ty le, cung chi so voi ty_le_ky_vong.

        Ngoai le:
            (khong co)
        """
        dem = chu_so.value_counts().reindex(self.cac_chu_so, fill_value=0)
        tong = dem.sum()
        if tong == 0:
            return dem.astype(float)
        return dem / tong

    @staticmethod
    def _so_mu(mang: np.ndarray) -> np.ndarray:
        """Bac mu thap phan e sao cho 10^e <= x < 10^(e+1), da sua sai so cua log10."""
        mu = np.floor(np.log10(mang)).astype(int)
        mu[mang >= np.power(10.0, mu + 1)] += 1
        mu[mang < np.power(10.0, mu)] -= 1
        return mu

    def __repr__(self) -> str:
        """Ten lop, dung khi ghi nhat ky."""
        return f"{self.__class__.__name__}()"


class ChuSoDau(KiemTraChuSo):
    """Phep thu chu so dau tien (1 den 9), chi xet so tu 1 tro len."""

    ten = "chu_so_dau"

    @property
    def cac_chu_so(self) -> np.ndarray:
        """Cac chu so 1 den 9.

        Tham so:
            (khong co)

        Tra ve:
            Mang so nguyen tu 1 den 9.

        Ngoai le:
            (khong co)
        """
        return np.arange(1, 10)

    @property
    def ty_le_ky_vong(self) -> pd.Series:
        """P(d) = log10(1 + 1/d).

        Tham so:
            (khong co)

        Tra ve:
            Series ty le, chi so la chu so 1 den 9.

        Ngoai le:
            (khong co)
        """
        chu_so = self.cac_chu_so
        return pd.Series(np.log10(1 + 1 / chu_so), index=chu_so)

    def trich_mang(self, mang: np.ndarray) -> np.ndarray:
        """Chu so dau cua tung phan tu; -1 voi phan tu nho hon 1.

        Tham so:
            mang: mang so thuc, moi phan tu la mot gia tri.

        Tra ve:
            Mang so nguyen cung hinh dang voi mang.

        Ngoai le:
            (khong co)
        """
        ket_qua = np.full(mang.shape, -1, dtype=int)
        hop_le = mang >= 1
        if np.any(hop_le):
            x = mang[hop_le]
            mu = self._so_mu(x)
            ket_qua[hop_le] = np.clip(np.floor(x / np.power(10.0, mu)).astype(int), 1, 9)
        return ket_qua


class ChuSoThuHai(KiemTraChuSo):
    """Phep thu chu so thu hai (0 den 9), chi xet so tu 10 tro len."""

    ten = "chu_so_thu_hai"

    @property
    def cac_chu_so(self) -> np.ndarray:
        """Cac chu so 0 den 9.

        Tham so:
            (khong co)

        Tra ve:
            Mang so nguyen tu 0 den 9.

        Ngoai le:
            (khong co)
        """
        return np.arange(0, 10)

    @property
    def ty_le_ky_vong(self) -> pd.Series:
        """P2(d) = tong theo chu so dau k cua log10(1 + 1/(10k + d)).

        Tham so:
            (khong co)

        Tra ve:
            Series ty le, chi so la chu so 0 den 9.

        Ngoai le:
            (khong co)
        """
        k = np.arange(1, 10)[:, None]
        d = self.cac_chu_so[None, :]
        ty_le = np.log10(1 + 1 / (10 * k + d)).sum(axis=0)
        return pd.Series(ty_le, index=self.cac_chu_so)

    def trich_mang(self, mang: np.ndarray) -> np.ndarray:
        """Chu so thu hai cua tung phan tu; -1 voi phan tu nho hon 10.

        Tham so:
            mang: mang so thuc, moi phan tu la mot gia tri.

        Tra ve:
            Mang so nguyen cung hinh dang voi mang.

        Ngoai le:
            (khong co)
        """
        ket_qua = np.full(mang.shape, -1, dtype=int)
        hop_le = mang >= 10
        if np.any(hop_le):
            x = mang[hop_le]
            mu = self._so_mu(x)
            ket_qua[hop_le] = np.floor(x / np.power(10.0, mu - 1)).astype(int) % 10
        return ket_qua
