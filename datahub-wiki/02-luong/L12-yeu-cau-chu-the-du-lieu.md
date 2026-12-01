---
trang: luong/L12
ten: Yêu cầu của chủ thể dữ liệu, đồng ý, che và báo vi phạm
phan_he: PH-09, PH-06, PH-14, PH-13 (cùng PH-19, PH-18, PH-07 hỗ trợ)
nguon: D02-06 §2.2 §2.4 §4.4, D03-02-PH09 §4.10 §4.11 §4.14 §5.3 §5.8 §5.9, D02-03-PH09 FR-09-029, FR-09-045…060, D02-03-PH06 FR-06-058, D02-03-PH14 FR-14-011, FR-14-035, D02-03-PH13 (tra nhật ký theo băm), D02-08 (PERM-09-*)
cap_nhat: 2026-12-01
---

# L12 · Yêu cầu của chủ thể dữ liệu, đồng ý, che và báo vi phạm

> Trang điều hướng. Nguồn sự thật: D03-02-PH09 (SDD), D02-03-PH09 (FRS), D02-03-PH06 FR-06-058, D02-06 §2.2 (căn cứ pháp lý). D02-06 §6 không có DFD mức 2 riêng cho luồng này, nên các chặng ở đây tổng hợp từ SDD PH-09 §5.3, §5.8, §5.9 và §4.10, §4.11, §4.14. Căn cứ pháp lý: Luật Bảo vệ dữ liệu cá nhân 91/2025, NĐ 356/2025. Khi lệch, tài liệu gốc đúng.

## 1. Mục tiêu và phạm vi

Trang gom bốn hành trình cùng chung một đòi hỏi pháp lý: bảo đảm quyền của chủ thể và chứng minh được điều đó.

1. **Yêu cầu của chủ thể** (biết, truy cập, sửa, hạn chế, xóa, rút đồng ý): tiếp nhận, xác minh, tra theo băm, chuyển xử lý, trả lời, đóng.
2. **Sự đồng ý** cho tiện ích không bắt buộc: ghi nhận, tra cứu tại điểm thực thi, rút.
3. **Che và xem đầy đủ dữ liệu nhạy cảm**: che mặc định, cấp phiếu xem 60 giây có lý do.
4. **Vi phạm dữ liệu cá nhân**: ghi nhận, đồng hồ 72 giờ, thông báo Cục A05 và chủ thể.

**Kích hoạt.** Chủ thể (hoặc người đại diện hợp pháp) đến quầy hoặc gửi qua kênh của đơn vị; HTTT hoặc luồng gọi điểm thực thi PH-09; cán bộ cần xem giá trị gốc; sự cố có DLCN từ PH-18, PH-13 hoặc phát hiện bất thường.

**Kết quả mong đợi.**
1. Mỗi yêu cầu có hạn trả lời, có người phụ trách, có bằng chứng và hồ sơ lưu 5 năm (BR-09-048).
2. Dữ liệu về chủ thể chỉ được tra bằng băm HMAC khóa theo tenant, không lưu định danh rõ ngoài phiếu mã hóa (BR-09-045).
3. Sửa dữ liệu thực hiện tại nguồn (BR-06-014, BR-06-030); xóa không áp dụng khi có căn cứ phải giữ (BR-09-046).
4. Thông báo vi phạm tới Cục A05 trong 72 giờ kể từ `detectedAt`, đồng hồ không dừng không đặt lại (BR-09-054, BR-09-055).

**Tác nhân.**

| Vai | Việc trong luồng |
|---|---|
| Chủ thể dữ liệu | Gửi yêu cầu, được trả lời, đồng ý hoặc rút |
| `ROLE-DATA_STEWARD`, `ROLE-TENANT_ADMIN`, `ROLE-SECURITY_OFFICER` | Tiếp nhận, xử lý (`PERM-09-dsr`, `PERM-06-dsr`); SO chủ trì vi phạm |
| `ROLE-DATA_OWNER` | Chủ quản dữ liệu: xử lý phần của tổ chức mình, có `PERM-09-unmask` phạm vi tổ chức |
| `ROLE-TENANT_OPERATOR`, `ROLE-SECURITY_OFFICER` | Ghi nhận vi phạm (`PERM-09-breach`), SO cấp quyền xem đầy đủ |
| `ROLE-AUDITOR` | Rà nhật ký truy cập và kiểm toán |
| HTTT, luồng PH-04 | Gọi điểm thực thi tra mục đích, đồng ý, kế hoạch che |

**Bounded context tham gia.**

