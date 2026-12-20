# -*- coding: utf-8 -*-
"""Lam sach bang da ghep va dem so o, so dong da xu ly cho tung khuyet tat.

MTH10605 - Python cho Khoa hoc Du lieu.
"""

from __future__ import annotations

import logging

import numpy as np
import pandas as pd

from .cau_hinh import CauHinh
from .lop_co_so import DuLieuRongError, ThieuCotError

_nhat_ky = logging.getLogger(__name__)


class BoLamSach:
    """Ap cac quy tac lam sach trong cau hinh len mot ban sao cua bang da ghep."""

    def __init__(self, cau_hinh: CauHinh) -> None:
        self.cau_hinh = cau_hinh
        quy_tac = cau_hinh["lam_sach"]
        self.cot_so = quy_tac["cot_so"]
        self.cot_khong_duoc_thieu = quy_tac["cot_khong_duoc_thieu"]
        self.so_khong_gia = quy_tac["so_khong_gia"]
        self.quy_tac_danh_muc = quy_tac["danh_muc"]
        self.dinh_dang_ngay = quy_tac["dinh_dang_ngay_trending"]

    @property
    def cot_can_co(self) -> list[str]:
        """Cot bang dau vao phai co de lam sach duoc.

        Tham so:
            (khong co)

        Tra ve:
            Danh sach ten cot bat buoc.

        Ngoai le:
            (khong co)
        """
        return [
            "quoc_gia", "video_id", "trending_date", "views",
            "likes", "dislikes", "comment_count", "ratings_disabled",
            "comments_disabled", "category_id", "danh_muc",
        ]

    def lam_sach(self, df: pd.DataFrame) -> pd.DataFrame:
        """Bo dong trung, ep kieu, doi so 0 gia thanh NaN, chuan hoa danh muc, bo dong hong.

        Tham so:
            df: bang ghep tu nap_du_lieu; khong bi sua.

        Tra ve:
            Bang moi, giu chi so dong cua df de doi chieu truoc va sau.

        Ngoai le:
            DuLieuRongError: khi df rong, hoac mot cot bat buoc toan gia tri thieu.
            ThieuCotError: khi df thieu cot can de lam sach.
        """
        # Kiem tra truoc khi xu ly de bao loi ro rang.
        cot_thieu = []
        for cot in self.cot_can_co:
            if cot not in df.columns:
                cot_thieu.append(cot)
        if cot_thieu:
            raise ThieuCotError(f"Bang lam sach thieu cot: {cot_thieu}")
        if df.empty:
            raise DuLieuRongError("Bang dau vao khong co dong nao.")
        for cot in self.cot_khong_duoc_thieu:
            if df[cot].isna().all():
                raise DuLieuRongError(f"Cot {cot} toan gia tri thieu.")

        # Lam tren ban sao, giu nguyen bang goc va chi so dong.
        bang = df.copy()
        bang = bang.drop_duplicates()

        bang = self._ep_kieu(bang)
        bang = self._doi_so_khong_gia(bang)
        bang = self._chuan_hoa_danh_muc(bang)
        bang = self._bo_dong_hong(bang)

        return bang

    def _ep_kieu(self, bang: pd.DataFrame) -> pd.DataFrame:
        """Ep ngay trending theo dinh dang trong cau hinh, publish_time ve UTC, cot so ve so."""
        # Ngay da dung kieu thi khong doc lai theo dinh dang chuoi.
        if pd.api.types.is_datetime64_any_dtype(bang["trending_date"]):
            ngay = pd.to_datetime(bang["trending_date"], utc=True, errors="coerce")
        else:
            ngay = pd.to_datetime(
                bang["trending_date"], format=self.dinh_dang_ngay,
                utc=True, errors="coerce",
            )
        bang["trending_date"] = ngay.dt.tz_localize(None).astype("datetime64[us]")

        # Thoi diem dang la cot tuy chon trong dau vao lam sach.
        if "publish_time" in bang.columns:
            gio_dang = pd.to_datetime(bang["publish_time"], utc=True, errors="coerce")
            bang["publish_time"] = gio_dang.dt.tz_localize(None).astype("datetime64[us]")

        for cot in self.cot_so:
            bang[cot] = pd.to_numeric(bang[cot], errors="coerce").astype("float64")

        ma = pd.to_numeric(bang["category_id"], errors="coerce")
        # Ma khong phai so nguyen duoc xem la thieu, de gan nhan khong ro.
        ma = ma.where(ma % 1 == 0)
        bang["category_id"] = ma.astype("Int64")
        return bang

    def _doi_so_khong_gia(self, bang: pd.DataFrame) -> pd.DataFrame:
        """Chuc nang bi tat thi so 0 o cot lien quan la 'khong co so lieu': doi thanh NaN."""
        for cot_tat, cac_cot in self.so_khong_gia.items():
            for cot in cac_cot:
                can_doi = (bang[cot_tat] == True) & (bang[cot] == 0)
                bang.loc[can_doi, cot] = np.nan
        return bang

    def _chuan_hoa_danh_muc(self, bang: pd.DataFrame) -> pd.DataFrame:
        """Dien danh muc thieu tu ma bo sung, doi ten theo doi_ten, con lai gan nhan khong ro."""
        ten_bo_sung = bang["category_id"].map(self.quy_tac_danh_muc["ma_bo_sung"])
        bang["danh_muc"] = bang["danh_muc"].fillna(ten_bo_sung)
        bang["danh_muc"] = bang["danh_muc"].replace(self.quy_tac_danh_muc["doi_ten"])
        bang["danh_muc"] = bang["danh_muc"].fillna(self.quy_tac_danh_muc["nhan_khong_ro"])
        return bang

    def _bo_dong_hong(self, bang: pd.DataFrame) -> pd.DataFrame:
        """Bo dong thieu gia tri bat buoc hoac co luot xem am; ghi so dong bo theo ly do."""
        thieu_bat_buoc = bang[self.cot_khong_duoc_thieu].isna().any(axis=1)
        luot_xem_am = bang["views"] < 0
        can_bo = thieu_bat_buoc | luot_xem_am
        sach = bang.loc[~can_bo].copy()

        if sach.empty:
            raise DuLieuRongError("Khong con dong hop le sau khi lam sach.")
        return sach


