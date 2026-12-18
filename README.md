# Chuẩn bị hồ sơ xin Giấy phép xây dựng và điều chỉnh giấy phép

> **Nhóm chuyên môn:** Bất động sản, Xây dựng & Đấu thầu | **Kho độc lập:** `vbc-official/reb-construction-permit-procedure` | **Giấy phép:** MIT

Hướng dẫn kiểm tra đối tượng phải xin phép hoặc được miễn Giấy phép xây dựng (GPXD), chuẩn bị bộ hồ sơ pháp lý - bản vẽ thiết kế xin cấp mới, điều chỉnh hoặc gia hạn GPXD theo Luật Xây dựng.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Chuẩn bị hồ sơ xin Giấy phép xây dựng và điều chỉnh giấy phép** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Trước khi khởi công xây dựng nhà ở riêng lẻ, nhà xưởng, văn phòng hoặc công trình dự án.
- Khi có thay đổi thiết kế mặt đứng, quy mô diện tích sàn, số tầng, công năng hoặc kết cấu chịu lực chính so với GPXD đã cấp.
- Khi GPXD sắp hết hiệu lực 12 tháng mà công trình chưa thể khởi công và cần làm thủ tục gia hạn.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `reb-construction-permit-procedure` để thực hiện: Chuẩn bị hồ sơ xin Giấy phép xây dựng và điều chỉnh giấy phép."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Chuẩn bị hồ sơ xin Giấy phép xây dựng và điều chỉnh giấy phép."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Chuẩn bị hồ sơ xin Giấy phép xây dựng và điều chỉnh giấy phép."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Xây dựng số 50/2014/QH13 và Luật sửa đổi, bổ sung số 62/2020/QH14 (Điều 89 đến Điều 106).
- Nghị định 15/2021/NĐ-CP và Nghị định 35/2023/NĐ-CP quy định chi tiết một số nội dung về quản lý dự án đầu tư xây dựng.
- Nghị định 136/2020/NĐ-CP (và Nghị định 50/2024/NĐ-CP) về thẩm duyệt thiết kế PCCC đối với công trình thuộc diện phải thẩm duyệt.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Giấy tờ hợp pháp về đất đai** | Giấy chứng nhận quyền sử dụng đất đúng mục đích xây dựng, không tranh chấp; nếu là đất thuê phải có hợp đồng thuê và văn bản chấp thuận của chủ đất. |
| **Loại công trình và quy mô** | Nhà ở riêng lẻ hay công trình dự án/công nghiệp; tổng diện tích sàn, chiều cao, số tầng hầm/nổi và vị trí xây dựng. |
| **Bộ bản vẽ thiết kế xin GPXD** | Bản vẽ mặt bằng vị trí công trình trên lô đất, mặt bằng các tầng, các mặt đứng, mặt cắt chính, mặt bằng móng và sơ đồ đấu nối hạ tầng. |
| **Hồ sơ năng lực đơn vị thiết kế & thẩm duyệt liên quan** | Chứng chỉ năng lực hoạt động xây dựng của tổ chức thiết kế, chứng chỉ hành nghề KTS/KS chủ trì; văn bản thẩm duyệt PCCC và ĐTM (nếu thuộc diện phải có). |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Giấy tờ hợp pháp về đất đai": "<Giấy chứng nhận quyền sử dụng đất đúng mục đích >",
  "Loại công trình và quy mô": "<Nhà ở riêng lẻ hay công trình dự án/công nghiệp;>",
  "Bộ bản vẽ thiết kế xin GPXD": "<Bản vẽ mặt bằng vị trí công trình trên lô đất, m>",
  "Hồ sơ năng lực đơn vị thiết kế & thẩm duyệt liên quan": "<Chứng chỉ năng lực hoạt động xây dựng của tổ chứ>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Xác định đối tượng miễn GPXD và thẩm quyền cấp phép
  - Kiểm tra công trình có thuộc diện được miễn GPXD theo Khoản 2 Điều 89 Luật Xây dựng sửa đổi 2020 hay không (ví dụ: công trình thuộc dự án đã được cơ quan chuyên môn thẩm định thiết kế triển khai sau thiết kế cơ sở, nhà ở riêng lẻ dưới 7 tầng thuộc dự án có quy hoạch 1/500 đã duyệt).
  - Xác định đúng cơ quan cấp phép: UBND cấp huyện (nhà ở riêng lẻ, công trình cấp III-IV) hay Sở Xây dựng / Ban quản lý KCN (công trình cấp I-II, công trình trong KCN).

