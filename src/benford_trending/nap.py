# -*- coding: utf-8 -*-
"""Nap du lieu: CSV trending va JSON danh muc cua tung nuoc, roi ghep theo khoa.

MTH10605 - Python cho Khoa hoc Du lieu.
"""

from __future__ import annotations

import json
import logging
import re
from pathlib import Path

import pandas as pd

from .cau_hinh import CauHinh
from .lop_co_so import KhongTimThayTepError, NguonDuLieu, ThieuCotError, kiem_tra_cot

_nhat_ky = logging.getLogger(__name__)
KHOA_GHEP = ["quoc_gia", "category_id"]


class NguonCsvTrending(NguonDuLieu):
    """Tep CSV danh sach trending hang ngay cua mot nuoc."""

    loai = "csv"

    def __init__(
        self,
        duong_dan: str | Path,
        quoc_gia: str,
        cot_bat_buoc: list[str],
        cot_bo: list[str],
        ma_hoa: str = "utf-8",
    ) -> None:
        super().__init__(duong_dan, quoc_gia)
        self.cot_bat_buoc = list(cot_bat_buoc)
        self.cot_bo = list(cot_bo)
        self.ma_hoa = ma_hoa

    def doc(self) -> pd.DataFrame:
        """Doc CSV, kiem tra cot bat buoc, bo cot van ban, them cot quoc_gia.

        Tham so:
            (khong co)

        Tra ve:
            Bang trending cua mot nuoc.

        Ngoai le:
            KhongTimThayTepError: khi tep CSV khong ton tai.
            ThieuCotError: khi CSV thieu mot cot bat buoc.
        """
        self._kiem_tra_ton_tai()
        bang = pd.read_csv(self.duong_dan, encoding=self.ma_hoa)
        kiem_tra_cot(bang, self.cot_bat_buoc, self.duong_dan.name)
        bang = bang.drop(columns=[c for c in self.cot_bo if c in bang.columns])
        bang.insert(0, "quoc_gia", self.quoc_gia)
        _nhat_ky.info("doc %s: %d dong, %d cot", self.duong_dan.name, len(bang), bang.shape[1])
        return bang


class NguonJsonDanhMuc(NguonDuLieu):
    """Tep JSON danh muc video cua mot nuoc (phan hoi videoCategories cua YouTube API)."""

    loai = "json"

    def doc(self) -> pd.DataFrame:
        """Lam phang items[] thanh bang (quoc_gia, category_id, danh_muc).

        Tham so:
            (khong co)

        Tra ve:
            Bang danh muc, category_id da ep sang so nguyen.

        Ngoai le:
            KhongTimThayTepError: khi tep JSON khong ton tai.
            ThieuCotError: khi JSON thieu items, id hoac snippet.title.
        """
        self._kiem_tra_ton_tai()
        goc = json.loads(self.duong_dan.read_text(encoding="utf-8"))
        hang = []
        try:
            for muc in goc["items"]:
                # JSON ghi id la chuoi, CSV ghi category_id la so: ep truoc khi ghep
                hang.append(
                    {
                        "quoc_gia": self.quoc_gia,
                        "category_id": int(muc["id"]),
                        "danh_muc": muc["snippet"]["title"],
                    }
                )
        except (KeyError, TypeError) as loi:
            raise ThieuCotError(f"{self.duong_dan.name}: thieu khoa {loi}") from loi
        bang = pd.DataFrame(hang, columns=["quoc_gia", "category_id", "danh_muc"])
        _nhat_ky.info("doc %s: %d danh muc", self.duong_dan.name, len(bang))
        return bang


