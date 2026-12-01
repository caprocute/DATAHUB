---
trang: luong/L11
ten: Xử lý bản tin lỗi
phan_he: PH-18, PH-04, PH-10, PH-13 (cùng PH-09 che dữ liệu, PH-05, PH-06, PH-07, PH-08, PH-19 là nguồn lỗi)
nguon: D02-06 §6.6, D03-02-PH18 §4.6 §4.8 §4.9 §4.11 §4.12 §5.2 §5.5 §5.6, D02-03-PH18 FR-18-012…034 (bảng 4.1b hợp đồng ngữ cảnh), D02-03-PH04 (xử lý lỗi và DLQ), D02-03-PH10 và D03-04-PH10 (DLQ tầng sự kiện)
cap_nhat: 2026-12-01
---

# L11 · Xử lý bản tin lỗi

> Trang điều hướng. Nguồn sự thật: D02-06 §6.6 (DFD mức 2), D03-02-PH18 (SDD), D02-03-PH18 (FRS, bảng 4.1b hợp đồng ngữ cảnh DLQ), D03-04-PH18 và `openapi-ops.yaml`. Khi lệch, tài liệu gốc đúng. Điểm lệch đã phát hiện ghi ở cuối mục 4.

## 1. Mục tiêu và phạm vi

**Kích hoạt.** Một bản tin không xử lý được ở một trong ba nơi:
1. Luồng tích hợp của PH-04 (`dh-runtime`): chặng ném ngoại lệ, hết lượt thử, ngắt mạch (FR-04 xử lý lỗi).
2. Tầng sự kiện của PH-10: bên nhận hết lượt giao, mục vào topic `{topicName}.dlq` (BR-10-023).
3. Phân hệ nghiệp vụ khác (PH-01, PH-05, PH-06, PH-07, PH-08, PH-19…): gọi API ghi `API-18-035`, `API-18-036`.

**Kết quả mong đợi.** Không mất bản tin lỗi nào (kiểm thử chaos: 0 mục mất, mục hiện trên màn ≤ 5 giây p95, NFR-18-001, NFR-18-002). Người vận hành thấy mục kèm lý do, phân loại, xem payload có lý do và vết kiểm toán, sửa, phát lại qua đúng lối vào của nguồn, và mục được đóng `RESOLVED` hoặc `DISCARDED` có căn cứ.

**Tác nhân.**

| Vai | Việc trong luồng |
|---|---|
| Nguồn lỗi (PH-04 runtime, PH khác) | Ghi bản tin lỗi kèm ngữ cảnh chuẩn, thực hiện phát lại, báo kết quả |
| `ROLE-TENANT_OPERATOR` (vận hành tỉnh) | Lọc, phân loại, gán, xem payload (`PERM-18-dlq-payload`), tạo bản sửa, phát lại, bỏ qua |
| `ROLE-TENANT_ADMIN` | Duyệt bản sửa có dữ liệu Hạn chế, duyệt lượt phát lại loạt lớn |
| `ROLE-PLATFORM_OPERATOR` | Giám sát tồn đọng DLQ liên tenant ở mức tổng hợp |
| `ROLE-SECURITY_OFFICER`, `ROLE-AUDITOR` | Rà kiểm toán xem payload |

**Bounded context tham gia.**

| Trang bc | Vai |
|---|---|
| [PH-18 Vận hành](../01-mien/bc/PH18-van-hanh.md) | Chủ luồng: topic DLQ chung, chỉ mục `ph18_ops`, phân loại, gom nhóm, payload, phát lại, dọn |
| [PH-04 Tích hợp](../01-mien/bc/PH04-tich-hop.md) | Nguồn chính, có cổng phát lại `KAFKA_TOPIC` |
| [PH-10 Sự kiện](../01-mien/bc/PH10-su-kien.md) | DLQ tầng sự kiện, nhận đề nghị phát lại loại `EVENT_LAYER`, Kafka |
| [PH-13 Giám sát, kiểm toán](../01-mien/bc/PH13-giam-sat-kiem-toan.md) | Ngữ cảnh chẩn đoán theo `trace_id` (`API-13-069`), kiểm toán, cảnh báo |
| [PH-09 Quyền riêng tư](../01-mien/bc/PH09-quyen-rieng-tu.md) | Phân loại trường và chính sách che khi xem, sửa payload |

**Đợt phát hành.** PH-18 là nền tảng vận hành, topic DLQ chung được PH-04 dùng từ đầu (CC-CAMEL-05). Liên thông DLQ PH-10 (FR-18-017) và phát lại tầng sự kiện đi theo đợt của PH-10.