| Trang bc | Vai |
|---|---|
| [PH-09 Quyền riêng tư](../01-mien/bc/PH09-quyen-rieng-tu.md) | Chủ luồng: yêu cầu chủ thể (`dsr`), đồng ý (`consent`), che và phiếu xem (`policy`), vi phạm (`breach`), DPIA, bundle OPA |
| [PH-06 Dữ liệu chủ](../01-mien/bc/PH06-du-lieu-chu.md) | Nơi giữ bản ghi vàng; thực hiện truy cập, sửa tại nguồn, hạn chế (`LOCKED`, cờ `restricted`) |
| [PH-14 Kết nối quốc gia](../01-mien/bc/PH14-ket-noi-quoc-gia.md) | Điểm thực thi chiều ra: kiểm mục đích, chặn dữ liệu `noEgress`, không đệm CN2, nhận sự kiện thu hồi chấp thuận |
| [PH-13 Giám sát, kiểm toán](../01-mien/bc/PH13-giam-sat-kiem-toan.md) | Tra nhật ký theo `subjectHash`, ghi kiểm toán, lưu WORM |
| [PH-19](../01-mien/bc/PH19-thanh-toan.md), [PH-18](../01-mien/bc/PH18-van-hanh.md) | PH-19 là đích tra cứu (`PH19_PAYMENT`); PH-18 chuyển sự cố có DLCN thành vụ vi phạm |

**Đợt phát hành.** PH-09 chủ yếu Đợt 2; yêu cầu chủ thể ở PH-06 (FR-06-058) ghi Đợt 3. Trước khi bật PH-09, nhãn khai báo trong mã và chính sách che mặc định của thư viện log (D02-06 §2.3).

**NFR then chốt.** Phiếu xem hết hạn đúng 60 giây sai số ±1 giây (NFR-09-015); rút đồng ý hiệu lực tại tra cứu ≤ 60 giây (BR-09-051); thu hồi chấp thuận có hiệu lực tại điểm thực thi ≤ 15 giây (đẩy), ≤ 60 giây (bundle) theo BR-09-017; `purpose:decide` p95 ≤ 200 ms (NFR-09-027); nhắc mốc vi phạm ở 24, 48, 60 giờ sai số ±1 phút.

## 2. Sơ đồ trình tự

```mermaid
sequenceDiagram
    autonumber
    actor CT as Chủ thể
    actor CB as Cán bộ tiếp nhận
    participant P9 as PH-09 dsr
    participant P6 as PH-06
    participant P19 as PH-19
    participant P13 as PH-13
    participant P14 as PH-14 (điểm thực thi)
    participant K as Kafka
    CT->>CB: đề nghị truy cập, sửa, hạn chế
    CB->>P9: API-09-165 tiếp nhận, Idempotency-Key
    P9->>P9: subjectHash HMAC, mã hóa định danh, RECEIVED
    CB->>P9: API-09-167 ghi kết quả xác minh
    P9->>P6: tra theo subjectHash
    P9->>P19: tra theo subjectHash
    P9->>P13: tra nhật ký theo subjectHash
    P6-->>P9: số lượng, loại, vị trí
    P9->>P9: API-09-170 tác vụ PH06_MASTER, PH19_PAYMENT, CONTROLLER
    P9->>P6: chuyển tác vụ ACCESS, RECTIFICATION, RESTRICTION
    P6->>P6: API-06-092 hoàn tất, hoặc API-06-119 chuyển nguồn, EVT-06-15
    P6-->>P9: kết quả, API-09-172 tác vụ xong
    CB->>P9: API-09-175 trả lời, API-09-176 đóng
    P9->>K: EVT-09-22 received, EVT-09-25 closed
    CT->>P9: API-09-188 đồng ý, API-09-189 rút
    P9->>K: EVT-09-28 withdrawn xóa đệm
    P14->>P9: API-09-227 purpose:decide, API-09-231 classification:check
    P9-->>P14: cho phép, chặn noEgress
    P14->>P9: API-09-237 usage-events:report
    CB->>P9: API-09-102 xin phiếu xem 60 giây
    P9->>P13: kiểm toán trước khi cấp phiếu
    P9->>P9: API-09-203 ghi vụ vi phạm, deadline 72 giờ
    P9->>K: EVT-09-30, EVT-09-31 tại 24, 48, 60 giờ
```

Sơ đồ cho thấy chỉ `subjectHash` rời PH-09 khi tra, việc sửa và hạn chế thực hiện ở nơi giữ dữ liệu, kiểm toán luôn ghi trước khi cấp quyền xem, và đồng hồ 72 giờ chạy độc lập với người xử lý.

## 3. Các bước

