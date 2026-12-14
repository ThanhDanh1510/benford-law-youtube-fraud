# -*- coding: utf-8 -*-
"""Kiem thu ve_bieu_do.

MTH10605 - Python cho Khoa hoc Du lieu.
"""

from pathlib import Path

import pytest

from benford_trending import lam_sach, nap_du_lieu, ve_bieu_do
from benford_trending.bieu_do import BoVeBieuDo
from benford_trending.lop_co_so import DuLieuRongError, ThieuCotError

MAU = Path(__file__).parent / "du_lieu_mau"


@pytest.fixture(scope="module")
def bang_sach():
    """Bang sach cua mau trending."""
    return lam_sach(nap_du_lieu(MAU / "trending"))


def test_ve_bieu_do_nam_tep_png(bang_sach, tmp_path):
    """Ghi dung nam tep PNG, tat ca nam trong thu_muc_ra."""
    thu_muc = tmp_path / "hinh"
    cac_tep = ve_bieu_do(bang_sach, thu_muc)
    assert len(cac_tep) == 5
    assert [p.name for p in cac_tep] == list(BoVeBieuDo.TEN_HINH)
    assert all(p.is_file() and p.suffix == ".png" for p in cac_tep)
    assert all(p.stat().st_size > 0 for p in cac_tep)
    assert all(p.parent == thu_muc for p in cac_tep)
    assert set(thu_muc.iterdir()) == set(cac_tep)


def test_ve_bieu_do_bang_rong(bang_sach, tmp_path):
    """Bang rong thi bao DuLieuRongError va khong ghi hinh nao."""
    with pytest.raises(DuLieuRongError):
        ve_bieu_do(bang_sach.iloc[0:0], tmp_path / "hinh")
    assert list(tmp_path.iterdir()) == []


def test_ve_bieu_do_thieu_cot(bang_sach, tmp_path):
    """Bang thieu cot views thi bao ThieuCotError."""
    with pytest.raises(ThieuCotError):
        ve_bieu_do(bang_sach.drop(columns="views"), tmp_path / "hinh")
    assert list(tmp_path.iterdir()) == []