**NFR then chốt.** NFR-18-001, NFR-18-002 (tiếp nhận không mất, hiện ≤ 5 giây); NFR-18-006 (phát lại có giới hạn tốc độ); NFR-18-016 (giữ topic DLQ). Tiếp nhận 200 bản tin mỗi giây mỗi phân vùng, tối đa 6 phân vùng mỗi topic tenant.

## 2. Sơ đồ trình tự

```mermaid
sequenceDiagram
    autonumber
    participant SRC as Nguồn lỗi (PH-04 runtime)
    participant K as Kafka t68.ops.dlq.v1
    participant ING as PH-18 DlqIngestService
    participant G as Garage dh-t68-ops
    participant DB as PH-18 ph18_ops
    actor OP as Vận hành tỉnh
    participant P9 as PH-09
    participant P13 as PH-13
    actor AP as Người duyệt
    SRC->>SRC: thử lại 3 lần, ngắt mạch, hết lượt
    SRC->>K: bản tin mã hóa trường Hạn chế, Nhạy cảm, header dh-dlq-*
    K->>ING: lô tới 500 bản ghi
    ING->>ING: kiểm ngữ cảnh, dlqId từ offset, khử trùng dlqKey
    ING->>G: payload lớn kèm SHA-256
    ING->>DB: dlq_message NEW hoặc POISON, outbox EVT-18-05 gộp theo phút
    ING->>K: commit offset sau khi chỉ mục bền
    OP->>DB: API-18-049 triage, API-18-050 assign
    OP->>ING: API-18-047 payload:reveal kèm lý do
    ING->>P13: kiểm toán trước khi trả
    ING->>P9: che trường theo phân loại
    ING-->>OP: phiếu xem 15 phút, trường nhạy cảm che
    OP->>DB: API-18-053 bản sửa, API-18-055 duyệt nếu Hạn chế
    OP->>DB: API-18-065 tạo lượt, API-18-069 gửi
    DB->>AP: vượt ngưỡng nên chờ duyệt API-18-070
    DB->>SRC: EVT-18-09 replay.requested qua outbox
    SRC->>ING: API-18-188 lấy payload, chạy lại luồng, khử trùng theo dlqId:revision
    SRC->>DB: API-18-076 kết quả, mục RESOLVED hoặc REPLAY_FAILED
    DB->>K: EVT-18-10 replay-job.state-changed
```

Sơ đồ cho thấy mọi bản tin lỗi đi qua một cổng chung `{tenant}.ops.dlq.v1`, payload không lộ khi xem nếu không có lý do và kiểm toán, và phát lại không bao giờ đi đường tắt mà quay về đúng lối vào của nguồn.

## 3. Các bước