| Bước | BC | Lệnh hoặc sự kiện (mã) | Dữ liệu chính | Bất biến (BR) | Lỗi và cách xử lý (ERR) |
|---|---|---|---|---|---|
| 1. Tiếp nhận | PH-09 | `API-09-165` POST `/subject-requests` kèm `Idempotency-Key` (FR-09-045); PH-06 có `API-06-090` cho kênh dữ liệu chủ | `subjectHash = HMAC-SHA256(khóa tenant, định danh chuẩn hóa)`, `identifier_enc`, `content_enc` mã hóa envelope; loại `ACCESS`, `RECTIFY`, `RESTRICT`, `ERASE`, `OBJECT`, `WITHDRAW_CONSENT`, `INFO` | BR-09-045 tra bằng băm; BR-09-061 idempotent; EVT-09-22 | ERR-09-062 thiếu loại hoặc định danh; ERR-09-064 đã có yêu cầu cùng loại đang xử lý; ERR-09-065 chưa chứng minh là chủ thể |
| 2. Xác minh danh tính | PH-09 | `API-09-167` ghi kết quả (FR-09-046) | `subject_verification`, bằng chứng | BR-09-042 chưa xác minh thì chỉ tiếp nhận, không tra, không trả lời nội dung | ERR-09-063; PH-06 ERR-06-046 |
| 3. Tra theo băm | PH-09 → PH-06, PH-19, PH-13, PH-14 | `API-09-168` `:search` (FR-09-047); song song, chờ 5 giây mỗi bên | Chỉ `subjectHash` đi; bên trả `{count, dataTypes[], location}`, không giá trị | BR-09-044 dữ liệu đi qua không lưu nên chuyển bên kiểm soát; PH-13 không có thì "chưa tra cứu tự động" (Q09-16) | Một bên quá 5 giây: ghi "chưa tra cứu tự động", vẫn tiếp tục |
| 4. Chuyển tác vụ | PH-09 → PH-06, PH-19 | `API-09-170` tạo, chuyển tác vụ; `DsrTarget`: `PH06_MASTER`, `PH19_PAYMENT`, `CONTROLLER`, `MANUAL` (FR-09-048) | `subject_task`; PH-06 nhận `ACCESS`, `RECTIFICATION`, `RESTRICTION`; các loại khác PH-06 không nhận qua kênh này | BR-06-030 trả lời trong `06.dsr.sla-days` | ERR-09-066 chưa chuyển được (502), tự thử lại |
| 5a. Truy cập | PH-06 | FR-06-058 bước 3, `API-06-092` hoàn tất | Báo cáo thuộc tính (giá trị rõ cho chính chủ thể), nguồn từng thuộc tính, HTTT và mục đích đã truy cập 12 tháng | BR-06-010 nhật ký truy cập; giá trị rõ chỉ trả cho chính chủ thể đã xác minh | Không tìm thấy bản ghi: trả lời "không xử lý dữ liệu chủ về chủ thể", `COMPLETED` |
| 5b. Sửa | PH-06 → nguồn | `API-06-119` `:forward` chuyển yêu cầu sửa tới nguồn, `EVT-06-15` source-correction.requested | Thuộc tính khiếu nại, nguồn theo lineage | BR-06-014 sửa tại nguồn, sửa tay chỉ tạm thời có hạn; BR-06-025 thuộc tính thẩm quyền quốc gia không sửa tay, hướng dẫn tới cơ quan đăng ký | ERR-06-035 thao tác trái thẩm quyền quốc gia; trạng thái `FORWARDED_TO_SOURCE` tới khi nguồn xác nhận |
| 5c. Hạn chế | PH-06, PH-09 | PH-06 đặt `LOCKED` và cờ `restricted`; `EVT-09-26` restriction-changed; gỡ bằng `API-09-178` và `API-06-125` | Bản ghi `LOCKED`, chính sách PH-09 cập nhật | BR-09-047 chỉ mục đích bắt buộc theo luật còn truy cập được; gỡ cần lý do ≥ 20 ký tự nêu căn cứ | ERR-06-006 gỡ khi không có cờ `restricted`; ERR-06-031 bản ghi đang `LOCKED` |
| 5d. Xóa, phản đối | PH-09 | `API-09-177` `:reject` từ chối có căn cứ; hoặc chuyển bên kiểm soát | Câu trả lời nêu căn cứ pháp lý giữ dữ liệu | BR-09-046 xóa không áp dụng khi có căn cứ phải giữ; dữ liệu nguồn thẩm quyền quốc gia thì hướng dẫn tới cơ quan đó; BR-06-007 PH-06 không xóa bản ghi vàng | Giữ pháp lý chặn mọi xóa liên quan (BR-09-039, ERR-06-114) |
| 6. Trả lời, đóng | PH-09 | `API-09-175` `:respond`, `API-09-176` `:close`; `API-09-179` báo cáo "ai đã truy cập dữ liệu của tôi"; gia hạn `API-09-242` (FR-09-049, 050, 051) | `DsrOutcome`, tệp bằng chứng, báo cáo che người truy cập về mức tổ chức | BR-09-043 hạn 10 ngày làm việc (giả định Q09-02), nhắc trước 3 ngày; BR-09-048 lưu 5 năm; đóng khi mọi tác vụ `DONE` hoặc `REFUSED` | ERR-09-067 còn tác vụ chưa xong; ERR-09-068 thiếu kết quả hoặc bằng chứng; EVT-09-23 due-soon, EVT-09-24 overdue (cờ, không phải trạng thái) |
| 7. Ghi nhận đồng ý | PH-09 | `API-09-188` POST `/consents` (FR-09-052, 053) | Bằng chứng: `subjectHash`, mẫu và phiên bản, SHA-256 nội dung đã hiển thị, thời điểm, kênh, người ghi nhận | BR-09-049 chỉ cho tiện ích không bắt buộc, không là điều kiện thủ tục hành chính; BR-09-050 bằng chứng bắt buộc | ERR-09-069 mẫu thiếu mục đích; ERR-09-071 thiếu bằng chứng; EVT-09-27 |
| 8. Tra, rút đồng ý | PH-09, điểm thực thi | `API-09-234` `consents:check`, `API-09-245` `consents:search`, `API-09-189` rút (FR-09-054) | Trạng thái `GIVEN` hoặc `WITHDRAWN`, đệm ≤ `09.consent.cache-seconds` (trần 60) | BR-09-051 hiệu lực ≤ 60 giây, không làm mất hiệu lực xử lý đã thực hiện; EVT-09-28 xóa đệm | ERR-09-072 đã rút hoặc hết hiệu lực |
| 9. Kiểm tra tại điểm thực thi | PH-14 (và PEP khác) → PH-09 | `API-09-227` `purpose:decide`, `API-09-231` `classification:check` (`egressScope`), `API-09-237` báo lượt khai thác; sự kiện thu hồi `EVT-09-07`, `EVT-09-08` | Mục đích, `ropaActivityId`, cờ `noEgress`, đếm lượt theo (HTTT, mục đích, hợp đồng) | BR-09-063 trường `noEgress` hoặc chưa `CONFIRMED` không ra ngoài tỉnh; BR-14-009, BR-14-014 dữ liệu CN2 không đệm; FR-14-011 thiếu `ropaActivityId` thì từ chối | ERR-14-106 mục đích bị từ chối; ERR-14-126 lô chứa trường `noEgress`; PH-09 ngừng thì `FailMode CLOSED` |
| 10. Che dữ liệu | PH-09 | `API-09-228` `mask-plans:resolve`, `API-09-229` `messages:apply` | Kế hoạch che theo chủ thể, mục đích, kênh | BR-09-021 `SENSITIVE` che mặc định; BR-09-022 quy tắc cụ thể hơn thắng; BR-09-027 không có kế hoạch thì chỉ `PUBLIC` | `X-Datahub-Masking: fallback` |
| 11. Xem đầy đủ 60 giây | PH-09, PH-13, DU chứa dữ liệu | `API-09-102` POST `/reveal-grants`, `API-09-236` `reveal-grants:verify` (FR-09-029); `EVT-09-15` reveal.granted | Phiếu dùng một lần, chỉ lưu `token_hash`, giá trị rõ đi thẳng DU nguồn về giao diện | BR-09-026 `PERM-09-unmask`, lý do ≥ 20 ký tự, tối đa 60 giây, giới hạn lần mỗi giờ, trường `neverReveal` không có đường xem; BR-09-057 không ghi được kiểm toán thì từ chối | ERR-09-010 không ghi được kiểm toán; ERR-09-112 phiếu hết hạn hoặc đã dùng |
| 12. Ghi nhận vi phạm | PH-09 ← PH-18, PH-13, cán bộ | `API-09-203` POST `/breaches` (nguồn `PERSON`, `INCIDENT_PH18`, `AUDIT_PH13`, `ANOMALY`); `EVT-09-30` | `detectedAt`, mô tả, `deadlineAt = detectedAt + 72 giờ` | BR-09-054 đồng hồ không tạm dừng không đặt lại; BR-09-056 hồ sơ không chứa DLCN rõ, chỉ số lượng, loại, băm | ERR-09-075 thiếu `detectedAt` hoặc mô tả |
| 13. Thông báo | PH-09 | `API-09-206` `:assess`, `API-09-208` soạn thông báo A05 và chủ thể, `API-09-209` `:mark-sent`; `EVT-09-31` tại 24, 48, 60 giờ, `EVT-09-32` notified | `breach_notification`, bằng chứng gửi | BR-09-055 thông báo Cục A05 trong 72 giờ, thông báo chủ thể khi rủi ro cao, không thông báo phải nêu căn cứ miễn trừ | ERR-09-077 thiếu căn cứ miễn trừ; ERR-09-076 còn nghĩa vụ chưa xong khi đóng (`API-09-213`) |
| 14. DPIA cho dữ liệu nhạy cảm | PH-09 | `API-09-193`…`API-09-201`, `API-09-088` kiểm điều kiện kích hoạt hợp đồng; `EVT-09-29` review-due | Hồ sơ đánh giá tác động, xuất gửi Cục A05 | BR-09-052 lập cho hoạt động Datahub là bên kiểm soát; BR-09-053 rà ≥ 12 tháng một lần | ERR-09-073 hồ sơ thiếu; ERR-09-074 chưa duyệt chưa xuất được |