class ThongKeLamSach:
    """So o hoac so dong da xu ly cho tung loai khuyet tat, tinh tu bang truoc va sau."""

    KHOA = ("gia_tri_thieu", "ban_ghi_trung", "kieu_sai", "danh_muc_chuan_hoa")

    def __init__(self, truoc: pd.DataFrame, sau: pd.DataFrame, cau_hinh: CauHinh) -> None:
        for ten, bang, cac_cot in [
            ("truoc", truoc, ["danh_muc", "trending_date"]),
            ("sau", sau, ["danh_muc"]),
        ]:
            cot_thieu = [cot for cot in cac_cot if cot not in bang.columns]
            if cot_thieu:
                raise ThieuCotError(f"Bang {ten} thieu cot: {cot_thieu}")

        self.truoc = truoc
        self.sau = sau
        self.cau_hinh = cau_hinh
        self._khong_trung = truoc.drop_duplicates()

    @property
    def ban_ghi_trung(self) -> int:
        """Dem dong trung hoan toan da bi bo.

        Tham so:
            (khong co)

        Tra ve:
            So dong trung.

        Ngoai le:
            (khong co)
        """
        return int(len(self.truoc) - len(self._khong_trung))

    @property
    def gia_tri_thieu(self) -> int:
        """Dem o thieu bat buoc va o '0 gia' tren bang da bo trung.

        Tham so:
            (khong co)

        Tra ve:
            Tong so o thieu va o bang 0 khi chuc nang tuong ung bi tat.

        Ngoai le:
            (khong co)
        """
        bang = self._khong_trung
        quy_tac = self.cau_hinh["lam_sach"]
        cot_bat_buoc = [cot for cot in quy_tac["cot_khong_duoc_thieu"] if cot in bang.columns]
        so_dong_trong = int(bang[cot_bat_buoc].isna().sum().sum())
        for cot_tat, cac_cot in quy_tac["so_khong_gia"].items():
            if cot_tat not in bang.columns:
                continue
            for cot in cac_cot:
                if cot in bang.columns:
                    so = pd.to_numeric(bang[cot], errors="coerce")
                    so_dong_trong += int((bang[cot_tat].eq(True) & so.eq(0)).sum())
        return so_dong_trong

    @property
    def kieu_sai(self) -> int:
        """Dem moi dong can ep kieu mot lan, ke ca dong co nhieu o sai.

        Tham so:
            (khong co)

        Tra ve:
            So dong co ngay dang chuoi hoac gia tri so khong doc duoc.

        Ngoai le:
            (khong co)
        """
        bang = self._khong_trung
        sai_kieu = bang["trending_date"].map(lambda ngay: isinstance(ngay, str))
        for cot in self.cau_hinh["lam_sach"]["cot_so"]:
            if cot in bang.columns:
                so = pd.to_numeric(bang[cot], errors="coerce")
                sai_kieu |= bang[cot].notna() & so.isna()
        return int(sai_kieu.sum()) #Đếm nếu bị lỗi 1 trong 2

    @property
    def danh_muc_chuan_hoa(self) -> int:
        """Dem danh muc thay doi tren cac dong con lai, doi chieu theo chi so.

        Tham so:
            (khong co)

        Tra ve:
            So dong duoc dien hoac doi ten danh muc.

        Ngoai le:
            (khong co)
        """
        goc = self.truoc.loc[self.sau.index, "danh_muc"]
        moi = self.sau["danh_muc"]
        giong_nhau = goc.eq(moi).fillna(False) | (goc.isna() & moi.isna())
        return int((~giong_nhau).sum())

    def thanh_tu_dien(self) -> dict[str, int]:
        """Tu dien dung bon khoa cua thong_ke_lam_sach.

        Tham so:
            (khong co)

        Tra ve:
            Tu dien khoa -> so nguyen.

        Ngoai le:
            (khong co)
        """
        return {khoa: getattr(self, khoa) for khoa in self.KHOA}

    def __repr__(self) -> str:
        """Bieu dien ngan gon bon thong ke lam sach.

        Tham so:
            (khong co)

        Tra ve:
            Chuoi ThongKeLamSach(gia_tri_thieu=..., ...).

        Ngoai le:
            (khong co)
        """
        noi_dung = ", ".join(f"{khoa}={so}" for khoa, so in self.thanh_tu_dien().items())
        return f"ThongKeLamSach({noi_dung})"


