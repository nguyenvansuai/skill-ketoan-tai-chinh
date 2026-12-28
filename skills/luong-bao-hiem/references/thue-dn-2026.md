# Thuế doanh nghiệp nhỏ và vừa – tóm tắt kỳ 2026 và thay đổi từ 2027

> Cập nhật 28/12/2026. Căn cứ và độ tin cậy: `van-ban-hieu-luc.md`. Mục có **[cần kiểm tra]** chưa đối chiếu văn bản gốc. Mọi so sánh dưới đây là **trước miễn, giảm, ưu đãi** trừ khi ghi rõ.

## 0. Từ 01/01/2027 đổi gì

| Mốc | Thay đổi | Tin cậy |
|---|---|---|
| 01/01/2027 | GTGT 8% **trở lại 10%**, hết giảm 20% tỷ lệ % (Công điện 44/CĐ-CT ngày 25/12/2026) | TC |
| 01/01/2027 | Lương tối thiểu vùng: I 5.700.000; II 5.080.000; III 4.450.000; IV 4.040.000 (NĐ 399/2026) | TC |
| Kỳ 2027 | DN doanh thu năm **≤10 tỷ được chọn** TNDN theo thu nhập hoặc theo % doanh thu (Luật 33/2026) | TC; tỷ lệ, thời gian ổn định **[cần kiểm tra]** |
| Kỳ 2026, 2027 | Giảm 30% TNDN khi doanh thu năm ≤10 tỷ (NQ 43/2026, NĐ 398/2026) | TC |
| 01/01/2027 | Hết gia hạn nộp thuế NĐ 245/2026; TT 45/2013, TT 48/2019 hết thời gian kéo dài, thông tư thay còn dự thảo | TC |
| 01/3/2027 | Thêm 2 ngày nghỉ lễ 27/7, 24/11 (Luật 52/2026); Luật 62/2026 sửa Luật Kế toán (chủ yếu dịch vụ kế toán) | TC |
| 01/7/2027 | Lương cơ sở, tỷ lệ BHYT có thể đổi | Dự báo – **[cần kiểm tra]** |

Script có con số theo thời gian dùng `scripts/han_dung.py`: tính cho ngày quá hạn dùng thì in **⛔ QUÁ HẠN DÙNG** – không được bỏ qua dòng này khi trả lời.

## 1. Thuế GTGT

### 1.1 Phương pháp
| Phương pháp | Ai | Cách tính |
|---|---|---|
| **Khấu trừ** (Luật 48/2024 Đ.11) | DN thực hiện đầy đủ chế độ kế toán, hóa đơn, chứng từ **và** (a) doanh thu bán hàng, dịch vụ hằng năm **từ 1 tỷ đồng trở lên**, hoặc (b) **tự nguyện** áp dụng (Đ.11 k.2) | GTGT phải nộp = GTGT đầu ra − GTGT đầu vào **đủ điều kiện khấu trừ** (Đ.11 k.1) |
| **Trực tiếp theo doanh thu** (Đ.12 k.2) | DN, HTX doanh thu hằng năm **dưới 1 tỷ đồng**, **trừ** khi tự nguyện khấu trừ; tổ chức khác không thuộc Đ.11 k.2 | Tỷ lệ % × doanh thu (Đ.12 k.2 điểm b): phân phối, cung cấp hàng hóa 1%; dịch vụ, xây dựng không bao thầu nguyên vật liệu 5%; sản xuất, vận tải, dịch vụ gắn hàng hóa, xây dựng có bao thầu nguyên vật liệu 3%; khác 2% |

- Căn cứ: nguyên văn Luật 48/2024/QH15 Đ.11–12 (bản vbpl.vn lấy 30/10/2026, thư mục `van-ban/` của repo). Có sửa đổi bởi Luật 149/2025/QH15 **[cần kiểm tra]** các khoản này; cách xác định "doanh thu hằng năm" và thủ tục đăng ký tự nguyện theo nghị định hướng dẫn **[cần kiểm tra]**.
- DN doanh thu dưới 1 tỷ **được chọn** khấu trừ (đăng ký tự nguyện) – nên cân nhắc khi mua vào nhiều có thuế GTGT. DN từ 1 tỷ trở lên làm đủ sổ sách thì **không** dùng phương pháp trực tiếp.
- TNDN theo % doanh thu **không tự động** làm mất quyền khấu trừ GTGT – đánh giá GTGT độc lập với TNDN.

