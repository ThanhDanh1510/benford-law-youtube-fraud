# -*- coding: utf-8 -*-
"""Doc cau_hinh.yaml, kiem tra gia tri va tra tham so qua thuoc tinh.

MTH10605 - Python cho Khoa hoc Du lieu.
"""

from __future__ import annotations

from pathlib import Path

import yaml

from .lop_co_so import CauHinhError, KhongTimThayTepError


class CauHinh:
    """Toan bo tham so cua mot lan chay, doc tu mot tep YAML va da kiem tra."""

    KHOA_BAT_BUOC = ("seed", "duong_dan", "nguon", "lam_sach", "phan_tich", "bieu_do")

    def __init__(self, du_lieu: dict, goc: str | Path) -> None:
        self._du_lieu = du_lieu
        self.goc = Path(goc)
        self._kiem_tra()

    @classmethod
    def tu_tep(cls, duong_dan: str | Path | None = None) -> CauHinh:
        """Doc tep YAML va tao CauHinh; goc la thu muc chua tep.

        Tham so:
            duong_dan: tep YAML; None thi dung cau_hinh.yaml o goc kho.

        Tra ve:
            Doi tuong CauHinh da kiem tra.

        Ngoai le:
            KhongTimThayTepError: khi tep khong ton tai.
            CauHinhError: khi tep khong phai YAML dang tu dien hoac thieu khoa.
        """
        if duong_dan is None:
            tep = cls.tep_mac_dinh()
        else:
            tep = Path(duong_dan)

        if not tep.is_file():
            raise KhongTimThayTepError(f"{tep.as_posix()}: tep khong ton tai")

        thu_muc_goc = tep.resolve().parent
        try:
            with tep.open("r", encoding="utf-8") as f:
                du_lieu = yaml.safe_load(f)
        except yaml.YAMLError as e:
            raise CauHinhError(f"{tep.as_posix()}: tep YAML khong hop le: {e}")

        if not isinstance(du_lieu, dict):
            raise CauHinhError(f"{tep.name}: noi dung phai la tu dien YAML")

        cau_hinh = cls(du_lieu, thu_muc_goc)
        return cau_hinh

    @staticmethod
    def tep_mac_dinh() -> Path:
        """cau_hinh.yaml o goc kho (hai cap tren thu muc src/benford_trending).

        Tham so:
            (khong co)

        Tra ve:
            Path toi cau_hinh.yaml, khong kiem tra tep co ton tai.

        Ngoai le:
            (khong co)
        """
        tep = Path(__file__).resolve().parents[2] / "cau_hinh.yaml"
        return tep

    def _kiem_tra(self) -> None:
        """Bao CauHinhError neu thieu khoa hoac gia tri nam ngoai mien cho phep."""
        thieu = [k for k in self.KHOA_BAT_BUOC if k not in self._du_lieu]
        if thieu:
            raise CauHinhError(f"cau_hinh.yaml: thieu khoa {', '.join(thieu)}")
        if not isinstance(self.seed, int):
            raise CauHinhError(f"seed {self.seed} khong co kieu du lieu hop le (so nguyen int)")
        if not (isinstance(self.so_video_toi_thieu, int) and self.so_video_toi_thieu > 0):
            raise CauHinhError("so video toi thieu khong hop le theo quy tac du an")
        if not 0 < self["phan_tich.phan_vi_nhieu"] < 1:
            raise CauHinhError(
                f"gia tri phan vi nhieu o muc {self['phan_tich.phan_vi_nhieu']} "
                "khong nam trong (0,1)"
            )
        if self["bieu_do.dpi"] < 150:
            raise CauHinhError(
                f"chi so dpi khong dat o muc {self['bieu_do.dpi']} trong khi yeu cau la 150"
            )

    def __getitem__(self, khoa: str) -> object:
        """Lay gia tri theo khoa long nhau viet bang dau cham, vi du 'phan_tich.seed'.

        Tham so:
            khoa: chuoi cac khoa noi bang dau cham.

        Tra ve:
            Gia tri tai khoa do.

        Ngoai le:
            CauHinhError: khi mot khoa trong chuoi khong ton tai.
        """
        cac_khoa = khoa.split(".")
        gia_tri = self._du_lieu

        for khoa_con in cac_khoa:
            if not isinstance(gia_tri, dict) or khoa_con not in gia_tri:
                raise CauHinhError(f"{self.goc.as_posix()}: khoa {khoa} khong ton tai")
            gia_tri = gia_tri[khoa_con]

        return gia_tri

    def duong_dan(self, khoa: str) -> Path:
        """Duong dan trong muc duong_dan, noi vao thu muc goc kho.

        Tham so:
            khoa: ten khoa trong muc duong_dan, vi du 'raw' hoac 'tom_tat'.

        Tra ve:
            Path tinh tu goc kho.

        Ngoai le:
            CauHinhError: khi khoa khong co trong muc duong_dan.
        """
        if khoa not in self._du_lieu["duong_dan"]:
            raise CauHinhError(f"{self.goc.as_posix()}: khoa {khoa} khong co trong muc duong_dan")
        duong = self.goc / str(self[f"duong_dan.{khoa}"])
        return duong

    def tuong_doi(self, duong: str | Path) -> str:
        """Duong dan tuong doi tu goc kho, dang chuoi co dau '/'.

        Tham so:
            duong: duong dan nam trong kho.

        Tra ve:
            Chuoi duong dan tuong doi.

        Ngoai le:
            (khong co)
        """
        chuoi = Path(duong).resolve().relative_to(self.goc.resolve()).as_posix()
        return chuoi

    @property
    def seed(self) -> int:
        """Seed dung cho moi buoc co yeu to ngau nhien.

        Tham so:
            (khong co)

        Tra ve:
            So nguyen seed trong cau hinh.

        Ngoai le:
            (khong co)
        """
        seed = self._du_lieu["seed"]
        return seed

    @property
    def quoc_gia(self) -> list[str]:
        """Lay nhom quoc gia can phan tich theo thu tu trong bieu do.

        Tham so:
            (khong co)

        Tra ve:
            Danh sach ma quoc gia, vi du ['US', 'CA', 'DE', 'FR'].

        Ngoai le:
            CauHinhError: khi cau hinh thieu khoa nguon.quoc_gia.
        """
        quoc_gia = list(self["nguon.quoc_gia"])
        return quoc_gia

    @property
    def so_video_toi_thieu(self) -> int:
        """Nhom co it video hon so nay khong vao bang xep hang.

        Tham so:
            (khong co)

        Tra ve:
            So video toi thieu cua mot nhom.

        Ngoai le:
            CauHinhError: khi cau hinh thieu khoa phan_tich.so_video_toi_thieu.
        """
        so_video = self["phan_tich.so_video_toi_thieu"]
        return so_video
