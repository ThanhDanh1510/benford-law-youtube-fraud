# -*- coding: utf-8 -*-
"""Kiem thu ve_bieu_do.

MTH10605 - Python cho Khoa hoc Du lieu.
"""

from pathlib import Path

import pytest

from benford_trending import lam_sach, nap_du_lieu, ve_bieu_do
from benford_trending.lop_co_so import DuLieuRongError, ThieuCotError

MAU = Path(__file__).parent / "du_lieu_mau"


@pytest.fixture(scope="module")
def bang_sach():
    """Bang sach cua mau trending."""
    return lam_sach(nap_du_lieu(MAU / "trending"))


def test_ve_bieu_do_nam_tep_png(bang_sach, tmp_path):
    """Ghi dung nam tep PNG, tat ca nam trong thu_muc_ra."""
    # TODO(TV4): viet kiem thu theo docstring
    pytest.fail("chua viet kiem thu")


def test_ve_bieu_do_bang_rong(bang_sach, tmp_path):
    """Bang rong thi bao DuLieuRongError va khong ghi hinh nao."""
    # TODO(TV4): viet kiem thu theo docstring
    pytest.fail("chua viet kiem thu")


def test_ve_bieu_do_thieu_cot(bang_sach, tmp_path):
    """Bang thieu cot views thi bao ThieuCotError."""
    # TODO(TV4): viet kiem thu theo docstring
    pytest.fail("chua viet kiem thu")
