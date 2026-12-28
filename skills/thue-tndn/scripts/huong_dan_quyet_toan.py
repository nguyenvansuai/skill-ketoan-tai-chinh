#!/usr/bin/env python3
"""Lập file Word "Hướng dẫn điền tờ khai quyết toán thuế TNDN" (Mẫu 03/TNDN – Phụ lục I Thông tư 89/2026/TT-BTC, phương pháp doanh thu – chi phí).
Gọn, không thừa: (1) chỉ tiêu cần điền; (2) số phần mềm tự tính để đối chiếu; (3) khoản điều chỉnh vào chỉ tiêu nào; (4) hồ sơ kèm; (5) hạn và số tiền; (6) còn thiếu.

Dùng cho DN sản xuất, thương mại, dịch vụ thông thường. Có chuyển nhượng BĐS, giao dịch liên kết, ưu đãi đầu tư, thu nhập ở nước ngoài → DỪNG, chuyển người hành nghề.
dieu_chinh.csv: cùng định dạng với tinh_tndn.py (noi_dung,so_tien,loai[,chi_tieu]).

  python3 huong_dan_quyet_toan.py --loi-nhuan 850000000 --dieu-chinh dieu_chinh.csv --doanh-thu-can-cu 6.5e9 --doanh-thu-nam-nay 8.2e9 \\
      --da-tam-nop 90000000 --ngoai-le khong --ten "Công ty..." --mst 0319876543 --ra huong-dan-quyet-toan-tndn-2026.docx
"""
import argparse
import datetime as dt
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tinh_tndn import d, doc_dieu_chinh, quyet_toan, so  # noqa: E402

TEN = {
    "A1": "Tổng lợi nhuận kế toán trước thuế TNDN", "B1": "Điều chỉnh tăng lợi nhuận (cộng B2 đến B7)",
    "B2": "Các khoản điều chỉnh tăng doanh thu", "B3": "Chi phí của phần doanh thu điều chỉnh giảm",
    "B4": "Các khoản chi không được trừ khi xác định thu nhập chịu thuế", "B5": "Thuế thu nhập đã nộp ở nước ngoài",
    "B6": "Điều chỉnh tăng do giao dịch liên kết", "B7": "Các khoản điều chỉnh tăng khác", "B8": "Điều chỉnh giảm lợi nhuận (cộng B9 đến B12)",
    "B9": "Giảm trừ doanh thu đã tính thuế năm trước", "B10": "Chi phí của phần doanh thu điều chỉnh tăng",
    "B11": "Lãi vay kỳ trước được chuyển (giao dịch liên kết)", "B12": "Các khoản điều chỉnh giảm khác",
    "B13": "Tổng thu nhập chịu thuế (A1 + B1 − B8)", "B14": "Thu nhập chịu thuế từ sản xuất kinh doanh", "C1": "Thu nhập chịu thuế (= B14)",
    "C2": "Thu nhập miễn thuế", "C3": "Chuyển lỗ (C3a + C3b)", "C3a": "Lỗ sản xuất kinh doanh được chuyển trong kỳ",
    "C4": "Thu nhập tính thuế (C1 − C2 − C3)", "C6": "Thu nhập tính thuế sau khi trích quỹ KHCN", "C7": "Thu nhập tính thuế theo thuế suất phổ thông",
    "C7a": "Thuế suất phổ thông (%)", "C8": "Thu nhập tính theo thuế suất không ưu đãi khác", "C8a": "Thuế suất không ưu đãi khác (%)",
    "C9": "Thuế TNDN tính theo thuế suất không ưu đãi", "C15": "Thuế TNDN được miễn, giảm theo từng thời kỳ (giảm 30%)",
    "C17": "Thuế TNDN phải nộp của hoạt động sản xuất kinh doanh", "E": "Số thuế TNDN phải nộp quyết toán trong kỳ", "E1": "Thuế TNDN của sản xuất kinh doanh (= C17)",
    "G1": "Thuế nộp thừa kỳ trước chuyển sang", "G2": "Thuế TNDN đã tạm nộp trong năm", "G": "Số thuế đã tạm nộp",
    "I": "Số thuế còn phải nộp (âm là nộp thừa)", "I1": "Còn phải nộp của sản xuất kinh doanh (E1 − G1 − G2)"}