| Bước | BC | Lệnh hoặc sự kiện (mã) | Dữ liệu chính | Bất biến (BR) | Lỗi và cách xử lý (ERR) |
|---|---|---|---|---|---|
| 0. Đăng ký nguồn | PH-18 | `API-18-034` nguồn tự đăng ký, `API-18-032` khai báo tay (FR-18-012) | `dlq_source`: `sourceCode`, `replayMode` (`KAFKA_TOPIC`, `HTTP_PORT`, `EVENT_LAYER`, `NONE`) | Cổng phát lại là tên dịch vụ trong cụm DU nguồn, không địa chỉ HTTT đích | ERR-18-026 nguồn chưa đăng ký hoặc tạm ngừng |
| 1. Nguồn thử lại, hết lượt | PH-04 | `ErrorClassifier`, thử lại lỗi tạm thời 3 lần (1 s, 4 s, 16 s, nhiễu ±20%), mạch mở khi lỗi ≥ 50% trên 20 lượt | Lớp lỗi `TransientException`, `BusinessException`, `DataException`, `AuthzDeniedException` | CC-CAMEL-05 có `deadLetterChannel` tới `{tenant}.ops.dlq.v1` | Lỗi nghiệp vụ không thử lại, vào DLQ ngay; luồng đồng bộ trả RFC 9457 (ERR-04-101…112) |
| 2. Đóng gói, gửi DLQ | PH-04 | `dhDlqEnvelope` gửi topic `{tenant}.ops.dlq.v1` | Payload với trường Hạn chế, Nhạy cảm đã mã hóa bằng DEK tenant (OpenBao transit); header `dh-tenant`, `dh-source-ph`, `dh-dlq-reason`, `dh-dlq-error-code`, `dh-dlq-stage`, `dh-dlq-attempts`, `dh-flow`, `dh-version`, `traceparent`, `dh-message-id` | D02-06 §6.6-a mã hóa trước khi gửi; BR-09-025 không rõ giá trị nhạy cảm | Thiếu ngữ cảnh thì vẫn gửi, PH-18 ghi `POISON` |
| 3. Nhận, kiểm, khử trùng | PH-18 | `DlqTopicConsumer` hoặc `API-18-035`, `API-18-036` (lô ≤ 500) (FR-18-013, 014, 015, 016) | `dlq_message` (phân vùng tháng), `dlqId` UUID v7 dựng từ offset, `dlqKey = sourceCode:flow:messageId:stage` | BR-18-013 thiếu trường bắt buộc thì `POISON`; BR-18-015 cùng `dlqKey` chỉ tăng bộ đếm; BR-18-014 payload > 256 KB hoặc không phải JSON lưu Garage kèm SHA-256; commit offset chỉ khi chỉ mục bền | ERR-18-024 thiếu ngữ cảnh (API); ERR-18-025 payload quá lớn; ERR-18-101 không giải mã được; ERR-18-102 thiếu header; ERR-18-103 tenant header lệch topic; ERR-18-104 tổng kiểm tra Garage lệch; ERR-18-105 trùng `dlqKey` |
| 4. Liên thông DLQ tầng sự kiện | PH-10 → PH-18 | `EVT-10-11` mục DLQ sự kiện mới; PH-18 ghi `dlq_message` `FEDERATED` chỉ siêu dữ liệu; chi tiết lấy bằng `API-10-061` (FR-18-017) | Siêu dữ liệu, không sao chép nội dung | BR-18-016 PH-18 không giữ bản sao nội dung DLQ sự kiện, scope `ops:dlq-read` chỉ đọc; BR-10-024 mục DLQ `NEW` giữ tới khi xử lý | ERR-18-035 PH-10 không phản hồi; đối soát chỉ mục với Kafka `API-18-038` (FR-18-018) |
| 5. Phân loại, gom nhóm | PH-18 | `API-18-049` triage, `API-18-050` assign, `API-18-051` bulk-triage ≤ 1.000, `API-18-044` gán cả nhóm | `dlq_group` theo dấu hiệu lỗi SHA-256 của (nguồn, luồng, mã lỗi, thông điệp chuẩn hóa), ưu tiên `P1…P4`; EVT-18-07 khi `NEW → TRIAGED` | Dấu hiệu lỗi không chứa giá trị của thân | ERR-18-006 sai trạng thái; ERR-18-004 `If-Match` lệch |
| 6. Chẩn đoán | PH-18 → PH-13 | `API-13-069` theo `trace_id`, chờ 3 giây (FR-18-021) | Vết, log của luồng | Đệm 5 phút theo `trace_id` | ERR-18-106 quá hạn, màn vẫn hiện phần còn lại |
| 7. Xem payload có lý do | PH-18, PH-09, PH-13 | `API-18-047` `payload:reveal` (FR-18-022) | Phiếu xem 15 phút, nội dung đã che | BR-18-017 `PERM-18-dlq-payload`, lý do ≥ 10 ký tự, kiểm toán **trước** khi trả; trường nguồn đã mã hóa vẫn che, PH-18 không giải mã; D02-06 cấm xuất hàng loạt | ERR-18-007 thiếu lý do; ERR-18-008 không ghi được kiểm toán thì không trả nội dung; ERR-18-027 payload đã hết hạn |
| 8. Sửa payload | PH-18 | `API-18-053` tạo bản sửa, `API-18-055` duyệt, `API-18-056` từ chối | `dlq_revision` số thứ tự, khác biệt (JSON Patch RFC 6902) | BR-18-012 payload gốc không bao giờ bị sửa; BR-18-018 trường Hạn chế, Nhạy cảm cần bốn mắt | ERR-18-029 sai lược đồ; ERR-18-030 đã có bản sửa chờ duyệt; ERR-18-005 người duyệt trùng người lập |
| 9. Tạo lượt phát lại | PH-18 | `API-18-064` phát lại một mục, `API-18-065` tạo lượt loạt, `API-18-069` gửi, `API-18-070` duyệt, `API-18-071` từ chối (FR-18-027, 028) | `replay_job`, `replay_item` chốt danh sách ngay khi tạo | BR-18-021 vượt `18.dlq.replay.approval-threshold` cần bốn mắt, vượt `batch-max` bị từ chối, danh sách kiểm lại khi duyệt; BR-18-023 `POISON` chỉ bỏ qua hoặc sửa | ERR-18-028 mục `POISON`; ERR-18-031 mục đang trong lượt khác; ERR-18-032 vượt số mục; ERR-18-033 nguồn không có cổng; ERR-18-036 rỗng |
| 10. Phát qua cổng nguồn | PH-18 → PH-04 hoặc nguồn | `EVT-18-09` `{tenant}.ops.replay.requested.v1` (`KAFKA_TOPIC`); POST nội bộ (`HTTP_PORT`); đề nghị phát lại PH-10 (`EVENT_LAYER`: `API-10-064` POST `/replays`) | `dlqId`, `revision`, `idempotencyKey = dlqId:revision`, `payloadRef` | BR-18-019 qua cổng của nguồn, không gọi thẳng hệ đích; BR-18-022 tốc độ ≤ trần nguồn và `rate-per-second` (thùng token Valkey), tự dừng khi tỷ lệ lỗi vượt ngưỡng | ERR-18-037 tốc độ vượt trần; ERR-18-107 cổng nguồn từ chối |
| 11. Nguồn chạy lại | PH-04 `dh-runtime` | Nghe `EVT-18-09`, lấy nội dung `API-18-188` (scope `ops:replay-callback`), đưa vào lối vào theo `dh-flow`, `dh-version` | Bản tin phát lại qua đủ kiểm tra như lần đầu | BR-18-020 nguồn giữ khóa đã xử lý ≥ 30 ngày, khử trùng theo khóa | ERR-18-038 danh tính gọi không khớp nguồn |
| 12. Nhận kết quả | PH-18 | `API-18-076` kết quả, hoặc `EVT-10-12` cho tầng sự kiện (FR-18-030); `EVT-18-10` trạng thái lượt | `replay_item.result` ghi một lần; mục `RESOLVED` hoặc `REPLAY_FAILED` | BR-18-020 kết quả cuối một khóa chỉ ghi một lần | Báo trùng trả 200, không làm gì; quá `18.dlq.replay.result-timeout-minutes` thì `ReplayTimeoutSweeper` đánh thất bại |
| 13. Bỏ qua, dọn | PH-18 | `API-18-077` discard, `API-18-078` bulk-discard, `API-18-079` reopen (FR-18-031, 033) | Mã lý do và mô tả ≥ 10 ký tự | BR-18-024 `DISCARDED` mở lại tới khi `EXPIRED`; BR-18-025 mục đóng giữ payload 90 ngày rồi `EXPIRED` | ERR-18-034 hết hạn không mở lại được |
| 14. Giám sát | PH-18, PH-13 | `EVT-18-05` received, `EVT-18-06` poison-detected, `EVT-18-08` threshold-crossed | Chỉ số `dh_ops_dlq_*` | BR-18-026 PH-18 không tự làm luật cảnh báo, luật thuộc PH-13 | Cảnh báo tồn đọng, tuổi mục, `REPLAY_FAILURE_RATE` |

