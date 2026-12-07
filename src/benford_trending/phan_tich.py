# -*- coding: utf-8 -*-
"""Phan tich Benford: muc nhieu lay mau, xep hang nhom, tra loi cau hoi, mo ta trending.

MTH10605 - Python cho Khoa hoc Du lieu.
"""

from __future__ import annotations

import logging

import numpy as np
import pandas as pd

from .cau_hinh import CauHinh
from .lop_co_so import (
    ChuSoDau,
    ChuSoThuHai,
    DuLieuRongError,
    KiemTraChuSo,
    ThamSoSaiError,
    ThieuCotError,
    kiem_tra_cot,
    kiem_tra_khong_rong,
)

_nhat_ky = logging.getLogger(__name__)
COT_KET_QUA = ["so_video", "mad_dau", "mad_hai", "muc_nigrini", "pv95_nhieu", "ty_so_nhieu"]


class MucNhieu:
    """MAD sinh ra chi do lay mau n so dung Benford, uoc bang mo phong va nho san theo n."""

    SO_SO_MOI_KHOI = 2_000_000

    def __init__(
        self,
        kiem_tra: KiemTraChuSo,
        so_lan: int,
        seed: int,
        phan_vi: float,
        khoang_log10: tuple[float, float],
    ) -> None:
        # TODO(TV3): gan thuoc tinh kiem_tra, so_lan, seed, muc_phan_vi, khoang_log10, _bo_nho
        pass

    def mad_mo_phong(self, n: int) -> np.ndarray:
        """MAD cua so_lan mau, moi mau n so 10^U(a, b); moi n dung lai seed tu dau.

        Tham so:
            n: so luong so trong mot mau, tu 1 tro len.

        Tra ve:
            Mang so_lan gia tri MAD.

        Ngoai le:
            ThamSoSaiError: khi n nho hon 1.
        """
        # TODO(TV3): tu viet than ham
        return self._bo_nho[n]

    def _mad_mot_khoi(self, rng: np.random.Generator, so_dong: int, n: int) -> np.ndarray:
        """MAD cua so_dong mau, moi mau n so; dem chu so cua ca khoi bang mot lan bincount."""
        # TODO(TV3): tu viet than ham
        return mad

    def phan_vi(self, n: int) -> float:
        """Phan vi muc_phan_vi cua MAD nhieu o co mau n."""
        # TODO(TV3): tu viet than ham
        return gia_tri

    def trung_vi(self, n: int) -> float:
        """Trung vi cua MAD nhieu o co mau n."""
        # TODO(TV3): tu viet than ham
        return gia_tri

    def __len__(self) -> int:
        """So co mau n da mo phong va dang nho."""
        # TODO(TV3): tu viet than ham
        return so_n

    def __repr__(self) -> str:
        """Vi du MucNhieu(ChuSoDau(), so_lan=200, da_nho=12)."""
        # TODO(TV3): tu viet than ham
        return chuoi


class KetQuaNhom:
    """Do lech Benford cua mot nhom; hai ket qua so sanh voi nhau theo ty so nhieu."""

    def __init__(
        self,
        khoa: dict[str, object],
        so_video: int,
        mad_dau: float,
        mad_hai: float,
        pv95_nhieu: float,
        muc_nigrini: str,
    ) -> None:
        # TODO(TV3): gan thuoc tinh khoa, so_video, mad_dau, mad_hai, pv95_nhieu, muc_nigrini
        pass

    @property
    def ty_so_nhieu(self) -> float:
        """MAD chu so dau chia phan vi 95 cua MAD nhieu; lon hon 1 la lech vuot nhieu."""
        # TODO(TV3): tu viet than ham
        return ty_so

    def thanh_dong(self) -> dict[str, object]:
        """Mot dong cua bang tong hop: cac cot khoa roi cac cot COT_KET_QUA."""
        # TODO(TV3): tu viet than ham
        return dong

    def __lt__(self, khac: object) -> bool:
        """Nho hon khi ty so nhieu nho hon, de sorted() xep hang nhom."""
        # TODO(TV3): tu viet than ham
        return nho_hon

    def __repr__(self) -> str:
        """Vi du KetQuaNhom(DE/Entertainment, n=10846, ty_so=3.20)."""
        # TODO(TV3): tu viet than ham
        return chuoi


