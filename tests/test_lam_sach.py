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
    ket_qua = lam_sach(bang_nho)

    # Con 5 dong, giu ca hai ngay cua video a1 va chi so dong goc.
    assert len(ket_qua) == 5
    assert ket_qua.index.tolist() == [0, 1, 2, 3, 4]
    assert ket_qua["video_id"].tolist() == ["a1", "a1", "a2", "a3", "a4"]

    # Ngay va cac cot so phai dung kieu, dung gia tri.
    assert pd.api.types.is_datetime64_any_dtype(ket_qua["trending_date"])
    assert ket_qua["trending_date"].tolist() == [
        pd.Timestamp("2017-11-14"),
        pd.Timestamp("2017-11-15"),
        pd.Timestamp("2017-11-14"),
        pd.Timestamp("2017-11-14"),
        pd.Timestamp("2017-11-16"),
    ]
    assert pd.api.types.is_datetime64_any_dtype(ket_qua["publish_time"])
    assert ket_qua["publish_time"].dt.tz is None
    assert ket_qua.loc[0, "publish_time"] == pd.Timestamp("2017-11-13 10:00:00")
    assert str(ket_qua["category_id"].dtype) == "Int64"
    for cot in ["views", "likes", "dislikes", "comment_count"]:
        assert ket_qua[cot].dtype == "float64"
    assert ket_qua["views"].tolist() == [1200, 2500, 34000, 560, 78]

    # Doi 0 khi chuc nang bi tat; giu 0 khi chuc nang van bat.
    assert pd.isna(ket_qua.loc[2, "likes"])
    assert pd.isna(ket_qua.loc[2, "dislikes"])
    assert pd.isna(ket_qua.loc[3, "comment_count"])
    assert ket_qua.loc[3, "dislikes"] == 0
    assert ket_qua.loc[4, "dislikes"] == 0
    assert ket_qua.loc[4, "likes"] == 1
    assert ket_qua.loc[4, "comment_count"] == 2

    # Giu ten da co, dien ma 29 va gan nhan khong ro cho ma 99.
    assert ket_qua["danh_muc"].tolist() == [
        "Entertainment", "Entertainment", "Music",
        "Nonprofits & Activism", "Khong xac dinh",
    ]


def test_lam_sach_khong_sua_dau_vao(bang_nho):
    """Goi hai lan tren cung df cho hai ket qua bang nhau va df goc khong doi."""
    ban_goc = bang_nho.copy(deep=True)

    ket_qua_1 = lam_sach(bang_nho)
    pd.testing.assert_frame_equal(bang_nho, ban_goc)

    ket_qua_2 = lam_sach(bang_nho)
    pd.testing.assert_frame_equal(bang_nho, ban_goc)
    pd.testing.assert_frame_equal(ket_qua_1, ket_qua_2)


def test_lam_sach_bang_rong(bang_nho):
    """Bang rong thi bao DuLieuRongError."""
    bang_rong = bang_nho.iloc[:0].copy()

    with pytest.raises(DuLieuRongError):
        lam_sach(bang_rong)


def test_lam_sach_thieu_cot_bat_buoc(bang_nho):
    """Bang thieu cot views thi bao ThieuCotError."""
    bang_thieu_cot = bang_nho.drop(columns=["views"])

    with pytest.raises(ThieuCotError):
        lam_sach(bang_thieu_cot)


def test_lam_sach_cot_toan_gia_tri_thieu(bang_nho):
    """Cot views toan NaN thi bao DuLieuRongError."""
    bang_thieu_views = bang_nho.copy()
    bang_thieu_views["views"] = np.nan

    with pytest.raises(DuLieuRongError):
        lam_sach(bang_thieu_views)


def test_thong_ke_lam_sach_bat_bien(bang_nho):
    """So lieu tinh tay tren mau_nho: 3 o thieu, 1 dong trung, 7 dong sai kieu, 2 danh muc."""
    bang_sach = lam_sach(bang_nho)
    thong_ke = thong_ke_lam_sach(bang_nho, bang_sach)

    assert thong_ke == {
        "gia_tri_thieu": 3,
        "ban_ghi_trung": 1,
        "kieu_sai": 7,
        "danh_muc_chuan_hoa": 2,
    }
    for gia_tri in thong_ke.values():
        assert type(gia_tri) is int


def test_thong_ke_lam_sach_bang_da_sach(bang_nho):
    """Lam sach lai khong doi bang, khong phat sinh trung, ep kieu hay doi danh muc."""
    bang_sach = lam_sach(bang_nho)
    ban_goc = bang_sach.copy(deep=True)

    sach_lan_hai = lam_sach(bang_sach)
    pd.testing.assert_frame_equal(bang_sach, ban_goc)
    pd.testing.assert_frame_equal(sach_lan_hai, ban_goc)

    thong_ke = thong_ke_lam_sach(bang_sach, sach_lan_hai)
    assert thong_ke["ban_ghi_trung"] == 0
    assert thong_ke["kieu_sai"] == 0
    assert thong_ke["danh_muc_chuan_hoa"] == 0
    # NaN hop le o cot tuong tac van duoc giu trong bang sach.
    assert pd.isna(sach_lan_hai.loc[2, "likes"])
    assert pd.isna(sach_lan_hai.loc[2, "dislikes"])
    assert pd.isna(sach_lan_hai.loc[3, "comment_count"])