## 4. Nhất quán, bù trừ và thời gian

**Kiểu phối hợp.** Choreography một chiều từ nguồn vào PH-18, rồi một saga rất mỏng "phát lại" có ba bên: PH-18 điều phối, nguồn thực hiện, PH-18 nhận kết quả. Bù trừ của một lần phát lại hỏng không phải thao tác ngược mà là trạng thái `REPLAY_FAILED` cho phép phát lại lần nữa (khóa lũy đẳng mới nếu có bản sửa mới) hoặc `DISCARDED` có lý do.

**Outbox, inbox, idempotency.**
- Phía nguồn PH-04: bản tin DLQ gửi trực tiếp lên Kafka sau khi hết lượt thử, không qua outbox, nên bảo đảm "ít nhất một lần" và PH-18 khử trùng.
- PH-18 ghi `inbox_event` khóa `dlq:{topic}:{partition}:{offset}` trong cùng giao dịch với chỉ mục (ADR-042), cộng khóa tư vấn `dlqKey`. `dlqId` dựng từ offset nên đọc lại cùng bản ghi sau sự cố cho đúng `dlqId` cũ và đúng khóa Garage.
- EVT-18-09, EVT-18-10, EVT-18-07 đi qua outbox của PH-18 cùng giao dịch với đổi trạng thái (CC-TX-03).
- Phát lại lũy đẳng theo `dlqId:revision`: nguồn không xử lý hai lần cùng một khóa (BR-18-020).

**Điểm hỏng và bù trừ.**

