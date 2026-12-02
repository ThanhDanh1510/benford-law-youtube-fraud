# -*- coding: utf-8 -*-
"""Kiem thu tong_hop, tra_loi_cau_hoi va cac lop phep thu chu so.

MTH10605 - Python cho Khoa hoc Du lieu.
"""

from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from benford_trending import lam_sach, nap_du_lieu, tong_hop, tra_loi_cau_hoi
from benford_trending.lop_co_so import ChuSoDau, ChuSoThuHai, DuLieuRongError, ThieuCotError

MAU = Path(__file__).parent / "du_lieu_mau"


@pytest.fixture(scope="module")
def bang_sach():
    """Bang sach cua mau trending: moi nuoc khoang 330 video Entertainment."""
    return lam_sach(nap_du_lieu(MAU / "trending"))


def test_chu_so_dau_bo_so_nho_hon_mot():
    """Chu so dau cua 0, 7, 1234, 98765 la [7, 1, 9]; so 0 bi bo."""
    # TODO(TV3): viet kiem thu theo docstring
    pytest.fail("chua viet kiem thu")


def test_chu_so_thu_hai_bo_so_nho_hon_muoi():
    """Chu so thu hai cua 5, 12, 1234, 1000 la [2, 2, 0]; so 5 bi bo."""
    # TODO(TV3): viet kiem thu theo docstring
    pytest.fail("chua viet kiem thu")


def test_ty_le_ky_vong_tong_bang_mot():
    """Ty le Benford cong lai bang 1; P(1) = 0,301 va P2(0) = 0,120."""
    # TODO(TV3): viet kiem thu theo docstring
    pytest.fail("chua viet kiem thu")


def test_tong_hop_theo_quoc_gia(bang_sach):
    """Moi nuoc mot dong, xep giam dan theo ty_so_nhieu, ty so duong."""
    # TODO(TV3): viet kiem thu theo docstring
    pytest.fail("chua viet kiem thu")


def test_tong_hop_thieu_cot_theo(bang_sach):
    """Cot nhom khong co trong df thi bao ThieuCotError."""
    # TODO(TV3): viet kiem thu theo docstring
    pytest.fail("chua viet kiem thu")


def test_tong_hop_nhom_nho_bi_loai(bang_sach):
    """Nhom duoi so video toi thieu bi loai; bang rong van du cot."""
    # TODO(TV3): viet kiem thu theo docstring
    pytest.fail("chua viet kiem thu")


def test_tra_loi_cau_hoi_du_khoa(bang_sach):
    """Tu ba khoa tro len; lech nhat co ty so khong nho hon khop nhat."""
    # TODO(TV3): viet kiem thu theo docstring
    pytest.fail("chua viet kiem thu")


def test_tra_loi_cau_hoi_bang_rong(bang_sach):
    """Bang rong thi bao DuLieuRongError."""
    # TODO(TV3): viet kiem thu theo docstring
    pytest.fail("chua viet kiem thu")


def test_tra_loi_cau_hoi_tai_lap(bang_sach):
    """Chay hai lan cho cung tung con so (seed co dinh)."""
    # TODO(TV3): viet kiem thu theo docstring
    pytest.fail("chua viet kiem thu")
