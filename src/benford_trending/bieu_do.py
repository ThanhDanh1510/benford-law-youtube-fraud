# -*- coding: utf-8 -*-
"""Ve nam bieu do tra loi cau hoi va ghi ra tep PNG.

MTH10605 - Python cho Khoa hoc Du lieu.
"""

from __future__ import annotations

import logging
import math
from pathlib import Path

import numpy as np
import pandas as pd
from matplotlib import colormaps
from matplotlib.axes import Axes
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure

from .cau_hinh import CauHinh
from .lop_co_so import DuLieuRongError, kiem_tra_cot, kiem_tra_khong_rong
from .phan_tich import MoTaTrending, PhanTichBenford

_nhat_ky = logging.getLogger(__name__)


class BoVeBieuDo:
    """Ve nam bieu do Benford tu bang da lam sach va luu ra PNG.

    Tham so:
        phan_tich: doi tuong PhanTichBenford dung tinh do lech va muc nhieu.
        mo_ta: doi tuong MoTaTrending dung lay quoc gia va chuoi theo thang.
        dpi: do phan giai anh PNG (tu 150 tro len).

    Tra ve:
        (khong co)

    Ngoai le:
        (khong co)
    """

    TEN_HINH = (
        "h1_chu_so_dau_tong_the.png",
        "h2_chu_so_1_theo_thang.png",
        "h3_bay_nhieu_lay_mau.png",
        "h4_ty_so_nhieu_quoc_gia_danh_muc.png",
        "h5_ngay_dau_ngay_cuoi.png",
    )
    BANG_MAU = ("#1F77B4", "#FF7F0E", "#D62728", "#2CA02C", "#9467BD", "#8C564B")
    VMAX_NHIET = 4.0

    def __init__(
        self, phan_tich: PhanTichBenford, mo_ta: MoTaTrending, dpi: int
    ) -> None:
        self.phan_tich = phan_tich
        self.mo_ta = mo_ta
        self.dpi = int(dpi)

    def _mau_quoc_gia(self, quoc_gia: str) -> str:
        """Tra ve ma mau co dinh cho mot quoc gia theo thu tu cau hinh."""
        cac_nuoc = self.phan_tich.cau_hinh.quoc_gia
        if quoc_gia in cac_nuoc:
            vi_tri = cac_nuoc.index(quoc_gia)
        else:
            vi_tri = len(cac_nuoc) + abs(hash(quoc_gia))
        return self.BANG_MAU[vi_tri % len(self.BANG_MAU)]

    def _thu_tu_quoc_gia(self, cac_gia_tri: pd.Index | list[str]) -> list[str]:
        """Sap quoc gia theo thu tu trong cau hinh, nuoc la xep sau theo bang chu cai."""
        co_mat = set(cac_gia_tri)
        thu_tu = [nuoc for nuoc in self.phan_tich.cau_hinh.quoc_gia if nuoc in co_mat]
        con_lai = sorted(co_mat - set(thu_tu))
        return thu_tu + con_lai

    def _cac_co_mau_nhieu(self, bang: pd.DataFrame) -> list[int]:
        """Tap cac co mau n tang dan de ve duong va vung nhieu lay mau."""
        so_video = bang["so_video"].astype(int)
        n_min = int(so_video.min())
        n_max = int(so_video.max())
        cac_n_san = self.phan_tich.cau_hinh["phan_tich.cac_n_bang_nhieu"]
        cac_n = set(so_video.tolist())
        cac_n.update(int(n) for n in cac_n_san if n_min <= int(n) <= n_max)
        if len(cac_n) < 2:
            cac_n.add(max(1, int(n_min * 0.85)))
            cac_n.add(max(n_max + 1, int(n_max * 1.15)))
        return sorted(cac_n)

    def _luu(self, hinh: Figure, duong_dan: Path) -> Path:
        """Ghi hinh ra PNG o dpi cua cau hinh roi giai phong bo nho."""
        FigureCanvasAgg(hinh)
        hinh.savefig(duong_dan, dpi=self.dpi, bbox_inches="tight")
        hinh.clear()
        _nhat_ky.info("ghi hinh %s (%d dpi)", duong_dan.name, self.dpi)
        return duong_dan

    def ve_tat_ca(self, df: pd.DataFrame, thu_muc_ra: str | Path) -> list[Path]:
        """Tinh bang can thiet mot lan roi ve nam hinh vao thu_muc_ra.

        Tham so:
            df: bang da lam sach.
            thu_muc_ra: thu muc ghi hinh; tao moi neu chua co.

        Tra ve:
            Danh sach duong dan cac tep PNG da ghi, theo thu tu h1 den h5.

        Ngoai le:
            DuLieuRongError: khi df rong hoac khong nhom nao du so video toi thieu.
            ThieuCotError: khi df thieu cot can de ve.
        """
        kiem_tra_khong_rong(df, "bang_sach")
        theo = list(self.phan_tich.cau_hinh["phan_tich.nhom_theo"])
        cot_can = list(
            dict.fromkeys(["quoc_gia", "trending_date", self.phan_tich.cot_so, *theo])
        )
        kiem_tra_cot(df, cot_can, "bang_sach")

        thu_muc = Path(thu_muc_ra)
        thu_muc.mkdir(parents=True, exist_ok=True)

        bang_dau = self.phan_tich.tong_hop(df, theo, "dau")
        if bang_dau.empty:
            raise DuLieuRongError(
                "bang_sach: khong co nhom nao du so video toi thieu de ve bieu do"
            )
        bang_cuoi = self.phan_tich.tong_hop(df, theo, "cuoi")

        cac_hinh = [
            self.ve_chu_so_tong_the(df),
            self.ve_chu_so_1_theo_thang(df),
            self.ve_bay_nhieu(bang_dau),
            self.ve_ban_do_nhiet(bang_dau, theo),
            self.ve_dau_cuoi(bang_dau, bang_cuoi, theo),
        ]
        duong_dan = [
            self._luu(hinh, thu_muc / ten)
            for ten, hinh in zip(self.TEN_HINH, cac_hinh, strict=True)
        ]
        return duong_dan

    def _ve_mot_nuoc_h1(
        self, ax: Axes, mot_dong: pd.DataFrame, nuoc: str
    ) -> None:
        """Ve cot ty le chu so dau quan sat va duong Benford cho mot quoc gia."""
        kiem_tra = self.phan_tich.chu_so_dau
        chu_so = kiem_tra.cac_chu_so
        ky_vong = kiem_tra.ty_le_ky_vong * 100.0

        so = mot_dong.loc[mot_dong["quoc_gia"] == nuoc, self.phan_tich.cot_so]
        quan_sat = kiem_tra.ty_le_quan_sat(kiem_tra.trich(so)) * 100.0

        ax.bar(
            chu_so,
            quan_sat.values,
            color=self._mau_quoc_gia(nuoc),
            alpha=0.78,
            label="Quan sat",
        )
        ax.plot(
            chu_so,
            ky_vong.values,
            color="#222222",
            marker="o",
            linewidth=1.8,
            label="Chuan Benford",
        )
        ax.set_title(f"{nuoc} (n = {len(so):,})")
        ax.set_xlabel("Chu so dau")
        ax.set_ylabel("Ty le (%)")
        ax.set_xticks(chu_so)
        ax.set_ylim(bottom=0.0)
        ax.grid(axis="y", linestyle="--", alpha=0.35)
        ax.legend(frameon=False, fontsize=9)

    def ve_chu_so_tong_the(self, df: pd.DataFrame) -> Figure:
        """Ve cot ty le chu so dau quan sat va duong Benford cho tung quoc gia.

        Tham so:
            df: bang da lam sach.

        Tra ve:
            Doi tuong Figure chua bieu do h1.

        Ngoai le:
            (khong co)
        """
        cac_nuoc = self.mo_ta.cac_quoc_gia(df)
        mot_dong = self.phan_tich.chon_mot_dong(df, "dau")
        so_cot = 1 if len(cac_nuoc) == 1 else 2
        so_hang = math.ceil(len(cac_nuoc) / so_cot)

        hinh = Figure(figsize=(5.5 * so_cot, 3.8 * so_hang))
        luoi = hinh.subplots(so_hang, so_cot, squeeze=False)
        for chi_so, nuoc in enumerate(cac_nuoc):
            ax = luoi[chi_so // so_cot][chi_so % so_cot]
            self._ve_mot_nuoc_h1(ax, mot_dong, nuoc)

        for thua in range(len(cac_nuoc), so_hang * so_cot):
            luoi[thua // so_cot][thua % so_cot].set_visible(False)

        hinh.suptitle(
            "Ty le chu so dau cua luot xem ngay dau so voi luat Benford",
            fontsize=12,
        )
        hinh.tight_layout()
        return hinh

    def ve_chu_so_1_theo_thang(self, df: pd.DataFrame) -> Figure:
        """Ve duong phan tram chu so 1 theo thang cua moi nuoc kem muc Benford.

        Tham so:
            df: bang da lam sach.

        Tra ve:
            Doi tuong Figure chua bieu do h2.

        Ngoai le:
            (khong co)
        """
        bang = self.mo_ta.chu_so_1_theo_thang(df)
        muc_benford = float(self.phan_tich.chu_so_dau.ty_le_ky_vong.loc[1]) * 100.0

        hinh = Figure(figsize=(8.6, 4.8))
        ax = hinh.subplots()
        cac_thang = [str(thang) for thang in bang.index]
        for nuoc in bang.columns:
            ax.plot(
                cac_thang,
                bang[nuoc].to_numpy(dtype=float),
                marker="o",
                linewidth=1.8,
                color=self._mau_quoc_gia(str(nuoc)),
                label=str(nuoc),
            )

        ax.axhline(
            muc_benford,
            color="#222222",
            linestyle="--",
            linewidth=1.4,
            label=f"Benford ({muc_benford:.1f}%)",
        )
        y_min, y_max = self._gioi_han_truc_y_h2(bang, muc_benford)
        ax.set_ylim(y_min, y_max)
        ghi_chu = f" (truc tung cat tu {y_min:.0f}%)" if y_min > 0 else ""

        ax.set_title("Ty le video co chu so dau la 1 theo thang len trending")
        ax.set_xlabel("Thang (YYYY-MM)")
        ax.set_ylabel(f"Ty le chu so 1 (%){ghi_chu}")
        ax.tick_params(axis="x", rotation=30)
        ax.grid(True, linestyle="--", alpha=0.35)
        ax.legend(frameon=False, ncol=min(5, len(bang.columns) + 1))
        hinh.tight_layout()
        return hinh

    @staticmethod
    def _gioi_han_truc_y_h2(
        bang: pd.DataFrame, muc_benford: float
    ) -> tuple[float, float]:
        """Tinh gioi han truc tung cho h2 sao cho nhin ro bien thien quanh muc Benford."""
        mang = bang.to_numpy(dtype=float)
        hop_le = mang[~np.isnan(mang)]
        if hop_le.size == 0:
            return (0.0, 40.0)
        y_min = max(0.0, math.floor(min(float(hop_le.min()), muc_benford) - 2.0))
        y_max = min(100.0, math.ceil(max(float(hop_le.max()), muc_benford) + 2.0))
        return (y_min, y_max)

    def ve_bay_nhieu(self, bang: pd.DataFrame) -> Figure:
        """Ve MAD tung nhom theo so video, vung nhieu lay mau va nguong Nigrini.

        Tham so:
            bang: bang tong hop do lech theo nhom (b1).

        Tra ve:
            Doi tuong Figure chua bieu do h3.

        Ngoai le:
            (khong co)
        """
        cac_n = self._cac_co_mau_nhieu(bang)
        nhieu = self.phan_tich.nhieu
        trung_vi = [nhieu.trung_vi(n) for n in cac_n]
        pv_nhieu = [nhieu.phan_vi(n) for n in cac_n]
        muc_pv = int(round(nhieu.muc_phan_vi * 100))

        hinh = Figure(figsize=(8.8, 5.2))
        ax = hinh.subplots()
        ax.fill_between(
            cac_n,
            0.0,
            pv_nhieu,
            color="#B0BEC5",
            alpha=0.28,
            label=f"Vung nhieu lay mau (<= pv{muc_pv})",
        )
        ax.plot(
            cac_n,
            pv_nhieu,
            color="#455A64",
            linewidth=1.6,
            label=f"Phan vi {muc_pv} nhieu",
        )
        ax.plot(
            cac_n,
            trung_vi,
            color="#607D8B",
            linestyle=":",
            linewidth=1.3,
            label="Trung vi nhieu",
        )
        self._ve_nguong_nigrini(ax)
        self._ve_diem_nhom_h3(ax, bang)

        ax.set_xscale("log")
        ax.set_ylim(bottom=0.0)
        ax.set_title("Bay nhieu lay mau: MAD theo co mau va nguong Nigrini")
        ax.set_xlabel("So video trong nhom (thang log)")
        ax.set_ylabel("MAD chu so dau (ty le)")
        ax.grid(True, which="both", linestyle="--", alpha=0.3)
        ax.legend(frameon=False, fontsize=8.5, ncol=2)
        hinh.tight_layout()
        return hinh

    def _ve_nguong_nigrini(self, ax: Axes) -> None:
        """Ve hai duong ngang nguong Nigrini tu cau hinh len truc toa do."""
        nguong = list(self.phan_tich.nguong)
        if len(nguong) >= 2:
            ax.axhline(
                nguong[1],
                color="#E65100",
                linestyle="--",
                linewidth=1.3,
                label=f"Nigrini chap nhan ({nguong[1]:.3f})",
            )
        if len(nguong) >= 3:
            ax.axhline(
                nguong[2],
                color="#B71C1C",
                linestyle="-.",
                linewidth=1.3,
                label=f"Nigrini khong phu hop ({nguong[2]:.3f})",
            )

    def _ve_diem_nhom_h3(self, ax: Axes, bang: pd.DataFrame) -> None:
        """Ve cac diem nhom theo tung quoc gia cho bieu do h3."""
        if "quoc_gia" not in bang.columns:
            ax.scatter(
                bang["so_video"],
                bang["mad_dau"],
                color=self.BANG_MAU[0],
                s=42,
                alpha=0.85,
                label="Nhom",
            )
            return
        for nuoc in self._thu_tu_quoc_gia(bang["quoc_gia"].unique().tolist()):
            nhom = bang.loc[bang["quoc_gia"] == nuoc]
            ax.scatter(
                nhom["so_video"],
                nhom["mad_dau"],
                color=self._mau_quoc_gia(nuoc),
                s=45,
                alpha=0.88,
                label=nuoc,
            )

    def _tao_ma_tran_nhiet(
        self, bang: pd.DataFrame, theo: list[str]
    ) -> pd.DataFrame:
        """Xoay bang tong hop thanh ma tran ty so nhieu da sap thu tu hang va cot."""
        cot_x = theo[0]
        cot_y = theo[1] if len(theo) >= 2 else theo[0]
        ma_tran = bang.pivot(index=cot_y, columns=cot_x, values="ty_so_nhieu")
        if cot_x == "quoc_gia":
            ma_tran = ma_tran.reindex(columns=self._thu_tu_quoc_gia(ma_tran.columns))
        trung_binh = ma_tran.mean(axis=1, skipna=True)
        thu_tu_hang = sorted(
            ma_tran.index,
            key=lambda nhan: (-float(trung_binh.loc[nhan]), str(nhan)),
        )
        return ma_tran.loc[thu_tu_hang]

    def ve_ban_do_nhiet(self, bang: pd.DataFrame, theo: list[str]) -> Figure:
        """Ve ban do nhiet ty so nhieu theo danh muc va quoc gia.

        Tham so:
            bang: bang tong hop do lech theo nhom (b1).
            theo: hai cot nhom, vi du ['quoc_gia', 'danh_muc'].

        Tra ve:
            Doi tuong Figure chua bieu do h4.

        Ngoai le:
            (khong co)
        """
        ma_tran = self._tao_ma_tran_nhiet(bang, theo)
        mang = ma_tran.to_numpy(dtype=float)
        so_hang, so_cot = mang.shape

        hinh = Figure(figsize=(max(6.4, 1.45 * so_cot + 3.0), max(4.5, 0.45 * so_hang + 1.8)))
        ax = hinh.subplots()
        bang_mau = colormaps["YlOrRd"].copy()
        bang_mau.set_bad("#ECEFF1")
        anh = ax.imshow(
            mang, cmap=bang_mau, aspect="auto", vmin=0.0, vmax=self.VMAX_NHIET
        )
        thanh_mau = hinh.colorbar(anh, ax=ax)
        thanh_mau.set_label("Ty so nhieu (MAD / pv95, lan)")

        for hang in range(so_hang):
            for cot in range(so_cot):
                gia_tri = mang[hang, cot]
                if np.isnan(gia_tri):
                    ax.text(cot, hang, "-", ha="center", va="center", color="#607D8B")
                else:
                    mau_chu = "white" if gia_tri >= self.VMAX_NHIET * 0.6 else "#1A1A1A"
                    ax.text(
                        cot,
                        hang,
                        f"{gia_tri:.2f}",
                        ha="center",
                        va="center",
                        color=mau_chu,
                        fontsize=8.5,
                    )

        ax.set_xticks(range(so_cot))
        ax.set_xticklabels([str(c) for c in ma_tran.columns])
        ax.set_yticks(range(so_hang))
        ax.set_yticklabels([str(r) for r in ma_tran.index])
        ax.set_xlabel("Quoc gia (o '-' la nhom chua du so video toi thieu)")
        ax.set_ylabel("Danh muc")
        ax.set_title("Ban do nhiet ty so nhieu theo danh muc va quoc gia")
        hinh.tight_layout()
        return hinh

    def ve_dau_cuoi(
        self, bang_dau: pd.DataFrame, bang_cuoi: pd.DataFrame, theo: list[str]
    ) -> Figure:
        """Ve diem ty so nhieu ngay dau (truc x) va ngay cuoi (truc y).

        Tham so:
            bang_dau: bang tong hop ngay dau (b1).
            bang_cuoi: bang tong hop ngay cuoi (b2).
            theo: cac cot khoa nhom dung de ghep hai bang.

        Tra ve:
            Doi tuong Figure chua bieu do h5.

        Ngoai le:
            (khong co)
        """
        cot_ghep = [*theo, "ty_so_nhieu"]
        ghep = bang_dau[cot_ghep].merge(
            bang_cuoi[cot_ghep], on=theo, how="inner", suffixes=("_dau", "_cuoi")
        )
        rho = self.phan_tich.spearman(
            ghep["ty_so_nhieu_dau"], ghep["ty_so_nhieu_cuoi"]
        )

        hinh = Figure(figsize=(7.0, 5.6))
        ax = hinh.subplots()
        self._ve_diem_dau_cuoi(ax, ghep)

        if not ghep.empty:
            lon_nhat = float(
                max(ghep["ty_so_nhieu_dau"].max(), ghep["ty_so_nhieu_cuoi"].max())
            )
            gioi_han = max(1.2, lon_nhat * 1.08)
            ax.plot(
                [0.0, gioi_han],
                [0.0, gioi_han],
                color="#455A64",
                linestyle="--",
                linewidth=1.3,
                label="Duong y = x",
            )
            ax.set_xlim(0.0, gioi_han)
            ax.set_ylim(0.0, gioi_han)

        tieu_de = "Ty so nhieu ngay dau so voi ngay cuoi tren trending"
        if not np.isnan(rho):
            tieu_de = f"{tieu_de} (Spearman = {rho:.2f})"
        ax.set_title(tieu_de)
        ax.set_xlabel("Ty so nhieu ngay dau (lan)")
        ax.set_ylabel("Ty so nhieu ngay cuoi (lan)")
        ax.grid(True, linestyle="--", alpha=0.35)
        ax.legend(frameon=False)
        hinh.tight_layout()
        return hinh

    def _ve_diem_dau_cuoi(self, ax: Axes, ghep: pd.DataFrame) -> None:
        """Ve cac diem ngay dau - ngay cuoi theo tung quoc gia cho bieu do h5."""
        if "quoc_gia" not in ghep.columns:
            ax.scatter(
                ghep["ty_so_nhieu_dau"],
                ghep["ty_so_nhieu_cuoi"],
                color=self.BANG_MAU[0],
                s=45,
                alpha=0.85,
                label="Nhom",
            )
            return
        for nuoc in self._thu_tu_quoc_gia(ghep["quoc_gia"].unique().tolist()):
            nhom = ghep.loc[ghep["quoc_gia"] == nuoc]
            ax.scatter(
                nhom["ty_so_nhieu_dau"],
                nhom["ty_so_nhieu_cuoi"],
                color=self._mau_quoc_gia(nuoc),
                s=48,
                alpha=0.88,
                label=nuoc,
            )


def ve_bieu_do(df: pd.DataFrame, thu_muc_ra: str | Path) -> list[Path]:
    """Ve nam bieu do tu bang da lam sach va ghi vao thu_muc_ra.

    Tham so:
        df: bang du lieu da lam sach.
        thu_muc_ra: thu muc ghi tep PNG; chi ghi vao thu muc nay.

    Tra ve:
        Danh sach duong dan cac tep PNG da ghi.

    Ngoai le:
        DuLieuRongError: khi df rong hoac khong nhom nao du so video toi thieu.
        ThieuCotError: khi df thieu cot can de ve.
    """
    cau_hinh = CauHinh.tu_tep()
    phan_tich = PhanTichBenford(cau_hinh)
    mo_ta = MoTaTrending(phan_tich)
    bo_ve = BoVeBieuDo(phan_tich, mo_ta, int(cau_hinh["bieu_do.dpi"]))
    return bo_ve.ve_tat_ca(df, thu_muc_ra)