| Điểm hỏng | Hậu quả | Xử lý, bù trừ |
|---|---|---|
| PH-18 ngừng khi bản tin lỗi tới | Không lập chỉ mục | Bản tin ở lại topic Kafka (giữ 14 ngày), `auto.commit` tắt, offset chỉ commit sau khi chỉ mục bền; khi PH-18 phục hồi đọc tiếp, `dlqId` cũ nên không trùng |
| Garage lỗi khi lưu payload lớn | Chưa có tệp | Ghi Garage trước giao dịch CSDL, ghi lại cùng khóa là lũy đẳng; lỗi thì không commit offset, thử lại; ERR-18-104 khi SHA-256 lệch |
| Bản tin không giải mã, thiếu ngữ cảnh | Không có luồng để phát lại | Vẫn lưu dạng `POISON` (không mất), `missing_context` liệt kê trường, EVT-18-06; chỉ cho sửa hoặc bỏ qua (BR-18-023) |
| Bản sao `worker` chết giữa hai giao dịch phát lại | Mục kẹt `REPLAYING` | `ReplayTimeoutSweeper` mỗi phút đánh thất bại quá hạn, mục sang `REPLAY_FAILED`; nguồn khử trùng nên phát lại lần nữa an toàn |
| Nguồn nhận phát lại nhưng lỗi lại | Lặp lỗi | `ReplayFailureGuard` tính trên 50 kết quả gần nhất, vượt ngưỡng thì lượt `PAUSED` và phát EVT-18-08 loại `REPLAY_FAILURE_RATE` (BR-18-022); người vận hành sửa nguyên nhân rồi `API-18-073` tiếp tục |
| Phát lại loạt lớn làm quá tải đích | Đích sập | Thùng token Valkey theo `min(tốc độ lượt, trần nguồn)`; `API-18-075` đổi tốc độ; `API-18-074` hủy chỉ dừng mục chưa gửi, mục đã gửi vẫn chờ kết quả |
| Không ghi được kiểm toán PH-13 | Xem payload không có vết | Từ chối trả nội dung (ERR-18-008), không có chế độ "xem rồi ghi sau" |
| PH-10 không phản hồi (tầng sự kiện) | Không lấy được chi tiết, không phát lại được | ERR-18-035; mục `FEDERATED` vẫn hiện siêu dữ liệu; đề nghị phát lại thử lại sau |
| PH-09 không trả lời khi sửa trường Hạn chế | Không biết mức phân loại | Coi là Hạn chế, bắt buộc bốn mắt |
| Mục liên kết sự cố mở hoặc lệnh giữ pháp lý | Có thể bị dọn | Không `EXPIRED` cho tới khi gỡ liên kết (BR-18-025, BR-09-039) |

**Thứ tự và thời gian.** Khóa phân vùng `dh-message-id` bảo đảm thứ tự trong một luồng chỉ khi nguồn đặt khóa; phát lại không bảo đảm thứ tự với bản tin mới đã qua, nên nguồn phải xử lý idempotent. Phiếu xem payload 15 phút (`18.dlq.reveal.ttl-minutes`); trường Nhạy cảm hiện tối đa 60 giây khi có `PERM-09-unmask` (D02-06 §6.6-d). Mục đóng giữ payload 90 ngày. `ReplayDispatcher` chạy mỗi giây; lượt giành khóa thuê Valkey 30 giây để chỉ một bản sao gửi.

**Điểm lệch giữa tài liệu gốc cần theo dõi.**
1. Thời hạn giữ DLQ Nhạy cảm: D02-06 §6.6 ghi mục của hợp đồng Nhạy cảm tự xóa sau tối đa 7 ngày; D02-03-PH18 (NFR-18-016, FR-18-018) giữ topic DLQ 14 ngày theo ADR-181 và ghi rõ SDD §13.5 điểm 6 (Q18-21) lệch. Cần chốt cách hiểu: 7 ngày áp cho payload Nhạy cảm, 14 ngày cho topic, hay thống nhất một giá trị. Triển khai theo FRS PH-18 cho tới khi D02-06 đồng bộ.
2. SDD PH-18 §4.11 dùng `API-10-063` để đề nghị phát lại tầng sự kiện, nhưng D03-04-PH10 định nghĩa `API-10-063` là `GET /replays` (danh sách) còn `API-10-064` là `POST /replays` (đề nghị). Lời gọi ghi phải là `API-10-064`; FRS PH-18 `API-18-040` đã dẫn đúng `API-10-064`.
3. BR-10-028 cho phép ngưỡng tự duyệt phát lại DLQ đặt bằng tham số, mặc định 0 (luôn duyệt), trong khi D02-06 §6.6-f gọi ngưỡng `18.dlq.replay.approval-threshold`. Hai ngưỡng thuộc hai tầng khác nhau (tầng sự kiện của PH-10 và tầng chung của PH-18); đội hai bên cần ghi rõ ngưỡng nào áp cho đường nào.

