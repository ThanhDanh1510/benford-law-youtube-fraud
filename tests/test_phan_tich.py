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
    ket_qua = ChuSoDau().trich(pd.Series([0, 7, 1234, 98765]))
    assert ket_qua.tolist() == [7, 1, 9]


def test_chu_so_thu_hai_bo_so_nho_hon_muoi():
    """Chu so thu hai cua 5, 12, 1234, 1000 la [2, 2, 0]; so 5 bi bo."""
    ket_qua = ChuSoThuHai().trich(pd.Series([5, 12, 1234, 1000]))
    assert ket_qua.tolist() == [2, 2, 0]


def test_ty_le_ky_vong_tong_bang_mot():
    """Ty le Benford cong lai bang 1; P(1) = 0,301 va P2(0) = 0,120."""
    dau = ChuSoDau().ty_le_ky_vong
    hai = ChuSoThuHai().ty_le_ky_vong
    assert np.isclose(dau.sum(), 1.0, atol=1e-5)
    assert np.isclose(hai.sum(), 1.0, atol=1e-5)
    assert np.isclose(dau.loc[1], 0.30103, atol=1e-5)
    assert np.isclose(hai.loc[0], 0.11968, atol=1e-5)


def test_tong_hop_theo_quoc_gia(bang_sach):
    """Moi nuoc mot dong, xep giam dan theo ty_so_nhieu, ty so duong."""
    bang = tong_hop(bang_sach, ["quoc_gia"])
    assert set(bang["quoc_gia"]) == {"US", "DE"}
    assert len(bang) == 2
    assert (bang["ty_so_nhieu"] > 0).all()
    assert bang["ty_so_nhieu"].is_monotonic_decreasing


def test_tong_hop_thieu_cot_theo(bang_sach):
    """Cot nhom khong co trong df thi bao ThieuCotError."""
    with pytest.raises(ThieuCotError):
        tong_hop(bang_sach, ["cot_khong_ton_tai"])


def test_tong_hop_nhom_nho_bi_loai(bang_sach):
    """Nhom duoi so video toi thieu bi loai; bang rong van du cot."""
    bang = tong_hop(bang_sach.head(50), ["quoc_gia", "danh_muc"])
    assert bang.empty
    assert "ty_so_nhieu" in bang.columns


def test_tra_loi_cau_hoi_du_khoa(bang_sach):
    """Tu ba khoa tro len; lech nhat co ty so khong nho hon khop nhat."""
    kq = tra_loi_cau_hoi(bang_sach)
    assert len(kq) >= 3
    assert kq["ty_so_lech_nhat"] >= kq["ty_so_khop_nhat"]
    assert kq["so_nhom"] == 2


def test_tra_loi_cau_hoi_bang_rong(bang_sach):
    """Bang rong thi bao DuLieuRongError."""
    with pytest.raises(DuLieuRongError):
        tra_loi_cau_hoi(bang_sach.iloc[0:0])


def test_tra_loi_cau_hoi_tai_lap(bang_sach):
    """Chay hai lan cho cung tung con so (seed co dinh)."""
    kq1 = tra_loi_cau_hoi(bang_sach)
    kq2 = tra_loi_cau_hoi(bang_sach)
    assert kq1 == kq2