### 1.2 Thuế suất
- 0% (xuất khẩu, điều kiện riêng); 5%; 10%.
- **Giảm 10% → 8%** từ 01/07/2025 đến **31/12/2026** (NĐ 174/2025 theo NQ 204/2025), **trừ** Phụ lục I (viễn thông, tài chính, ngân hàng, chứng khoán, bảo hiểm, bất động sản, kim loại, khai khoáng trừ than…) và Phụ lục II (hàng chịu thuế TTĐB). Phương pháp trực tiếp: giảm 20% tỷ lệ %.
- **Từ 01/01/2027: 10%**, không gia hạn (Công điện 44/CĐ-CT). Hàng giao, dịch vụ hoàn thành hoặc hóa đơn lập từ 01/01/2027 → 10%. Hóa đơn mua vào 8% lập trong năm 2026 vẫn khấu trừ bình thường. Hóa đơn điều chỉnh cho hóa đơn 8% đã lập năm 2026: **[cần kiểm tra]** thuế suất.

### 1.3 Điều kiện khấu trừ đầu vào (Luật 48/2024 Đ.14 – NV; ngưỡng tại NĐ 181/2025 Đ.26 – TC)
1. Có hóa đơn GTGT (hoặc chứng từ nộp thuế GTGT khâu nhập khẩu, chứng từ nộp thuế thay cho phía nước ngoài) – Đ.14 k.2 điểm a.
2. Có **chứng từ thanh toán không dùng tiền mặt** đối với hàng hóa, dịch vụ mua vào, trừ trường hợp đặc thù Chính phủ quy định (Đ.14 k.2 điểm b). NĐ 181/2025 Đ.26: áp dụng với hóa đơn **từ 5 triệu đồng trở lên (giá đã có thuế)**; nhiều lần mua của **cùng người bán trong cùng ngày** cộng lại từ 5 triệu cũng phải thanh toán không dùng tiền mặt.
3. Dùng cho hoạt động chịu thuế GTGT; dùng chung cho hoạt động chịu thuế và không chịu thuế mà không hạch toán riêng được → khấu trừ theo **tỷ lệ doanh thu chịu thuế / tổng doanh thu** (Đ.14 k.1 điểm b).
4. Đầu vào chưa khấu trừ hết trong tháng, quý được chuyển sang kỳ sau (Đ.14 k.1 điểm đ).
5. Thuế GTGT đầu vào không được khấu trừ được tính vào chi phí TNDN hoặc nguyên giá TSCĐ, **trừ** thuế GTGT của hàng hóa, dịch vụ mua vào **không có chứng từ thanh toán không dùng tiền mặt** (Đ.14 k.1 điểm e) → khoản này vừa mất khấu trừ vừa không được tính chi phí.
- DN ủy quyền nhân viên thanh toán rồi hoàn trả: vẫn được khấu trừ nếu có quy chế ủy quyền và chứng từ (TC).
- Mua trả chậm: kiểm tra quy định chứng từ thanh toán đến hạn **[cần kiểm tra]**.

### 1.4 Kỳ khai
- **Quý**: DN có doanh thu năm trước **≤50 tỷ**, DN mới thành lập (quy tắc cũ tại NĐ 126/2020 Đ.9, nay thay bằng NĐ 252/2026 – **[cần kiểm tra điều khoản mới]**). **Tháng**: doanh thu năm trước >50 tỷ.
- Mẫu tờ khai GTGT khấu trừ 01/GTGT theo TT 89/2026 **[cần kiểm tra số mẫu]**.

## 2. Thuế TNDN

### 2.1 Thuế suất (Luật 67/2025 Đ.10; NĐ 320/2025 Đ.11) – NV
| Doanh thu **căn cứ** (tổng doanh thu kỳ tính thuế trước liền kề) | Thuế suất |
|---|---|
| ≤3 tỷ | 15% |
| >3 tỷ đến ≤50 tỷ | 17% |
| >50 tỷ | 20% |