THU_TU = ["A1", "B1", "B2", "B3", "B4", "B5", "B6", "B7", "B8", "B9", "B10", "B11", "B12", "B13", "B14", "C1", "C2", "C3", "C3a", "C4", "C6", "C7",
          "C7a", "C9", "C15", "C17", "E", "E1", "G", "G1", "G2", "I", "I1"]
NHAP = ["A1", "B2", "B3", "B4", "B5", "B6", "B7", "B9", "B10", "B11", "B12", "C2", "C3a", "C7", "C7a", "C15", "G1", "G2"]
DOI_CHIEU = ["B13", "C4", "C9", "C17", "E", "I"]  # phần mềm tự tính, người khai so lại
TU_NHAP = {"A1": "Báo cáo kết quả kinh doanh (B02-DNN mã 50)", "C3a": "Phụ lục chuyển lỗ 03-2/TNDN", "C7": "Bằng [C6]", "C7a": "Theo doanh thu năm trước",
           "C15": "30% × C9 (NĐ 398/2026)", "G1": "Quyết toán năm trước", "G2": "Giấy nộp tiền các quý, tính đến ngày nộp hồ sơ"}
LUON_HIEN = {"A1", "C7a", "G2"}


def han_quyet_toan(nam):
    """(hạn quyết toán, hạn tạm nộp quý 4) của năm tài chính dương lịch; trùng thứ Bảy, Chủ nhật thì lùi. Tết: xem lich-thue-dn."""
    kq = []
    for x in (dt.date(nam + 1, 3, 31), dt.date(nam + 1, 1, 31)):
        while x.weekday() >= 5:
            x += dt.timedelta(days=1)
        kq.append(x)
    return kq


def chi_tieu(kq, tang, giam, thua_truoc=0.0):
    ct = {k: 0.0 for k in THU_TU}
    ct["A1"] = kq["loi_nhuan_ke_toan"]
    for x in tang + giam:
        ct[x[2]] += x[1]
    ct["B1"], ct["B8"] = kq["dieu_chinh_tang"], kq["dieu_chinh_giam"]
    ct["B13"] = ct["B14"] = ct["C1"] = kq["thu_nhap_chiu_thue"]
    ct["C2"], ct["C3"] = kq["thu_nhap_mien"], kq["lo_ket_chuyen_dung"]
    if kq["mien_1ty"]:  # NĐ 141/2026 xếp là thu nhập miễn thuế (khoản 15 Điều 4 NĐ 320/2025)
        ct["C2"] += kq["thu_nhap_tinh_thue"]
    ct["C3a"] = ct["C3"]
    ct["C4"] = ct["C6"] = ct["C7"] = 0.0 if kq["mien_1ty"] else kq["thu_nhap_tinh_thue"]
    ct["C7a"] = f"{kq['thue_suat'] * 100:g}%"
    ct["C9"] = 0.0 if kq["mien_1ty"] else kq["thue_truoc_giam"]
    ct["C15"], ct["C17"] = kq["giam_nq43"], kq["thue_phai_nop"]
    ct["E"] = ct["E1"] = ct["C17"]
    ct["G1"], ct["G2"] = thua_truoc, kq["da_tam_nop"]
    ct["G"] = ct["G1"] + ct["G2"]
    ct["I"] = ct["I1"] = ct["E"] - ct["G"]
    return ct


