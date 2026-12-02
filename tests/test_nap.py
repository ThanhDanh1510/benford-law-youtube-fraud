# -*- coding: utf-8 -*-
"""Kiem thu nap_du_lieu.

MTH10605 - Python cho Khoa hoc Du lieu.
"""

from pathlib import Path

import pandas as pd
import pytest

from benford_trending import nap_du_lieu
from benford_trending.lop_co_so import KhongTimThayTepError, ThieuCotError

MAU = Path(__file__).parent / "du_lieu_mau"


def test_nap_du_lieu_thu_muc_hai_nuoc():
    """Nap thu muc co US va DE: du hai nuoc, co cot danh_muc, bo cot van ban."""
    # TODO(TV1): viet kiem thu theo docstring
    pytest.fail("chua viet kiem thu")


def test_nap_du_lieu_khoa_khong_khop_giu_dong():
    """Ma danh muc khong co trong JSON van giu dong, danh_muc la NaN."""
    # TODO(TV1): viet kiem thu theo docstring
    pytest.fail("chua viet kiem thu")


def test_nap_du_lieu_thu_muc_khong_ton_tai():
    """Thu muc khong ton tai thi bao KhongTimThayTepError."""
    # TODO(TV1): viet kiem thu theo docstring
    pytest.fail("chua viet kiem thu")


def test_nap_du_lieu_thieu_cot_bat_buoc(tmp_path):
    """CSV thieu cot views thi bao ThieuCotError."""
    # TODO(TV1): viet kiem thu theo docstring
    pytest.fail("chua viet kiem thu")
