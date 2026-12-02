# -*- coding: utf-8 -*-
"""Kiem thu lam_sach va thong_ke_lam_sach.

MTH10605 - Python cho Khoa hoc Du lieu.
"""

from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from benford_trending import lam_sach, nap_du_lieu, thong_ke_lam_sach
from benford_trending.lop_co_so import DuLieuRongError, ThieuCotError

MAU = Path(__file__).parent / "du_lieu_mau"


@pytest.fixture
def bang_nho():
    """Bang ghep cua mau_nho: 8 dong, da biet dap so lam sach."""
    return nap_du_lieu(MAU / "mau_nho")


def test_lam_sach_mau_nho(bang_nho):
    """Bo dong trung, dong ngay sai, dong luot xem hong; so 0 gia thanh NaN."""
    # TODO(TV2): viet kiem thu theo docstring
    pytest.fail("chua viet kiem thu")


def test_lam_sach_khong_sua_dau_vao(bang_nho):
    """Goi hai lan tren cung df cho hai ket qua bang nhau va df goc khong doi."""
    # TODO(TV2): viet kiem thu theo docstring
    pytest.fail("chua viet kiem thu")


def test_lam_sach_bang_rong(bang_nho):
    """Bang rong thi bao DuLieuRongError."""
    # TODO(TV2): viet kiem thu theo docstring
    pytest.fail("chua viet kiem thu")


def test_lam_sach_thieu_cot_bat_buoc(bang_nho):
    """Bang thieu cot views thi bao ThieuCotError."""
    # TODO(TV2): viet kiem thu theo docstring
    pytest.fail("chua viet kiem thu")


def test_lam_sach_cot_toan_gia_tri_thieu(bang_nho):
    """Cot views toan NaN thi bao DuLieuRongError."""
    # TODO(TV2): viet kiem thu theo docstring
    pytest.fail("chua viet kiem thu")


def test_thong_ke_lam_sach_bat_bien(bang_nho):
    """So lieu tinh tay tren mau_nho: 3 o thieu, 1 dong trung, 7 dong sai kieu, 2 danh muc."""
    # TODO(TV2): viet kiem thu theo docstring
    pytest.fail("chua viet kiem thu")


def test_thong_ke_lam_sach_bang_da_sach(bang_nho):
    """Lam sach lan hai tren bang da sach: khong con gi de xu ly."""
    # TODO(TV2): viet kiem thu theo docstring
    pytest.fail("chua viet kiem thu")