def lam_sach(df: pd.DataFrame) -> pd.DataFrame:
    """Lam sach bang ghep theo quy tac trong cau_hinh.yaml.

    Tham so:
        df: bang ghep tu nap_du_lieu; khong bi sua.

    Tra ve:
        Bang moi da lam sach, moi dong la mot video trong mot ngay trending.

    Ngoai le:
        DuLieuRongError: khi df rong hoac mot cot bat buoc toan gia tri thieu.
        ThieuCotError: khi df thieu cot can de lam sach.
    """
    cau_hinh = CauHinh.tu_tep()
    bo_lam_sach = BoLamSach(cau_hinh)
    return bo_lam_sach.lam_sach(df)


def thong_ke_lam_sach(truoc: pd.DataFrame, sau: pd.DataFrame) -> dict[str, int]:
    """Dem so o hoac so dong da xu ly cho tung khuyet tat.

    Tham so:
        truoc: bang ghep truoc khi lam sach.
        sau: ket qua lam_sach(truoc).

    Tra ve:
        Tu dien dung bon khoa gia_tri_thieu, ban_ghi_trung, kieu_sai, danh_muc_chuan_hoa.

    Ngoai le:
        ThieuCotError: khi truoc thieu danh_muc, trending_date; sau thieu danh_muc.
    """
    cau_hinh = CauHinh.tu_tep()
    thong_ke = ThongKeLamSach(truoc, sau, cau_hinh)
    return thong_ke.thanh_tu_dien()
