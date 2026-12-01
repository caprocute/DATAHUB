---
ma_tai_lieu: D04-03
ten: Kế hoạch phát triển hệ thống theo phase và lane
phien_ban: 0.1
ngay: 2026-11-29
trang_thai: Dự thảo
nguoi_doc: Hội đồng thẩm định, trưởng nhóm kỹ thuật, kỹ sư, người điều phối phiên AI, kiểm thử viên
mo_ta: Kế hoạch phát triển mã nguồn Datahub theo hạng mục, chia phase và lane song song, mỗi task vừa một phiên làm việc, có dẫn chiếu thiết kế và cột phụ thuộc để không phải làm lại.
tai_lieu_lien_quan: D01-02 Kế hoạch dự án; D02-05 Backlog; D04-01 Coding convention; D04-02 Quy trình kỹ thuật; D05-01 Master Test Plan; D04-03-01 Danh sách task
---

# D04-03 · Kế hoạch phát triển hệ thống theo phase và lane

## Tóm tắt cho hội đồng thẩm định

**Mục tiêu.** Biến bộ tài liệu thiết kế đã hoàn thành của 20 phân hệ thành danh sách hạng mục phát triển cụ thể, mỗi hạng mục (task) đủ nhỏ để một phiên làm việc của kỹ sư hoặc tác nhân AI làm xong với ngữ cảnh nhỏ, nhưng vẫn nối với nhau bằng quan hệ phụ thuộc chặt để làm đúng thứ tự và không phải sửa lại phần đã xong. Kế hoạch tổ chức theo lane tương ứng các quy trình phát triển phần mềm, nên có thể tăng số lane chạy cùng lúc khi cần đẩy nhanh.

**Phạm vi.** Toàn bộ mã nguồn của Datahub thế hệ mới trong cây `datahub/` (gói `vn.datahub`): nền móng và CI, nhân dùng chung, design system, 20 phân hệ, tích hợp giữa phân hệ và với hệ ngoài, kiểm thử, bảo mật, vận hành, di trú hệ cũ, nghiệm thu và bàn giao. Kế hoạch không xếp lịch theo ngày; lịch, nhân lực và chi phí nằm ở D01-02.