- Doanh thu căn cứ = doanh thu bán hàng, cung cấp dịch vụ (nguyên văn: "không bao gồm các khoản giảm trừ doanh thu") + doanh thu tài chính + thu nhập khác của **năm trước**, theo phụ lục kết quả kinh doanh kèm quyết toán. Kỳ trước dưới 12 tháng: quy đổi (chia số tháng × 12). DN mới: quy tắc dự kiến riêng. Công ty con/liên kết: có ngoại lệ (Luật 67 Đ.18 k.4) → chuyển người hành nghề.
- **Miễn TNDN** khi tổng doanh thu **năm trước liền kề ≤1 tỷ** (Luật 09/2026; NĐ 141/2026 Đ.2 – NV); DN mới thành lập xét theo doanh thu năm đầu. **Không áp dụng** cho công ty con, công ty liên kết với DN không đủ điều kiện miễn.
- **Giảm 30% số TNDN phải nộp** kỳ 2026, 2027 nếu doanh thu từng năm **≤10 tỷ** (NQ 43/2026, NĐ 398/2026 Đ.3 – TC): tổng doanh thu năm = bán hàng, dịch vụ + tài chính + thu nhập khác; tính trên số thuế **sau** ưu đãi khác; DN **tự xác định khi tạm nộp quý**; cuối năm vượt 10 tỷ thì nộp lại phần đã giảm; khai chỉ tiêu [C15] tờ khai 03/TNDN; không áp dụng cho DN hình thành từ chia, tách sau 24/08/2026 mà tổng doanh thu các DN trên 10 tỷ. Không đổi thuế suất. Không gọi 15% × 70% là "thuế suất 10,5%".
- Miễn TNDN 3 năm cho DNNVV đăng ký kinh doanh lần đầu (NQ 198/2025 Đ.10 k.4; NĐ 20/2026; Luật 33/2026 đưa vào luật từ 01/01/2027) – có điều kiện.

### 2.2 TNDN theo tỷ lệ % doanh thu – **nhánh có điều kiện, không phải quyền chọn rẻ nhất**
**Kỳ 2026** chỉ khi: xác định được doanh thu, tổng doanh thu năm ≤3 tỷ, **không xác định được chi phí, thu nhập** (Luật 67 Đ.11 k.2 điểm b; NĐ 320 Đ.12 k.4):

| Hoạt động | Tỷ lệ TNDN/doanh thu |
|---|---|
| Phân phối, cung cấp hàng hóa | 0,3% |
| Sản xuất, vận tải, dịch vụ gắn hàng hóa, xây dựng có bao thầu vật liệu | 1,2% |
| Dịch vụ (gồm lãi tiền gửi, cho vay), xây dựng không bao thầu vật liệu | 1,5% |
| Cho thuê tài sản, đại lý bảo hiểm, xổ số, bán hàng đa cấp | 4% |
| Nội dung thông tin số giải trí, trò chơi, phim, ảnh, nhạc số, quảng cáo số | 4% |
| Hoạt động khác | 0,5% |

**Kỳ 2027 trở đi**: DN tổng doanh thu năm ≤10 tỷ được **chọn** theo thu nhập hoặc theo % doanh thu (Luật 33/2026 sửa Đ.11 – TC). Bảng tỷ lệ trên là của kỳ 2026; tỷ lệ kỳ 2027 và thời gian phải giữ phương pháp do Chính phủ quy định **[cần kiểm tra]**. So sánh nhanh: % doanh thu có lợi khi tỷ suất lợi nhuận tính thuế × thuế suất > tỷ lệ của ngành; chọn % thì không dùng được lỗ chuyển sang [cần kiểm tra].

### 2.3 Thu nhập tính thuế ≠ lợi nhuận kế toán
Thu nhập tính thuế = (doanh thu − chi phí được trừ + thu nhập khác) − thu nhập miễn thuế − lỗ được kết chuyển (Luật 67 Đ.7). Điều chỉnh thường gặp:
- Chi phí **không được trừ**: khoản chi **từ 5 triệu đồng** không có chứng từ thanh toán không dùng tiền mặt (NĐ 320/2025; trước đây 20 triệu) – việc áp dụng cho **tiền lương** trả tiền mặt **[cần kiểm tra]** (có công văn hướng dẫn, nguồn thứ cấp); chi không có hóa đơn, chứng từ hợp pháp; chi không phục vụ hoạt động kinh doanh; tiền phạt vi phạm hành chính; **lương của chủ DN tư nhân, chủ công ty TNHH MTV là cá nhân** (Luật 67 Đ.9 k.2 điểm h); khấu hao vượt khung, TSCĐ không phục vụ SXKD; chi phí đã hạch toán nhưng không thực chi.
- Lỗ: được chuyển sang năm sau, tối đa 5 năm liên tục **[cần kiểm tra theo Luật 67]**.

### 2.4 Tạm nộp và quyết toán (NĐ 252/2026)
- Tạm nộp TNDN **theo quý**, hạn **ngày cuối cùng của tháng đầu quý sau** (Đ.24 k.2, TC). Không phải nộp tờ khai tạm tính quý.
- Tổng tạm nộp 4 quý **≥80%** số TNDN phải nộp theo quyết toán; thiếu thì tính tiền chậm nộp trên phần thiếu từ ngày sau hạn tạm nộp quý IV (Đ.24 k.3, TC).
- Quyết toán năm (tờ khai quyết toán + BCTC): **ngày cuối tháng thứ 3** sau năm tài chính (Đ.10 k.5 điểm a, NV) → năm 2026 là **31/03/2027**.