## 4. Nhất quán, bù trừ và thời gian

**Kiểu phối hợp.** Yêu cầu chủ thể là một quy trình nhiều tác vụ con do PH-09 điều phối (orchestration nhẹ theo `subject_task`), vì mỗi tác vụ thực hiện ở một DU khác và không thể gộp giao dịch. Không có giao dịch phân tán: mỗi tác vụ con có trạng thái riêng và PH-09 chỉ đóng yêu cầu khi mọi tác vụ `DONE` hoặc `REFUSED` (ERR-09-067). Đồng ý, vi phạm và phiếu xem là các luồng ngắn trong PH-09, đi cùng outbox (CC-TX-03).

**Outbox, idempotency.** Mọi POST tạo hoặc chuyển trạng thái nhận `Idempotency-Key` (BR-09-061, ADR-041): cùng khóa cùng thân trả cùng kết quả, khác thân thì ERR-09-081. Sự kiện EVT-09-22…28, 30…32 qua outbox cùng giao dịch. Bên nhận chống trùng bằng `ce_id`.

**Điểm hỏng và bù trừ.**

| Điểm hỏng | Hậu quả | Xử lý, bù trừ |
|---|---|---|
| PH-13 không phản hồi khi tra theo băm | Thiếu số liệu truy cập | Ghi "chưa tra cứu tự động", cán bộ nhập tay; yêu cầu không bị chặn |
| Chuyển tác vụ sang PH-06 lỗi (ERR-09-066) | Tác vụ chưa tới nơi | Thử lại theo lịch; yêu cầu giữ `IN_PROGRESS`, `DsrClock` mỗi giờ nhắc và đặt cờ `overdue` khi quá hạn |
| Hạn chế đặt rồi chủ thể rút, hoặc đặt nhầm | Bản ghi kẹt `LOCKED` | Gỡ bằng `API-09-178` và `API-06-125` có lý do và căn cứ; PH-06 phát `EVT-06-02`, PH-09 phát `EVT-09-26`, kiểm toán người gỡ; nếu còn thao tác chờ duyệt thì giữ `LOCKED` vì lý do khác |
| Sửa tại nguồn bị từ chối hoặc chậm | Dữ liệu sai còn tồn tại | Sửa tay tạm ở PH-06 loại `DSR_CORRECTION` có hạn, kèm yêu cầu sửa tại nguồn; trạng thái `FORWARDED_TO_SOURCE` tới khi nguồn xác nhận (BR-06-014) |
| Rút đồng ý nhưng đệm điểm thực thi còn | Xử lý tiếp sau khi rút | Xóa đệm theo EVT-09-28 và trần `consent.cache-seconds` ≤ 60 giây (BR-09-051) |
| Thu hồi, tạm dừng chấp thuận mục đích | Điểm thực thi còn cho qua | EVT-09-07 hoặc EVT-09-08 đẩy ≤ 15 giây; bundle OPA ký ≤ 60 giây; PH-14 vô hiệu đệm liên quan (`API-14-047`); đệm quyết định `ALLOW` tối đa 15 giây, `DENY` tối đa 5 giây (BR-09-062) |
| PH-09 ngừng | Không quyết định được mục đích, che | `FailMode CLOSED`: PH-14 từ chối thao tác cần quyết định; đọc dữ liệu chủ chỉ trả `PUBLIC` kèm `X-Datahub-Masking: fallback` |
| Không ghi được kiểm toán | Xem đầy đủ, khôi phục, gỡ nhãn không có vết | Từ chối thao tác đặc quyền (BR-09-057, ERR-09-010); không có chế độ ghi sau |
| Vi phạm: người phụ trách vắng, quá hạn | Trễ thông báo A05 | Đồng hồ không dừng; EVT-09-31 tại 24, 48, 60 giờ; chuyển việc qua "Việc của tôi"; mục "không thông báo" bắt buộc nêu căn cứ |
| Phiếu xem đã cấp nhưng người dùng hết quyền | Lạm quyền | Phiếu một lần, hết đúng 60 giây, kiểm `verify` mỗi lần; thu hồi quyền có hiệu lực ở lần verify kế |