class PhanTichBenford:
    """Chon mot dong moi video, do lech Benford tung nhom so voi muc nhieu, va tra loi cau hoi."""

    def __init__(
        self,
        cau_hinh: CauHinh,
        chu_so_dau: KiemTraChuSo | None = None,
        chu_so_hai: KiemTraChuSo | None = None,
    ) -> None:
        # TODO(TV3): gan thuoc tinh cau_hinh, chu_so_dau, chu_so_hai, nhieu, cot_so, khoa_video, nguong
        pass

    @staticmethod
    def tinh_mad(quan_sat: pd.Series, ky_vong: pd.Series) -> float:
        """Trung binh tri tuyet doi chenh lech giua ty le quan sat va ty le ky vong.

        Tham so:
            quan_sat: ty le quan sat theo chu so.
            ky_vong: ty le Benford theo chu so, cung chi so.

        Tra ve:
            MAD, so thuc khong am.

        Ngoai le:
            (khong co)
        """
        # TODO(TV3): tu viet than ham
        return mad

    def muc_nigrini(self, mad: float) -> str:
        """Nhan Nigrini cho MAD chu so dau theo ba nguong trong cau hinh."""
        # TODO(TV3): tu viet than ham
        return muc

    def chon_mot_dong(self, df: pd.DataFrame, cach: str = "dau") -> pd.DataFrame:
        """Moi video giu dong ngay dau ('dau') hoac ngay cuoi ('cuoi') tren trending.

        Tham so:
            df: bang da lam sach, moi dong la mot video trong mot ngay.
            cach: 'dau' hoac 'cuoi'.

        Tra ve:
            Bang moi, moi khoa video mot dong.

        Ngoai le:
            ThamSoSaiError: khi cach khong phai 'dau' hay 'cuoi'.
            ThieuCotError: khi df thieu cot khoa video hoac trending_date.
        """
        # TODO(TV3): tu viet than ham
        return mot_dong

    def ty_so_nhieu(self, so: pd.Series) -> float:
        """Ty so MAD chu so dau / phan vi nhieu cua mot cot so bat ky."""
        # TODO(TV3): tu viet than ham
        return ty_so

    def danh_gia_nhom(self, so: pd.Series, khoa: dict[str, object]) -> KetQuaNhom | None:
        """KetQuaNhom cua mot nhom; None neu nhom co it hon so_video_toi_thieu so dung duoc."""
        # TODO(TV3): tu viet than ham
        return ket_qua

    def tong_hop(self, df: pd.DataFrame, theo: list[str], cach: str = "dau") -> pd.DataFrame:
        """Bang do lech Benford cua tung nhom, xep tu lech nhat den khop nhat.

        Tham so:
            df: bang da lam sach.
            theo: cac cot dung de nhom.
            cach: lay luot xem ngay 'dau' hay ngay 'cuoi' tren trending.

        Tra ve:
            Bang cac cot theo + COT_KET_QUA; rong neu khong nhom nao du so video toi thieu.

        Ngoai le:
            DuLieuRongError: khi df rong.
            ThieuCotError: khi mot cot trong theo hoac cot so khong co trong df.
        """
        # TODO(TV3): tu viet than ham
        return bang

    def tra_loi(self, df: pd.DataFrame) -> dict[str, object]:
        """Cac con so tra loi cau hoi phan tich.

        Tham so:
            df: bang da lam sach.

        Tra ve:
            Tu dien khoa -> so hoac chuoi, dung cho muc ket_qua cua tom_tat.json.

        Ngoai le:
            DuLieuRongError: khi df rong hoac khong nhom nao du so video toi thieu.
            ThieuCotError: khi df thieu cot nhom hoac cot so.
        """
        # TODO(TV3): tu viet than ham
        return ket_qua

    @staticmethod
    def spearman(a: pd.Series, b: pd.Series) -> float:
        """He so Spearman = Pearson cua thu hang; NaN neu duoi 3 cap (khong can scipy)."""
        # TODO(TV3): tu viet than ham
        return he_so

    @staticmethod
    def nhan_nhom(dong: pd.Series, theo: list[str]) -> str:
        """Nhan doc duoc cua mot nhom, vi du 'Science & Technology (DE)'."""
        # TODO(TV3): tu viet than ham
        return nhan

    def bang_nhieu_nen(self, cac_n: list[int]) -> pd.DataFrame:
        """Trung vi va phan vi nhieu cua MAD chu so dau theo tung co mau n."""
        # TODO(TV3): tu viet than ham
        return bang


