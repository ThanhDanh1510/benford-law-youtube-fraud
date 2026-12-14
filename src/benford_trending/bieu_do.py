# -*- coding: utf-8 -*-
"""Ve nam bieu do tra loi cau hoi va ghi ra tep PNG.

MTH10605 - Python cho Khoa hoc Du lieu.
"""

from __future__ import annotations

import logging
from pathlib import Path

import numpy as np
import pandas as pd
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure

from .cau_hinh import CauHinh
from .lop_co_so import DuLieuRongError, kiem_tra_cot, kiem_tra_khong_rong
from .phan_tich import MoTaTrending, PhanTichBenford

_nhat_ky = logging.getLogger(__name__)


class BoVeBieuDo:
    """Ve nam bieu do Benford tu bang da lam sach va luu ra PNG.

    Tham so:
        phan_tich: doi tuong PhanTichBenford dung tinh do lech va muc nhieu.
        mo_ta: doi tuong MoTaTrending dung lay quoc gia va chuoi theo thang.
        dpi: do phan giai anh PNG (tu 150 tro len).

    Tra ve:
        (khong co)

    Ngoai le:
        (khong co)
    """

    TEN_HINH = (
        "h1_chu_so_dau_tong_the.png",
        "h2_chu_so_1_theo_thang.png",
        "h3_bay_nhieu_lay_mau.png",
        "h4_ty_so_nhieu_quoc_gia_danh_muc.png",
        "h5_ngay_dau_ngay_cuoi.png",
    )

    BANG_MAU = ("#1F77B4", "#FF7F0E", "#D62728", "#2CA02C", "#9467BD", "#8C564B")
    VMAX_NHIET = 4.0

    def __init__(self, phan_tich: PhanTichBenford, mo_ta: MoTaTrending, dpi: int) -> None:
        self.phan_tich = phan_tich
        self.mo_ta = mo_ta
        self.dpi = int(dpi)

    def _mau_quoc_gia(self, quoc_gia: str) -> str:
        """Tra ve ma mau co dinh cho mot quoc gia theo thu tu cau hinh."""
        cac_nuoc = self.phan_tich.cau_hinh.quoc_gia
        if quoc_gia in cac_nuoc:
            vi_tri = cac_nuoc.index(quoc_gia)
        else:
            vi_tri = len(cac_nuoc) + sum(ord(ky_tu) for ky_tu in quoc_gia)
        return self.BANG_MAU[vi_tri % len(self.BANG_MAU)]

    def _thu_tu_quoc_gia(self, cac_gia_tri: pd.Index | list[str]) -> list[str]:
        """Sap quoc gia theo thu tu trong cau hinh, nuoc la xep sau theo bang chu cai."""
        co_mat = set(cac_gia_tri)
        thu_tu = [nuoc for nuoc in self.phan_tich.cau_hinh.quoc_gia if nuoc in co_mat]
        con_lai = sorted(co_mat - set(thu_tu))
        return thu_tu + con_lai

    def _cac_co_mau_nhieu(self, bang: pd.DataFrame) -> list[int]:
        """Tap cac co mau n tang dan de ve duong va vung nhieu lay mau."""
        kiem_tra_khong_rong(bang, "bang nhom")
        so_video = bang["so_video"].astype(int)
        n_min = int(so_video.min())
        n_max = int(so_video.max())
        cac_n_san = self.phan_tich.cau_hinh["phan_tich.cac_n_bang_nhieu"]
        cac_n = set(so_video.to_list())
        cac_n.update(int(n) for n in cac_n_san if n_min <= int(n) <= n_max)
        if len(cac_n) < 2:
            cac_n.add(max(1, int(n_min * 0.85)))
            cac_n.add(max(n_max + 1, int(n_max * 1.15)))
        return sorted(cac_n)

    def _luu(self, hinh: Figure, duong_dan: Path) -> Path:
        """Ghi hinh ra PNG o dpi cua cau hinh roi giai phong bo nho."""
        FigureCanvasAgg(hinh)
        hinh.savefig(duong_dan, dpi=self.dpi, bbox_inches="tight")
        hinh.clear()
        _nhat_ky.info("Ghi hinh %s (%d dpi)", duong_dan.name, self.dpi)
        return duong_dan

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