**Thời gian.** Hạn trả lời `due_at` = ngày hợp lệ cộng `09.dsr.sla-days` ngày làm việc, tính theo lịch nghỉ của PH-07 (giả định Q09-02 chờ đối chiếu NĐ 356/2025); nhắc trước `09.dsr.remind-days`; hạn chấp thuận mục đích tối đa 365 ngày gia hạn 3 lần (BR-09-015); thông báo vi phạm 72 giờ; phiếu xem 60 giây; lưu hồ sơ yêu cầu 5 năm.

**Điểm lệch giữa tài liệu gốc cần theo dõi.**
1. Cùng một nghĩa vụ trả lời có hai tham số: `06.dsr.sla-days` (BR-06-030, FR-06-058) và `09.dsr.sla-days` (BR-09-043, SDD PH-09 §4.10), cùng giả định 10 ngày làm việc nhưng chờ chốt riêng (Q06-01, Q09-02). Phải thống nhất về một giá trị do PH-09 sở hữu, PH-06 đọc lại.
2. FRS PH-06 xếp yêu cầu chủ thể vào Đợt 3, FRS PH-09 xếp PH-09 chủ yếu Đợt 2; trong khoảng giữa hai đợt luồng chỉ chạy nửa chặng. Đội cần thống nhất lịch trước khi đưa vào kế hoạch.
3. FRS PH-06 chỉ nhận ba loại `ACCESS`, `RECTIFICATION`, `RESTRICTION`; loại `ERASE`, `OBJECT`, `WITHDRAW_CONSENT`, `INFO` do PH-09 xử lý hoặc chuyển bên kiểm soát khác. Kịch bản bên dưới theo cách chia này.
4. D02-06 không có DFD mức 2 cho luồng này (chỉ 8 luồng trọng yếu, §6.1…6.8). Đề nghị bổ sung khi D02-06 cập nhật vì đây là luồng chứa CN1, CN2 nhiều nhất.

## 5. Ranh giới tenant và an toàn thông tin