class BoNapDuLieu:
    """Chua cac nguon CSV va JSON cua nhieu nuoc, nap tung nguon roi ghep thanh mot bang."""

    def __init__(
        self, nguon_csv: list[NguonCsvTrending], nguon_json: list[NguonJsonDanhMuc]
    ) -> None:
        self.nguon_csv = list(nguon_csv)
        self.nguon_json = list(nguon_json)

    @classmethod
    def tu_thu_muc(
        cls, thu_muc: str | Path, cau_hinh: CauHinh, chi_quoc_gia: list[str] | None = None
    ) -> BoNapDuLieu:
        """Tim cap tep CSV va JSON cua tung nuoc trong thu muc theo mau ten trong cau hinh.

        Tham so:
            thu_muc: thu muc chua du lieu tho, hoac mot tep CSV trending.
            cau_hinh: cau hinh chua mau ten tep va danh sach cot.
            chi_quoc_gia: chi lay cac nuoc nay; None thi lay moi nuoc tim thay.

        Tra ve:
            BoNapDuLieu chua mot NguonCsvTrending va mot NguonJsonDanhMuc cho moi nuoc.

        Ngoai le:
            KhongTimThayTepError: khi thu muc khong ton tai, khong co CSV nao, hoac thieu JSON.
        """
        thu_muc = Path(thu_muc)
        cac_csv = [thu_muc] if thu_muc.is_file() else sorted(thu_muc.glob("*.csv"))
        thu_muc = thu_muc.parent if thu_muc.is_file() else thu_muc
        if not thu_muc.is_dir():
            raise KhongTimThayTepError(f"khong tim thay thu muc du lieu {thu_muc.as_posix()}")
        mau = re.escape(str(cau_hinh["nguon.mau_tep_csv"])).replace(
            r"\{quoc_gia\}", "(?P<qg>[A-Z]{2})"
        )
        nguon_csv, nguon_json = [], []
        for tep in cac_csv:
            khop = re.fullmatch(mau, tep.name)
            if khop is None or (chi_quoc_gia is not None and khop["qg"] not in chi_quoc_gia):
                continue
            quoc_gia = khop["qg"]
            nguon_csv.append(
                NguonCsvTrending(
                    tep,
                    quoc_gia,
                    cau_hinh["nguon.cot_bat_buoc"],
                    cau_hinh["nguon.cot_bo"],
                    cau_hinh["nguon.ma_hoa"],
                )
            )
            tep_json = thu_muc / str(cau_hinh["nguon.mau_tep_json"]).format(quoc_gia=quoc_gia)
            nguon_json.append(NguonJsonDanhMuc(tep_json, quoc_gia))
        if not nguon_csv:
            raise KhongTimThayTepError(f"{thu_muc.as_posix()}: khong co tep CSV trending nao")
        bo_nap = cls(nguon_csv, nguon_json)
        return bo_nap

    def nap(self) -> pd.DataFrame:
        """Doc moi nguon, noi cac nuoc, ghep trai CSV voi JSON theo (quoc_gia, category_id).

        Tham so:
            (khong co)

        Tra ve:
            Bang ghep; ma danh muc khong co trong JSON giu NaN o cot danh_muc.

        Ngoai le:
            KhongTimThayTepError: khi mot tep nguon khong ton tai.
            ThieuCotError: khi mot tep thieu cot bat buoc.
        """
        trending = pd.concat([n.doc() for n in self.nguon_csv], ignore_index=True)
        danh_muc = pd.concat([n.doc() for n in self.nguon_json], ignore_index=True)
        bang = trending.merge(danh_muc, on=KHOA_GHEP, how="left", validate="many_to_one")
        khong_khop = bang.loc[bang["danh_muc"].isna(), KHOA_GHEP].value_counts()
        for (quoc_gia, ma), so_dong in khong_khop.items():
            _nhat_ky.warning("khoa khong khop: %s category_id=%s, %d dong", quoc_gia, ma, so_dong)
        _nhat_ky.info(
            "ghep %d nguon: %d dong vao, %d dong ra, %d dong khong khop danh muc",
            len(self),
            len(trending),
            len(bang),
            int(khong_khop.sum()),
        )
        return bang

    def mo_ta_nguon(self) -> list[dict[str, str]]:
        """Mo ta moi nguon cho muc nguon_du_lieu cua tom_tat.json.

        Tham so:
            (khong co)

        Tra ve:
            Danh sach tu dien ten, loai, duong_dan.

        Ngoai le:
            (khong co)
        """
        mo_ta = [n.mo_ta() for n in self]
        return mo_ta

    def __len__(self) -> int:
        """So nguon (CSV cong JSON) dang chua."""
        so_nguon = len(self.nguon_csv) + len(self.nguon_json)
        return so_nguon

    def __iter__(self):
        """Duyet lan luot nguon CSV roi nguon JSON."""
        cac_nguon = iter(self.nguon_csv + self.nguon_json)
        return cac_nguon

    def __repr__(self) -> str:
        """Vi du BoNapDuLieu(4 csv, 4 json)."""
        chuoi = f"BoNapDuLieu({len(self.nguon_csv)} csv, {len(self.nguon_json)} json)"
        return chuoi


def nap_du_lieu(duong_dan: str | Path) -> pd.DataFrame:
    """Nap va ghep moi nguon trending trong mot thu muc.

    Tham so:
        duong_dan: thu muc chua cap tep {QG}videos.csv va {QG}_category_id.json,
            hoac mot tep CSV trending.

    Tra ve:
        Bang ghep CSV voi danh muc; chua lam sach.

    Ngoai le:
        KhongTimThayTepError: khi thu muc hoac tep nguon khong ton tai.
        ThieuCotError: khi mot tep thieu cot bat buoc.
    """
    bo_nap = BoNapDuLieu.tu_thu_muc(duong_dan, CauHinh.tu_tep())
    return bo_nap.nap()