## 3. Thuế TNCN khấu trừ của người lao động (DN là tổ chức trả thu nhập)

- HĐLĐ từ 3 tháng: khấu trừ theo **biểu lũy tiến tháng** (Luật 109/2025 Đ.9): đến 10 triệu 5%; >10–30 triệu 10%; >30–60 triệu 20%; >60–100 triệu 30%; >100 triệu 35%.
- Thu nhập tính thuế = thu nhập chịu thuế − bảo hiểm bắt buộc phần NLĐ − giảm trừ bản thân **15,5 triệu/tháng** − người phụ thuộc **6,2 triệu/người/tháng** − giảm trừ khác.
- Không ký HĐ hoặc HĐLĐ dưới 3 tháng, **kể cả khoản trả cho người đã nghỉ việc**: khấu trừ **10% mỗi lần trả từ 5 triệu đồng** (NĐ 253/2026 Đ.50); cá nhân có thể làm cam kết nếu chỉ có thu nhập này và chưa tới mức chịu thuế.
- Không tính thu nhập chịu thuế: ăn ca ≤1,2 triệu/tháng (từ 01/07/2026); tiền lương làm thêm giờ, làm đêm được miễn **toàn bộ phần ứng với giờ trong giới hạn luật lao động** – không còn chỉ miễn phần trả cao hơn; giờ vượt giới hạn vẫn chịu thuế; phải có bảng kê giờ (Luật 109/2025 Đ.4 k.8 – NV; NĐ 253/2026 Đ.26 – TC).
- Khai khấu trừ theo tháng hoặc quý cùng kỳ khai GTGT **[cần kiểm tra quy định mới]**; quyết toán thay cho NLĐ ủy quyền: **31/03 năm sau** (NĐ 252 Đ.10 k.5 điểm a).
- Chi tiết thuế TNCN cá nhân (quyết toán, người phụ thuộc, người nước ngoài): skill `tncn` (github.com/tndvnn/tncn).

## 4. Bảo hiểm bắt buộc (trên tiền lương làm căn cứ đóng) – [cần kiểm tra với cơ quan BHXH]

| Khoản | DN đóng | NLĐ đóng | Tài khoản |
|---|---|---|---|
| BHXH (ốm đau, thai sản 3% + hưu trí, tử tuất 14%) | 17% | 8% | 3383 |
| Tai nạn lao động, bệnh nghề nghiệp | 0,5% | – | 3383 |
| BHYT | 3% | 1,5% | 3384 |
| BHTN | 1% | 1% | 3385 |
| **Cộng** | **21,5%** | **10,5%** | |
| Kinh phí công đoàn | 2% quỹ lương đóng BHXH | – | 3382 |

- Trần lương đóng BHXH, BHYT: 20 × lương cơ sở 2.530.000 = **50.600.000 đồng** (từ 01/07/2026). Trần BHTN: 20 × lương tối thiểu vùng (vùng I: 106.200.000 năm 2026; **114.000.000 từ 01/01/2027**).
- Lương tối thiểu vùng 2026: I 5.310.000; II 4.730.000; III 4.140.000; IV 3.700.000 (NĐ 293/2025). **Từ 01/01/2027**: I 5.700.000; II 5.080.000; III 4.450.000; IV 4.040.000 (NĐ 399/2026 – TC) → người đang hưởng hoặc đóng BHXH dưới mức mới phải nâng từ tháng 01/2027.
- Đối tượng bắt buộc: HĐLĐ từ đủ 1 tháng (Luật BHXH 41/2024).

## 5. Thuế nhà thầu nước ngoài (FCT)

Phát sinh khi DN Việt Nam trả tiền cho tổ chức, cá nhân nước ngoài **không có cơ sở thường trú tại Việt Nam** cung cấp dịch vụ, bản quyền, lãi vay, cho thuê máy móc… Phương pháp trực tiếp: **bên Việt Nam khấu trừ, khai, nộp thay** theo từng lần thanh toán.