class MoTaTrending:
    """Mo ta cau truc danh sach trending tung nuoc, dung mot PhanTichBenford de do do lech."""

    def __init__(self, phan_tich: PhanTichBenford) -> None:
        self.phan_tich = phan_tich
        self.nguong_kenh_quen = phan_tich.cau_hinh["phan_tich"]["nguong_kenh_quen"]

    def cac_quoc_gia(self, df: pd.DataFrame) -> list[str]:
        """Lay cac nuoc co trong bang theo thu tu cau hinh.

        Tham so:
            df: bang da lam sach.

        Tra ve:
            Danh sach quoc gia, nuoc la xep sau theo thu tu xuat hien.

        Ngoai le:
            ThieuCotError: khi df thieu quoc_gia.
        """
        if "quoc_gia" not in df.columns:
            raise ThieuCotError("Bang mo ta thieu cot: quoc_gia")
        cac_quoc_gia = df["quoc_gia"].dropna().unique().tolist()
        thu_tu = self.phan_tich.cau_hinh["nguon"]["quoc_gia"]
        cac_nuoc = [nuoc for nuoc in thu_tu if nuoc in cac_quoc_gia]
        for nuoc in cac_quoc_gia:
            if nuoc not in cac_nuoc:
                cac_nuoc.append(nuoc)
        return cac_nuoc #Đảm bảo các nước có trong cấu hình được xếp theo thứ tự

    def cau_truc_quoc_gia(self, df: pd.DataFrame) -> pd.DataFrame:
        """Tong hop cau truc trending thanh mot dong cho moi quoc gia.

        Tham so:
            df: bang da lam sach, giu lich su cac ngay trending.

        Tra ve:
            Bang b4 theo thu tu quoc gia trong cau hinh.

        Ngoai le:
            ThieuCotError: khi df thieu cot can de tong hop.
            DuLieuRongError: khi df khong co dong nao.
        """
        cot_so = self.phan_tich.cot_so
        cot_can_co = [
            "quoc_gia", "video_id", "trending_date", "publish_time", "channel_title", cot_so,
        ]
        cot_thieu = [cot for cot in cot_can_co if cot not in df.columns]
        if cot_thieu:
            raise ThieuCotError(f"Bang mo ta thieu cot: {cot_thieu}")
        if df.empty:
            raise DuLieuRongError("Bang mo ta khong co dong nao.")

        ngay_dau = self.phan_tich.chon_mot_dong(df, cach="dau") #df mới, thể hiện lần đầu mỗi video xuất hiện trên trending ở từng quốc gia
        cac_dong = []
        for nuoc in self.cac_quoc_gia(df):
            lich_su = df.loc[df["quoc_gia"] == nuoc]
            bang = ngay_dau.loc[ngay_dau["quoc_gia"] == nuoc]
            so_ngay = lich_su.groupby("video_id").size() #Số ngày lên trending theo từng video
            so_video = len(bang)

            video_theo_kenh = bang.groupby("channel_title")["video_id"].nunique() #số video khác nhau trong mỗi channel
            kenh_quen = video_theo_kenh[video_theo_kenh >= self.nguong_kenh_quen].index
            thuoc_kenh_quen = bang["channel_title"].isin(kenh_quen) #Series các kênh quen
            khoang_cach = bang["trending_date"] - bang["publish_time"]

            luot_xem = bang[cot_so]
            bo_kenh_quen = bang.loc[~thuoc_kenh_quen, cot_so]
            ty_so = np.nan #tỷ số nhiễu tính từ lượt xem của tất cả video trong nước.
            ty_so_sau_bo = np.nan #tỷ số nhiễu tính sau khi loại video thuộc các kênh quen.
            if (luot_xem > 0).any():
                ty_so = self.phan_tich.ty_so_nhieu(luot_xem) #kết quả là số thực
            if (bo_kenh_quen > 0).any():
                ty_so_sau_bo = self.phan_tich.ty_so_nhieu(bo_kenh_quen) #số thực

            cac_dong.append({
                "quoc_gia": nuoc,
                "so_video": so_video,
                "so_ngay_trung_vi": float(so_ngay.median()),
                "ty_le_len_trong_1_ngay": round(
                    float((khoang_cach <= pd.Timedelta(days=1)).mean()), 3,
                ),
                "so_kenh_quen": len(kenh_quen),
                "ty_le_video_kenh_quen": round(float(thuoc_kenh_quen.mean()), 3),
                "ty_so_nhieu": ty_so,
                "ty_so_bo_kenh_quen": ty_so_sau_bo,
            })
        return pd.DataFrame(cac_dong)

    def chu_so_1_theo_thang(self, df: pd.DataFrame) -> pd.DataFrame:
        """Tinh phan tram video co chu so dau la 1 theo thang va quoc gia.

        Tham so:
            df: bang da lam sach, giu lich su cac ngay trending.

        Tra ve:
            Bang co chi so thang YYYY-MM va moi quoc gia mot cot phan tram.

        Ngoai le:
            ThieuCotError: khi df thieu cot can de tong hop.
            DuLieuRongError: khi df khong co dong nao.
        """
        cot_so = self.phan_tich.cot_so
        cot_can_co = ["quoc_gia", "video_id", "trending_date", cot_so]
        cot_thieu = [cot for cot in cot_can_co if cot not in df.columns]
        if cot_thieu:
            raise ThieuCotError(f"Bang mo ta thieu cot: {cot_thieu}")
        if df.empty:
            raise DuLieuRongError("Bang mo ta khong co dong nao.")

        ngay_dau = self.phan_tich.chon_mot_dong(df, cach="dau")
        ngay_dau["thang"] = ngay_dau["trending_date"].dt.strftime("%Y-%m") #Chuyển ngày thành chuỗi theo dịnh dạng
        chu_so = self.phan_tich.chu_so_dau.trich(ngay_dau[cot_so]) #Series chứa chữ số đầu của cot_so
        ngay_dau["chu_so_1"] = (chu_so == 1).astype(float)

        bang = ngay_dau.groupby(["thang", "quoc_gia"])["chu_so_1"].mean().unstack() #Tính trung bình theo từng quốc gia trong tháng
        bang = bang.reindex(columns=self.cac_quoc_gia(df)).sort_index() * 100
        bang.columns.name = None #Xóa tên chung của trục cột
        return bang