def lap_file(ra, kq, ct, tang, giam, lo, nam, ten="", mst="", thieu=()):
    from docx import Document
    from docx.shared import Cm, Pt
    doc = Document()
    for c in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(doc.sections[0], c, Cm(1.8))
    doc.styles["Normal"].font.name, doc.styles["Normal"].font.size = "Times New Roman", Pt(11)
    doc.styles["Normal"].paragraph_format.space_after = Pt(4)

    def dam(text, co=None):
        r = doc.add_paragraph().add_run(text)
        r.bold = True
        if co:
            r.font.size = Pt(co)

    def bang(tieu_de, hang, rong):
        t = doc.add_table(rows=1, cols=len(tieu_de))
        t.style, t.autofit = "Table Grid", False
        for c, v in zip(t.rows[0].cells, tieu_de):
            c.text = v
            c.paragraphs[0].runs[0].bold = True
        for row in hang:
            for c, v in zip(t.add_row().cells, row):
                c.text = str(v)
        for col, w in zip(t.columns, rong):
            col.width = Cm(w)
        for row in t.rows:
            for c, w in zip(row.cells, rong):
                c.width = Cm(w)

    dam(f"HƯỚNG DẪN ĐIỀN TỜ KHAI QUYẾT TOÁN THUẾ TNDN NĂM {nam}", 15)
    doc.add_paragraph(" – ".join(x for x in [ten, f"MST {mst}" if mst else "", "Mẫu 03/TNDN (Thông tư 89/2026/TT-BTC)"] if x))
    dam("1. Chỉ tiêu cần điền")
    ds = []
    for k in NHAP:
        v = ct[k]
        if v in (0, 0.0) and k not in LUON_HIEN:
            continue
        nguon = TU_NHAP.get(k) or ("Cộng các khoản ở mục 3" if k[0] == "B" else
                                   "Doanh thu năm trước ≤ 1 tỷ, miễn theo NĐ 141/2026" if kq["mien_1ty"] else "Hồ sơ thu nhập được miễn")
        ds.append([f"[{k}]", TEN[k], v if isinstance(v, str) else d(v), nguon])
    bang(["Chỉ tiêu", "Nội dung", "Số điền", "Lấy từ đâu"], ds, [1.6, 7.4, 3.0, 5.4])
    dam("2. Số phần mềm tự tính – phải khớp")
    bang(["Chỉ tiêu", "Nội dung", "Số đúng"], [[f"[{k}]", TEN[k], d(ct[k])] for k in DOI_CHIEU], [1.6, 11.4, 4.4])
    if tang or giam or lo:
            dam("3. Các khoản điều chỉnh")
        bang(["Khoản", "Số tiền", "Vào chỉ tiêu"], [[x[0], d(x[1]), f"[{x[2]}] {'tăng' if x in tang else 'giảm' if x in giam else 'chuyển lỗ'}"]
                                                  for x in tang + giam + lo], [10.4, 3.4, 3.6])
        if kq["lo_con_chuyen_tiep"]:
            doc.add_paragraph(f"Lỗ còn chuyển sang năm sau: {d(kq['lo_con_chuyen_tiep'])}.")
    dam("4. Hồ sơ nộp cùng tờ khai")
    kem = ["Phụ lục kết quả hoạt động kinh doanh (03-1A/TNDN với DN sản xuất, thương mại, dịch vụ) [cần kiểm tra tên mẫu khi mở tờ khai]"]
    if ct["C3"]:
        kem.append("Phụ lục chuyển lỗ 03-2/TNDN")
    kem.append(f"Báo cáo tài chính năm {nam}")
    for x in kem:
        doc.add_paragraph(x, style="List Bullet")
    han, han_q4 = han_quyet_toan(nam)
    con = ct["I"]
    dam(f"5. Hạn nộp tờ khai, BCTC và tiền: {han:%d/%m/%Y}" + (f" – nộp thêm {d(con)} đồng." if con > 0 else f" – nộp thừa {d(-con)} đồng, bù trừ kỳ sau hoặc đề nghị hoàn."
                                                            if con < 0 else " – không phải nộp thêm."))
    if kq["thieu_80"]:
        doc.add_paragraph(f"Đã tạm nộp {d(kq['da_tam_nop'])}, thấp hơn 80% số quyết toán ({d(kq['toi_thieu_80'])}). Nộp thêm ít nhất {d(kq['thieu_80'])} "
                          f"chậm nhất {han_q4:%d/%m/%Y} (hạn tạm nộp quý 4) để không bị tính tiền chậm nộp 0,03%/ngày.")
    if thieu:
            dam("6. Còn thiếu – phải có trước khi nộp")
        for x in thieu:
            doc.add_paragraph(x, style="List Bullet")
    doc.save(ra)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--loi-nhuan", type=so)
    ap.add_argument("--dieu-chinh")
    ap.add_argument("--doanh-thu-can-cu", type=so, help="tổng doanh thu năm trước")
    ap.add_argument("--doanh-thu-nam-nay", type=so, help="tổng doanh thu năm quyết toán")
    ap.add_argument("--da-tam-nop", type=so, help="tổng đã tạm nộp cho năm quyết toán (nhập 0 nếu chưa nộp)")
    ap.add_argument("--thua-ky-truoc", type=so, default=0.0)
    ap.add_argument("--ngoai-le", choices=["co", "khong", "chua-ro"], default="chua-ro",
                    help="có công ty con/liên kết, ưu đãi đầu tư, chuyển nhượng BĐS, thu nhập nước ngoài không")
    ap.add_argument("--khong-giam-30", action="store_true")
    ap.add_argument("--nam", type=int, default=2026)
    ap.add_argument("--ten", default="")
    ap.add_argument("--mst", default="")
    ap.add_argument("--thieu", action="append", default=[], help="chứng từ, số liệu còn thiếu (lặp lại được)")
    ap.add_argument("--ra", default="huong-dan-quyet-toan-tndn.docx")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args(argv)
    if a.self_test:
        return self_test()
    thieu = [n for n, v in (("lợi nhuận kế toán trước thuế (--loi-nhuan)", a.loi_nhuan), ("tổng doanh thu năm trước (--doanh-thu-can-cu)", a.doanh_thu_can_cu),
                            ("tổng doanh thu năm quyết toán (--doanh-thu-nam-nay)", a.doanh_thu_nam_nay), ("số đã tạm nộp (--da-tam-nop)", a.da_tam_nop)) if v is None]
    if thieu:
        print("✗ CHƯA LẬP FILE – THIẾU: " + "; ".join(thieu) + ". Hỏi người dùng, không tự điền.")
        return 2
    try:
        tang, giam, mien, lo = doc_dieu_chinh(a.dieu_chinh)
        kq = quyet_toan(a.loi_nhuan, tang, giam, mien, lo, a.doanh_thu_can_cu, a.doanh_thu_nam_nay, a.da_tam_nop, a.ngoai_le, None, not a.khong_giam_30, a.nam)
    except ValueError as e:
        print("✗ " + str(e))
        return 2
    ct = chi_tieu(kq, tang, giam, a.thua_ky_truoc)
    lap_file(a.ra, kq, ct, tang, giam, lo, a.nam, a.ten, a.mst, a.thieu)
    for k in ("A1", "B1", "B8", "C4", "C7a", "C9", "C15", "C17", "G", "I"):
        print(f"[{k}] {ct[k] if isinstance(ct[k], str) else d(ct[k])}")
    for x in kq["co"]:
        print("! " + x)
    print(f"Đã ghi {a.ra}. Đối chiếu trên phần mềm khai thuế trước khi nộp.")
    return 0