- GTGT nhà thầu = doanh thu tính thuế GTGT × tỷ lệ (TT 69/2025 Đ.9): hàng hóa 1%; dịch vụ, cho thuê máy móc thiết bị, bảo hiểm 5%; dịch vụ gắn hàng hóa 3%; khác 2%.
- TNDN nhà thầu = doanh thu tính thuế TNDN × tỷ lệ (NĐ 320/2025 Đ.12): thương mại hàng hóa 1%; dịch vụ 5%; lãi tiền vay 5%; bản quyền 10%; cho thuê máy móc thiết bị 5%; xây lắp 2%; vận chuyển 2%…
- Hợp đồng giá **chưa gồm thuế (net)**: phải quy đổi gross-up. Công thức quy đổi theo TT 20/2026 **[cần kiểm tra]**; cách phổ biến: doanh thu tính TNDN = giá net ÷ (1 − tỷ lệ TNDN), doanh thu tính GTGT = doanh thu tính TNDN ÷ (1 − tỷ lệ GTGT). Script: skill `thue-nha-thau`.
- Mua dịch vụ số qua nền tảng nước ngoài (quảng cáo Facebook, Google, TikTok, SaaS, cloud): nhà cung cấp đã **đăng ký, khai nộp thuế trực tiếp** qua Cổng thông tin cho nhà cung cấp nước ngoài thì bên mua thường không khấu trừ lại – **[cần kiểm tra]** quy định hiện hành và tình trạng đăng ký của từng nhà cung cấp; chưa rõ thì hỏi cơ quan thuế, lưu hóa đơn/chứng từ thanh toán.

## 6. Lịch khai, nộp (NĐ 252/2026 Đ.10, Đ.24; hạn trùng ngày nghỉ lùi sang ngày làm việc tiếp theo – Đ.3 k.7)

| Việc | Hạn |
|---|---|
| Khai GTGT, TNCN khấu trừ theo tháng | Ngày 20 tháng sau |
| Khai GTGT, TNCN khấu trừ theo quý | Ngày cuối tháng đầu quý sau |
| Tạm nộp TNDN quý (không nộp tờ khai) | Ngày cuối tháng đầu quý sau |
| Quyết toán TNDN + BCTC năm | Ngày cuối tháng thứ 3 sau năm tài chính |
| Quyết toán TNCN thay cho NLĐ | Ngày cuối tháng thứ 3 sau năm |
| Thuế nhà thầu (từng lần) | Theo từng lần thanh toán – xem TT 89/2026 **[cần kiểm tra số ngày]** |
| Lệ phí môn bài | **Không còn** từ 01/01/2026 (NQ 198/2025) – chỉ rà nợ tồn đọng trước 2026 |

Hạn nộp tiền = hạn nộp hồ sơ khai. Lịch tự động, file .ics: skill `lich-thue-dn`.

## 6a. Gia hạn nộp thuế năm 2026 (NĐ 245/2026/NĐ-CP – TC)

> Mốc cuối 30/12/2026. **Chưa có gia hạn cho năm 2027** tại 28/12/2026.

- **Ai**: DN **nhỏ, siêu nhỏ** (NĐ 80/2021) và tổ chức, hộ, cá nhân thuộc 43 ngành ở Phụ lục I (DN đa ngành chỉ cần một ngành thuộc Phụ lục I).
- **Chỉ lùi hạn nộp tiền**, **không lùi hạn nộp tờ khai**. Không tính tiền chậm nộp trên số được gia hạn trong thời gian gia hạn.
- GTGT (trừ khâu nhập khẩu): tháng 5/2026 → 20/11/2026; tháng 6, 7, 8, 9/2026 → 21/12/2026; quý II/2026 → 02/11/2026; quý III/2026 → 30/12/2026.
- Tạm nộp TNDN: quý II/2026 → 02/11/2026; quý III/2026 → 30/12/2026.
- **Không gia hạn** TNCN do DN khấu trừ của người lao động.
- Thủ tục: gửi **Văn bản đề nghị gia hạn (Phụ lục II)** một lần cho tất cả kỳ, **chậm nhất 02/11/2026**; nộp sau hạn này không được gia hạn. Cơ quan thuế không gửi thông báo chấp nhận – giữ bằng chứng đã gửi.

## 7. Chế tài khi chậm

- Tiền chậm nộp thuế: **0,03%/ngày** trên số thuế chậm nộp (Luật 108/2025 Đ.16).
- Phạt chậm nộp hồ sơ khai (NĐ 125/2020 Đ.13, mức cho tổ chức): 1–5 ngày có tình tiết giảm nhẹ: cảnh cáo; 1–30 ngày: 2–5 triệu; 31–60 ngày: 5–8 triệu; 61–90 ngày (hoặc >90 ngày không phát sinh thuế): 8–15 triệu; >90 ngày có thuế phải nộp và đã nộp đủ trước khi bị kiểm tra: 15–25 triệu.
- Tự khai bổ sung và nộp đủ trước khi cơ quan thuế công bố quyết định kiểm tra: không bị phạt hành vi khai sai (Luật 108/2025 Đ.44 k.2 điểm a).
