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
    bang = nap_du_lieu(MAU / "trending")
    assert set(bang["quoc_gia"]) == {"US", "DE"}
    assert "danh_muc" in bang.columns
    assert "title" not in bang.columns
    assert len(bang) == sum(len(pd.read_csv(p)) for p in (MAU / "trending").glob("*.csv"))


def test_nap_du_lieu_khoa_khong_khop_giu_dong():
    """Ma danh muc khong co trong JSON van giu dong, danh_muc la NaN."""
    bang = nap_du_lieu(MAU / "mau_nho")
    assert len(bang) == 8
    assert bang.loc[bang["category_id"].isin([29, 99]), "danh_muc"].isna().all()


def test_nap_du_lieu_thu_muc_khong_ton_tai():
    """Thu muc khong ton tai thi bao KhongTimThayTepError."""
    with pytest.raises(KhongTimThayTepError):
        nap_du_lieu(MAU / "khong_co")


def test_nap_du_lieu_thieu_cot_bat_buoc(tmp_path):
    """CSV thieu cot views thi bao ThieuCotError."""
    pd.read_csv(MAU / "mau_nho" / "USvideos.csv").drop(columns="views").to_csv(
        tmp_path / "USvideos.csv", index=False
    )
    (tmp_path / "US_category_id.json").write_text(
        (MAU / "mau_nho" / "US_category_id.json").read_text(encoding="utf-8"), encoding="utf-8"
    )
    with pytest.raises(ThieuCotError):
        nap_du_lieu(tmp_path)