- **Tenant lấy từ đâu.** Từ token của cán bộ hoặc tài khoản máy của điểm thực thi, từ tiền tố topic cho sự kiện. Mọi bảng PH-09 mang `tenant_id` với RLS (BR-09-060); điểm thực thi chỉ nhận dữ liệu của tenant mình.
- **Cách ly.** `subjectHash` dùng khóa HMAC riêng từng tenant, nên cùng một CCCD cho hai băm khác nhau ở hai tenant và tra cứu của tenant này không bao giờ khớp dữ liệu tenant kia. Khóa giả danh hóa riêng theo tenant và theo mục đích (BR-09-028). KEK `dh-{tenant}-pii` mã hóa định danh rõ trong phiếu; xóa mật mã tenant cần hai người (BR-09-041).
- **Nhóm dữ liệu (D02-06 §2.1, §2.4).** CN1 cho thông tin liên hệ người yêu cầu; CN2 cho dữ liệu nhạy cảm của chủ thể (sức khỏe, sinh trắc, trẻ em, tài khoản ngân hàng cá nhân); hồ sơ vi phạm chỉ chứa số lượng, loại, băm (NB). CN2 cần DPIA gửi Cục A05, chấp thuận mục đích của chủ quản dữ liệu, khóa mã hóa riêng tenant, không đệm ở PH-14 (FR-14-035), không tới PH-17, DLQ mã hóa ≤ 7 ngày.
- **Biện pháp SEC.** SEC-32 che log, trace, DLQ; SEC-36 khóa ký bundle OPA không xuất được; SEC-37 mỗi trường DLCN thuộc ít nhất một hoạt động xử lý `ACTIVE`; SEC-38 ngưỡng k tối thiểu 10 khi ẩn danh hóa; SEC-39 áp lại danh sách xóa khi khôi phục sao lưu. Che mặc định theo bảng D03-07 §3.2; nhãn `STATE_SECRET` chặn tuyệt đối (BR-09-005).
- **Ghi kiểm toán.** Kiểm toán đồng bộ trước mọi thao tác đặc quyền (xem đầy đủ, khôi phục giá trị gốc, hủy khóa, xóa mật mã, gỡ nhãn); nhật ký không chứa giá trị `SENSITIVE` (BR-09-058); yêu cầu, bằng chứng và kết quả lưu 5 năm; PH-13 lưu WORM theo thời hạn riêng. Báo cáo "ai đã truy cập" che người truy cập về mức tổ chức.

## 6. Kịch bản chấp nhận