def tong_hop(df: pd.DataFrame, theo: list[str]) -> pd.DataFrame:
    """Tong hop do lech Benford cua luot xem theo cac cot duoc chi dinh.

    Tham so:
        df: bang du lieu da lam sach.
        theo: danh sach ten cot dung de nhom.

    Tra ve:
        Bang moi, moi dong la mot nhom du so video toi thieu, kem so video, MAD,
        nhan Nigrini, muc nhieu va ty so nhieu; xep tu lech nhat.

    Ngoai le:
        ThieuCotError: khi mot ten cot trong `theo` khong co trong df.
        DuLieuRongError: khi df rong.
    """
    # TODO(TV3): tu viet than ham
    return phan_tich.tong_hop(df, theo)


def tra_loi_cau_hoi(df: pd.DataFrame) -> dict[str, object]:
    """Tra loi cau hoi phan tich bang cac con so.

    Tham so:
        df: bang du lieu da lam sach.

    Tra ve:
        Tu dien tu ba khoa tro len, moi khoa la mot so hoac mot chuoi.

    Ngoai le:
        DuLieuRongError: khi df rong hoac khong nhom nao du so video toi thieu.
        ThieuCotError: khi df thieu cot nhom hoac cot luot xem.
    """
    # TODO(TV3): tu viet than ham
    return phan_tich.tra_loi(df)
