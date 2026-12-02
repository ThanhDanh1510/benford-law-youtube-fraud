# -*- coding: utf-8 -*-
"""Doc cau_hinh.yaml, kiem tra gia tri va tra tham so qua thuoc tinh.

MTH10605 - Python cho Khoa hoc Du lieu.
"""

from __future__ import annotations

from pathlib import Path

import yaml

from .lop_co_so import CauHinhError, KhongTimThayTepError


class CauHinh:
    """Toan bo tham so cua mot lan chay, doc tu mot tep YAML va da kiem tra."""

    KHOA_BAT_BUOC = ("seed", "duong_dan", "nguon", "lam_sach", "phan_tich", "bieu_do")

    def __init__(self, du_lieu: dict, goc: str | Path) -> None:
        # TODO(TV1): gan thuoc tinh _du_lieu, goc
        pass

    @classmethod
    def tu_tep(cls, duong_dan: str | Path | None = None) -> CauHinh:
        """Doc tep YAML va tao CauHinh; goc la thu muc chua tep.

        Tham so:
            duong_dan: tep YAML; None thi dung cau_hinh.yaml o goc kho.

        Tra ve:
            Doi tuong CauHinh da kiem tra.

        Ngoai le:
            KhongTimThayTepError: khi tep khong ton tai.
            CauHinhError: khi tep khong phai YAML dang tu dien hoac thieu khoa.
        """
        # TODO(TV1): tu viet than ham
        return cau_hinh

    @staticmethod
    def tep_mac_dinh() -> Path:
        """cau_hinh.yaml o goc kho (hai cap tren thu muc src/benford_trending)."""
        # TODO(TV1): tu viet than ham
        return tep

    def _kiem_tra(self) -> None:
        """Bao CauHinhError neu thieu khoa hoac gia tri nam ngoai mien cho phep."""
        # TODO(TV1): tu viet than ham
        pass

    def __getitem__(self, khoa: str) -> object:
        """Lay gia tri theo khoa long nhau viet bang dau cham, vi du 'phan_tich.seed'.

        Tham so:
            khoa: chuoi cac khoa noi bang dau cham.

        Tra ve:
            Gia tri tai khoa do.

        Ngoai le:
            CauHinhError: khi mot khoa trong chuoi khong ton tai.
        """
        # TODO(TV1): tu viet than ham
        return gia_tri

    def duong_dan(self, khoa: str) -> Path:
        """Duong dan trong muc duong_dan, noi vao thu muc goc kho.

        Tham so:
            khoa: ten khoa trong muc duong_dan, vi du 'raw' hoac 'tom_tat'.

        Tra ve:
            Path tinh tu goc kho.

        Ngoai le:
            CauHinhError: khi khoa khong co trong muc duong_dan.
        """
        # TODO(TV1): tu viet than ham
        return duong

    def tuong_doi(self, duong: str | Path) -> str:
        """Duong dan tuong doi tu goc kho, dang chuoi co dau '/'.

        Tham so:
            duong: duong dan nam trong kho.

        Tra ve:
            Chuoi duong dan tuong doi.

        Ngoai le:
            (khong co)
        """
        # TODO(TV1): tu viet than ham
        return chuoi

    @property
    def seed(self) -> int:
        """Seed dung cho moi buoc co yeu to ngau nhien."""
        # TODO(TV1): tu viet than ham
        return seed

    @property
    def quoc_gia(self) -> list[str]:
        """Cac quoc gia duoc phan tich, theo thu tu ve bieu do."""
        # TODO(TV1): tu viet than ham
        return quoc_gia

    @property
    def so_video_toi_thieu(self) -> int:
        """Nhom co it video hon so nay khong vao bang xep hang."""
        # TODO(TV1): tu viet than ham
        return so_video
