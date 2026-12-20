# -*- coding: utf-8 -*-
"""Diem vao duy nhat: python chay.py --giai-doan <nap|lam-sach|phan-tich|bieu-do|tat-ca>.

MTH10605 - Python cho Khoa hoc Du lieu.
"""

from __future__ import annotations

import argparse
import json
import logging
import platform
import sys
import time
from pathlib import Path

import pandas as pd

GOC = Path(__file__).resolve().parent
sys.path.insert(0, str(GOC / "src"))  # goi nam trong src/, khong cai bang pip

from benford_trending.bieu_do import BoVeBieuDo  # noqa: E402
from benford_trending.cau_hinh import CauHinh  # noqa: E402
from benford_trending.lam_sach import BoLamSach, ThongKeLamSach  # noqa: E402
from benford_trending.lop_co_so import KhongTimThayTepError, LoiDoAn  # noqa: E402
from benford_trending.nap import BoNapDuLieu  # noqa: E402
from benford_trending.phan_tich import MoTaTrending, PhanTichBenford  # noqa: E402

GIAI_DOAN = ["nap", "lam-sach", "phan-tich", "bieu-do"]
_nhat_ky = logging.getLogger("chay")


class ChuongTrinh:
    """Chay tung giai doan theo cau hinh, ghi ket qua trung gian va tom_tat.json."""

    def __init__(self, cau_hinh: CauHinh) -> None:
        self.cau_hinh = cau_hinh
        self.bat_dau = time.perf_counter()
        self.phan_tich = PhanTichBenford(cau_hinh)
        self.mo_ta = MoTaTrending(self.phan_tich)

    def chay(self, giai_doan: str) -> None:
        """Chay mot giai doan, hoac ca bon theo thu tu khi giai_doan la 'tat-ca'.

        Tham so:
            giai_doan: mot trong GIAI_DOAN hoac 'tat-ca'.

        Tra ve:
            None.

        Ngoai le:
            LoiDoAn: loi du lieu hoac cau hinh trong mot giai doan.
        """
        cac_buoc = GIAI_DOAN if giai_doan == "tat-ca" else [giai_doan]
        for buoc in cac_buoc:
            _nhat_ky.info("bat dau giai doan %s", buoc)
            getattr(self, "giai_doan_" + buoc.replace("-", "_"))()
            print(f"[xong] {buoc}")

    def _doc_bang(self, khoa: str, giai_doan_truoc: str) -> pd.DataFrame:
        """Doc bang pickle trung gian; chua co thi bao can chay giai doan truoc."""
        tep = self.cau_hinh.duong_dan(khoa)
        if not tep.is_file():
            raise KhongTimThayTepError(
                f"chua co {self.cau_hinh.tuong_doi(tep)}: chay --giai-doan {giai_doan_truoc} truoc"
            )
        bang = pd.read_pickle(tep)
        return bang

    def _doc_json(self, khoa: str, giai_doan_truoc: str) -> dict:
        """Doc tep JSON trung gian; chua co thi bao can chay giai doan truoc."""
        tep = self.cau_hinh.duong_dan(khoa)
        if not tep.is_file():
            raise KhongTimThayTepError(
                f"chua co {self.cau_hinh.tuong_doi(tep)}: chay --giai-doan {giai_doan_truoc} truoc"
            )
        du_lieu = json.loads(tep.read_text(encoding="utf-8"))
        return du_lieu

    def _ghi_json(self, khoa: str, du_lieu: dict) -> None:
        """Ghi tu dien ra tep JSON UTF-8 tai duong dan cua khoa."""
        tep = self.cau_hinh.duong_dan(khoa)
        tep.parent.mkdir(parents=True, exist_ok=True)
        tep.write_text(json.dumps(du_lieu, ensure_ascii=False, indent=2), encoding="utf-8")

    def giai_doan_nap(self) -> None:
        """Nap cac nguon trong data/raw, ghep va luu vao data/interim.

        Tham so:
            (khong co)

        Tra ve:
            None.

        Ngoai le:
            KhongTimThayTepError: khi thieu thu muc hoac tep nguon.
            ThieuCotError: khi mot tep nguon thieu cot hoac khoa bat buoc.
        """
        bo_nap = BoNapDuLieu.tu_thu_muc(
            self.cau_hinh.duong_dan("raw"), self.cau_hinh, self.cau_hinh.quoc_gia
        )
        bang = bo_nap.nap()
        tep = self.cau_hinh.duong_dan("bang_ghep")
        tep.parent.mkdir(parents=True, exist_ok=True)
        bang.to_pickle(tep)
        _nhat_ky.info(
            "nap: %r, %d dong ra, ghi %s", bo_nap, len(bang), self.cau_hinh.tuong_doi(tep)
        )

    def giai_doan_lam_sach(self) -> None:
        """Lam sach bang ghep, luu bang sach vao data/processed va thong ke vao data/interim.

        Tham so:
            (khong co)

        Tra ve:
            None.

        Ngoai le:
            KhongTimThayTepError: khi chua chay giai doan nap.
            ThieuCotError: khi bang ghep thieu cot can de lam sach.
            DuLieuRongError: khi bang ghep rong hoac khong con dong hop le.
        """
        truoc = self._doc_bang("bang_ghep", "nap")
        sau = BoLamSach(self.cau_hinh).lam_sach(truoc)
        tep = self.cau_hinh.duong_dan("bang_sach")
        tep.parent.mkdir(parents=True, exist_ok=True)
        sau.to_pickle(tep)
        thong_ke = ThongKeLamSach(truoc, sau, self.cau_hinh)
        self._ghi_json(
            "thong_ke_lam_sach",
            {
                "so_dong_tho": len(truoc),
                "so_dong_sach": len(sau),
                "thong_ke_lam_sach": thong_ke.thanh_tu_dien(),
            },
        )
        _nhat_ky.info(
            "lam sach: %d dong vao, %d dong ra, %d dong bi loai; %r",
            len(truoc),
            len(sau),
            len(truoc) - len(sau),
            thong_ke,
        )

    def giai_doan_phan_tich(self) -> None:
        """Tinh nam bang ket qua, cac con so tra loi cau hoi, roi ghi tom_tat.json.

        Tham so:
            (khong co)

        Tra ve:
            None.

        Ngoai le:
            KhongTimThayTepError: khi chua chay giai doan lam-sach.
            ThieuCotError: khi bang sach thieu cot can de phan tich.
            DuLieuRongError: khi bang sach rong hoac khong nhom nao du so video.
        """
        sach = self._doc_bang("bang_sach", "lam-sach")
        theo = list(self.cau_hinh["phan_tich.nhom_theo"])
        cac_bang = {
            "b1_do_lech_theo_nhom_ngay_dau.csv": self.phan_tich.tong_hop(sach, theo, "dau"),
            "b2_do_lech_theo_nhom_ngay_cuoi.csv": self.phan_tich.tong_hop(sach, theo, "cuoi"),
            "b3_muc_nhieu_theo_co_mau.csv": self.phan_tich.bang_nhieu_nen(
                self.cau_hinh["phan_tich.cac_n_bang_nhieu"]
            ),
            "b4_cau_truc_quoc_gia.csv": self.mo_ta.cau_truc_quoc_gia(sach),
            "b5_chu_so_1_theo_thang.csv": self.mo_ta.chu_so_1_theo_thang(sach).reset_index(),
        }
        thu_muc = self.cau_hinh.duong_dan("bang")
        thu_muc.mkdir(parents=True, exist_ok=True)
        for ten, bang in cac_bang.items():
            bang.round(6).to_csv(thu_muc / ten, index=False, encoding="utf-8")
            _nhat_ky.info("ghi bang %s: %d dong", ten, len(bang))
        self._ghi_json("ket_qua_phan_tich", self.phan_tich.tra_loi(sach))
        self.ghi_tom_tat()

    def giai_doan_bieu_do(self) -> None:
        """Ve nam bieu do vao ket_qua/hinh roi cap nhat tom_tat.json.

        Tham so:
            (khong co)

        Tra ve:
            None.

        Ngoai le:
            KhongTimThayTepError: khi chua chay giai doan lam-sach hoac phan-tich.
            ThieuCotError: khi bang sach thieu cot can de ve.
            DuLieuRongError: khi bang sach rong.
        """
        sach = self._doc_bang("bang_sach", "lam-sach")
        bo_ve = BoVeBieuDo(self.phan_tich, self.mo_ta, int(self.cau_hinh["bieu_do.dpi"]))
        cac_hinh = bo_ve.ve_tat_ca(sach, self.cau_hinh.duong_dan("hinh"))
        _nhat_ky.info("bieu do: %d hinh", len(cac_hinh))
        self.ghi_tom_tat()

    def ghi_tom_tat(self) -> None:
        """Ghep so lieu cua cac giai doan da chay thanh ket_qua/tom_tat.json dung khuon de bai.

        Tham so:
            (khong co)

        Tra ve:
            None.

        Ngoai le:
            KhongTimThayTepError: khi chua chay giai doan lam-sach hoac phan-tich.
        """
        ch = self.cau_hinh
        lam_sach = self._doc_json("thong_ke_lam_sach", "lam-sach")
        bo_nap = BoNapDuLieu.tu_thu_muc(ch.duong_dan("raw"), ch, ch.quoc_gia)
        nguon = [{**m, "duong_dan": ch.tuong_doi(m["duong_dan"])} for m in bo_nap.mo_ta_nguon()]
        tom_tat = {
            "nhom": str(ch["nhom"]),
            "thanh_vien": list(ch["thanh_vien"]),
            "cau_hoi": ch["cau_hoi"],
            "nguon_du_lieu": nguon,
            "so_dong_tho": lam_sach["so_dong_tho"],
            "so_dong_sach": lam_sach["so_dong_sach"],
            "thong_ke_lam_sach": lam_sach["thong_ke_lam_sach"],
            "ket_qua": self._doc_json("ket_qua_phan_tich", "phan-tich"),
            "hinh": [ch.tuong_doi(p) for p in sorted(ch.duong_dan("hinh").glob("*.png"))],
            "bang": [ch.tuong_doi(p) for p in sorted(ch.duong_dan("bang").glob("*.csv"))],
            "seed": ch.seed,
            "phien_ban_python": platform.python_version(),
            "thoi_gian_chay_giay": round(time.perf_counter() - self.bat_dau, 1),
        }
        self._ghi_json("tom_tat", tom_tat)