## 5. Ranh giới tenant và an toàn thông tin

- **Tenant lấy từ đâu.** Từ tiền tố topic `{tenant}.ops.dlq.v1` (bộ tiêu thụ nghe mẫu `^[a-z0-9]+\.ops\.dlq\.v1$`), không từ nội dung bản tin. Header `dh-tenant` phải khớp tiền tố topic; lệch thì lưu dưới tenant của topic với trạng thái `POISON` (ERR-18-103), không bao giờ lưu sang tenant khác. Với API ghi, tenant lấy từ token dịch vụ.
- **Cách ly.** RLS trên `ph18_ops`; `SET LOCAL app.tenant_id` đầu mỗi giao dịch; bucket `dh-{tenant}-ops` riêng; ACL Kafka theo tiền tố tenant (BR-10-018); phát lại chỉ tới cổng nguồn của đúng tenant, callback kiểm danh tính SPIFFE khớp nguồn của mục (ERR-18-038). Vận hành tỉnh A không thấy mục của tỉnh B; vận hành nền tảng chỉ thấy tổng hợp.
- **Nhóm dữ liệu (D02-06 §6.6).** Payload theo hợp đồng của luồng nguồn, nên có thể CN1, CN2, TC; chỉ mục `ph18_ops` chỉ chứa siêu dữ liệu (NB): lý do, công đoạn, mã lỗi, luồng, `traceparent`, không chứa giá trị của thân. Dấu hiệu gom nhóm thay chuỗi số, UUID, URL nên không rò giá trị. Mục DLQ của hợp đồng Nhạy cảm giữ ngắn và mã hóa; DLQ mã hóa, ≤ 7 ngày theo D02-06 §2.4 (xem điểm lệch 1).
- **Biện pháp SEC.** Mã hóa trường bằng DEK tenant ở nguồn trước khi vào DLQ (ADR-032, ADR-048); PH-18 không giải mã trường nguồn đã mã hóa; che theo PH-09 khi hiển thị (SEC-32, BR-09-025); xem payload cần quyền, lý do, kiểm toán; xuất payload hàng loạt bị cấm, chỉ xem từng mục (D02-06 §6.6); không có đường phát lại nào bỏ qua kiểm tra của nguồn.
- **Kiểm toán.** Bảng `dlq_audit` ghi mọi lượt xem, sửa, phát lại, bỏ qua (người, lý do, thời điểm); đồng bộ sang PH-13. Duyệt bốn mắt cho bản sửa Hạn chế, Nhạy cảm và lượt phát lại loạt lớn kiểm ở máy chủ (ERR-18-005).

## 6. Kịch bản chấp nhận

