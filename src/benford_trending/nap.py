# -*- coding: utf-8 -*-
"""Nap du lieu: CSV trending va JSON danh muc cua tung nuoc, roi ghep theo khoa.

MTH10605 - Python cho Khoa hoc Du lieu.
"""

from __future__ import annotations

import json
import logging
import re
from pathlib import Path

import pandas as pd

from .cau_hinh import CauHinh
from .lop_co_so import KhongTimThayTepError, NguonDuLieu, ThieuCotError, kiem_tra_cot

_nhat_ky = logging.getLogger(__name__)
KHOA_GHEP = ["quoc_gia", "category_id"]


class NguonCsvTrending(NguonDuLieu):
    """Tep CSV danh sach trending hang ngay cua mot nuoc."""

    loai = "csv"

    def __init__(
        self,
        duong_dan: str | Path,
        quoc_gia: str,
        cot_bat_buoc: list[str],
        cot_bo: list[str],
        ma_hoa: str = "utf-8",
    ) -> None:
        # TODO(TV1): gan thuoc tinh cot_bat_buoc, cot_bo, ma_hoa (nho goi super().__init__)
        pass

    def doc(self) -> pd.DataFrame:
        """Doc CSV, kiem tra cot bat buoc, bo cot van ban, them cot quoc_gia.

        Tham so:
            (khong co)

        Tra ve:
            Bang trending cua mot nuoc.

        Ngoai le:
            KhongTimThayTepError: khi tep CSV khong ton tai.
            ThieuCotError: khi CSV thieu mot cot bat buoc.
        """
        # TODO(TV1): tu viet than ham
        return bang


class NguonJsonDanhMuc(NguonDuLieu):
    """Tep JSON danh muc video cua mot nuoc (phan hoi videoCategories cua YouTube API)."""

    loai = "json"

    def doc(self) -> pd.DataFrame:
        """Lam phang items[] thanh bang (quoc_gia, category_id, danh_muc).

        Tham so:
            (khong co)

        Tra ve:
            Bang danh muc, category_id da ep sang so nguyen.

        Ngoai le:
            KhongTimThayTepError: khi tep JSON khong ton tai.
            ThieuCotError: khi JSON thieu items, id hoac snippet.title.
        """
        # TODO(TV1): tu viet than ham
        return bang


class BoNapDuLieu:
    """Chua cac nguon CSV va JSON cua nhieu nuoc, nap tung nguon roi ghep thanh mot bang."""

    def __init__(
        self, nguon_csv: list[NguonCsvTrending], nguon_json: list[NguonJsonDanhMuc]
    ) -> None:
        # TODO(TV1): gan thuoc tinh nguon_csv, nguon_json
        pass

    @classmethod
    def tu_thu_muc(
        cls, thu_muc: str | Path, cau_hinh: CauHinh, chi_quoc_gia: list[str] | None = None
    ) -> BoNapDuLieu:
        """Tim cap tep CSV va JSON cua tung nuoc trong thu muc theo mau ten trong cau hinh.

        Tham so:
            thu_muc: thu muc chua du lieu tho, hoac mot tep CSV trending.
            cau_hinh: cau hinh chua mau ten tep va danh sach cot.
            chi_quoc_gia: chi lay cac nuoc nay; None thi lay moi nuoc tim thay.

        Tra ve:
            BoNapDuLieu chua mot NguonCsvTrending va mot NguonJsonDanhMuc cho moi nuoc.

        Ngoai le:
            KhongTimThayTepError: khi thu muc khong ton tai, khong co CSV nao, hoac thieu JSON.
        """
        # TODO(TV1): tu viet than ham
        return bo_nap

    def nap(self) -> pd.DataFrame:
        """Doc moi nguon, noi cac nuoc, ghep trai CSV voi JSON theo (quoc_gia, category_id).

        Tham so:
            (khong co)

        Tra ve:
            Bang ghep; ma danh muc khong co trong JSON giu NaN o cot danh_muc.

        Ngoai le:
            KhongTimThayTepError: khi mot tep nguon khong ton tai.
            ThieuCotError: khi mot tep thieu cot bat buoc.
        """
        # TODO(TV1): tu viet than ham
        return bang

    def mo_ta_nguon(self) -> list[dict[str, str]]:
        """Mo ta moi nguon cho muc nguon_du_lieu cua tom_tat.json.

        Tham so:
            (khong co)

        Tra ve:
            Danh sach tu dien ten, loai, duong_dan.

        Ngoai le:
            (khong co)
        """
        # TODO(TV1): tu viet than ham
        return mo_ta

    def __len__(self) -> int:
        """So nguon (CSV cong JSON) dang chua."""
        # TODO(TV1): tu viet than ham
        return so_nguon

    def __iter__(self):
        """Duyet lan luot nguon CSV roi nguon JSON."""
        # TODO(TV1): tu viet than ham
        return cac_nguon

    def __repr__(self) -> str:
        """Vi du BoNapDuLieu(4 csv, 4 json)."""
        # TODO(TV1): tu viet than ham
        return chuoi


def nap_du_lieu(duong_dan: str | Path) -> pd.DataFrame:
    """Nap va ghep moi nguon trending trong mot thu muc.

    Tham so:
        duong_dan: thu muc chua cap tep {QG}videos.csv va {QG}_category_id.json,
            hoac mot tep CSV trending.

    Tra ve:
        Bang ghep CSV voi danh muc; chua lam sach.

    Ngoai le:
        KhongTimThayTepError: khi thu muc hoac tep nguon khong ton tai.
        ThieuCotError: khi mot tep thieu cot bat buoc.
    """
    # TODO(TV1): tu viet than ham
    return bo_nap.nap()