def tao_bo_doc_tham_so() -> argparse.ArgumentParser:
    """Bo doc tham so dong lenh: --giai-doan va --cau-hinh.

    Tham so:
        (khong co)

    Tra ve:
        ArgumentParser da khai bao hai tham so.

    Ngoai le:
        (khong co)
    """
    bo_doc = argparse.ArgumentParser(description="Dau van tay Benford tren YouTube Trending")
    bo_doc.add_argument(
        "--giai-doan", required=True, choices=GIAI_DOAN + ["tat-ca"], help="giai doan can chay"
    )
    bo_doc.add_argument("--cau-hinh", default=str(GOC / "cau_hinh.yaml"), help="tep cau hinh YAML")
    return bo_doc


def cai_nhat_ky(tep: Path) -> None:
    """Ghi nhat ky lan chay nay vao tep (ghi de lan truoc), muc INFO.

    Tham so:
        tep: duong dan tep nhat ky.

    Tra ve:
        None.

    Ngoai le:
        OSError: khi khong tao hoac khong ghi duoc tep.
    """
    tep.parent.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        filename=tep,
        filemode="w",
        encoding="utf-8",
        level=logging.INFO,
        force=True,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )


def main(argv: list[str] | None = None) -> int:
    """Doc tham so, chay giai doan; loi thi in mot dong va tra ma khac 0.

    Tham so:
        argv: danh sach tham so; None thi lay tu dong lenh.

    Tra ve:
        Ma thoat: 0 khi thanh cong, 1 khi co loi.

    Ngoai le:
        SystemExit: khi tham so dong lenh sai (argparse thoat ma 2).
    """
    tham_so = tao_bo_doc_tham_so().parse_args(argv)  # gia tri sai: argparse thoat ma 2
    try:
        cau_hinh = CauHinh.tu_tep(tham_so.cau_hinh)
        cai_nhat_ky(cau_hinh.duong_dan("nhat_ky"))
        ChuongTrinh(cau_hinh).chay(tham_so.giai_doan)
    except LoiDoAn as loi:
        _nhat_ky.error("dung vi loi: %s", loi)
        print(f"[loi] {loi}", file=sys.stderr)
        return 1
    except Exception as loi:  # loi ngoai du kien: truy vet chi vao nhat ky, khong ra man hinh
        _nhat_ky.exception("loi ngoai du kien")
        print(
            f"[loi] {type(loi).__name__}: {loi} (chi tiet trong ket_qua/nhat_ky.log)",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