```gherkin
@L11 @FR-18-013 @FR-18-027 @BR-18-019 @BR-18-020
Kịch bản: Luồng tích hợp hỏng, lập chỉ mục, sửa rồi phát lại thành công
  Điều kiện tenant "T68" có luồng "FL-HOTICH" gọi hệ đích và nguồn PH-04 đã đăng ký cổng KAFKA_TOPIC
  Khi hệ đích trả 422 cho bản tin "M-1"
  Thì dh-runtime gửi bản tin lên topic "t68.ops.dlq.v1" với header dh-flow, dh-dlq-error-code và trường Nhạy cảm đã mã hóa
  Và PH-18 tạo mục NEW trong 5 giây, dlqId sinh từ offset, và phát EVT-18-05
  Khi người vận hành xem payload với lý do 20 ký tự
  Thì kiểm toán được ghi trước khi trả, trường Nhạy cảm vẫn che
  Khi người vận hành tạo bản sửa rồi gọi API-18-064 phát lại
  Thì EVT-18-09 được phát với idempotencyKey "dlqId:1"
  Và dh-runtime lấy payload qua API-18-188, chạy lại luồng, báo API-18-076 thành công
  Và mục chuyển RESOLVED, payload gốc không đổi (BR-18-012)

@L11 @FR-18-015 @BR-18-013 @BR-18-023
Kịch bản: Bản tin thiếu ngữ cảnh được giữ lại dạng POISON và không phát lại được
  Điều kiện bản tin lên "t68.ops.dlq.v1" thiếu header dh-flow
  Thì PH-18 vẫn lưu mục POISON với missing_context chứa "dh-flow" và phát EVT-18-06
  Khi người vận hành gọi API-18-064 phát lại mục này
  Thì nhận ERR-18-028
  Khi người vận hành bỏ qua mục với mã lý do và mô tả 12 ký tự
  Thì mục DISCARDED và có thể mở lại bằng API-18-079 trong hạn lưu giữ

@L11 @FR-18-016 @BR-18-015
Kịch bản: Cùng một lỗi lặp lại chỉ tăng bộ đếm, và đọc lại Kafka không sinh mục trùng
  Điều kiện đã có mục chưa đóng với dlqKey "PH-04:FL-HOTICH:M-1:SEND"
  Khi cùng bản tin lỗi tới lần nữa với offset mới
  Thì không có mục thứ hai, chỉ tăng số lần gặp và dlq_group cập nhật open_count
  Khi consumer khởi động lại và đọc lại đúng offset cũ
  Thì inbox_event chặn, dlqId không đổi, không tăng bộ đếm thêm

@L11 @FR-18-028 @BR-18-021 @BR-18-022
Kịch bản: Phát lại loạt lớn qua bốn mắt, tự dừng khi đích hỏng giữa chừng
  Điều kiện 3.200 mục thuộc cùng dấu hiệu lỗi, ngưỡng duyệt 500
  Khi người vận hành "A" gửi lượt phát lại
  Thì lượt PENDING_APPROVAL và danh sách mục đã chốt từ lúc tạo
  Khi chính "A" gọi API-18-070 duyệt
  Thì nhận ERR-18-005
  Khi người duyệt "B" duyệt thì lượt RUNNING với tốc độ không vượt trần của nguồn
  Khi 50 kết quả gần nhất có tỷ lệ lỗi vượt 18.dlq.threshold.replay-failure-percent
  Thì lượt PAUSED, phát EVT-18-08 loại REPLAY_FAILURE_RATE
  Và các mục chưa gửi vẫn TRIAGED, mục đã gửi vẫn chờ kết quả, không gửi lại mục nào hai lần

@L11 @FR-18-030 @BR-18-020
Kịch bản: Hỏng giữa chừng khi phát lại, nguồn không xử lý hai lần
  Điều kiện lượt phát lại đã gửi EVT-18-09 cho mục "D-9" rồi bản sao worker của PH-18 chết trước khi ghi kết quả
  Khi nguồn xử lý xong và báo API-18-076 hai lần cùng idempotencyKey "D-9:0"
  Thì kết quả chỉ được ghi một lần, lần báo thứ hai trả 200 không làm gì
  Khi nguồn không báo kết quả trong 18.dlq.replay.result-timeout-minutes
  Thì ReplayTimeoutSweeper đặt mục REPLAY_FAILED, và phát lại lần nữa dùng cùng khóa nên nguồn không chạy lại hai lần

@L11 @FR-18-017 @BR-18-016
Kịch bản: DLQ tầng sự kiện chỉ hiện siêu dữ liệu và phát lại qua PH-10
  Điều kiện bên nhận webhook hết lượt giao và PH-10 phát EVT-10-11
  Thì PH-18 tạo mục FEDERATED chỉ có siêu dữ liệu, không có bản sao nội dung
  Khi người vận hành mở chi tiết
  Thì PH-18 lấy phần chi tiết bằng API-10-061 và không lưu lại
  Khi người vận hành phát lại
  Thì PH-18 gọi API-10-064 với scope event:replay, PH-10 tự duyệt phía sự kiện, và kết quả về qua EVT-10-12

@L11 @BR-18-017 @ERR-18-008
Kịch bản: Không ghi được kiểm toán thì không lộ payload
  Điều kiện PH-13 không nhận kiểm toán
  Khi người vận hành có PERM-18-dlq-payload gọi API-18-047 kèm lý do hợp lệ
  Thì nhận ERR-18-008 và không có nội dung nào được trả
  Và khi gọi thiếu lý do thì nhận ERR-18-007

@L11 @BR-10-018 @ERR-18-103 @ERR-18-038
Kịch bản: Cách ly tenant trên DLQ và phát lại
  Điều kiện tenant "T68" có mục DLQ "D-100" và tenant "T91" có người vận hành hợp lệ
  Khi người vận hành T91 gọi API-18-047 payload:reveal cho "D-100"
  Thì nhận lỗi như mục không tồn tại, không lộ metadata của T68
  Khi một bản tin lên topic "t91.ops.dlq.v1" mang header dh-tenant là "t68"
  Thì PH-18 lưu dưới tenant "T91" với trạng thái POISON và ERR-18-103, không tạo mục trong T68
  Khi dh-runtime của T91 gọi API-18-076 báo kết quả cho mục "D-100" của T68
  Thì nhận ERR-18-038 vì danh tính không khớp nguồn của mục
  Và EVT-18-09 của T68 không xuất hiện trên topic "t91.ops.replay.requested.v1"
```

