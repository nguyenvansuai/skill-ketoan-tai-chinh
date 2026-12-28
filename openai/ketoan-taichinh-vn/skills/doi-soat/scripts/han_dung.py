#!/usr/bin/env python3
"""Hạn dùng của các con số thuế, lương, bảo hiểm trong bộ skill. Quá hạn thì công cụ BÁO, không lặng lẽ tính sai.

File gốc: shared/scripts/han_dung.py – build.py chép vào scripts/ của các skill cần dùng. Sửa ở file gốc.

  python3 han_dung.py                    (liệt kê toàn bộ hạn dùng, đánh dấu số đã quá hạn hôm nay)
  python3 han_dung.py --ngay 2027-07-01  (xem tại một ngày khác)
"""
import argparse
import datetime as dt
import sys

D = dt.date
# mã: (tên, dùng đúng từ, dùng đúng đến, việc phải làm khi quá hạn)
HAN_DUNG = {
    "gtgt_8": ("Giảm thuế GTGT 10% → 8%, giảm 20% tỷ lệ % (NQ 204/2025, NĐ 174/2025)", D(2025, 7, 1), D(2026, 12, 31),
               "từ 01/01/2027 trở lại 10% và tỷ lệ % đầy đủ (Công điện 44/CĐ-CT ngày 25/12/2026)"),
    "gia_han_2026": ("Gia hạn nộp thuế 2026 (NĐ 245/2026)", D(2026, 6, 27), D(2026, 12, 30),
                     "đã hết; chưa có văn bản gia hạn cho năm 2027 tại 28/12/2026"),
    "giam_30": ("Giảm 30% thuế TNDN, TNCN kinh doanh khi doanh thu năm ≤10 tỷ (NQ 43/2026, NĐ 398/2026)", D(2026, 1, 1), D(2027, 12, 31),
                "chỉ áp dụng kỳ tính thuế 2026 và 2027"),
    "tndn": ("Thuế suất TNDN 15%/17%/20% (Luật 67/2025)", D(2025, 10, 1), D(2027, 12, 31), "kiểm tra luật sửa đổi trước khi dùng"),
    "tncn": ("Biểu TNCN 5 bậc, giảm trừ 15,5 triệu và 6,2 triệu (Luật 109/2025)", D(2026, 1, 1), D(2027, 12, 31),
             "kiểm tra mức giảm trừ mới trước khi dùng"),
    "luong_toi_thieu": ("Lương tối thiểu vùng 2026 (NĐ 293/2025) và 2027 (NĐ 399/2026)", D(2026, 1, 1), D(2027, 12, 31),
                        "nhập --luong-toi-thieu theo nghị định mới"),
    "luong_co_so": ("Lương cơ sở 2.530.000 → trần BHXH, BHYT 50,6 triệu (NĐ 161/2026)", D(2026, 1, 1), D(2027, 6, 30),
                    "lương cơ sở hay đổi từ 01/7 hằng năm – kiểm tra nghị định mới"),
    "bhyt": ("Tỷ lệ đóng BHYT 4,5% (DN 3%, NLĐ 1,5%)", D(2025, 7, 1), D(2027, 6, 30),
             "có dự thảo tăng lên 5,1% từ 01/7/2027 – kiểm tra văn bản chính thức"),
    "khau_hao": ("Khung khấu hao TT 45/2013, mức dự phòng TT 48/2019", D(2013, 6, 10), D(2026, 12, 31),
                 "thông tư thay thế còn là dự thảo tại 28/12/2026 – kiểm tra trước khi trích cho năm 2027"),
}


def qua_han(ngay, *ma):
    """Trả danh sách cảnh báo cho các mã đã quá hạn (hoặc chưa có hiệu lực) tại `ngay`."""
    ds = []
    for m in ma:
        ten, tu, den, viec = HAN_DUNG[m]
        if ngay > den:
            ds.append(f"QUÁ HẠN DÙNG từ {den + dt.timedelta(days=1):%d/%m/%Y} – {ten}: {viec}.")
        elif ngay < tu:
            ds.append(f"CHƯA ÁP DỤNG trước {tu:%d/%m/%Y} – {ten}: dùng quy định cũ của kỳ đó.")
    return ds


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ngay", type=dt.date.fromisoformat, default=dt.date.today())
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args(argv)
    if a.self_test:
        assert not qua_han(D(2026, 12, 31), "gtgt_8", "luong_toi_thieu") and len(qua_han(D(2027, 1, 1), "gtgt_8", "luong_toi_thieu")) == 1
        assert "50,6" in qua_han(D(2027, 7, 1), "luong_co_so")[0] and "CHƯA" in qua_han(D(2025, 1, 1), "tncn")[0]
        print("self-test OK")
        return 0
    print(f"HẠN DÙNG CON SỐ – tại {a.ngay:%d/%m/%Y}")
    for m, (ten, tu, den, viec) in HAN_DUNG.items():
        print(f"  [{'QUÁ HẠN' if a.ngay > den else 'CÒN HẠN'}] đến {den:%d/%m/%Y}  {ten}" + (f" → {viec}" if a.ngay > den else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
