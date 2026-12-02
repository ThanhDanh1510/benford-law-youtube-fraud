# -*- coding: utf-8 -*-
"""Diem vao duy nhat: python chay.py --giai-doan <nap|lam-sach|phan-tich|bieu-do|tat-ca>.

MTH10605 - Python cho Khoa hoc Du lieu.
"""

from __future__ import annotations

import argparse
import json
import logging
import platform
import sys
import time
from pathlib import Path

import pandas as pd

GOC = Path(__file__).resolve().parent
sys.path.insert(0, str(GOC / "src"))  # goi nam trong src/, khong cai bang pip

from benford_trending.bieu_do import BoVeBieuDo  # noqa: E402
from benford_trending.cau_hinh import CauHinh  # noqa: E402
from benford_trending.lam_sach import BoLamSach, ThongKeLamSach  # noqa: E402
from benford_trending.lop_co_so import KhongTimThayTepError, LoiDoAn  # noqa: E402
from benford_trending.nap import BoNapDuLieu  # noqa: E402
from benford_trending.phan_tich import MoTaTrending, PhanTichBenford  # noqa: E402

GIAI_DOAN = ["nap", "lam-sach", "phan-tich", "bieu-do"]
_nhat_ky = logging.getLogger("chay")


class ChuongTrinh:
    """Chay tung giai doan theo cau hinh, ghi ket qua trung gian va tom_tat.json."""

    def __init__(self, cau_hinh: CauHinh) -> None:
        # TODO(TV1): gan thuoc tinh cau_hinh, bat_dau, phan_tich, mo_ta
        pass

    def chay(self, giai_doan: str) -> None:
        """Chay mot giai doan, hoac ca bon theo thu tu khi giai_doan la 'tat-ca'.

        Tham so:
            giai_doan: mot trong GIAI_DOAN hoac 'tat-ca'.

        Tra ve:
            None.

        Ngoai le:
            LoiDoAn: loi du lieu hoac cau hinh trong mot giai doan.
        """
        # TODO(TV1): tu viet than ham
        pass

    def _doc_bang(self, khoa: str, giai_doan_truoc: str) -> pd.DataFrame:
        """Doc bang pickle trung gian; chua co thi bao can chay giai doan truoc."""
        # TODO(TV1): tu viet than ham
        return bang

    def _doc_json(self, khoa: str, giai_doan_truoc: str) -> dict:
        """Doc tep JSON trung gian; chua co thi bao can chay giai doan truoc."""
        # TODO(TV1): tu viet than ham
        return du_lieu

    def _ghi_json(self, khoa: str, du_lieu: dict) -> None:
        """Ghi tu dien ra tep JSON UTF-8 tai duong dan cua khoa."""
        # TODO(TV1): tu viet than ham
        pass

    def giai_doan_nap(self) -> None:
        """Nap cac nguon trong data/raw, ghep va luu vao data/interim."""
        # TODO(TV1): tu viet than ham
        pass

    def giai_doan_lam_sach(self) -> None:
        """Lam sach bang ghep, luu bang sach vao data/processed va thong ke vao data/interim."""
        # TODO(TV1): tu viet than ham
        pass

    def giai_doan_phan_tich(self) -> None:
        """Tinh nam bang ket qua, cac con so tra loi cau hoi, roi ghi tom_tat.json."""
        # TODO(TV1): tu viet than ham
        pass

    def giai_doan_bieu_do(self) -> None:
        """Ve nam bieu do vao ket_qua/hinh roi cap nhat tom_tat.json."""
        # TODO(TV1): tu viet than ham
        pass

    def ghi_tom_tat(self) -> None:
        """Ghep so lieu cua cac giai doan da chay thanh ket_qua/tom_tat.json dung khuon de bai."""
        # TODO(TV1): tu viet than ham
        pass


def tao_bo_doc_tham_so() -> argparse.ArgumentParser:
    """Bo doc tham so dong lenh: --giai-doan va --cau-hinh."""
    # TODO(TV1): tu viet than ham
    return bo_doc


def cai_nhat_ky(tep: Path) -> None:
    """Ghi nhat ky lan chay nay vao tep (ghi de lan truoc), muc INFO."""
    # TODO(TV1): tu viet than ham
    pass


def main(argv: list[str] | None = None) -> int:
    """Doc tham so, chay giai doan; loi thi in mot dong va tra ma khac 0."""
    # TODO(TV1): tu viet than ham
    return 0


if __name__ == "__main__":
    sys.exit(main())
