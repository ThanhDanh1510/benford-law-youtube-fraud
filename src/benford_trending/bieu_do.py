# -*- coding: utf-8 -*-
"""Ve nam bieu do tra loi cau hoi va ghi ra tep PNG.

MTH10605 - Python cho Khoa hoc Du lieu.
"""

from __future__ import annotations

import logging
from pathlib import Path

import numpy as np
import pandas as pd
from matplotlib.figure import Figure

from .cau_hinh import CauHinh
from .lop_co_so import DuLieuRongError, kiem_tra_cot, kiem_tra_khong_rong
from .phan_tich import MoTaTrending, PhanTichBenford

_nhat_ky = logging.getLogger(__name__)


class BoVeBieuDo:
    """Dung mot PhanTichBenford va mot MoTaTrending de ve nam hinh tu bang da lam sach."""

    TEN_HINH = (
        "h1_chu_so_dau_tong_the.png",
        "h2_chu_so_1_theo_thang.png",
        "h3_bay_nhieu_lay_mau.png",
        "h4_ty_so_nhieu_quoc_gia_danh_muc.png",
        "h5_ngay_dau_ngay_cuoi.png",
    )

    def __init__(self, phan_tich: PhanTichBenford, mo_ta: MoTaTrending, dpi: int) -> None:
        # TODO(TV4): gan thuoc tinh phan_tich, mo_ta, dpi
        pass

    def ve_tat_ca(self, df: pd.DataFrame, thu_muc_ra: str | Path) -> list[Path]:
        """Tinh bang can thiet mot lan roi ve nam hinh vao thu_muc_ra.

        Tham so:
            df: bang da lam sach.
            thu_muc_ra: thu muc ghi hinh; tao moi neu chua co.

        Tra ve:
            Danh sach duong dan cac tep PNG da ghi, theo thu tu h1 den h5.

        Ngoai le:
            DuLieuRongError: khi df rong.
            ThieuCotError: khi df thieu cot can de ve.
        """
        # TODO(TV4): tu viet than ham
        return duong_dan

    def _luu(self, hinh: Figure, duong_dan: Path) -> Path:
        """Ghi hinh ra PNG o dpi cua cau hinh."""
        # TODO(TV4): tu viet than ham
        return duong_dan

    def ve_chu_so_tong_the(self, df: pd.DataFrame) -> Figure:
        """Cot ty le chu so dau quan sat va duong Benford, moi nuoc mot o."""
        # TODO(TV4): tu viet than ham
        return hinh

    def ve_chu_so_1_theo_thang(self, df: pd.DataFrame) -> Figure:
        """Duong phan tram chu so 1 theo thang cua moi nuoc, kem muc Benford."""
        # TODO(TV4): tu viet than ham
        return hinh

    def ve_bay_nhieu(self, bang: pd.DataFrame) -> Figure:
        """MAD tung nhom theo so video (truc log), vung nhieu lay mau va nguong Nigrini."""
        # TODO(TV4): tu viet than ham
        return hinh

    def ve_ban_do_nhiet(self, bang: pd.DataFrame, theo: list[str]) -> Figure:
        """Ban do nhiet ty so nhieu theo danh muc va quoc gia; o "-" la nhom chua du video."""
        # TODO(TV4): tu viet than ham
        return hinh

    def ve_dau_cuoi(
        self, bang_dau: pd.DataFrame, bang_cuoi: pd.DataFrame, theo: list[str]
    ) -> Figure:
        """Diem ty so nhieu ngay dau (truc x) va ngay cuoi (truc y), moi nuoc mot mau."""
        # TODO(TV4): tu viet than ham
        return hinh


def ve_bieu_do(df: pd.DataFrame, thu_muc_ra: str | Path) -> list[Path]:
    """Ve nam bieu do tu bang da lam sach va ghi vao thu_muc_ra.

    Tham so:
        df: bang du lieu da lam sach.
        thu_muc_ra: thu muc ghi tep PNG; chi ghi vao thu muc nay.

    Tra ve:
        Danh sach duong dan cac tep PNG da ghi.

    Ngoai le:
        DuLieuRongError: khi df rong.
        ThieuCotError: khi df thieu cot can de ve.
    """
    # TODO(TV4): tu viet than ham
    return bo_ve.ve_tat_ca(df, thu_muc_ra)