def self_test():
    import tempfile
    from docx import Document
    with tempfile.TemporaryDirectory() as t:
        p, ra = Path(t) / "dc.csv", Path(t) / "a.docx"
        p.write_text("noi_dung,so_tien,loai,chi_tieu\nChi tiền mặt từ 5 triệu,12000000,tang,\nLương chủ công ty,180000000,tang,B4\n"
                     "Hoàn nhập dự phòng,2000000,giam,\nLỗ 2024,50000000,lo,\n", encoding="utf-8")
        cl = ["--loi-nhuan", "850000000", "--dieu-chinh", str(p), "--doanh-thu-can-cu", "6.5e9", "--doanh-thu-nam-nay", "8.2e9",
              "--da-tam-nop", "90000000", "--ra", str(ra)]
        assert main(cl) == 2 and not ra.exists()  # chưa xác nhận ngoại lệ → không lập
        assert main(cl + ["--ngoai-le", "khong", "--thieu", "Hợp đồng vay"]) == 0
        chu = " ".join(c.text for tb in Document(str(ra)).tables for r in tb.rows for c in r.cells)
        for x in ("192.000.000", "990.000.000", "168.300.000", "50.490.000", "117.810.000", "27.810.000", "17%"):
            assert x in chu, x
        doan = " ".join(x.text for x in Document(str(ra)).paragraphs)
        assert "31/03/2027" in doan and "01/02/2027" in doan and "4.248.000" in doan, doan
        assert main(["--loi-nhuan", "1e8", "--ngoai-le", "khong"]) == 2  # thiếu số liệu → dừng
        kq = quyet_toan(100e6, [], [], [], [], 0.9e9, 0.8e9, 0, "khong")
        ct = chi_tieu(kq, [], [])
        assert ct["C2"] == 100e6 and ct["C4"] == ct["E"] == ct["I"] == 0
    print("self-test OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