### Bước 2: Kiểm tra điều kiện quy hoạch, mật độ và PCCC trước khi vẽ hồ sơ
  - Đối chiếu chỉ tiêu quy hoạch (chỉ giới đường đỏ, chỉ giới xây dựng, khoảng lùi, mật độ xây dựng, chiều cao tối đa, cốt nền) theo Quy chuẩn QCVN 01:2021/BXD.
  - Hoàn tất thủ tục thẩm duyệt thiết kế về PCCC và báo cáo đánh giá tác động môi trường/giấy phép môi trường (nếu công trình thuộc danh mục bắt buộc) trước khi nộp hồ sơ GPXD.

### Bước 3: Hoàn thiện thành phần hồ sơ xin cấp mới hoặc điều chỉnh GPXD
  - Soạn Đơn đề nghị cấp GPXD (hoặc điều chỉnh GPXD) theo mẫu tại Nghị định 15/2021/NĐ-CP.
  - Kiểm tra chữ ký, đóng dấu của chủ đầu tư và đơn vị tư vấn thiết kế trên 02 bộ bản vẽ thiết kế, kèm bản cam kết bảo đảm an toàn đối với công trình liền kề (nếu xây chen hoặc có tầng hầm).

### Bước 4: Nộp hồ sơ tại Bộ phận Một cửa và theo dõi xử lý
  - Nộp hồ sơ trực tiếp hoặc qua Cổng dịch vụ công trực tuyến cấp tỉnh; nhận giấy biên nhận hẹn ngày kiểm tra thực địa và trả kết quả.
  - Phối hợp với cán bộ thụ lý tiếp thu, giải trình hoặc chỉnh sửa bản vẽ kịp thời nếu có thông báo yêu cầu bổ sung (thời hạn giải quyết thông thường 15 ngày đối với nhà ở riêng lẻ, 20 ngày đối với công trình khác).

### Bước 5: Nhận GPXD và làm thủ tục thông báo khởi công
  - Kiểm tra kỹ thông số diện tích, số tầng, chiều cao, cốt nền ghi trên GPXD ngay khi nhận.
  - Gửi Thông báo ngày khởi công kèm bản sao GPXD đến UBND cấp xã và cơ quan quản lý trật tự xây dựng trước khi khởi công tối thiểu 03 ngày làm việc.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Thời hạn hiệu lực của GPXD: 12 tháng kể từ ngày cấp; được gia hạn tối đa 02 lần, mỗi lần 12 tháng (phải nộp hồ sơ gia hạn trước khi hết hạn tối thiểu 30 ngày).
- Mật độ xây dựng thuần tối đa của nhà ở riêng lẻ tại đô thị tuân theo bảng tra QCVN 01:2021/BXD (ví dụ: lô đất <= 90m2 tối đa 100%, 100m2 tối đa 90%, 200m2 tối đa 70%).
- Điều chỉnh GPXD bắt buộc thực hiện trước khi thi công phần nội dung thay đổi đối với: thay đổi hình thức kiến trúc mặt ngoài, thay đổi vị trí/diện tích xây dựng, thay đổi quy mô/số tầng/chiều cao, hoặc thay đổi kết cấu chịu lực chính.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Thi công trước rồi mới xin điều chỉnh GPXD dẫn đến bị lập biên bản vi phạm trật tự xây dựng, phạt tiền và buộc tháo dỡ phần sai phép.
- [!] Thiếu văn bản thẩm duyệt PCCC hoặc cam kết an toàn nhà liền kề khi đào hầm khiến hồ sơ bị trả lại nhiều lần.
- [!] Không gửi thông báo khởi công trước 03 ngày làm việc hoặc không treo biển báo công trình tại hiện trường.

### Checklist đầu ra bắt buộc
- [ ] Đơn đề nghị cấp/điều chỉnh/gia hạn GPXD theo đúng mẫu Nghị định 15/2021/NĐ-CP.
- [ ] Checklist kiểm tra 2 bộ bản vẽ thiết kế xin phép và hồ sơ năng lực tư vấn.
- [ ] Bản cam kết bảo đảm an toàn công trình lân cận (nếu xây chen/có hầm).
- [ ] Mẫu Thông báo khởi công xây dựng gửi UBND cấp xã trước khi thi công.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/reb-construction-permit-procedure.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\reb-construction-permit-procedure` (Windows) hoặc `~/.gemini/config/plugins/reb-construction-permit-procedure` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/reb-construction-permit-procedure/` vào `.agents/skills/reb-construction-permit-procedure` hoặc `.claude/skills/reb-construction-permit-procedure`.

### Cấu trúc tệp trong Repository
```text
reb-construction-permit-procedure/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/reb-construction-permit-procedure/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