**Căn cứ.** Quy trình phát triển 5 bước với cổng G1–G6 chủ đầu tư đã chọn ngày 26/11/2026 (báo cáo tư vấn phát triển bằng AI), kết quả lát cắt thử PH-07 F-07-010 (PR #39, #43), backlog D02-05, quy trình kỹ thuật D04-02 với cổng CI-1…CI-9, kế hoạch kiểm thử D05-01 với cổng RG-1…RG-5.

**Những điểm hội đồng cần lưu ý.** (1) Kế hoạch được sinh tự động từ chính bộ thiết kế (FR, API, bảng, màn hình, kịch bản kiểm thử) bằng `ke-hoach/tools/sinh_ke_hoach.py`, nên mỗi task truy vết được về yêu cầu và khi thiết kế đổi thì sinh lại, không sửa tay. (2) Nguyên tắc "hợp đồng trước": phase PD0 khóa hợp đồng API, sự kiện và DDL của cả 20 phân hệ trước khi viết mã nghiệp vụ, nhờ đó backend, giao diện và phân hệ khác làm song song trên hợp đồng mà không chờ nhau. (3) Phụ thuộc được kiểm bằng máy: không có vòng, không trỏ tới task không có, không task nào đứng ở phase sớm hơn phụ thuộc của nó. (4) Kế hoạch đưa PH-12 Định danh và PH-20 Quản trị tenant vào phase nhân nền tảng, sớm hơn wave W2 của PH-20 trong D01-02, vì gần như mọi phân hệ cần tenant và người dùng thật (câu hỏi mở Q460).

**Con số chính.**

<!-- sinh:con-so -->
| Chỉ số | Giá trị |
|---|---|
| Phase | 9 (PD0 đến PD8) |
| Lane chạy song song | 11 |
| Tổng số task | 3492 |
| Task nền viết tay | 86 |
| Task sinh từ thiết kế | 3406 |
| Phân hệ | 20 |
| Chuỗi phụ thuộc dài nhất | 28 task |
| Số task nhiều nhất chạy được cùng lúc (một cấp trong một phase) | 219 |

: Con số chính của kế hoạch phát triển (sinh tự động)
<!-- /sinh:con-so -->

## Giới thiệu tài liệu

### Mục đích

Cho trưởng nhóm kỹ thuật và người điều phối phiên AI biết phải làm những hạng mục nào, theo thứ tự nào, lane nào làm được song song, và mỗi phiên làm việc đọc gì, làm gì, xong khi nào.

### Phạm vi

Tài liệu gồm phần nguyên tắc, định nghĩa phase và lane, luật sinh task và phụ thuộc, cách làm một task, tổng hợp số liệu và các task nền viết tay. Danh sách đầy đủ từng task nằm ở phụ lục [D04-03-01](D04-03-01-danh-sach-task.md) và bảng tính `ke-hoach/D04-03-task.xlsx`, `ke-hoach/D04-03-task.csv`.

### Người đọc

Hội đồng thẩm định đọc phần Tóm tắt và chương 1, 2. Trưởng nhóm kỹ thuật và người điều phối đọc chương 1 đến 8. Kỹ sư và phiên AI đọc chương 4, 5 và dòng task của mình trong phụ lục.

### Thuật ngữ và chữ viết tắt

Bảng dưới chỉ gồm thuật ngữ riêng của tài liệu này; thuật ngữ chung theo D00-01 §2.

| Thuật ngữ | Giải thích |
|---|---|
| Task | Hạng mục phát triển nhỏ nhất, vừa một phiên làm việc, có đầu ra kiểm chứng được bằng cổng tự động |
| Phiên | Một lần làm việc liên tục của kỹ sư hoặc tác nhân AI trên một task, với ngữ cảnh chỉ gồm gói đặc tả của task |
| Lane | Dòng công việc theo một quy trình phát triển phần mềm (đặc tả, hạ tầng, CSDL, backend…); mỗi lane sở hữu một vùng thư mục |
| Phase | Nhóm task có cùng mục tiêu và điều kiện ra; mã `PD0` đến `PD8`. Không đồng nghĩa với wave W0–W5 của D01-02 (wave là mốc thời gian) |
| Phụ thuộc | Task phải xong trước khi task này bắt đầu; ghi trực tiếp, đã rút gọn bắc cầu |
| Rút gọn bắc cầu | Bỏ phụ thuộc A khỏi danh sách của C khi A đã là phụ thuộc (trực tiếp hoặc gián tiếp) của một phụ thuộc B khác của C |
| Cấp | Vị trí của task trên chuỗi phụ thuộc: cấp 1 không phụ thuộc gì, cấp n phụ thuộc ít nhất một task cấp n − 1. Task cùng cấp chạy song song được |
| Mở khóa | Số task phụ thuộc trực tiếp vào task này; task mở khóa nhiều nên ưu tiên làm trước |
| Cỡ S, M, L | Ước lượng ngữ cảnh và khối lượng của một phiên (mục 4.7) |
| Hợp đồng | OpenAPI, AsyncAPI và DDL của phân hệ đã qua lint và chạy thử; là nguồn sự thật cho cả backend, giao diện và phân hệ tiêu dùng |
| MSW | Mock Service Worker, giả lập API ở trình duyệt từ ví dụ trong OpenAPI để làm giao diện trước khi có backend |

: Thuật ngữ riêng của D04-03

### Tài liệu tham chiếu

Kế hoạch dựa trên các tài liệu dưới đây và không lặp lại nội dung của chúng.

| Tài liệu | Dùng cho |
|---|---|
| D01-02 Kế hoạch dự án | Wave W0–W5, cổng dự án G0–G5, nhân lực, lịch (kế hoạch này không lặp) |
| D02-05 Backlog | Story `US-{PH}-nnn`, epic `EP-{PH}-X`, điểm, wave, Gherkin của story |
| D04-01 Coding convention | Quy tắc mã `CC-*` mà mọi task phải tuân thủ |
| D04-02 Quy trình kỹ thuật | Nhánh, PR, cổng CI-1…CI-9, DoR, DoD |
| D05-01 Master Test Plan | Cổng RG-1…RG-5, loại kiểm thử, môi trường |
| `datahub/AGENTS.md` | Hiến chương cho tác nhân viết mã, stack chốt, lệnh cổng |
| `datahub/spec/PH07/` | Gói đặc tả mẫu và số đo lát cắt F-07-010 |
| Báo cáo tư vấn phát triển bằng AI (26/11/2026) | Quy trình 5 bước, cổng G1–G6 |

: Tài liệu tham chiếu của D04-03

### Cấu trúc tài liệu

Tài liệu đi từ nguyên tắc tới cách dùng, rồi tới số liệu.

| Chương | Nội dung |
|---|---|
| 1 | Nguyên tắc lập kế hoạch |
| 2 | Chín phase PD0–PD8: mục tiêu, phạm vi, điều kiện vào và ra |
| 3 | Mười một lane: trách nhiệm, thư mục sở hữu, bàn giao, chạy song song |
| 4 | Mã task, cột của bảng, luật sinh task và phụ thuộc |
| 5 | Cách làm một task trong một phiên, định nghĩa xong theo lane, ví dụ |
| 6 | Tổng hợp kế hoạch (sinh tự động) |
| 7 | Task nền viết tay của PD0, PD1, PD6, PD7 |
| 8 | Quản lý thay đổi để không làm lại |
| 9 | Nạp vào công cụ quản lý |
| 10 | Giả định, rủi ro và câu hỏi mở |

: Cấu trúc chương của D04-03

## 1. Nguyên tắc lập kế hoạch

Kế hoạch theo năm nguyên tắc dưới đây. Mỗi nguyên tắc nhắm vào một nguyên nhân làm lại thường gặp khi nhiều người hoặc nhiều tác nhân AI cùng viết một hệ thống lớn.

### 1.1. Theo hạng mục, không theo thời gian

Task được xếp theo quan hệ "cần cái gì trước", không theo ngày. Thời điểm thực hiện suy ra từ phụ thuộc và số lane được mở. Khi cần đối chiếu với lịch của D01-02, bảng ở mục 2.3 nối phase với wave và cổng dự án.

### 1.2. Hợp đồng trước, mã sau

Trước khi viết mã nghiệp vụ, mỗi phân hệ có hợp đồng sạch: OpenAPI và AsyncAPI qua lint, DDL chạy được trên PostgreSQL 18, Gherkin chạy được, quyết định sẵn sàng đã chốt (task `TK-SPEC-{PH}-001…005`). Backend làm theo hợp đồng; giao diện làm trên MSW sinh từ ví dụ của hợp đồng; phân hệ tiêu dùng gọi phân hệ khác qua hợp đồng (giả lập) cho tới khi task tích hợp `TK-INT-*` thay bằng gọi thật. Vì vậy backend, giao diện và phân hệ khác không phải chờ nhau, và khi một bên làm xong thì bên kia không phải sửa theo.

Lát cắt PH-07 cho thấy lý do: khi chạy thật, OpenAPI của PH-07 có khóa trùng và năm lỗi cấu trúc, phải vá trong lúc viết mã. Kế hoạch này dồn việc sửa đó vào PD0 cho cả 20 phân hệ.

### 1.3. Một task vừa một phiên

Task được cắt sao cho phiên làm việc chỉ cần đọc gói đặc tả của task (mục 5.1): một FR với các API của nó, một nhóm tối đa năm bảng, một màn hình hoặc một phần màn hình dài tối đa khoảng 220 dòng đặc tả, một kịch bản kiểm thử, một cặp phân hệ tích hợp với tối đa sáu FR. FR có điểm 8 trong D02-05 được tách hai phần (luồng chính; nhánh và ngoại lệ). Lát cắt F-07-010 (cỡ M, bốn API cộng một khung màn) làm xong trong khoảng 1,5 giờ; đó là thước đo cho cỡ M.

### 1.4. Lane theo quy trình phát triển phần mềm

Mỗi lane ứng với một quy trình của vòng đời phát triển (đặc tả, hạ tầng, CSDL, bảo mật, backend, design system, giao diện, tích hợp, kiểm thử, vận hành, di trú), sở hữu một vùng thư mục riêng và có cổng kiểm riêng. Hai lane khác nhau ít khi sửa cùng một tệp, nên chạy song song không tạo xung đột gộp mã.

### 1.5. Kế hoạch sinh từ thiết kế

Task phân hệ không viết tay mà sinh từ FRS, OpenAPI (`x-datahub-id`, `x-datahub-fr`), DDL và mục đặc tả bảng của D03-03, tập màn hình D03-06, tập test case D05-02 và backlog D02-05. Chỉ task nền (mã `TK-*-00-1nn`, số lượng ở bảng Con số chính) viết tay ở `ke-hoach/tools/task_nen.py`. Khi thiết kế đổi, chạy lại script; script dừng nếu phát hiện vòng phụ thuộc hoặc phase sai thứ tự.

```bash
python3 datahub-docs/04-lap-trinh/ke-hoach/tools/sinh_ke_hoach.py          # sinh lại mọi đầu ra
python3 datahub-docs/04-lap-trinh/ke-hoach/tools/sinh_ke_hoach.py --kiem   # chỉ soát và in thống kê
```

## 2. Phase

Chín phase nối tiếp nhau theo logic phụ thuộc; trong mỗi phase, các lane chạy song song. Phase sau chỉ bắt đầu một task khi mọi phụ thuộc của task đó đã xong, không cần chờ hết phase trước, nên các phase gối nhau trong thực tế.

### 2.1. Danh sách phase

Bảng dưới nêu mục tiêu, phạm vi phân hệ và điều kiện ra của từng phase.

| Phase | Mục tiêu | Phạm vi | Điều kiện ra | Cổng |
|---|---|---|---|---|
| PD0 Nền móng và khóa hợp đồng | Có kho mã, CI, môi trường phát triển; hợp đồng của 20 phân hệ sạch | INF nền, công cụ gói đặc tả, `TK-SPEC-{PH}-001…002` của mọi PH; `003…005` của PH thuộc PD1, PD2 | CI-1…CI-9 chạy được; G1 xanh cho mọi gói đặc tả; oasdiff có mốc | G1, CI-5 |
| PD1 Nhân nền tảng, định danh, tenant | Mọi DU dùng chung một nhân; có người dùng, quyền, tenant thật; design system đủ thành phần | Nhân `dh-kernel-*`, khung 8 DU, FR-00, mọi thành phần của D03-05-03, D03-05-04 và 14 mẫu màn, khung dh-console và dh-portal, giả lập hệ ngoài, PH-12, PH-20 | Đăng nhập, chọn tenant, gọi một API mẫu qua APISIX với RLS đúng; Storybook đủ thành phần, axe 0 lỗi | CI-1…CI-9, RG-1 |
| PD2 MVP kết nối và tích hợp | Kết nạp HTTT, danh mục dịch vụ, cổng API, lõi tích hợp, bộ điều hợp, giám sát và kiểm toán | PH-01, 02, 03, 04, 05, 13 | Luồng HTTT gọi API qua APISIX tới backend và phát hành luồng Camel chạy đầu cuối trên TEST | RG-1, RG-2 |
| PD3 MVP dữ liệu, sự kiện, vận hành | Danh mục dùng chung, sự kiện, kết nối quốc gia, vận hành và DLQ; khởi động di trú | PH-07, 10, 14, 18; khung di trú | Phát và nhận sự kiện qua Kafka đầu cuối; di trú thử dữ liệu hệ cũ giả lập | RG-2, RG-3 (MVP) |
| PD4 Đợt 2 | Quyền riêng tư, quy trình liên thông, cổng nhà phát triển, thanh toán; FR đợt 2 của phân hệ MVP | PH-09, 11, 15, 19 và FR "Đợt 2" của PH khác | RG-3 cho đợt 2 | RG-2, RG-3 |
| PD5 Đợt 3 | Dữ liệu chủ, chất lượng dữ liệu, báo cáo chỉ tiêu, trợ lý AI | PH-06, 08, 16, 17 và FR "Đợt 3" | RG-3 cho đợt 3 | RG-2, RG-3 |
| PD6 Tích hợp hệ thống, phi chức năng, ATTT, di trú | Toàn hệ chạy trên STAGING, đạt hiệu năng, qua pentest, có bằng chứng cấp độ 3, diễn tập DR và di trú | Task nền PD6 | Báo cáo hiệu năng, pentest, bằng chứng cấp độ, DR, hai lần diễn tập di trú | RG-3, RG-5 (điều kiện) |
| PD7 Nghiệm thu, tài liệu vận hành, bàn giao | UAT, cắt chuyển hệ cũ, viết D05-03…05 và D06-01…05 từ hệ thật, bàn giao GitLab on-prem | Task nền PD7 | Biên bản UAT, biên bản cắt chuyển, bộ tài liệu vận hành, build lại được trên hạ tầng chủ đầu tư | RG-4, RG-5 |
| PD8 Sau dự án | FR mức "Đợt sau" và phần phụ thuộc của chúng | Một số FR của PH-10, 13, 19 | Ngoài phạm vi G5 | — |

: Chín phase phát triển và điều kiện ra

### 2.2. Quan hệ giữa các phase

Hình dưới cho thấy hướng phụ thuộc giữa các phase. Mũi tên từ A sang B nghĩa là có task của B phụ thuộc task của A.

```{.mermaid caption="Quan hệ phụ thuộc giữa các phase"}
flowchart TB
  PD0["PD0 Nền móng, khóa hợp đồng 20 PH"] --> PD1["PD1 Nhân nền tảng, PH-12, PH-20, design system"]
  PD1 --> PD2["PD2 PH-01, 02, 03, 04, 05, 13"]
  PD1 --> PD3["PD3 PH-07, 10, 14, 18"]
  PD2 --> PD3
  PD1 --> PD4["PD4 PH-09, 11, 15, 19 và FR đợt 2"]
  PD3 --> PD4
  PD1 --> PD5["PD5 PH-06, 08, 16, 17 và FR đợt 3"]
  PD4 --> PD5
  PD2 --> PD6["PD6 Tích hợp hệ thống, hiệu năng, pentest, DR, diễn tập di trú"]
  PD3 --> PD6
  PD5 --> PD6
  PD6 --> PD7["PD7 UAT, cắt chuyển, tài liệu vận hành, bàn giao"]
  PD7 --> PD8["PD8 Sau dự án"]
```

Điểm cần thấy ở hình: PD2, PD3, PD4, PD5 đều chỉ cần PD1 cho phần mã của chính chúng (nhờ hợp đồng đã khóa ở PD0); các mũi tên giữa PD2…PD5 là của task tích hợp `TK-INT-*`, kiểm thử và gom kiểm tra. Vì vậy khi có đủ người hoặc tác nhân, có thể mở lane của PD3, PD4 ngay khi PD1 xong, không phải chờ PD2 kết thúc.

### 2.3. Đối chiếu với wave và cổng dự án của D01-02

Phase là nhóm logic, wave là mốc thời gian có nhân lực và hợp đồng. Bảng sau cho biết phase rơi vào wave nào khi theo lịch tham chiếu của D01-02.

| Phase | Wave D01-02 | Cổng dự án | Ghi chú |
|---|---|---|---|
| PD0 | W0 | G0 | Thêm khóa hợp đồng cho cả 20 PH (D01-02 chỉ ghi "hợp đồng") |
| PD1 | W0 cuối, W1 đầu | G1 | PH-12 ở W1 như D01-02; PH-20 đưa lên sớm hơn W2 (Q460) |
| PD2 | W1 | G1 | Như D01-02; PH-13 làm đủ ở đây thay vì tách W1, W2 |
| PD3 | W2 | G2 | PH-07, 10, 14, 18 như D01-02 |
| PD4 | W4 | G4 | PH-09, 11, 15, 19 như D01-02 |
| PD5 | W4 cuối, W5 | G5 | PH-06, 08, 16, 17 như D01-02 |
| PD6 | W3 (cho MVP), lặp ở cuối W4, W5 | G3 | Kiểm thử hệ thống, pentest, DR làm cho từng đợt phát hành |
| PD7 | W3 (MVP), W5 (toàn bộ) | G3, G5 | UAT và cắt chuyển theo đợt |

: Đối chiếu phase với wave và cổng dự án

### 2.4. Vì sao xếp phân hệ như vậy

Thứ tự phân hệ dựa trên số tham chiếu chéo trong khối đặc tả FR (một FR của phân hệ A nhắc API, sự kiện hoặc FR của phân hệ B). Các cặp nặng nhất: PH-15 dùng PH-02 (38 tham chiếu), PH-05 dùng PH-04 (19), PH-20 dùng PH-12 (19), PH-08 dùng PH-07 (14) và PH-06 (13), PH-18 dùng PH-10 (14), PH-17 dùng PH-09 (11), PH-20 dùng PH-03 (11). PH-12 và PH-20 phụ thuộc nhau và được gần như mọi phân hệ dùng, nên vào PD1 cùng nhân nền tảng. PH-13 nhận kiểm toán của mọi phân hệ và PH-01 dùng PH-13 nhiều, nên làm đủ ở PD2. Tham chiếu ngược chiều (phân hệ làm trước dùng phân hệ làm sau, ví dụ PH-04 dùng PH-09) không chặn phần mã vì đi qua hợp đồng; chỉ task tích hợp của cặp đó dời tới phase của bên làm sau.

## 3. Lane

Mười một lane dưới đây ứng với các quy trình của vòng đời phát triển phần mềm. Mỗi lane có thư mục sở hữu (ghi vào CODEOWNERS ở task `TK-INF-00-101`), cổng kiểm chính và đầu ra bàn giao cho lane khác.

### 3.1. Danh sách lane

Bảng dưới nêu từng lane với quy trình tương ứng, vùng thư mục được sửa, đầu vào, đầu ra bàn giao và cổng kiểm chính.

| Lane | Quy trình | Thư mục sở hữu | Đầu vào | Đầu ra bàn giao | Cổng chính |
|---|---|---|---|---|---|
| SPEC | Đặc tả máy đọc, khóa hợp đồng | `datahub/spec/`, nguồn hợp đồng trong `datahub-docs/03-thiet-ke/api`, `csdl` | Bộ tài liệu thiết kế | Gói đặc tả phân hệ, hợp đồng sạch, `san-sang.md` | G1, CI-5 |
| INF | Hạ tầng, CI, môi trường, GitOps | `.github/`, `datahub/deploy/`, `datahub/tools/` | D03-09, D04-02 | Pipeline, môi trường, manifest | CI-7, CI-8, RG-1 |
| DB | CSDL và lớp truy cập dữ liệu | `datahub/services/*/src/main/resources/db/`, gói `*.internal.persistence` | DDL và D03-03 | Changelog Liquibase, entity, repository, test RLS | CI-2, CI-3 |
| SEC | Bảo mật, định danh, phân quyền | `datahub/deploy/keycloak`, `datahub/policy/` (Rego), bộ test bảo mật | D02-08, D03-07 | Realm, vai trò, Rego, kết quả kiểm thử bảo mật | CI-2, CI-7, RG-3 |
| BE | Backend và API | `datahub/services/*` (trừ persistence), `datahub/libs/dh-kernel-*` | Hợp đồng, entity, chính sách quyền | API chạy đúng hợp đồng, sự kiện, kiểm toán | CI-1…CI-5 |
| DS | Design system | `datahub/web/packages/ui`, `i18n` | D03-05, D03-06-00 | Thành phần, mẫu màn, theme | CI-6, CI-9 |
| FE | Giao diện màn hình | `datahub/web/apps/*/src/features/*` | Đặc tả màn D03-06, api-client sinh, thành phần | Màn chạy trên MSW, test, axe | CI-4, CI-6, CI-9 |
| INT | Tích hợp giữa phân hệ và hệ ngoài | Bộ test tích hợp, giả lập hệ ngoài `datahub/tools/gia-lap/` | API và sự kiện của hai phía | Gọi thật thay mock, kiểm thử hợp đồng hai phía | CI-3, CI-5 |
| QA | Kiểm thử và phiên đánh giá | `datahub/tests/e2e`, bước Cucumber, k6 | D05-02, Gherkin | Kịch bản tự động, kết quả đánh giá, đề nghị lật `passes` | CI-9, RG-2, RG-3 |
| OPS | Vận hành, quan sát, tài liệu vận hành | `datahub/deploy/observability`, runbook | NFR, D03-09 | Dashboard, cảnh báo, runbook, D06-02…05 | RG-4 |
| MIG | Di trú hệ cũ, cắt chuyển | `datahub/tools/di-tru/` | Mục ánh xạ hệ cũ của D03-03 | Script di trú, báo cáo đối soát, D06-01 | RG-5 |

: Mười một lane và vùng sở hữu

### 3.2. Bàn giao giữa lane cho một tính năng

Một tính năng (một FR) đi qua các lane theo chuỗi dưới đây. Mỗi mũi tên là một phụ thuộc trong bảng task.

```{.mermaid caption="Chuỗi bàn giao giữa lane cho một FR"}
flowchart TB
  S1["SPEC · gói đặc tả, hợp đồng, san-sang"] --> P["SEC · chính sách quyền PERM của PH"]
  S1 --> D["DB · changeset, entity, test RLS của nhóm bảng FR dùng"]
  S1 --> F0["FE · khung tính năng, api-client, MSW"]
  P --> B["BE · FR: API, nghiệp vụ, sự kiện, kiểm toán"]
  D --> B
  F0 --> F["FE · màn hình của FR trên MSW"]
  B --> I["INT · thay mock bằng phân hệ thật"]
  B --> Q["QA · kịch bản TS: E2E với backend thật, phiên đánh giá"]
  F --> Q
  Q --> SE["SEC · kiểm thử bảo mật của PH"]
  SE --> U["QA · chuẩn bị UAT và hồi quy PH"]
```

Hình cho thấy backend và giao diện của cùng một FR chạy song song sau khi hợp đồng khóa: FE không chờ BE nhờ MSW; QA là nơi hai nhánh gặp nhau. Task tích hợp chỉ cần backend của hai phía.

### 3.3. Chạy nhiều lane cùng lúc

Người điều phối chạy song song bằng cách lấy task "sẵn sàng": task chưa làm mà mọi phụ thuộc đã xong. Quy tắc chọn:

1. Ưu tiên task có cột **Mở khóa** lớn, rồi task có **Cấp** nhỏ, rồi task mức ưu tiên M của D02-05.
2. Mỗi lane giới hạn số task đang làm (WIP) bằng số phiên được cấp cho lane đó. Gợi ý khởi điểm theo bề rộng song song ở mục 6.3: PD1 tám đến mười phiên (DS và BE nhân chiếm nhiều nhất), PD2 trở đi mỗi phân hệ ba đến năm phiên (BE hai, FE một, QA một, DB hoặc SEC luân phiên).
3. Hai phiên không làm cùng lúc hai task cùng sửa một tệp. Trong một lane, task của cùng phân hệ và cùng nhóm bảng hoặc cùng màn hình làm tuần tự; task khác phân hệ chạy song song.
4. Lane SPEC, DB, SEC ngắn và đứng đầu chuỗi; nên cho chúng đi trước một phase so với BE, FE để BE, FE không bị đói việc.
5. Khi tăng số lane, không cắt task nhỏ thêm; mở thêm phân hệ chạy cùng lúc. Kế hoạch cho phép mọi phân hệ của PD2 và PD3 cùng chạy khi PD1 xong.

## 4. Mã task, cột của bảng và luật sinh

Chương này định nghĩa cách đặt mã, ý nghĩa từng cột và luật mà script dùng để sinh task và phụ thuộc. Người viết task nền viết tay cũng theo đúng các luật này.

### 4.1. Mã task

Mã task có dạng `TK-{LANE}-{PH}-{số}`. `{PH}` là `00` cho phần nền dùng chung, `01` đến `20` cho phân hệ. Phần số được chọn để nhìn mã là biết nguồn:

| Lane | Phần số | Ví dụ | Nghĩa |
|---|---|---|---|
| SPEC | `001` gói đặc tả, `002` hợp đồng, `003` DDL, `004` features và Gherkin, `005` quyết định sẵn sàng | `TK-SPEC-07-002` | Khóa hợp đồng PH-07 |
| DB | `001` khung schema, `002…` nhóm bảng theo thứ tự DDL, `090` dữ liệu khởi tạo và kiểm cách ly | `TK-DB-07-002` | Nhóm bảng đầu tiên của PH-07 |
| SEC | `001` chính sách quyền, `002` kiểm thử bảo mật phần phase chính, `003…` phần phase sau | `TK-SEC-07-001` | Rego và vai trò PERM-07 |
| BE | `000` khung mô-đun; `nnn` = số FR; hậu tố `-2` là phần 2 của FR điểm 8 | `TK-BE-07-010` | FR-07-010 |
| FE | `00` khung tính năng; `nn` = số UI; hậu tố `-k` là phần k của màn dài | `TK-FE-04-04-3` | Phần 3 của UI-04-04 |
| QA | `nn` = số TS; hậu tố `-k` là phần phủ FR của phase sau; `99`, `98…` chuẩn bị UAT theo phase | `TK-QA-07-02` | TS-07-02 |
| INT | `001…` theo cặp phân hệ, mỗi task ≤ 6 FR bên tiêu dùng | `TK-INT-15-001` | PH-15 với PH-02 |
| OPS | `001` quan sát, `002…` runbook theo phase | `TK-OPS-07-001` | Dashboard PH-07 |
| MIG | `001` di trú dữ liệu hệ cũ của PH | `TK-MIG-07-001` | Di trú Aita |
| Phần nền 00 | `1nn` task viết tay; `0nn` = số FR-00 (BE, FE); DS `2nn` nguyên tử, `3nn` phức hợp, `4nn` mẫu màn PTN | `TK-DS-00-401` | Mẫu màn PTN-01 |

: Quy ước phần số của mã task theo lane

Mã task không đổi khi sinh lại, trừ khi nguồn đổi số (thêm FR, tách màn). Task bị bỏ vì nguồn bị xóa thì công cụ quản lý giữ lịch sử, bảng mới không còn dòng đó.

### 4.2. Cột của bảng task

Bảng tính `ke-hoach/D04-03-task.xlsx` (trang `Task`) và tệp `ke-hoach/D04-03-task.csv` (UTF-8 có BOM) có cùng các cột sau.

| Cột | Ý nghĩa |
|---|---|
| `ma` | Mã task (mục 4.1) |
| `phase`, `ten_phase` | Mã và tên phase |
| `lane`, `ten_lane` | Mã và tên lane |
| `phan_he`, `du` | Phân hệ và đơn vị triển khai (DU) chứa mã |
| `ten` | Tên task |
| `dau_ra` | Đầu ra kiểm chứng được (điều kiện xong riêng của task, cộng DoD của lane ở mục 5.3) |
| `dan_chieu` | Dẫn chiếu tới FR, US, EP, API, EVT, UI, TS, TC, bảng, mục tài liệu |
| `phu_thuoc` | Phụ thuộc trực tiếp đã rút gọn bắc cầu (dùng để chọn task sẵn sàng) |
| `phu_thuoc_day_du` | Mọi phụ thuộc trước rút gọn (dùng để phân tích ảnh hưởng khi thay đổi) |
| `so_phu_thuoc`, `mo_khoa` | Số phụ thuộc đầy đủ; số task phụ thuộc trực tiếp vào task này |
| `co` | Cỡ S, M, L |
| `cap`, `cap_trong_phase` | Cấp trên chuỗi phụ thuộc toàn kế hoạch và trong phase |
| `fr`, `us`, `api`, `ui`, `evt`, `err`, `ts`, `tc`, `bang` | Mã truy vết tách cột để lọc |
| `epic`, `wave`, `uu_tien` | Từ D02-05 |
| `cong` | Cổng kiểm chính của lane |
| `trang_thai` | Tình trạng đã biết khi sinh (ví dụ task của lát cắt F-07-010 đã xong) |

: Cột của bảng task

### 4.3. Luật sinh task theo lane

Script sinh task phân hệ theo bảng dưới. Mỗi dòng nói nguồn nào sinh ra loại task nào.

| Lane | Nguồn | Task sinh ra |
|---|---|---|
| SPEC | Mỗi phân hệ | Năm task `001…005` |
| DB | DDL của phân hệ (bỏ tệp `_all`, `migrate`), tách khối theo tệp hoặc dấu `@file` và tối đa năm bảng; khối một bảng gộp vào khối trước | Một task khung `001`, một task mỗi khối, một task `090` |
| SEC | Mỗi phân hệ; mỗi phase có FR của phân hệ | `001` chính sách; `002…` kiểm thử bảo mật theo phase |
| BE | Mỗi FR trong FRS (khối đặc tả 17 mục); FR-00 của SRS | Một task mỗi FR, hai task nếu điểm D02-05 là 8; `000` khung mô-đun |
| FE | Mỗi màn `UI-{PH}-nn` của D03-06; FR-00 có phần giao diện | Một task mỗi màn, tách phần theo mục con khi đặc tả màn dài hơn 220 dòng; `00` khung tính năng |
| DS | Mỗi thành phần `CMP-*` có mục riêng ở D03-05-03, D03-05-04; mỗi mẫu `PTN-*` ở D03-06-00 §4 | Một task mỗi thành phần, mỗi mẫu màn |
| QA | Mỗi kịch bản `TS-{PH}-nn` của D05-02 | Một task mỗi kịch bản, thêm phần khi kịch bản phủ FR của phase sau; `99…` chuẩn bị UAT theo phase |
| INT | Mỗi cặp (phân hệ tiêu dùng, phân hệ cung cấp) có tham chiếu chéo trong khối đặc tả FR | Một task cho tối đa sáu FR tiêu dùng cùng phase cần |
| OPS | Mỗi phân hệ; mỗi phase | `001` quan sát; `002…` runbook theo phase |
| MIG | Phân hệ có dữ liệu hệ cũ (PH-01, 02, 03, 04, 05, 07, 10, 12, 19) | `001` di trú dữ liệu |

: Luật sinh task theo lane

### 4.4. Luật phụ thuộc

Mỗi luật dưới đây có lý do là chặn một kiểu làm lại cụ thể.

| Mã luật | Luật | Chặn kiểu làm lại |
|---|---|---|
| PT-01 | Hợp đồng phân hệ (`SPEC-{PH}-002`) cần gói đặc tả `001`, hợp đồng dùng chung `TK-SPEC-00-105` và cổng G1 | Mỗi phân hệ tự định nghĩa lỗi, phân trang, tiêu đề khác nhau |
| PT-02 | `SPEC-003` (DDL) cần `001`; `004` cần `002`, `003`; `005` cần `004` | Chốt quyết định khi hợp đồng còn lỗi |
| PT-03 | Khung mô-đun `BE-{PH}-000` cần khung DU, `SPEC-005` và mọi task BE của FR-00 | Phân hệ tự làm lại đăng nhập, danh sách, kiểm toán, nhập xuất |
| PT-04 | Task DB nhóm bảng cần `DB-001` và nhóm chứa bảng được khóa ngoại trỏ tới | Tạo bảng trước bảng cha, sửa changeset |
| PT-05 | Task BE của FR cần nhóm bảng phục vụ FR đó (theo dòng "FR phục vụ" của D03-03; không có thì `DB-001`), chính sách quyền `SEC-001` và khung mô-đun | Tự sửa entity hay schema trong task nghiệp vụ |
| PT-06 | Task BE cần task BE của FR cùng phân hệ được nhắc ở "Tiền điều kiện" hoặc "Kích hoạt", nếu FR đó không ở đợt sau | Làm nghiệp vụ trên trạng thái chưa có |
| PT-07 | Task BE nhắc API, sự kiện, FR hoặc màn của phân hệ khác thì cần hợp đồng `SPEC-{PH khác}-002`, không cần mã của phân hệ đó | Chờ nhau giữa phân hệ; gọi API chưa ổn định |
| PT-08 | Task BE có khối đặc tả nhắc hệ ngoài (NDXP, VNeID, PayGov, ngân hàng, SMTP, SMS, LLM, SOAP, SFTP, FTPS, Debezium) cần task giả lập tương ứng `TK-INT-00-101…107`; FR runtime của PH-04, 05, 10, 14 cần khung Camel `TK-BE-00-111` | Viết mã gọi hệ ngoài không kiểm thử được |
| PT-09 | Task FE màn hình cần khung tính năng `FE-{PH}-00`, `SPEC-005`, các task DS của thành phần `CMP-*` và mẫu `PTN-*` được nhắc trong đặc tả màn; không cần task BE | Màn tự vẽ thành phần; màn chờ backend |
| PT-10 | Phần k của màn dài cần phần k − 1 | Hai phiên sửa cùng một màn |
| PT-11 | Task QA kịch bản cần task BE của các FR được phủ và task FE của các màn được nhắc, cùng khung E2E `TK-QA-00-101`, `102` | Tự động hóa trên mã chưa xong |
| PT-12 | Task INT cần task BE của các FR tiêu dùng và task BE của FR cung cấp (API theo `x-datahub-fr`, sự kiện theo "Sự kiện phát ra") | Tích hợp khi một phía chưa có |
| PT-13 | Kiểm thử bảo mật, runbook, chuẩn bị UAT của một phase cần mọi task BE, FE, QA của phân hệ trong phase đó | Kiểm thử bảo mật khi còn đổi mã |
| PT-14 | Task nền PD6 cần chuẩn bị UAT của mọi phân hệ MVP và kiểm thử bảo mật của mọi phân hệ; PD7 cần PD6 tương ứng | Pentest, hiệu năng trên hệ chưa đủ |

: Luật phụ thuộc và kiểu làm lại mỗi luật chặn

Khi luật PT-06 tạo vòng (hai FR nhắc nhau làm tiền điều kiện), script bỏ cạnh thêm sau và ghi vào mục 10.3; khi FR mức MVP nhắc FR ở đợt sau làm tiền điều kiện, script bỏ cạnh và ghi vào mục 10.4, vì đó là lệch giữa FR và đợt cần đồng bộ.

### 4.5. Phase của task

Task phân hệ nhận phase chính của phân hệ (mục 2.1). FR có "Mức ưu tiên, đợt" muộn hơn đợt của phân hệ (ví dụ FR-07-010 là "Đợt 2" trong PH-07 thuộc MVP) nhận phase của đợt đó: Đợt 2 là PD4, Đợt 3 là PD5, Đợt sau là PD8. Màn hình nhận phase sớm nhất trong các FR dùng nó. Sau cùng, mỗi task được đẩy tới phase lớn nhất trong các phụ thuộc của nó; task nền viết tay mà đứng sớm hơn phụ thuộc thì script báo lỗi thay vì tự đẩy. Task SPEC `003…005` của phân hệ thuộc PD3 trở đi được xếp sớm hơn một phase để chuẩn bị đi trước.

### 4.6. Rút gọn bắc cầu và cấp

Cột `phu_thuoc` chỉ giữ phụ thuộc không suy ra được từ phụ thuộc khác. Ví dụ `TK-BE-07-010` cần `TK-BE-07-000`, `TK-SEC-07-001`, `TK-DB-07-002`; vì `TK-DB-07-002` đã cần `TK-DB-07-001`, và `TK-DB-07-001` đã cần `TK-BE-07-000`, bảng chỉ ghi `TK-SEC-07-001, TK-DB-07-002`. Cấp được tính trên đồ thị đã rút gọn; task cùng cấp và cùng phase không phụ thuộc nhau nên chạy song song được.

### 4.7. Cỡ task

Cỡ dùng để chia phiên, không dùng để tính tiền.

| Cỡ | BE (theo điểm D02-05) | FE (theo độ dài đặc tả màn) | Khác | Mốc so sánh |
|---|---|---|---|---|
| S | 1–2 điểm | dưới 120 dòng | Khung, cấu hình, một nhóm ≤ 3 bảng | Dưới một giờ |
| M | 3 điểm; phần 2 của FR 8 điểm | 120–260 dòng, phần dưới 300 dòng | Nhóm 4–5 bảng, kịch bản ≤ 10 ca | Như lát cắt F-07-010, khoảng 1,5 giờ |
| L | 5 điểm; phần 1 của FR 8 điểm | trên 260 dòng không tách được | Kịch bản trên 10 ca, task nền lớn | Hai đến ba giờ; tách nếu vượt |

: Cỡ task theo lane

## 5. Cách làm một task trong một phiên

Mọi phiên đi theo quy trình 5 bước đã chọn và hiến chương `datahub/AGENTS.md`. Chương này nói thêm phần riêng của từng lane.

### 5.1. Gói ngữ cảnh theo lane

Phiên chỉ đọc những gì bảng dưới chỉ ra, theo thứ tự; không đọc nguyên một tập tài liệu.

| Lane | Đọc theo thứ tự |
|---|---|
| Mọi lane | `datahub/AGENTS.md`; dòng task trong bảng (đầu ra, dẫn chiếu); `spec/PHnn/AGENTS.md`, `tom-tat.md`, `san-sang.md` |
| SPEC | Khuôn K-GOI-DAC-TA; tệp nguồn hợp đồng hoặc DDL của phân hệ; câu hỏi mở của tập liên quan |
| DB | Đoạn DDL của nhóm bảng; mục đặc tả bảng ở D03-03; test cách ly của phân hệ |
| SEC | Phần PH ở D02-08; mục SEC liên quan ở D03-07 |
| BE | Mục FR trong `features.json`; lát cắt OpenAPI của các API (`cat_lat_openapi.py`); Gherkin story; TC được nhắc; mã mẫu lát cắt F-07-010 |
| DS | Mục thành phần ở D03-05-03 hoặc D03-05-04; bảng token liên quan ở D03-05-02 |
| FE | Mục màn ở D03-06 của phân hệ (đúng phần của task); ảnh hi-fi; kiểu sinh từ api-client |
| INT | Lát cắt hợp đồng của hai phía; FR tiêu dùng; sự kiện liên quan ở AsyncAPI |
| QA | Mục TS và các TC ở D05-02; Gherkin; dữ liệu kiểm thử của tập |
| OPS | NFR của phân hệ; mục tham số 8.2 của FRS; D03-09 phần quan sát |
| MIG | Mục ánh xạ hệ cũ của D03-03; mã LGC liên quan ở D00-03 |

: Gói ngữ cảnh của một phiên theo lane

### 5.2. Các bước của một phiên

Một phiên làm đúng một task theo bảy bước sau; bước 6 là điểm dừng bắt buộc khi hợp đồng có vấn đề.

1. Kiểm task "sẵn sàng": mọi mã ở cột `phu_thuoc` đã xong. Chạy cổng một lần để biết trạng thái xuất phát.
2. Đọc gói ngữ cảnh theo mục 5.1.
3. Viết test trước (bước Gherkin, test đơn vị, test RLS, story thành phần), thấy đỏ.
4. Viết mã tới khi xanh; khi sửa chỉ chạy lại test đỏ, chạy cả bộ một lần cuối.
5. Commit nhỏ theo tầng, ghi `spec/PHnn/tien-do.md`: task, lệnh đã chạy, điều còn lại.
6. Nếu hợp đồng sai hoặc thiếu: ghi `spec/PHnn/hang-cho.md`, dừng task, mở task thay đổi hợp đồng theo mục 8; không tự sửa hợp đồng trong task BE, FE.
7. Mở PR; khi cổng tự động xanh, phiên đánh giá (lane QA) quyết định; chỉ CI hoặc người lật `passes`.

### 5.3. Định nghĩa xong theo lane

Ngoài DoD chung ở D04-02 §7.2, mỗi lane có điều kiện xong riêng.

| Lane | Xong khi |
|---|---|
| SPEC | G1 xanh; không còn câu hỏi mở chặn; oasdiff có mốc |
| DB | Changelog chạy từ đầu trên postgres:18; test RLS đọc và ghi chéo tenant bị chặn; không đổi DDL nguồn |
| SEC | `opa test` phủ mọi quyền của phân hệ; test thiếu quyền sinh đủ; kiểm thử bảo mật không lỗi mức cao |
| BE | CI-1…CI-5 xanh; mọi API của FR có test rò rỉ và thiếu quyền; sự kiện và kiểm toán đúng FRS; Gherkin của story xanh |
| DS | Story đủ tám trạng thái; axe 0 lỗi; chỉ token `--dh-*` |
| FE | CI-6 xanh, độ phủ ≥ 70%; axe 0 lỗi; khớp hi-fi; chạy được trên MSW |
| INT | Kiểm thử hợp đồng hai phía xanh; mock của cặp đã gỡ khỏi đường chạy chính |
| QA | Mọi TC của kịch bản tự động hóa và xanh với backend thật; `danh_gia` ghi kết quả đối chiếu FR |
| OPS | Dashboard, cảnh báo đã nạp qua GitOps; runbook có bước kiểm chứng |
| MIG | Chạy lại hai lần cho cùng kết quả; đối soát số lượng khớp |

: Điều kiện xong riêng của từng lane

### 5.4. Ví dụ chuỗi của một tính năng đã làm

Lát cắt F-07-010 Quản lý nhóm danh mục đã làm xong theo đúng chuỗi này (PR #39, #43), nên dùng làm mẫu. Trong bảng task, `TK-BE-07-010` có `trang_thai` là đã xong.

| Bước | Task | Việc |
|---|---|---|
| 1 | `TK-SPEC-07-001…005` | Gói `datahub/spec/PH07`, vá OpenAPI, DDL kiểm, Gherkin `F-07-010.feature`, quyết định SS-07-01…13 |
| 2 | `TK-SEC-07-001` | Quyền PERM-07-create, PERM-07-update theo D02-08 |
| 3 | `TK-DB-07-002` | Bảng `catalog_group` và nhóm bảng đầu của `ph07_rdm`, test RLS |
| 4 | `TK-BE-07-010` | API-07-007…010, lỗi ERR-07-039, ERR-07-009 |
| 5 | `TK-FE-07-01` | Khung cây nhóm của UI-07-01 |
| 6 | `TK-QA-07-02` | TS-07-02 Nhóm danh mục, phiên đánh giá, G6 người duyệt |

: Chuỗi task của lát cắt F-07-010

## 6. Tổng hợp kế hoạch

Các bảng trong chương này sinh tự động mỗi lần chạy script; không sửa tay.

### 6.1. Số task theo phase và lane

Bảng cho thấy khối lượng mỗi phase rơi vào lane nào; BE và QA chiếm phần lớn từ PD2 trở đi, DS tập trung ở PD1.

<!-- sinh:phase-lane -->
| Phase | SPEC | INF | DB | SEC | BE | DS | FE | INT | QA | OPS | MIG | Tổng |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PD0 Nền móng và khóa hợp đồng | 70 | 10 |  |  |  |  |  |  |  |  |  | 80 |
| PD1 Nhân nền tảng, định danh, tenant |  | 1 | 30 | 10 | 201 | 150 | 80 | 8 | 82 | 6 |  | 568 |
| PD2 MVP kết nối và tích hợp | 12 |  | 67 | 12 | 352 |  | 110 | 16 | 207 | 12 |  | 788 |
| PD3 MVP dữ liệu, sự kiện, vận hành | 12 |  | 50 | 8 | 272 |  | 79 | 16 | 149 | 8 | 9 | 603 |
| PD4 Đợt 2 | 12 |  | 50 | 17 | 308 |  | 116 | 22 | 240 | 17 | 1 | 783 |
| PD5 Đợt 3 |  |  | 51 | 13 | 262 |  | 83 | 22 | 177 | 13 |  | 621 |
| PD6 Tích hợp hệ thống, phi chức năng, ATTT, di trú |  | 1 |  | 3 |  |  |  |  | 2 | 1 | 2 | 9 |
| PD7 Nghiệm thu, tài liệu vận hành, bàn giao |  | 1 |  |  |  |  |  |  | 4 | 5 | 5 | 15 |
| PD8 Sau dự án |  |  |  | 3 | 6 |  | 1 | 3 | 9 | 3 |  | 25 |
| **Tổng** | **106** | **13** | **248** | **66** | **1401** | **150** | **469** | **87** | **870** | **65** | **17** | **3492** |

: Số task theo phase và lane (sinh tự động)
<!-- /sinh:phase-lane -->

### 6.2. Số task theo phân hệ và lane

Bảng dùng để chia đội hoặc chia phiên theo phân hệ.

<!-- sinh:ph-lane -->
| Phân hệ | Phase chính | SPEC | INF | DB | SEC | BE | DS | FE | INT | QA | OPS | MIG | Tổng |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Nền (00) | PD0, PD1, PD6, PD7 | 6 | 13 |  | 9 | 57 | 150 | 38 | 7 | 9 | 8 | 8 | 305 |
| PH-01 | PD2 | 5 |  | 9 | 3 | 61 |  | 18 | 4 | 41 | 3 | 1 | 145 |
| PH-02 | PD2 | 5 |  | 14 | 3 | 67 |  | 18 | 2 | 35 | 3 | 1 | 148 |
| PH-03 | PD2 | 5 |  | 11 | 4 | 60 |  | 19 | 3 | 50 | 4 | 1 | 157 |
| PH-04 | PD2 | 5 |  | 9 | 3 | 65 |  | 25 | 5 | 51 | 3 | 1 | 167 |
| PH-05 | PD2 | 5 |  | 10 | 3 | 69 |  | 19 | 6 | 41 | 3 | 1 | 157 |
| PH-06 | PD5 | 5 |  | 13 | 2 | 63 |  | 19 | 5 | 36 | 2 |  | 145 |
| PH-07 | PD3 | 5 |  | 8 | 3 | 67 |  | 15 |  | 38 | 3 | 1 | 140 |
| PH-08 | PD5 | 5 |  | 11 | 2 | 62 |  | 21 | 3 | 36 | 2 |  | 142 |
| PH-09 | PD4 | 5 |  | 15 | 3 | 65 |  | 23 | 2 | 50 | 3 |  | 166 |
| PH-10 | PD3 | 5 |  | 10 | 3 | 87 |  | 23 | 5 | 38 | 3 | 1 | 175 |
| PH-11 | PD4 | 5 |  | 11 | 2 | 67 |  | 25 | 2 | 36 | 2 |  | 150 |
| PH-12 | PD1 | 5 |  | 15 | 3 | 78 |  | 20 | 1 | 47 | 3 | 1 | 173 |
| PH-13 | PD2 | 5 |  | 14 | 3 | 65 |  | 19 | 2 | 47 | 3 |  | 158 |
| PH-14 | PD3 | 5 |  | 13 | 4 | 61 |  | 18 | 4 | 46 | 4 |  | 155 |
| PH-15 | PD4 | 5 |  | 10 | 3 | 64 |  | 29 | 5 | 44 | 3 |  | 163 |
| PH-16 | PD5 | 5 |  | 12 | 2 | 59 |  | 21 | 8 | 37 | 2 |  | 146 |
| PH-17 | PD5 | 5 |  | 15 | 2 | 63 |  | 22 | 1 | 46 | 2 |  | 156 |
| PH-18 | PD3 | 5 |  | 19 | 3 | 73 |  | 25 | 9 | 54 | 3 |  | 191 |
| PH-19 | PD4 | 5 |  | 14 | 3 | 75 |  | 29 | 1 | 37 | 3 | 1 | 168 |
| PH-20 | PD1 | 5 |  | 15 | 3 | 73 |  | 23 | 12 | 51 | 3 |  | 185 |

: Số task theo phân hệ và lane (sinh tự động)
<!-- /sinh:ph-lane -->

### 6.3. Độ sâu và bề rộng song song

"Số cấp tuần tự trong phase" là số bước nối tiếp tối thiểu nếu có đủ phiên; "số task nhiều nhất ở một cấp" là số phiên tối đa có việc cùng lúc.

<!-- sinh:song-song -->
| Phase | Số task | Số cấp tuần tự trong phase | Số task nhiều nhất ở một cấp | Bề rộng trung bình | Cỡ phổ biến |
|---|---|---|---|---|---|
| PD0 | 80 | 6 | 29 | 13.3 | M |
| PD1 | 568 | 19 | 67 | 29.9 | M |
| PD2 | 788 | 15 | 116 | 52.5 | M |
| PD3 | 603 | 11 | 117 | 54.8 | M |
| PD4 | 783 | 13 | 219 | 60.2 | M |
| PD5 | 621 | 12 | 115 | 51.8 | M |
| PD6 | 9 | 4 | 3 | 2.2 | M |
| PD7 | 15 | 3 | 7 | 5.0 | M |
| PD8 | 25 | 3 | 15 | 8.3 | M |

: Độ sâu và bề rộng song song của từng phase (sinh tự động)
<!-- /sinh:song-song -->

### 6.4. Chuỗi phụ thuộc dài nhất

Chuỗi dưới đây quyết định số bước tối thiểu của toàn kế hoạch dù mở bao nhiêu lane; rút ngắn kế hoạch thì rút ngắn task trên chuỗi này trước.

<!-- sinh:duong-gang -->
| Bước | Task | Phase | Lane | Tên |
|---|---|---|---|---|
| 1 | TK-INF-00-101 | PD0 | INF | Bố cục cây mã datahub/ cho cả 8 DU |
| 2 | TK-INF-00-102 | PD0 | INF | Cổng CI-1 và CI-2 dạng workflow tái dùng theo đường dẫn |
| 3 | TK-INF-00-104 | PD0 | INF | Cổng CI-4 độ phủ và CI-6 giao diện |
| 4 | TK-DS-00-104 | PD1 | DS | Storybook, kiểm thử thành phần và axe |
| 5 | TK-DS-00-201 | PD1 | DS | Thành phần CMP-Button |
| 6 | TK-DS-00-202 | PD1 | DS | Thành phần CMP-IconButton |
| 7 | TK-DS-00-204 | PD1 | DS | Thành phần CMP-CopyButton |
| 8 | TK-DS-00-209 | PD1 | DS | Thành phần CMP-CodeText |
| 9 | TK-DS-00-238 | PD1 | DS | Thành phần CMP-SecretRefField |
| 10 | TK-DS-00-246 | PD1 | DS | Thành phần CMP-MaskedValue |
| 11 | TK-DS-00-317 | PD1 | DS | Thành phần CMP-DescriptionList |
| 12 | TK-DS-00-328 | PD1 | DS | Thành phần CMP-DataTable |
| 13 | TK-DS-00-330 | PD1 | DS | Thành phần CMP-CodeEditor |
| 14 | TK-DS-00-331 | PD1 | DS | Thành phần CMP-JsonViewer |
| 15 | TK-DS-00-332 | PD1 | DS | Thành phần CMP-LogViewer |
| 16 | TK-DS-00-411 | PD1 | DS | Mẫu màn PTN-11 Giám sát thời gian thực và tra log |
| 17 | TK-FE-00-090 | PD1 | FE | FR-00-090 Di trú dữ liệu của hệ cũ (phía giao diện) |
| 18 | TK-FE-04-00 | PD2 | FE | Khung tính năng PH-04 trên dh-console |
| 19 | TK-FE-04-04 | PD2 | FE | UI-04-04 Trình thiết kế luồng · phần 1/4: Mục đích và phạm vi; Wireframe tổng thể (màn 1440 × 900); Lưới bố cụ |
| 20 | TK-FE-04-04-2 | PD2 | FE | UI-04-04 Trình thiết kế luồng · phần 2/4: ④ Canvas; Tương tác chuột trên canvas; Kéo thả; Menu ngữ cảnh |
| 21 | TK-FE-04-04-3 | PD2 | FE | UI-04-04 Trình thiết kế luồng · phần 3/4: ⑤ Inspector; ⑥ Bảng dưới; Phím tắt; Chế độ YAML và Chia đôi… |
| 22 | TK-FE-04-04-4 | PD2 | FE | UI-04-04 Trình thiết kế luồng · phần 4/4: Hoàn tác, làm lại; Gửi duyệt; Ngân sách hiệu năng; Tiêu chí nghiệm t |
| 23 | TK-QA-04-05 | PD2 | QA | TS-04-05 Phiên bản, lưu nháp, ETag, phiên soạn, gộp ba bên · phần PD2 |
| 24 | TK-QA-04-99 | PD2 | QA | Chuẩn bị UAT và hồi quy PH-04 |
| 25 | TK-QA-00-110 | PD6 | QA | Kiểm thử tích hợp hệ thống ba luồng chính |
| 26 | TK-QA-00-122 | PD7 | QA | Viết D05-05 Kế hoạch UAT |
| 27 | TK-QA-00-123 | PD7 | QA | Chạy UAT tại tỉnh thí điểm |
| 28 | TK-MIG-00-114 | PD7 | MIG | Cắt chuyển khối Thanh toán PayGov khỏi hệ cũ |

: Chuỗi phụ thuộc dài nhất toàn kế hoạch: 28 task nối tiếp (sinh tự động)
<!-- /sinh:duong-gang -->

### 6.5. Thống kê lần sinh

<!-- sinh:thong-ke -->
| Chỉ số | Giá trị |
|---|---|
| Tổng số task | 3492 |
| Task sinh từ FR (BE) | 1324 |
| Task màn hình (FE) | 411 |
| Task kịch bản kiểm thử (QA theo TS) | 824 |
| Task tích hợp giữa phân hệ (INT) | 80 |
| Cạnh phụ thuộc trước khi rút gọn bắc cầu | 25029 |
| Cạnh phụ thuộc giữ lại trong bảng | 17065 |
| Cạnh FR cùng phân hệ bị gỡ vì tạo vòng | 2 |
| Chuỗi phụ thuộc dài nhất | 28 task |

: Thống kê lần sinh gần nhất
<!-- /sinh:thong-ke -->

## 7. Task nền viết tay

Task nền là phần không sinh được từ tài liệu phân hệ: kho mã, CI, môi trường, nhân dùng chung, giả lập hệ ngoài, việc toàn hệ ở cuối. Task nền sinh tự động (thành phần DS, mẫu màn, FR-00) chỉ có trong phụ lục.

### 7.1. PD0 Nền móng và khóa hợp đồng

<!-- sinh:nen-pd0 -->
| Mã | Lane | Tên | Đầu ra kiểm chứng được | Phụ thuộc |
|---|---|---|---|---|
| TK-INF-00-101 | INF | Bố cục cây mã datahub/ cho cả 8 DU | Thư mục services/{dh-connect,dh-integration,dh-runtime,dh-data,dh-platform,dh-portal,dh-payment,dh-assist}, libs/, web/, deploy/, tools/; Maven parent và BOM ghim phiên bản; npm workspaces; CODEOWNERS theo lane; README mỗi thư mục | — |
| TK-INF-00-102 | INF | Cổng CI-1 và CI-2 dạng workflow tái dùng theo đường dẫn | Workflow build Maven (Error Prone, NullAway, Spotless), unit test, ArchUnit, Modulith verify, Squawk lint migration, opa test; chạy theo đường dẫn thay đổi; ≤ 5 phút | TK-INF-00-101 |
| TK-INF-00-103 | INF | Cổng CI-3 kiểm thử tích hợp và rò rỉ tenant | Failsafe + Testcontainers (postgres:18, Kafka, Keycloak, Valkey) dùng chung; kiểm tra RLS sau migration; meta-test mọi endpoint có test rò rỉ | TK-INF-00-102 |
| TK-INF-00-104 | INF | Cổng CI-4 độ phủ và CI-6 giao diện | JaCoCo ≥ 80% (nghiệp vụ), Vitest coverage ≥ 70%, độ phủ phần thay đổi ≥ 80%; tsc, ESLint max-warnings 0, Stylelint, Prettier, build Vite, kiểm kích thước gói | TK-INF-00-102 |
| TK-INF-00-105 | INF | Cổng CI-5 hợp đồng | Spectral bộ luật Datahub (build/tools/spectral.yaml) + OWASP API, oasdiff chặn thay đổi phá vỡ, kiểm sinh mã khách không lệch, Apicurio tương thích BACKWARD | TK-INF-00-101 |
| TK-INF-00-106 | INF | Cổng CI-7, CI-8, CI-9 | Semgrep, CodeQL, Trivy fs/config/image, gitleaks toàn lịch sử (có allowlist biến test), cosign ký ảnh, SBOM CycloneDX, SLSA L2; khung E2E Playwright + axe + Lighthouse trên môi trường tạm | TK-INF-00-102 |
| TK-INF-00-107 | INF | Môi trường phát triển cục bộ (compose) | Compose chạy được bằng một lệnh: PostgreSQL 18 (pg-core, pg-payment), Kafka KRaft, Apicurio, Keycloak, OPA, APISIX + Coraza, Valkey, OpenBao, Garage S3, Mailpit, WireMock, LGTM; dữ liệu mồi tenant T90–T99 | TK-INF-00-101 |
| TK-INF-00-108 | INF | Nền K8s: Kustomize/Helm cho DU, namespace, vùng mạng | Chart/kustomize base cho 8 DU và thành phần nền; namespace theo D03-09; NetworkPolicy vùng Z0–Z7 mặc định từ chối; Pod Security restricted | TK-INF-00-101 |
| TK-INF-00-109 | INF | GitOps Argo CD, kho cấu hình và Kyverno | Argo CD ApplicationSet theo môi trường; kho dh-flows-{tenant}, dh-config-{tenant} (ADR-068); Kyverno xác minh chữ ký cosign và chặn ảnh ngoài Harbor | TK-INF-00-108, TK-INF-00-106 |
| TK-INF-00-110 | INF | Renovate và chính sách ghim phiên bản | renovate.json theo D04-02 §8.3; nhóm bản vá Spring Boot/Modulith/Camel; cấm hạ phiên bản; Harbor proxy Maven/npm tránh giới hạn tốc độ | TK-INF-00-101 |
| TK-SPEC-00-101 | SPEC | Tổng quát hóa bộ công cụ gói đặc tả cho 20 phân hệ | cat_lat_openapi.py, sinh_features.py, g1_dac_ta.py đọc goi.yaml bất kỳ PH; khuôn K-GOI-DAC-TA áp được không sửa tay; thử trên PH-07 và một PH có DDL nhiều tệp (PH-01) | TK-INF-00-101 |
| TK-SPEC-00-102 | SPEC | Cổng G1 đặc tả cho mọi spec/PHnn trong CI | Workflow chạy G1 theo PH thay đổi: Spectral 0 lỗi, DDL áp được trên postgres:18, kiem_tra_ma.py sạch lỗi mới, Gherkin parse được (kiem_tra_gherkin.mjs) | TK-SPEC-00-101, TK-INF-00-105 |
| TK-SPEC-00-103 | SPEC | Harness phiên AI: khởi tạo, viết mã, đánh giá | Quy trình 5 bước thành lệnh: phiên khởi tạo dựng gói, phiên viết làm một task, phiên đánh giá chạy G4 và ghi danh_gia; passes chỉ CI hoặc người lật; mẫu tien-do.md, hang-cho.md | TK-SPEC-00-101 |
| TK-SPEC-00-104 | SPEC | Dọn lỗi tài liệu còn ghi ngoại lệ trước khi khóa hợp đồng | kiem_tra_ngoai_le.txt và chay_ddl_ngoai_le.txt rút về 0 hoặc mỗi dòng có lý do; OpenAPI không trùng khóa; ghi kết quả vào D00-03-01 | — |
| TK-SPEC-00-105 | SPEC | Hợp đồng dùng chung contracts/common | Schema dùng chung một nơi: Problem RFC 9457 với ERR-00, phân trang page/size và cursor, tiêu đề If-Match, Idempotency-Key, X-Request-Id, ETag; CloudEvents ce_*; các OpenAPI phân hệ $ref tới đây | TK-SPEC-00-104 |
| TK-SPEC-00-106 | SPEC | Chuỗi sinh mã từ hợp đồng | Sinh @datahub/api-client theo PH (openapi-typescript), sinh interface server và DTO record Java (interfaceOnly), sinh MSW handler từ ví dụ OpenAPI; CI-5 kiểm không lệch | TK-SPEC-00-105 |

: Task nền viết tay của PD0
<!-- /sinh:nen-pd0 -->

### 7.2. PD1 Nhân nền tảng

<!-- sinh:nen-pd1 -->
| Mã | Lane | Tên | Đầu ra kiểm chứng được | Phụ thuộc |
|---|---|---|---|---|
| TK-SEC-00-101 | SEC | Keycloak: realm theo tenant, client, chính sách mật khẩu và phiên | Realm mẫu sinh theo tenant; client console/portal (PKCE), client máy; mật khẩu ≥ 14 ký tự, MFA, khóa phiên 15 phút, vô hiệu sau 45 ngày; claim tenant, perms | TK-INF-00-107 |
| TK-SEC-00-102 | SEC | OPA: khung bundle và quy ước Rego PERM-* | Bundle OPA theo PH, quy ước tên gói, dữ liệu vai trò ↔ quyền từ D02-08, opa test trong CI-2, mặc định từ chối | TK-INF-00-102 |
| TK-SEC-00-103 | SEC | OpenBao: khóa theo tenant, ký, mã hóa cột | Đường dẫn kv/dh/{tenant}/…, transit ký và mã hóa, chính sách theo DU; thư viện khách trong nhân; xoay khóa | TK-INF-00-107 |
| TK-SEC-00-104 | SEC | APISIX + Coraza: lớp biên ngoài và cổng trong | apisix-ext (dh-edge, Z1) và apisix-int (dh-gateway, Z2); TLS, WAF CRS, giới hạn tốc độ nền, xác thực JWT ở biên; cấu hình qua GitOps | TK-INF-00-108 |
| TK-SEC-00-105 | SEC | Ma trận phân quyền thành bộ kiểm thử sinh | Từ D02-08 sinh bảng vai trò × PERM × operation; sinh test thiếu quyền (CC-TEST-04) cho mọi operation có x-datahub-permission | TK-SEC-00-102, TK-SPEC-00-106 |
| TK-SEC-00-106 | SEC | Danh mục kiểm tra review bảo mật và đa tenant vào mẫu PR | Mẫu PR có danh mục D04-02 §5.4, §5.5; CODEOWNERS bắt buộc người duyệt cho IAM, RLS, hợp đồng, test, cấu hình bảo mật | TK-INF-00-101 |
| TK-BE-00-101 | BE | dh-kernel-web: lỗi RFC 9457, mã ERR, tương quan yêu cầu | Một @RestControllerAdvice; ngoại lệ nghiệp vụ mang mã ERR-nn-nnn; type https://datahub.gov.vn/errors/…; X-Request-Id; phân trang page/size và cursor; ETag W/"{version}" | TK-SPEC-00-105, TK-INF-00-102 |
| TK-BE-00-102 | BE | dh-kernel-security: JWT, ngữ cảnh tenant, kiểm quyền | Resource server RS256; đọc tenant và perms từ token (không từ thân); chú thích kiểm quyền mặc định từ chối; khách OPA khi cần chính sách dữ liệu; ERR-00-401/403/003 | TK-BE-00-101, TK-SEC-00-101, TK-SEC-00-102 |
| TK-BE-00-103 | BE | dh-kernel-persistence: RLS theo giao dịch, khóa lạc quan, Liquibase | set_config('app.tenant_id', …, true) đầu mỗi giao dịch kể cả pool; cột version; kiểu chuẩn T-*; runner Liquibase đọc changelog sinh từ DDL; ArchUnit cấm vai BYPASSRLS, cấm SQL ghép chuỗi | TK-BE-00-101 |
| TK-BE-00-104 | BE | dh-kernel-idempotency | Bảng idempotency_key chuẩn theo phân hệ, bộ lọc Idempotency-Key cho lệnh tạo, ERR-00-422-IDEMPOTENCY, ERR-00-428 | TK-BE-00-103 |
| TK-BE-00-105 | BE | dh-kernel-messaging: outbox, inbox, CloudEvents trên Kafka | Outbox giao dịch → Kafka, inbox chống trùng; CloudEvents nhị phân ce_*, ce_dhtenant; serde Apicurio; tên topic {tenant}.{miền}.{thực-thể}.{sự-kiện}.v{n}; DLQ {tenant}.ops.dlq.v1 kèm header PH-18 | TK-BE-00-103, TK-INF-00-107 |
| TK-BE-00-106 | BE | dh-kernel-audit: ghi kiểm toán chuẩn | API ghi kiểm toán một dòng lệnh; bản ghi đủ trường FR-00 nhóm kiểm toán; phát lên topic audit để PH-13 nhận; không ghi dữ liệu nhạy cảm | TK-BE-00-105 |
| TK-BE-00-107 | BE | dh-kernel-param: khách kho tham số | Đọc khóa {PH}.{nhóm}.{tên} từ kho PH-18 với bộ đệm ≤ 60 giây; khi PH-18 chưa chạy dùng giá trị mặc định khai ở mục 8.2 FRS (tệp mặc định sinh) | TK-BE-00-101 |
| TK-BE-00-108 | BE | dh-kernel-test: bộ kiểm thử dùng chung | Testcontainers base; sinh test rò rỉ chéo tenant và thiếu quyền từ OpenAPI; tenant T90–T99; tiện ích JWT thử (khóa sinh lúc chạy, không đặt tên key/token/secret) | TK-BE-00-102, TK-BE-00-103, TK-SEC-00-105 |
| TK-BE-00-109 | BE | dh-kernel-observability | Log JSON có tenant, request-id, không ghi token; OpenTelemetry trace và metric chuẩn tên; health/readiness | TK-BE-00-101 |
| TK-BE-00-110 | BE | dh-kernel-file: lưu tệp đối tượng | Tải lên/xuống S3 (Garage, Ceph RGW), bucket dh-{tenant}-{mô-đun}-{mục-đích}, URL ký ngắn hạn, kiểm loại và kích thước tệp, quét mã độc qua hàng đợi | TK-BE-00-103 |
| TK-BE-00-111 | BE | Khung Camel Quarkus cho dh-runtime | Template route chuẩn, error handler và DLQ theo PH-18, ngữ cảnh tenant, metric route; build JVM và native (CI-8); catalog khớp Camel Quarkus 3.33.x | TK-BE-00-105, TK-BE-00-109 |
| TK-BE-00-121 | BE | Khung DU dh-connect (PH-01, 02, 03, 15 phần máy chủ) | Ứng dụng Spring Boot 4 + Modulith rỗng dùng dh-kernel-*, cấu hình bảo mật, ArchUnit, ảnh container, manifest K8s, health | TK-BE-00-102, TK-BE-00-106, TK-BE-00-109, TK-INF-00-108 |
| TK-BE-00-122 | BE | Khung DU dh-integration (PH-04, 05, 10, 14 control plane) | Như TK-BE-00-121 cho dh-integration; khách GitOps tạo commit vào kho dh-flows (không ra lệnh trực tiếp dh-runtime) | TK-BE-00-121, TK-INF-00-109 |
| TK-BE-00-123 | BE | Khung DU dh-runtime | Ứng dụng Camel Quarkus rỗng dùng TK-BE-00-111, nạp route từ kho GitOps | TK-BE-00-111, TK-INF-00-109 |
| TK-BE-00-124 | BE | Tách nhân dùng chung khỏi dh-data | Chuyển vn.datahub.data.shared.* của lát cắt PH-07 sang dh-kernel-*; dh-data chạy lại xanh G1–G5 không đổi hành vi F-07-010 | TK-BE-00-108, TK-BE-00-121 |
| TK-BE-00-125 | BE | Khung DU dh-platform (PH-11, 12, 13, 16, 18, 20) | Như TK-BE-00-121 cho dh-platform | TK-BE-00-121 |
| TK-BE-00-126 | BE | Khung DU dh-portal, dh-payment, dh-assist | Ba ứng dụng rỗng như TK-BE-00-121; dh-payment nối cụm pg-payment tách riêng (Q340) | TK-BE-00-121 |
| TK-DS-00-101 | DS | Design token thành biến CSS và theme antd v6 | Sinh --dh-* từ D03-05-02 (sáng, tối, tương phản cao); ConfigProvider theme; lint cấm màu và px viết cứng; chỉ tầng ngữ nghĩa | TK-INF-00-101 |
| TK-DS-00-102 | DS | Vật liệu Liquid Glass | Lớp kính cho điều hướng và lớp nổi, nền đặc cho nội dung dày; giảm trong suốt và giảm chuyển động theo tùy chọn hệ điều hành; đạt tương phản WCAG 2.2 AA | TK-DS-00-101 |
| TK-DS-00-103 | DS | Biểu tượng Lucide và gói i18n vi-VN | @datahub/i18n với không gian tên theo PH, định dạng ngày giờ, số, tiền VNĐ; bọc Lucide theo CMP-Icon | TK-DS-00-101 |
| TK-DS-00-104 | DS | Storybook, kiểm thử thành phần và axe | Storybook cho @datahub/ui; mỗi thành phần có story theo tám trạng thái, Vitest + Testing Library, axe 0 lỗi; chụp ảnh so sánh | TK-DS-00-101, TK-INF-00-104 |
| TK-FE-00-101 | FE | Khung ứng dụng dh-console | Bố cục D03-06-00 §2: thanh bên kính, đầu trang, breadcrumb, cây menu theo quyền, route tiếng Việt, liên kết sâu, khóa chiều cao cuộn trong khung | TK-DS-00-102, TK-DS-00-103 |
| TK-FE-00-102 | FE | Đăng nhập OIDC PKCE và quản lý phiên trên giao diện | Token chỉ trong bộ nhớ, làm mới im lặng, đăng xuất, cảnh báo và khóa phiên 15 phút, quay về trang cũ sau đăng nhập | TK-FE-00-101, TK-SEC-00-101 |
| TK-FE-00-103 | FE | Lớp gọi API và hiển thị lỗi | openapi-fetch + TanStack Query; tự gắn If-Match, Idempotency-Key; ánh xạ code lỗi → thông báo i18n; thử lại có giới hạn | TK-FE-00-101, TK-SPEC-00-106 |
| TK-FE-00-104 | FE | Ngữ cảnh tenant và quyền trên giao diện | Chọn tenant cho vai cấp nền tảng, ẩn hoặc khóa hành động theo perms và allowedActions | TK-FE-00-102 |
| TK-FE-00-105 | FE | Khung ứng dụng dh-portal (cổng nhà phát triển) | Ứng dụng riêng dùng chung @datahub/ui, i18n, api-client; bố cục PTN-14; truy cập ẩn danh có giới hạn | TK-FE-00-101 |
| TK-QA-00-101 | QA | Khung E2E Playwright và dữ liệu kiểm thử | Dự án Playwright dùng chung, đăng nhập theo vai bằng tài khoản mồi, dựng và dọn tenant T90–T99, axe trên mọi màn chạm tới | TK-INF-00-106, TK-FE-00-102 |
| TK-QA-00-102 | QA | Bước Cucumber dùng chung tiếng Việt | Cucumber-JVM 7 # language: vi; thư viện bước chung cho FR-00 (đăng nhập, danh sách, lỗi, kiểm toán); chạy được Gherkin us-*.feature của D02-05 | TK-BE-00-108 |
| TK-QA-00-103 | QA | Khung kiểm thử hiệu năng k6 | Kịch bản k6 mẫu, tenant tổng hợp T01–T34 (testTenant = true), xuất số đo về Grafana | TK-INF-00-107 |
| TK-INT-00-101 | INT | Giả lập Nền tảng chia sẻ dữ liệu quốc gia (NDXP, Agent Node) và CSDL quốc gia | WireMock/ứng dụng giả có kịch bản thành công, chậm, lỗi, chữ ký sai; hợp đồng theo NĐ 278/2025 | TK-INF-00-107 |
| TK-INT-00-102 | INT | Giả lập VNeID | OIDC giả lập VNeID cho đăng nhập công dân/cán bộ khi FR cần | TK-INF-00-107 |
| TK-INT-00-103 | INT | Giả lập PayGov và ngân hàng | Giả lập cổng thanh toán và đối tác: tạo giao dịch, callback ký số, đối soát tệp | TK-INF-00-107 |
| TK-INT-00-104 | INT | Giả lập thư điện tử và SMS | Mailpit, SMS giả có API tra hộp thư cho kiểm thử | TK-INF-00-107 |
| TK-INT-00-105 | INT | Giả lập mô hình ngôn ngữ | Máy chủ LLM giả trả lời xác định theo kịch bản, đo token, mô phỏng lỗi và chậm | TK-INF-00-107 |
| TK-INT-00-106 | INT | HTTT giả nhiều giao thức | HTTT giả REST, SOAP, SFTP, FTPS, CSDL nguồn để kiểm thử bộ điều hợp và luồng | TK-INF-00-107 |
| TK-INT-00-107 | INT | Nguồn CDC Debezium mẫu | PostgreSQL nguồn + Debezium Connect phát thay đổi vào Kafka | TK-INF-00-107 |
| TK-OPS-00-101 | OPS | Ngăn quan sát LGTM | OTel Collector, Loki, Grafana, Tempo, Mimir; dashboard nền theo DU; cảnh báo nền (CPU, bộ nhớ, lỗi 5xx, độ trễ, Kafka lag) | TK-INF-00-108 |
| TK-OPS-00-102 | OPS | Sao lưu, khôi phục và WORM | pgBackRest cho pg-core, pg-payment; bucket WORM Ceph RGW tách khỏi sao lưu; kiểm khôi phục tự động hằng tuần trên TEST | TK-INF-00-108 |
| TK-INF-00-111 | INF | Môi trường DEV và TEST dùng chung | Cụm DEV, TEST theo HT-A thu nhỏ; triển khai tự động từ main qua Argo CD; kiểm thử khói sau triển khai (RG-1) | TK-INF-00-109, TK-OPS-00-101 |

: Task nền viết tay của PD1
<!-- /sinh:nen-pd1 -->

### 7.3. PD6 Tích hợp hệ thống, phi chức năng, ATTT, di trú

<!-- sinh:nen-pd6 -->
| Mã | Lane | Tên | Đầu ra kiểm chứng được | Phụ thuộc |
|---|---|---|---|---|
| TK-INF-00-112 | INF | Môi trường STAGING, PERF, PROD và DR tỉnh thí điểm | Hai site active–standby theo ADR-034, quy mô QM-VUA; sao chép PostgreSQL, Kafka MirrorMaker, Ceph đa site; cấu hình bằng GitOps | TK-INF-00-111 |
| TK-QA-00-110 | QA | Kiểm thử tích hợp hệ thống ba luồng chính | Tự động hóa ba luồng SAD §7.4 (HTTT gọi API qua APISIX, phát hành luồng, phát và nhận sự kiện) trên STAGING với mọi PH MVP | TK-INF-00-112, TK-QA-01-99, TK-QA-02-99, TK-QA-03-99, TK-QA-04-99, TK-QA-05-99, TK-QA-07-99, TK-QA-10-99, TK-QA-12-99, TK-QA-13-99, TK-QA-14-99, TK-QA-18-99, TK-QA-20-99 |
| TK-QA-00-111 | QA | Kiểm thử hiệu năng toàn hệ | k6 theo NFR-00 và NFR từng PH ở quy mô QM-VUA (GĐ-01…07), 34 tenant tổng hợp; báo cáo điểm nghẽn | TK-QA-00-110, TK-QA-00-103 |
| TK-SEC-00-110 | SEC | Kiểm thử xâm nhập độc lập | Pentest hộp xám API, giao diện, biên, đa tenant; khắc phục lỗi mức cao trước RG-4 | TK-QA-00-110, TK-SEC-06-002, TK-SEC-08-002, TK-SEC-09-002, TK-SEC-11-002, TK-SEC-15-002, TK-SEC-16-002, TK-SEC-17-002, TK-SEC-19-002 |
| TK-SEC-00-111 | SEC | Bằng chứng hồ sơ cấp độ 3 | Đối chiếu 18 nhóm TCVN 14423:2026 cấp 3 với biện pháp đã chạy; thu bằng chứng (cấu hình, log, kết quả test) cho hồ sơ D03-08 | TK-SEC-00-110 |
| TK-SEC-00-112 | SEC | Bằng chứng đánh giá tác động dữ liệu cá nhân | Hồ sơ DPIA theo NĐ 356/2025 lấy số liệu thật từ PH-09 (phân loại, mục đích, lưu giữ) | TK-SEC-00-110 |
| TK-OPS-00-110 | OPS | Diễn tập DR và khôi phục tenant | Chuyển site, đo RPO/RTO theo TPH, khôi phục một tenant từ sao lưu; biên bản diễn tập | TK-INF-00-112, TK-OPS-00-102 |
| TK-MIG-00-102 | MIG | Định tuyến song song hệ cũ và hệ mới (strangler) | Tuyến APISIX chuyển dần theo nhóm dịch vụ, có cờ quay lui; đối chiếu kết quả hai hệ trên lưu lượng thật có che dữ liệu | TK-SEC-00-104, TK-INF-00-112 |
| TK-MIG-00-103 | MIG | Diễn tập di trú hai lần tại tỉnh thí điểm | Chạy toàn bộ TK-MIG-* trên STAGING hai lần, báo cáo đối chiếu 100% khớp hoặc sai khác có giải trình (điều kiện RG-5) | TK-MIG-00-102, TK-MIG-01-001, TK-MIG-02-001, TK-MIG-03-001, TK-MIG-04-001, TK-MIG-05-001, TK-MIG-07-001, TK-MIG-10-001, TK-MIG-12-001, TK-MIG-19-001 |

: Task nền viết tay của PD6
<!-- /sinh:nen-pd6 -->

### 7.4. PD7 Nghiệm thu, tài liệu vận hành, bàn giao

Các tài liệu D05-03, D05-04, D05-05, D06-01 đến D06-05 chỉ viết khi đã có mã chạy, theo quy tắc của chủ đầu tư ngày 26/11/2026; vì vậy chúng là task của PD7 và lấy số liệu từ hệ thật.

<!-- sinh:nen-pd7 -->
| Mã | Lane | Tên | Đầu ra kiểm chứng được | Phụ thuộc |
|---|---|---|---|---|
| TK-QA-00-120 | QA | Viết D05-03 Kế hoạch kiểm thử hiệu năng | Tài liệu theo dàn ý, lấy số đo thật từ TK-QA-00-111 | TK-QA-00-111 |
| TK-QA-00-121 | QA | Viết D05-04 Kế hoạch kiểm thử bảo mật | Tài liệu theo dàn ý, lấy kết quả pentest và CI-7…9 | TK-SEC-00-110 |
| TK-QA-00-122 | QA | Viết D05-05 Kế hoạch UAT | Gom UAT-nn của 20 tập D05-02, lịch, vai trò, biên bản mẫu | TK-QA-00-110 |
| TK-QA-00-123 | QA | Chạy UAT tại tỉnh thí điểm | Biên bản UAT ký theo D05-05; 0 lỗi S1, S2 còn mở (RG-4) | TK-QA-00-122, TK-OPS-00-110 |
| TK-OPS-00-120 | OPS | Viết D06-01 Kế hoạch di trú và cắt chuyển | Lấy kết quả diễn tập TK-MIG-00-103 | TK-MIG-00-103 |
| TK-OPS-00-121 | OPS | Viết D06-02 Hướng dẫn cài đặt | Từ manifest, GitOps và môi trường thật; cài lại được trên cụm trắng | TK-INF-00-112 |
| TK-OPS-00-122 | OPS | Viết D06-03 Hướng dẫn vận hành | Gom runbook TK-OPS-{PH}-002 của 20 phân hệ, dashboard, cảnh báo, sao lưu, DR | TK-OPS-00-110 |
| TK-OPS-00-123 | OPS | Viết D06-04 Hướng dẫn sử dụng | Theo màn hình đã chạy, ảnh chụp thật từ E2E | TK-QA-00-110 |
| TK-OPS-00-124 | OPS | Viết D06-05 Tài liệu đào tạo | Giáo trình theo vai trò D02-08, bài thực hành trên tenant đào tạo | TK-OPS-00-123 |
| TK-MIG-00-110 | MIG | Cắt chuyển khối Bus và Productivity Tooling khỏi hệ cũ | Chuyển toàn bộ lưu lượng nhóm sang Datahub theo kế hoạch D06-01, theo dõi 14 ngày, tắt thành phần hệ cũ tương ứng, biên bản cắt chuyển (RG-5) | TK-QA-00-123, TK-OPS-00-120 |
| TK-MIG-00-111 | MIG | Cắt chuyển khối Hub Pulsar khỏi hệ cũ | Chuyển toàn bộ lưu lượng nhóm sang Datahub theo kế hoạch D06-01, theo dõi 14 ngày, tắt thành phần hệ cũ tương ứng, biên bản cắt chuyển (RG-5) | TK-QA-00-123, TK-OPS-00-120 |
| TK-MIG-00-112 | MIG | Cắt chuyển khối API Management khỏi hệ cũ | Chuyển toàn bộ lưu lượng nhóm sang Datahub theo kế hoạch D06-01, theo dõi 14 ngày, tắt thành phần hệ cũ tương ứng, biên bản cắt chuyển (RG-5) | TK-QA-00-123, TK-OPS-00-120 |
| TK-MIG-00-113 | MIG | Cắt chuyển khối Danh mục dùng chung Aita khỏi hệ cũ | Chuyển toàn bộ lưu lượng nhóm sang Datahub theo kế hoạch D06-01, theo dõi 14 ngày, tắt thành phần hệ cũ tương ứng, biên bản cắt chuyển (RG-5) | TK-QA-00-123, TK-OPS-00-120 |
| TK-MIG-00-114 | MIG | Cắt chuyển khối Thanh toán PayGov khỏi hệ cũ | Chuyển toàn bộ lưu lượng nhóm sang Datahub theo kế hoạch D06-01, theo dõi 14 ngày, tắt thành phần hệ cũ tương ứng, biên bản cắt chuyển (RG-5) | TK-QA-00-123, TK-OPS-00-120 |
| TK-INF-00-130 | INF | Bàn giao mã nguồn sang GitLab on-prem | Chuyển kho, CI tương đương (GitLab CI), Harbor, tài liệu build; kiểm build lại từ đầu trên hạ tầng chủ đầu tư | TK-OPS-00-121 |

: Task nền viết tay của PD7
<!-- /sinh:nen-pd7 -->

## 8. Quản lý thay đổi để không làm lại

Hợp đồng đã khóa ở PD0 vẫn có thể phải đổi khi viết mã phát hiện sai. Quy trình dưới đây giữ thay đổi đó trong tầm kiểm soát.

1. Phiên phát hiện sai ghi vào `spec/PHnn/hang-cho.md` và dừng task.
2. Người điều phối mở task thay đổi lane SPEC (mã `TK-SPEC-{PH}-1nn`), sửa nguồn trong `datahub-docs/` trước, sinh lại gói đặc tả; oasdiff phải báo không phá vỡ, nếu phá vỡ thì tăng phiên bản chính theo NFR-00-055.
3. Tìm task bị ảnh hưởng bằng cột `phu_thuoc_day_du` (lọc các task có task SPEC của phân hệ đó, rồi lọc theo `api`, `bang`, `ui`); task đã xong và bị ảnh hưởng được mở lại có ghi lý do.
4. Chạy lại `sinh_ke_hoach.py`; nếu số FR, màn hay bảng đổi thì bảng task đổi theo và mã cũ không dùng lại.
5. Sửa tên chung (token, route, mã) giữa nhiều tài liệu gom vào đợt đồng bộ, không sửa rải rác trong task.

Hai quy tắc giữ phạm vi: task BE, FE không sửa tệp trong `spec/` và không nới cổng; task của lane này không sửa thư mục của lane khác mà mở task cho lane đó.

## 9. Nạp vào công cụ quản lý

Tệp `ke-hoach/D04-03-task.csv` nạp thẳng được vào Jira, GitLab hoặc GitHub Projects. Ánh xạ gợi ý:

| Cột CSV | Jira | GitLab | GitHub Projects |
|---|---|---|---|
| `ma` | Issue ID (khóa ngoài), Summary tiền tố | Tiêu đề tiền tố | Tiêu đề tiền tố |
| `ten` | Summary | Title | Title |
| `dau_ra`, `dan_chieu` | Description | Description | Body |
| `lane`, `phase`, `phan_he` | Labels; Component = `lane` | Labels `lane::`, `phase::`, `ph::` | Trường đơn chọn |
| `phu_thuoc` | Liên kết "is blocked by" (nhập lần hai sau khi có khóa) | Liên kết "blocked by" | Trường văn bản hoặc sub-issue |
| `co` | Story Points (S = 1, M = 3, L = 5) | Weight | Trường số |
| `trang_thai` | Status | Trạng thái | Status |

: Ánh xạ cột CSV sang công cụ quản lý

Bảng tính `.xlsx` có thêm trang "Phase x Lane", "Lane", "Phase" để xem nhanh, và trang `Task` có bộ lọc ở dòng tiêu đề.

## 10. Giả định, rủi ro và câu hỏi mở

### 10.1. Giả định

Thiếu số liệu thật thì kế hoạch dùng giả định có ghi cơ sở dưới đây; khi có số liệu thì sửa giả định và sinh lại.

| Mã | Giả định | Cơ sở |
|---|---|---|
| GĐ-KH-01 | Một phiên cỡ M làm xong trong khoảng 1,5 giờ với ngữ cảnh gói đặc tả | Số đo lát cắt F-07-010 (`datahub/spec/PH07/so-do-lat-cat.md`) |
| GĐ-KH-02 | Hợp đồng sau PD0 đổi ít; mỗi phân hệ dưới năm task thay đổi hợp đồng | Đợt đồng bộ chéo cuối đã sửa phần lớn lệch (D00-03-01) |
| GĐ-KH-03 | Hệ ngoài (NDXP, VNeID, PayGov, ngân hàng) chỉ có giả lập cho tới PD6 | Chưa có môi trường thử của bên ngoài |
| GĐ-KH-04 | Liên kết FR ↔ bảng lấy từ dòng "FR phục vụ" của D03-03; FR không có dòng nào chỉ cần khung schema | D03-03 của 20 phân hệ |

: Giả định của kế hoạch

### 10.2. Rủi ro

Các rủi ro dưới đây có thể làm kế hoạch phải sửa hoặc làm task phải làm lại.

| Rủi ro | Mức | Giảm thiểu |
|---|---|---|
| Hợp đồng đổi nhiều sau PD0 làm mở lại task đã xong | Cao | PD0 khóa đủ 20 PH; mục 8; oasdiff chặn thay đổi phá vỡ |
| Nhân dùng chung (PD1) chậm làm đói mọi lane sau | Cao | Đặt nhân trên chuỗi dài nhất, ưu tiên theo cột `mo_khoa`; giao nhiều phiên nhất cho BE nhân và DS ở PD1 |
| Màn PH-04 trình thiết kế luồng quá lớn cho một phiên | Trung bình | Tách theo mục con (UI-04-04 thành bốn phần), phần sau giữ khung phần trước |
| Tác nhân AI nới test hoặc sửa hợp đồng để qua cổng | Trung bình | Hiến chương cấm; CODEOWNERS bắt buộc người duyệt cho `spec/`, test, Rego; cờ `passes` chỉ CI hoặc người lật |
| Liên kết FR ↔ bảng hoặc FR ↔ màn thiếu làm phụ thuộc lỏng | Thấp | Phiên đầu của mỗi phân hệ (SPEC-004) soát `features.json`; sinh lại kế hoạch sau khi sửa |

: Rủi ro của kế hoạch và cách giảm

### 10.3. Cạnh phụ thuộc bị gỡ vì tạo vòng

Các cặp dưới đây là hai FR nhắc nhau làm tiền điều kiện; script giữ cạnh có trước và bỏ cạnh sau. Đề nghị đợt đồng bộ sau xem lại tiền điều kiện của hai FR.

<!-- sinh:vong -->
| Task giữ | Phụ thuộc bị bỏ |
|---|---|
| TK-BE-06-004 | TK-BE-06-006 |
| TK-BE-10-018 | TK-BE-10-019 |

: Cạnh phụ thuộc bị gỡ vì tạo vòng (sinh tự động)
<!-- /sinh:vong -->

### 10.4. FR nhắc FR ở đợt sau làm tiền điều kiện

Các FR dưới đây ở đợt sớm hơn nhưng có tiền điều kiện hoặc kích hoạt là FR ở đợt muộn hơn. Script bỏ phụ thuộc để không kéo FR sớm sang đợt sau; đề nghị đồng bộ lại đợt hoặc tiền điều kiện.

<!-- sinh:lech-dot -->
| TT | FR | FR tiền điều kiện ở đợt sau | Phase của FR | Phase của FR tiền điều kiện |
|---|---|---|---|---|
| 1 | FR-10-065 | FR-10-048 | PD3 | PD8 |
| 2 | FR-10-065 | FR-10-071 | PD3 | PD8 |
| 3 | FR-14-036 | FR-14-042 | PD3 | PD4 |
| 4 | FR-18-006 | FR-18-010 | PD3 | PD4 |

: FR nhắc FR ở đợt sau làm tiền điều kiện (sinh tự động)
<!-- /sinh:lech-dot -->

### 10.5. Câu hỏi mở

> **Câu hỏi mở Q460:** Đưa PH-20 Quản trị tenant vào PD1 cùng nhân nền tảng, sớm hơn wave W2 trong D01-02. Kế hoạch đang theo cách này vì PH-01, 10, 12, 18, 19 dùng tenant thật; nếu giữ W2 thì PD1 dùng tenant mồi T90–T99 và thêm task chuyển sang PH-20 thật.

> **Câu hỏi mở Q461:** Cổng G1–G6 của quy trình 5 bước và cổng CI-1…CI-9 của D04-02 đang dùng song song (ví dụ `datahub/tools/g1_dac_ta.py`). Đề nghị đợt đồng bộ ghi bảng đối chiếu G ↔ CI vào D04-02 §6.3 để tránh nhầm với cổng dự án G0–G5 của D01-02.

> **Câu hỏi mở Q462:** Sáu FR mức "Đợt sau" (PD8) và các task kéo theo nằm ngoài phạm vi G5; cần chủ đầu tư xác nhận có đưa vào hợp đồng hay không.

## Lịch sử phiên bản

| Phiên bản | Ngày | Người | Nội dung |
|---|---|---|---|
| 0.1 | 29/11/2026 | Nhóm viết tài liệu (Claude) | Bản đầu: nguyên tắc, chín phase, mười một lane, mã task, luật sinh và phụ thuộc, cách làm một phiên, tổng hợp sinh tự động, task nền, quản lý thay đổi, nạp công cụ quản lý; phụ lục D04-03-01 và bảng task CSV, xlsx |