## 7. Kiểm thử hợp đồng của luồng

| Cặp (bên dùng → bên cung cấp) | Hợp đồng (tệp, mã) | Công cụ | Ai giữ |
|---|---|---|---|
| PH-04 runtime → PH-18 (topic DLQ) | Bảng 4.1b FRS PH-18: bộ header `dh-*`; lược đồ bản tin DLQ ở Apicurio (BR-10-011 miễn lược đồ giá trị cho topic DLQ nên chốt bằng hợp đồng header) | Pact bản tin, Testcontainers Kafka, kiểm thử header | Đội PH-18 giữ hợp đồng, đội PH-04 giữ pact bên gửi |
| PH khác → PH-18 (ghi DLQ) | `openapi-ops.yaml`: `API-18-035`, `API-18-036` | Spectral, oasdiff, Pact | Đội PH-18 |
| PH-18 → PH-04 (phát lại) | `asyncapi-ops.yaml`: `EVT-18-09`; `API-18-188` lấy payload; `API-18-076` kết quả | Pact bản tin, Apicurio BACKWARD | Đội PH-18; đội PH-04 giữ phía nghe |
| PH-18 → PH-10 | `API-10-060`, `API-10-061`, `API-10-064`, `EVT-10-11`, `EVT-10-12` (scope `event:dlq-read`, `event:replay`) | Pact, Spectral | Đội PH-10 |
| PH-18 → PH-13 | `API-13-069` (chẩn đoán theo `trace_id`); kiểm toán qua `{tenant}.audit.recorded.v1` | Pact, WireMock khi PH-13 chưa sẵn sàng | Đội PH-13 |
| PH-18 → PH-09 | API phân loại và kế hoạch che (xem, sửa payload) | Pact, WireMock | Đội PH-09 |
| Ranh giới | PH-18 không gọi trực tiếp hệ đích (BR-18-019); `dh-platform` không đọc CSDL của DU khác | ArchUnit, Spring Modulith test, kiểm thử RLS T90…T99, chaos kiểm 0 mục mất | Đội PH-18 |

Cổng CI-1…9 (D04-02), RG-1…5 (D05-01). Kiểm thử chaos "không mất bản tin" (NFR-18-001) là bài kiểm thử riêng của lane QA và OPS, không thay cho kiểm thử hợp đồng.

## 8. Nguồn và trang liên quan

- [D02-06 §6.6](../../datahub-docs/02-yeu-cau/D02-06-dfd-phan-loai-du-lieu.md) DFD mức 2 xử lý bản tin lỗi
- [D03-02-PH18 SDD](../../datahub-docs/03-thiet-ke/sdd/D03-02-PH18-sdd-van-hanh.md) §4.6, §4.8, §4.9, §4.11, §5.2, §5.5, §5.6
- [D02-03-PH18 FRS](../../datahub-docs/02-yeu-cau/frs/D02-03-PH18-frs-van-hanh.md), [D02-03-PH04 FRS](../../datahub-docs/02-yeu-cau/frs/D02-03-PH04-frs-tich-hop.md) (mục xử lý lỗi), [D03-04-PH10 API](../../datahub-docs/03-thiet-ke/api/D03-04-PH10-api-su-kien.md)
- Trang bc: [PH-18](../01-mien/bc/PH18-van-hanh.md), [PH-04](../01-mien/bc/PH04-tich-hop.md), [PH-10](../01-mien/bc/PH10-su-kien.md), [PH-13](../01-mien/bc/PH13-giam-sat-kiem-toan.md), [PH-09](../01-mien/bc/PH09-quyen-rieng-tu.md)
- Luồng liên quan: [L07 Phát nhận sự kiện](L07-phat-nhan-su-kien.md), [L09 Dữ liệu chủ và chất lượng](L09-du-lieu-chu-va-chat-luong.md), [L10 Thanh toán, đối soát](L10-thanh-toan-doi-soat.md), [L13 Di trú hệ cũ](L13-di-tru-he-cu.md)
- [Bản đồ ngữ cảnh](../01-mien/02-ban-do-ngu-canh.md), [Nguyên tắc hợp đồng](../03-hop-dong/01-nguyen-tac.md), [Chiến lược kiểm thử](../04-kiem-thu-mien/01-chien-luoc.md)
