# -*- coding: utf-8 -*-
"""Lam sach bang da ghep va dem so o, so dong da xu ly cho tung khuyet tat.

MTH10605 - Python cho Khoa hoc Du lieu.
"""

from __future__ import annotations

import logging

import numpy as np
import pandas as pd

from .cau_hinh import CauHinh
from .lop_co_so import DuLieuRongError, kiem_tra_cot, kiem_tra_khong_rong

_nhat_ky = logging.getLogger(__name__)


class BoLamSach:
    """Ap cac quy tac lam sach trong cau hinh len mot ban sao cua bang da ghep."""

    def __init__(self, cau_hinh: CauHinh) -> None:
        # TODO(TV2): gan thuoc tinh cau_hinh, cot_so, cot_khong_duoc_thieu, so_khong_gia, quy_tac_danh_muc
        pass

    @property
    def cot_can_co(self) -> list[str]:
        """Cot bang dau vao phai co de lam sach duoc."""
        # TODO(TV2): tu viet than ham
        return cot

    def lam_sach(self, df: pd.DataFrame) -> pd.DataFrame:
        """Bo dong trung, ep kieu, doi so 0 gia thanh NaN, chuan hoa danh muc, bo dong hong.

        Tham so:
            df: bang ghep tu nap_du_lieu; khong bi sua.

        Tra ve:
            Bang moi, giu chi so dong cua df de doi chieu truoc va sau.

        Ngoai le:
            DuLieuRongError: khi df rong, hoac mot cot bat buoc toan gia tri thieu.
            ThieuCotError: khi df thieu cot can de lam sach.
        """
        # TODO(TV2): tu viet than ham
        return bang

    def _ep_kieu(self, bang: pd.DataFrame) -> pd.DataFrame:
        """Ep ngay trending theo dinh dang trong cau hinh, publish_time ve UTC, cot so ve so."""
        # TODO(TV2): tu viet than ham
        return bang

    def _doi_so_khong_gia(self, bang: pd.DataFrame) -> pd.DataFrame:
        """Chuc nang bi tat thi so 0 o cot lien quan la 'khong co so lieu': doi thanh NaN."""
        # TODO(TV2): tu viet than ham
        return bang

    def _chuan_hoa_danh_muc(self, bang: pd.DataFrame) -> pd.DataFrame:
        """Dien danh muc thieu tu ma bo sung, doi ten theo doi_ten, con lai gan nhan khong ro."""
        # TODO(TV2): tu viet than ham
        return bang

    def _bo_dong_hong(self, bang: pd.DataFrame) -> pd.DataFrame:
        """Bo dong thieu gia tri bat buoc hoac co luot xem am; ghi so dong bo theo ly do."""
        # TODO(TV2): tu viet than ham
        return sach


class ThongKeLamSach:
    """So o hoac so dong da xu ly cho tung loai khuyet tat, tinh tu bang truoc va sau."""

    KHOA = ("gia_tri_thieu", "ban_ghi_trung", "kieu_sai", "danh_muc_chuan_hoa")

    def __init__(self, truoc: pd.DataFrame, sau: pd.DataFrame, cau_hinh: CauHinh) -> None:
        # TODO(TV2): gan thuoc tinh truoc, sau, cau_hinh, _khong_trung
        pass

    @property
    def ban_ghi_trung(self) -> int:
        """So dong trung hoan toan voi mot dong khac da bi bo."""
        # TODO(TV2): tu viet than ham
        return so_dong

    @property
    def gia_tri_thieu(self) -> int:
        """So o thieu o cot bat buoc cong so o '0 gia' doi thanh NaN, tren dong khong trung."""
        # TODO(TV2): tu viet than ham
        return so_o

    @property
    def kieu_sai(self) -> int:
        """So dong co it nhat mot o phai ep kieu: ngay luu dang chuoi, hoac so khong doc duoc."""
        # TODO(TV2): tu viet than ham
        return so_dong

    @property
    def danh_muc_chuan_hoa(self) -> int:
        """So dong cua bang sau co danh muc khac gia tri goc (dien ma thieu hoac doi ten)."""
        # TODO(TV2): tu viet than ham
        return so_dong

    def thanh_tu_dien(self) -> dict[str, int]:
        """Tu dien dung bon khoa cua thong_ke_lam_sach.

        Tham so:
            (khong co)

        Tra ve:
            Tu dien khoa -> so nguyen.

        Ngoai le:
            (khong co)
        """
        # TODO(TV2): tu viet than ham
        return ket_qua

    def __repr__(self) -> str:
        """Vi du ThongKeLamSach(gia_tri_thieu=..., ...)."""
        # TODO(TV2): tu viet than ham
        return chuoi


def lam_sach(df: pd.DataFrame) -> pd.DataFrame:
    """Lam sach bang ghep theo quy tac trong cau_hinh.yaml.

    Tham so:
        df: bang ghep tu nap_du_lieu; khong bi sua.

    Tra ve:
        Bang moi da lam sach, moi dong la mot video trong mot ngay trending.

    Ngoai le:
        DuLieuRongError: khi df rong hoac mot cot bat buoc toan gia tri thieu.
        ThieuCotError: khi df thieu cot can de lam sach.
    """
    # TODO(TV2): tu viet than ham
    return bo_lam_sach.lam_sach(df)


def thong_ke_lam_sach(truoc: pd.DataFrame, sau: pd.DataFrame) -> dict[str, int]:
    """Dem so o hoac so dong da xu ly cho tung khuyet tat.

    Tham so:
        truoc: bang ghep truoc khi lam sach.
        sau: ket qua lam_sach(truoc).

    Tra ve:
        Tu dien dung bon khoa gia_tri_thieu, ban_ghi_trung, kieu_sai, danh_muc_chuan_hoa.

    Ngoai le:
        ThieuCotError: khi truoc hoac sau thieu cot danh_muc.
    """
    # TODO(TV2): tu viet than ham
    return thong_ke.thanh_tu_dien()