```gherkin
@L12 @FR-09-045 @FR-09-047 @FR-06-058 @BR-09-045
Kịch bản: Chủ thể yêu cầu truy cập dữ liệu, tra theo băm và trả lời đúng hạn
  Điều kiện tenant "T68" có bản ghi vàng CITIZEN mang CCCD "079090001234" và 2 giao dịch thanh toán của người đó
  Khi cán bộ tiếp nhận gọi API-09-165 loại ACCESS kèm Idempotency-Key
  Thì yêu cầu RECEIVED, subjectHash được tính bằng khóa HMAC của T68 và định danh rõ chỉ nằm trong identifier_enc
  Khi cán bộ ghi xác minh danh tính qua API-09-167 và gọi API-09-168 search
  Thì PH-09 chỉ gửi subjectHash tới PH-06, PH-19, PH-13 và nhận về số lượng, loại, vị trí, không có giá trị
  Và tác vụ con PH06_MASTER, PH19_PAYMENT được tạo với hạn theo 09.dsr.sla-days
  Khi PH-06 hoàn tất báo cáo qua API-06-092 và cán bộ gọi API-09-175 respond rồi API-09-176 close
  Thì yêu cầu CLOSED, EVT-09-25 được phát và hồ sơ lưu 5 năm

@L12 @FR-09-046 @BR-09-042
Kịch bản: Chưa xác minh danh tính thì không tra cứu, không trả lời nội dung
  Điều kiện yêu cầu "R-1" ở RECEIVED, chưa có kết quả xác minh
  Khi cán bộ gọi API-09-168 search hoặc API-09-175 respond
  Thì nhận ERR-09-063 và không có truy vấn nào tới PH-06, PH-19, PH-13
  Khi người gửi chưa chứng minh là chủ thể hoặc người đại diện
  Thì lúc tiếp nhận nhận ERR-09-065

@L12 @FR-06-058 @BR-06-014 @BR-06-025
Kịch bản: Yêu cầu sửa dữ liệu được thực hiện tại nguồn, thuộc tính quốc gia được hướng dẫn
  Điều kiện bản ghi vàng có họ tên từ nguồn "HT-HOTICH" và số định danh thẩm quyền quốc gia
  Khi chủ thể khiếu nại họ tên sai, tác vụ RECTIFICATION tới PH-06
  Thì PH-06 gọi API-06-119 chuyển yêu cầu tới nguồn, phát EVT-06-15, trạng thái FORWARDED_TO_SOURCE
  Khi chủ thể khiếu nại số định danh
  Thì PH-06 không cho sửa tay (ERR-06-035) và trả lời hướng dẫn tới cơ quan đăng ký
  Và khi nguồn xác nhận đã sửa, PH-06 cập nhật bản ghi vàng và PH-09 đóng tác vụ

@L12 @FR-06-058 @BR-09-047 @BR-06-007
Kịch bản: Hạn chế xử lý rồi gỡ, bản ghi không bị xóa
  Điều kiện chủ thể có yêu cầu RESTRICT đã xác minh
  Khi tác vụ RESTRICTION tới PH-06
  Thì bản ghi vàng LOCKED với cờ restricted, EVT-09-26 được phát, và chỉ mục đích bắt buộc theo luật còn truy cập được
  Khi khai thác với mục đích khác qua API-06-071
  Thì bị chặn (ERR-06-037)
  Khi hết thời hạn hạn chế, cán bộ gọi API-06-125 lift-restriction với lý do 22 ký tự nêu căn cứ
  Thì bản ghi trở về ACTIVE, PH-06 phát EVT-06-02, kiểm toán ghi người gỡ, căn cứ và thời điểm
  Và yêu cầu ERASE đối với cùng bản ghi vàng có nguồn thẩm quyền quốc gia bị từ chối bằng API-09-177 kèm căn cứ pháp lý (BR-09-046)

@L12 @FR-09-047 @FR-09-048 @BR-09-044
Kịch bản: Hỏng giữa chừng, PH-13 chậm và chuyển tác vụ lỗi, yêu cầu vẫn không mất hạn
  Điều kiện PH-13 không trả lời trong 5 giây và PH-06 trả 502 khi chuyển tác vụ
  Khi cán bộ gọi API-09-168 search
  Thì kết quả ghi "chưa tra cứu tự động" cho PH-13 và vẫn có số liệu của PH-06, PH-19
  Và tác vụ PH06_MASTER gặp ERR-09-066 được thử lại, yêu cầu giữ IN_PROGRESS
  Khi quá hạn trả lời
  Thì DsrClock đặt cờ overdue, phát EVT-09-24, và yêu cầu không bị đóng
  Khi cán bộ gọi API-09-176 close khi còn tác vụ chưa xong
  Thì nhận ERR-09-067

@L12 @FR-09-053 @FR-09-054 @BR-09-051
Kịch bản: Rút đồng ý có hiệu lực trong 60 giây tại điểm thực thi
  Điều kiện chủ thể đã đồng ý tiện ích "nhắc lịch" qua API-09-188 với bằng chứng đủ kênh, mẫu, SHA-256 nội dung
  Khi chủ thể rút đồng ý qua API-09-189
  Thì EVT-09-28 được phát và khóa đệm bị xóa
  Và trong 60 giây API-09-234 consents:check trả WITHDRAWN tại mọi điểm thực thi
  Và xử lý đã thực hiện trước đó không bị coi là mất hiệu lực
  Khi ghi nhận đồng ý thiếu bằng chứng kênh
  Thì nhận ERR-09-071

@L12 @FR-09-029 @BR-09-026 @BR-09-057
Kịch bản: Xem giá trị đầy đủ 60 giây và bị từ chối khi không ghi được kiểm toán
  Điều kiện cán bộ có PERM-09-unmask xem trường "so-dinh-danh" của hồ sơ nhạy cảm
  Khi cán bộ gọi API-09-102 với lý do 25 ký tự
  Thì kiểm toán được ghi trước, phiếu một lần được cấp với hạn 60 giây, EVT-09-15 được phát
  Và giá trị rõ đi từ DU chứa dữ liệu về giao diện, PH-09 chỉ giữ token_hash
  Khi dùng lại phiếu sau 61 giây
  Thì API-09-236 verify trả lỗi phiếu hết hạn (ERR-09-112)
  Khi PH-13 không nhận kiểm toán
  Thì nhận ERR-09-010 và không phiếu nào được cấp

@L12 @FR-09-058 @FR-09-059 @BR-09-054 @BR-09-055
Kịch bản: Báo vi phạm trong 72 giờ, đồng hồ không dừng
  Điều kiện PH-18 phát hiện sự cố lộ DLCN có đánh dấu DLCN lúc "2026-12-01T08:00"
  Khi PH-18 gọi API-09-203 với source "INCIDENT_PH18" và khóa lũy đẳng theo mã sự cố
  Thì vụ việc REPORTED với deadlineAt "2026-12-04T08:00", EVT-09-30 được phát, hồ sơ chỉ chứa số lượng, loại, băm
  Khi cán bộ SO đánh giá qua API-09-206 rồi tạm hoãn xử lý 30 giờ
  Thì đồng hồ vẫn chạy và EVT-09-31 phát ở mốc 24, 48, 60 giờ
  Khi SO gọi API-09-209 mark-sent thông báo Cục A05 trước hạn
  Thì vụ việc NOTIFIED, EVT-09-32 được phát và đồng hồ dừng
  Khi SO không thông báo chủ thể mà thiếu căn cứ miễn trừ
  Thì nhận ERR-09-077, và đóng hồ sơ khi còn nghĩa vụ chưa xong bị ERR-09-076

@L12 @BR-09-060 @BR-09-045 @BR-14-029
Kịch bản: Cách ly tenant, băm chủ thể và dữ liệu không lẫn giữa hai tỉnh
  Điều kiện tenant "T68" và "T91" cùng có công dân mang CCCD "079090001234"
  Khi cán bộ T68 tạo yêu cầu truy cập cho CCCD này và tra theo băm
  Thì subjectHash của T68 khác subjectHash của T91 và kết quả chỉ gồm dữ liệu T68
  Khi cán bộ T91 gọi API-09-168 trên yêu cầu của T68
  Thì nhận lỗi như yêu cầu không tồn tại
  Khi điểm thực thi PH-14 của T91 gọi API-09-231 với lô chứa trường noEgress của hợp đồng T68
  Thì PH-09 chỉ đánh giá theo cấu hình của T91, không lộ phân loại hay chấp thuận của T68
  Và EVT-09-22 của T68 không xuất hiện trên topic "t91.privacy.dsr.received.v1"
```

## 7. Kiểm thử hợp đồng của luồng

| Cặp (bên dùng → bên cung cấp) | Hợp đồng (tệp, mã) | Công cụ | Ai giữ |
|---|---|---|---|
| Cán bộ, cổng → PH-09 | `openapi-privacy.yaml`: `API-09-165`…`API-09-179`, `API-09-188`, `API-09-189`, `API-09-203`…`API-09-213` | Spectral, oasdiff | Đội PH-09 |
| Điểm thực thi PH-14, PH-04 → PH-09 | `API-09-227`…`API-09-237` (`/privacy/v1`, `purpose:decide`, `classification:check`, `consents:check`, `reveal-grants:verify`, `usage-events:report`) | Pact (cặp rủi ro cao PH-14 → PH-09 và PH-04 → PH-09), Pact Broker `can-i-deploy` | Đội PH-09 giữ hợp đồng; PH-14, PH-04 giữ pact bên dùng |
| PH-09 → PH-06 (tác vụ chủ thể, tra theo băm) | `API-06-090`…`API-06-092`, `API-06-119`, `API-06-120`, `API-06-125`; bộ tra theo `subjectHash` | Pact, Testcontainers | Đội PH-06 |
| PH-09 → PH-19, PH-13 (tra theo băm) | Bộ tra theo `subjectHash` (Q09-16 cho PH-13) | Pact, WireMock khi đích chưa có | Đội PH-19, PH-13 |
| PH-09 → Kafka | `asyncapi-privacy.yaml`: `EVT-09-22`…`EVT-09-32` | Apicurio BACKWARD | Đội PH-09 |
| PH-14 ← Kafka (thu hồi chấp thuận) | `EVT-09-07`, `EVT-09-08`, bundle OPA | Pact bản tin, kiểm thử độ trễ ≤ 15 giây | Đội PH-14 |
| PH-18 → PH-09 (sự cố DLCN) | `API-09-203` scope `privacy:register`, `source = INCIDENT_PH18` | Pact | Đội PH-09 |
| Ranh giới | Điểm thực thi dùng `dh-privacy-client`, không đọc CSDL PH-09; không có giá trị DLCN trong log | ArchUnit, kiểm thử quét rò rỉ log (mẫu CCCD), RLS T90…T99 | Đội PH-09, ATTT |

Cổng CI-1…9 (D04-02), RG-1…5 (D05-01). Kiểm thử đồng hồ (72 giờ, 60 giây, hạn trả lời) dùng đồng hồ giả của Testcontainers, không dùng chờ thật.

## 8. Nguồn và trang liên quan

- [D02-06](../../datahub-docs/02-yeu-cau/D02-06-dfd-phan-loai-du-lieu.md) §2.2 căn cứ pháp lý, §2.4 quy tắc nhóm CN1, CN2, §4.4 miền Dữ liệu dùng chung
- [D03-02-PH09 SDD](../../datahub-docs/03-thiet-ke/sdd/D03-02-PH09-sdd-quyen-rieng-tu.md) §4.10, §4.11, §4.14, §5.3, §5.8, §5.9
- [D02-03-PH09 FRS](../../datahub-docs/02-yeu-cau/frs/D02-03-PH09-frs-quyen-rieng-tu.md), [D02-03-PH06 FRS](../../datahub-docs/02-yeu-cau/frs/D02-03-PH06-frs-du-lieu-chu.md) FR-06-058, [D02-08 ma trận phân quyền](../../datahub-docs/02-yeu-cau/D02-08-ma-tran-phan-quyen.md)
- Trang bc: [PH-09](../01-mien/bc/PH09-quyen-rieng-tu.md), [PH-06](../01-mien/bc/PH06-du-lieu-chu.md), [PH-14](../01-mien/bc/PH14-ket-noi-quoc-gia.md), [PH-13](../01-mien/bc/PH13-giam-sat-kiem-toan.md), [PH-19](../01-mien/bc/PH19-thanh-toan.md), [PH-18](../01-mien/bc/PH18-van-hanh.md)
- Luồng liên quan: [L05 Tra cứu CSDL quốc gia](L05-tra-cuu-csdl-quoc-gia.md), [L09 Dữ liệu chủ và chất lượng](L09-du-lieu-chu-va-chat-luong.md), [L10 Thanh toán, đối soát](L10-thanh-toan-doi-soat.md), [L11 Xử lý bản tin lỗi](L11-xu-ly-ban-tin-loi.md)
- [Bản đồ ngữ cảnh](../01-mien/02-ban-do-ngu-canh.md), [Nguyên tắc hợp đồng](../03-hop-dong/01-nguyen-tac.md), [Chiến lược kiểm thử](../04-kiem-thu-mien/01-chien-luoc.md)
