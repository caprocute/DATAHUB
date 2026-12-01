---
trang: luong/L07
ten: Phát và nhận sự kiện qua PH-10
phan_he: PH-10, PH-03, PH-12, PH-09, PH-18, PH-01, PH-02, PH-13, PH-20
nguon: D02-06 §6.3, D03-01 SAD §7.3 §7.4.3, D03-02-PH10 §4.5 §4.6 §4.8 §4.9 §5.1 §5.3 §5.4 §5.5 §8, D02-03-PH10 BR-10-001…036
cap_nhat: 2026-12-01
---

# L07 · Phát và nhận sự kiện qua PH-10

> Trang điều hướng. Nguồn sự thật: [D02-06 §6.3](../../datahub-docs/02-yeu-cau/D02-06-dfd-phan-loai-du-lieu.md), [SAD §7.4.3](../../datahub-docs/03-thiet-ke/D03-01-sad.md), [FRS PH-10](../../datahub-docs/02-yeu-cau/frs/D02-03-PH10-frs-su-kien.md), [SDD PH-10](../../datahub-docs/03-thiet-ke/sdd/D03-02-PH10-sdd-su-kien.md). Khi lệch, tài liệu gốc đúng.

## 1. Mục tiêu và phạm vi

**Kích hoạt.** HTTT phát một sự kiện nghiệp vụ (ví dụ "đã đăng ký khai sinh") lên một topic; HTTT khác đã đăng ký nhận sẽ được giao sự kiện qua webhook có ký, hoặc kéo qua API. Luồng gồm hai pha: pha khai báo và duyệt (tạo dự án, topic, lược đồ, bên phát, bên nhận, publication, subscription) làm một lần, và pha chạy (data plane) làm mỗi sự kiện.

**Kết quả mong đợi.** Sự kiện đã qua kiểm phong bì CloudEvents 1.0, kiểm lược đồ, chống trùng, ghi bền lên Kafka (`acks=all`), giao ít nhất một lần tới đúng bên nhận có subscription được duyệt, giữ thứ tự trong phân vùng. Giao không được thì vào DLQ và không bao giờ bị mất hay gửi không ký (BR-10-024).

**Tác nhân.** IE (khai báo), IA (duyệt bốn mắt), TA, TO (xử lý DLQ), tài khoản máy của HTTT phát và nhận. Phạm vi `scope`: `topic:{tên}:publish`, `topic:{tên}:subscribe`.

**Bounded context.** Chủ luồng: [PH-10 Sự kiện](../01-mien/bc/PH10-su-kien.md) (`dh-integration` control plane; `dh-runtime` vai `gateway` và `dispatcher`; Kafka, Apicurio). [PH-03 Cổng API](../01-mien/bc/PH03-cong-api.md) (xác thực, scope, hạn mức, OPA). [PH-12](../01-mien/bc/PH12-dinh-danh-phan-quyen.md) (scope Keycloak, bundle OPA). [PH-09 Quyền riêng tư](../01-mien/bc/PH09-quyen-rieng-tu.md) (mức hợp đồng của topic, chấp thuận cho topic Nhạy cảm). [PH-18 Vận hành](../01-mien/bc/PH18-van-hanh.md) (xử lý lại DLQ, cảnh báo lag). [PH-01](../01-mien/bc/PH01-ket-nap-httt.md) (HTTT `ACTIVE`, trạng thái). [PH-02](../01-mien/bc/PH02-danh-muc-dich-vu.md) (hiển thị topic như dịch vụ). [PH-13](../01-mien/bc/PH13-giam-sat-kiem-toan.md) (lag, kiểm toán). [PH-20](../01-mien/bc/PH20-quan-tri-tenant.md) (hạn mức, ACL nền, tạo ở [L01](L01-khoi-tao-tenant.md)).

**NFR then chốt.** Phát một sự kiện p99 ≤ 50 ms (NFR-10-002). Từ chối truy cập sau khi tạm ngừng trong ≤ 60 giây (NFR-10-009). Topic đã duyệt tới `ACTIVE` trong khoảng 3 phút, subscription PUSH tới giao trong 2 phút (TC-10-012, TC-10-056). Giao nhận ít nhất một lần, bên nhận bắt buộc xử lý idempotent (BR-10-009).

**Ngoài phạm vi.** Sự kiện giữa các DU nội bộ của Datahub không qua cổng này mà theo mẫu outbox và Debezium (SAD §7.3). Chỉ phần đó cũng dùng lại nhà sản xuất Kafka nhưng không có publication, subscription.

## 2. Sơ đồ trình tự

```mermaid
sequenceDiagram
  actor IE as Kỹ sư tích hợp
  actor IA as Người duyệt
  participant P10 as PH-10 dh-integration
  participant AP as Apicurio
  participant K as Kafka topic t68
  participant HP as HTTT phát
  participant AX as APISIX và OPA
  participant GW as event-gateway
  participant DSP as event-dispatcher
  participant HN as HTTT nhận
  IE->>P10: API-10-009 tạo topic, API-10-033 bên phát, API-10-043 publication
  IE->>P10: API-10-038 bên nhận, API-10-051 xác minh endpoint, API-10-047 subscription
  IA->>P10: API-10-059 duyệt bốn mắt
  P10->>AP: Đăng ký lược đồ, quy tắc BACKWARD
  P10->>K: Cấp phát topic và DLQ qua Git, Strimzi, EVT-10-01
  P10->>AX: Scope publish và dữ liệu OPA, EVT-10-06, EVT-10-08
  HP->>AX: API-10-079 POST topics events, token, scope publish
  AX->>AX: Token, scope, limit-count, OPA
  AX->>GW: Chuyển tiếp kèm X-DH-Tenant qua mTLS
  GW->>AP: Lấy lược đồ theo contentId, có đệm
  GW->>GW: Kiểm phong bì CloudEvents, dữ liệu theo lược đồ, chống trùng
  GW->>K: Produce acks=all, idempotent
  K-->>GW: Partition, offset
  GW-->>HP: 202 đã nhận
  DSP->>K: Tiêu thụ theo nhóm của subscription
  DSP->>DSP: Kiểm dhtenant khớp tiền tố topic
  DSP->>HN: Webhook HTTPS ký HMAC-SHA256
  HN-->>DSP: 2xx
  DSP->>K: Commit offset
```

Sự kiện chỉ vào Kafka sau ba lớp kiểm: gateway (xác thực, hạn mức, ủy quyền), cổng sự kiện (lược đồ, chống trùng) và ACL Kafka theo tiền tố tenant. Phía nhận, bộ giao nhận kiểm tenant một lần nữa trước khi đẩy webhook.

## 3. Các bước

| Bước | BC | Lệnh hoặc sự kiện | Dữ liệu chính | Bất biến | Lỗi và xử lý |
|---|---|---|---|---|---|
| 1 Dự án, topic | PH-10 | API-10-002 `POST /projects`, API-10-009 `POST /topics`, API-10-012 `:submit` | Tên `{tenant}.{miền}.{thực-thể}.{sự-kiện}.v{n}`, số phân vùng, lưu giữ, mức hợp đồng | BR-10-002 tên theo mẫu; BR-10-003 mã bất biến; BR-10-004 nhân bản 3, `min.insync.replicas` 2; BR-10-030 `platform.`, `dh.` chỉ đăng ký máy | ERR-10-011 vượt hạn mức tenant |
| 2 Lược đồ | PH-10, Apicurio | API-10-023, API-10-026 `:check`, API-10-027 `:submit` | JSON Schema hoặc Avro; mức tương thích `BACKWARD` | BR-10-011 một lược đồ giá trị; BR-10-012; BR-10-013 phiên bản `ENABLED` bất biến, phá vỡ thì topic `.v{n+1}`; BR-10-014 sự kiện chỉ mang định danh nếu có DLCN | Lược đồ không hợp lệ chặn tạo topic |
| 3 Duyệt, cấp phát | PH-10, PH-09 | API-10-059 `:approve`, EVT-10-05, EVT-10-01 `topic.activated` | Topic `ACTIVE`, DLQ `{topicName}.dlq`, `KafkaTopic` qua Git và Strimzi | BR-10-010 bốn mắt; BR-10-036 cấu hình cụm qua Git; mức hợp đồng của topic do PH-09 xác nhận (D02-06 §6.3) | ERR-10-029 phụ thuộc không khả dụng (xóa bù artifact Apicurio nếu Git lỗi); thử lại API-10-013 hoặc hủy API-10-014 |
| 4 Bên phát, publication | PH-10, PH-12, PH-03 | API-10-033, API-10-043, EVT-10-06 | Scope `topic:{tên}:publish` gắn vào client Keycloak; cặp (client, topic, PUBLISH) vào bundle OPA | BR-10-020 scope chỉ khi `ACTIVE`; BR-10-019 topic Nhạy cảm cần bên phát đạt cấp độ ATTT | ERR-10-051 chưa đạt cấp độ ATTT |
| 5 Bên nhận, subscription | PH-10 | API-10-038, API-10-051 xác minh endpoint, API-10-047 `deliveryMode PUSH`, API-10-059, API-10-120 nhận khóa ký một lần, EVT-10-08 | Webhook HTTPS, `workerCount`, `startPosition`, chính sách `failurePolicy`, khóa ký ở OpenBao | BR-10-026 endpoint HTTPS TLS ≥ 1.2, FQDN trong danh sách egress; BR-10-027 khóa ký hiện một lần; BR-10-022 vị trí đọc đặt bằng Admin API | ERR-10-027 xác minh endpoint quá 24 giờ |
| 6 Phát | PH-10 gateway, PH-03 | API-10-079 `POST /api/event/v1/topics/{topicName}/events` | Phong bì CloudEvents 1.0 (`id`, `source`, `type`, `dataschema`, `dhtenant`), `data` | BR-10-001 tenant từ ngữ cảnh xác thực và tiền tố topic; BR-10-021 `source` thuộc HTTT của token, nền tảng ghi đè `dhtenant`; BR-10-007 `acks=all` | ERR-10-103 topic không tồn tại hoặc khác tenant; ERR-10-104 sai phong bì; ERR-10-105 sai lược đồ; ERR-10-108 không đủ bản sao thì 503 |
| 7 Chống trùng, ghi | PH-10 | Khóa Valkey `dh:{tenant}:evt:dedup:{publicationCode}:{id}` TTL 24 giờ | Kết quả `done:{partition}:{offset}` | Lô ghi bằng giao dịch Kafka: tất cả hoặc không | Lượt trùng trả `202` kết quả cũ |
| 8 Giao PUSH | PH-10 dispatcher | Nhóm `dh-sub-{tenant}-{subscriptionCode}`, `WebhookSigner`, `EgressGuard` | Webhook `X-Datahub-Signature: t=…,v1=…`, `Webhook-Id` (= `ce_id`), `Webhook-Timestamp`, `X-Datahub-Attempt` | BR-10-025 tuần tự trong phân vùng; BR-10-009 ít nhất một lần | ERR-10-111, ERR-10-112 tạm thời thì thử lại; ERR-10-113 vĩnh viễn vào DLQ; ERR-10-114, ERR-10-115 TLS và đích bị chặn; ERR-10-117 không đọc được khóa ký thì tạm dừng phân vùng |
| 9 Kéo | PH-10 gateway | API-10-081 `events:ack`, API-10-082 `events:nack` | Lease và cursor, scope `subscribe` | Nack đưa vào DLQ | Hết lease thì giao lại |
| 10 DLQ | PH-10, PH-18 | `DlqWriter`, `DlqIngestor`, EVT-10-11 `delivery.dead-lettered`; API-10-064 `POST /replays`, API-10-062 loại bỏ | Mục DLQ bền, nội dung Nhạy cảm mã hóa `transit/dh-{tenant}-event-dlq` | BR-10-024 chỉ commit offset sau khi DLQ xác nhận; BR-10-028 phát lại có lý do và duyệt | Ghi DLQ lỗi thì không commit, thử lại 5 giây, cảnh báo nghiêm trọng |
| 11 Giám sát | PH-10, PH-13, PH-18 | EVT-10-10 `lag-alerted`; API-10-085 báo cáo giao nhận | Lag, tỷ lệ giao, ngắt mạch | Tỷ lệ lỗi ≥ 50% kéo dài thì `SUSPENDED` (`CIRCUIT_BREAKER`) | API-10-086, API-10-119 tạm ngừng và tự tiếp tục |

## 4. Nhất quán, bù trừ và thời gian

**Pha khai báo.** Là saga ngắn nhiều hệ ngoài giao dịch CSDL: Apicurio, Git, Strimzi, Keycloak, OPA, OpenBao. Mỗi bước idempotent và ghi dấu hoàn tất vào `ApprovalRequest.checks`, nên chạy tiếp được sau lỗi. Bù trừ: commit Git lỗi sau khi artifact Apicurio đã tạo thì xóa bù artifact (ERR-10-029), yêu cầu giữ `PENDING`. Topic cấp phát không báo `Ready` thì `FAILED`, thử lại hoặc hủy về `DRAFT`. Subscription bước nào lỗi thì `FAILED`, phần đã làm được dọn bằng thao tác thu hồi.

**Pha chạy.** Không có giao dịch phân tán. Ngữ nghĩa là ít nhất một lần, nên trùng là bình thường và bên nhận chống trùng theo `id` hoặc `Webhook-Id`. Hai điểm tránh mất sự kiện: bên phát chỉ nhận `202` sau khi Kafka xác nhận `acks=all`, bên nhận chỉ được commit offset sau khi giao xong hoặc DLQ đã xác nhận. Sự kiện phát hành bởi DU nội bộ của Datahub đi qua outbox cùng giao dịch với thay đổi nghiệp vụ và Debezium (CC-TX-03), consumer nội bộ khử trùng bằng `ce_id` ở `inbox_event`.

**Hỏng giữa chừng.**

| Điểm hỏng | Ứng xử |
|---|---|
| Kafka không đủ bản sao đồng bộ | Từ chối ghi, 503 kèm `Retry-After`, xóa khóa chống trùng, không hạ `acks` (BR-10-007) |
| `event-gateway` chết giữa lúc ghi | Khóa `pending` cũ hơn 30 giây thì lượt sau ghi lại, chấp nhận trùng hiếm, bên nhận chống trùng |
| Webhook trả 5xx, 408, 425, 429 | Thử lại giãn dần `min(maxMs, initialMs × multiplier^(k-1))` nhiễu 0,8 đến 1,2, tôn trọng `Retry-After`, tạm dừng riêng phân vùng đó, giữ thứ tự |
| Hết `maxRetries`, `failurePolicy DEAD_LETTER` | Ghi DLQ rồi đi tiếp, commit offset sau khi DLQ xác nhận |
| Hết `maxRetries`, `failurePolicy BLOCK` | Tạm ngừng subscription `DELIVERY_BLOCKED`, không commit, bản tin giao lại từ vị trí cũ khi TO tiếp tục |
| Đầu nhận hỏng kéo dài | Ngắt mạch, subscription `SUSPENDED`, worker thăm dò mỗi 5 phút bằng bản tin đầu chưa commit, thành công thì tự `ACTIVE` |
| Không giải tuần tự được bản tin | Vào DLQ ngay với ERR-10-116 |
| `pg-core` ngừng | Bản tin DLQ nằm chờ trên topic `*.dlq` (giữ 7 ngày theo `10.dlq.topic-retention-hours`), `DlqIngestor` nạp lại không nhân đôi (`uq_dlq_entry_source`) |
| Control plane `dh-integration` ngừng | Data plane vẫn chạy bằng `RuntimeConfigCache` |
| Không đọc được khóa ký ở OpenBao | Tạm dừng phân vùng, không gửi không ký (ERR-10-117) |

**Phát lại.** DLQ hoặc đặt lại offset đều qua API-10-064 có lý do và duyệt; `RESET_OFFSET` đòi subscription `PAUSED` (BR-10-028).

**Thứ tự.** Chỉ bảo đảm trong một phân vùng. Topic `orderingRequired` phải dùng `KEY_HASH` hoặc `SINGLE_PARTITION` (BR-10-006).

## 5. Ranh giới tenant và an toàn thông tin

- **Nguồn tenant.** Từ token (APISIX ghi `X-Dh-Tenant`, `X-Dh-Client-Id` qua mTLS, SEC-15), không từ thân. Cổng tách tenant từ tiền tố `topicName` và so với `X-Dh-Tenant`; khác nhau thì ERR-10-103 mà không lộ topic tồn tại ở tenant khác. Bộ giao nhận kiểm `dhtenant` khớp tiền tố topic trước khi đẩy.
- **Cách ly.** Topic luôn có tiền tố tenant, không topic dùng chung giữa tenant trừ `COMMON` chỉ đọc. ACL Kafka theo principal và tiền tố `{tenant}.` (SEC-82), nhóm lược đồ Apicurio theo tenant, khóa Valkey có tiền tố tenant. Mã `dhtenant` do nền tảng ghi đè (BR-10-021).
- **Giả mạo bên phát.** `source` phải thuộc HTTT của token; một HTTT không phát được vào topic của HTTT khác (THR-24 trong D03-07, SEC-82).
- **Topic Nhạy cảm.** Mức hợp đồng của topic do PH-09 xác nhận khi tạo; thân bản tin mã hóa ở tầng ứng dụng trước khi vào Kafka, thời hạn giữ ngắn hơn mặc định; subscription cần chấp thuận của chủ quản qua PH-09 và căn cứ (BR-10-019, D02-06 §6.3). Topic Nhạy cảm chỉ có bên phát, bên nhận `SYSTEM` đạt cấp độ ATTT.
- **Webhook.** Ký HMAC-SHA256 với `Webhook-Id` và `Webhook-Timestamp` chống phát lại; bí mật ký chỉ ở OpenBao và hiện một lần (BR-10-027). Egress chặn dải riêng, ghim IP chống DNS rebinding, không theo chuyển hướng, TLS ≥ 1.2 (BR-10-026, SEC-16).
- **Nhóm dữ liệu D02-06 §6.3.** Sự kiện: theo hợp đồng của topic. Lược đồ: nội bộ nền tảng. DLQ nội dung Nhạy cảm mã hóa bằng khóa tenant (SEC-31, SEC-88).
- **Kiểm toán.** Mọi chuyển trạng thái, duyệt, phát lại ghi kiểm toán qua PH-13; lag và giao nhận gửi bằng OTLP.

## 6. Kịch bản chấp nhận

```gherkin
# language: vi
@L07 @FR-10-033 @FR-10-038 @BR-10-009
Tính năng: Phát và nhận sự kiện qua PH-10

  Kịch bản: Đường chính, từ khai báo tới giao webhook
    Biết topic `t68.ho-tich.khai-sinh.da-dang-ky.v1` ACTIVE với lược đồ BACKWARD
    Và HTTT phát `ho-tich` có publication ACTIVE, HTTT nhận `bao-hiem` có subscription PUSH ACTIVE đã xác minh endpoint
    Khi `ho-tich` gọi API-10-079 với sự kiện CloudEvents đúng lược đồ
    Thì cổng trả 202 sau khi Kafka xác nhận acks=all
    Và bộ giao nhận gọi webhook của `bao-hiem` kèm X-Datahub-Signature hợp lệ, nhận 200 và commit offset

  @FR-10-033 @BR-10-021
  Kịch bản: Từ chối sự kiện sai lược đồ hoặc sai nguồn
    Biết topic ACTIVE và `ho-tich` có publication
    Khi `ho-tich` gửi sự kiện thiếu trường bắt buộc theo lược đồ, rồi gửi sự kiện có source của HTTT khác
    Thì lần đầu nhận 422 ERR-10-105, lần hai nhận 400 ERR-10-104 và không có bản tin nào vào Kafka

  @FR-10-050 @BR-10-024
  Kịch bản: Hỏng giữa chừng, webhook lỗi kéo dài rồi vào DLQ và phát lại
    Biết subscription có maxRetries 5, failurePolicy DEAD_LETTER và webhook của `bao-hiem` trả 503 liên tục
    Khi bộ giao nhận thử đủ 5 lần giãn dần
    Thì bản tin gốc được ghi vào `t68.ho-tich.khai-sinh.da-dang-ky.v1.dlq`, topic DLQ xác nhận rồi offset mới commit
    Và DlqIngestor tạo mục NEW, EVT-10-11 báo PH-18
    Và sau khi webhook phục hồi, TO gửi API-10-064 phát lại có lý do, được duyệt và bản tin giao lại đúng một lần theo Webhook-Id

  @BR-10-007 @ERR-10-108
  Kịch bản: Hỏng giữa chừng, Kafka thiếu bản sao đồng bộ
    Biết cụm Kafka chỉ còn một bản sao đồng bộ cho phân vùng
    Khi HTTT phát gọi API-10-079
    Thì cổng trả 503 ERR-10-108 kèm Retry-After, khóa chống trùng bị xóa và `acks` không bị hạ
    Và khi cụm phục hồi, gửi lại cùng id được ghi đúng một bản

  @FR-10-050 @BR-10-009
  Kịch bản: Bên phát gửi trùng id, bên nhận không nhận hai lần
    Biết sự kiện id E1 đã ghi thành công và khóa chống trùng còn trong 24 giờ
    Khi `ho-tich` gửi lại E1 vì không nhận được phản hồi
    Thì cổng trả 202 kèm partition, offset cũ và không tạo bản tin thứ hai trên Kafka

  @BR-10-001 @BR-10-021 @SEC-82
  Kịch bản: Cách ly tenant, HTTT T91 không phát hay nhận topic của T68
    Biết topic của T68 ACTIVE và HTTT `so-y-te` ở T91 có publication trên topic của T91
    Khi `so-y-te` gọi API-10-079 vào topic `t68.ho-tich.khai-sinh.da-dang-ky.v1`
    Thì cổng trả 404 ERR-10-103 không lộ topic có tồn tại ở tenant khác
    Và principal của T91 không có ACL đọc trên tiền tố `t68.` nên một consumer Kafka của T91 cũng bị từ chối
    Và bộ giao nhận từ chối giao bản tin có dhtenant lệch tiền tố topic

  @BR-10-019 @SEC-37
  Kịch bản: Subscription tới topic Nhạy cảm cần đạt ATTT và chấp thuận
    Biết topic có trường Nhạy cảm và HTTT nhận chưa đạt cấp độ ATTT của tenant
    Khi IE đề nghị subscription cho HTTT đó
    Thì hệ thống từ chối ERR-10-051 và không cấp scope, không mở worker
```

## 7. Kiểm thử hợp đồng của luồng

| Cặp (bên dùng → bên cung cấp) | Hợp đồng | Công cụ | Ai giữ |
|---|---|---|---|
| HTTT phát → PH-10 gateway | `ph10/openapi-event.yaml` API-10-079; phong bì CloudEvents 1.0 | Spectral, oasdiff | PH-10 |
| PH-10 → Apicurio | Lược đồ nhóm theo tenant, quy tắc `BACKWARD` | Apicurio BACKWARD, kiểm tương thích tự động | PH-10 (chủ topic) |
| HTTT nhận ← PH-10 (webhook) | Đặc tả webhook (tiêu đề `X-Datahub-*`, `Webhook-Id`, chữ ký) | Kiểm thử chữ ký (TC-10-061, TC-10-062), WireMock đầu nhận | PH-10 |
| PH-10 → PH-12 | Scope `topic:{tên}:publish`, bundle OPA `event/grants/{tenant}.json` | Pact, kiểm thử chính sách OPA | PH-12 |
| PH-10 → PH-09 | Mức hợp đồng topic, chấp thuận | Pact (`ph09/openapi-privacy.yaml`) | PH-09 |
| PH-20 → PH-10 | EVT-20-01, EVT-20-04, API-20-166 (báo S06) | Apicurio BACKWARD, Pact | PH-20, PH-10 |
| PH-01 → PH-10 | EVT-01-03, API-01-063, API-01-064 (bản sao HTTT) | Apicurio BACKWARD, Pact | PH-01 |
| PH-10 → PH-18, PH-13, PH-02 | EVT-10-01, 03, 04, 07, 09, 10, 11, 12 (`ph10/asyncapi-event.yaml`) | Apicurio BACKWARD | PH-10 |
| Kafka | ACL theo tiền tố tenant (THR-25) | Testcontainers Kafka kiểm ACL | PH-10 |

Kiểm thử miền: TC-10-012 (duyệt tạo topic), TC-10-050 (chống trùng), TC-10-056, TC-10-061, TC-10-062, TC-10-067, TC-10-068, TC-10-071 (giao PUSH, thử lại, DLQ) trong [D05-02-PH10](../../datahub-docs/05-kiem-thu/test-case/D05-02-PH10-test-case.md). Dùng Testcontainers Kafka và Apicurio, đầu nhận giả bằng WireMock.

## 8. Nguồn và trang liên quan

- [D02-06 §6.3](../../datahub-docs/02-yeu-cau/D02-06-dfd-phan-loai-du-lieu.md); [SAD §7.3, §7.4.3](../../datahub-docs/03-thiet-ke/D03-01-sad.md)
- [FRS PH-10](../../datahub-docs/02-yeu-cau/frs/D02-03-PH10-frs-su-kien.md) FR-10-033, 036…053; [SDD PH-10](../../datahub-docs/03-thiet-ke/sdd/D03-02-PH10-sdd-su-kien.md) §4.5, §4.6, §4.8, §4.9, §5.1, §5.3 đến §5.5, §8
- Trang bc: [PH-10](../01-mien/bc/PH10-su-kien.md), [PH-03](../01-mien/bc/PH03-cong-api.md), [PH-09](../01-mien/bc/PH09-quyen-rieng-tu.md), [PH-18](../01-mien/bc/PH18-van-hanh.md), [PH-12](../01-mien/bc/PH12-dinh-danh-phan-quyen.md)
- Luồng liên quan: [L01](L01-khoi-tao-tenant.md) (S06 khai báo nền cho tenant), [L06](L06-thiet-ke-phat-hanh-luong.md) (luồng PH-04 là bên phát, nhận), [L11](L11-xu-ly-ban-tin-loi.md) (DLQ, phát lại), [L08](L08-dong-bo-danh-muc.md)

**Điểm lệch giữa tài liệu gốc cần biết.**

1. Quy ước D00-04 §4 (và PH-04, PH-18) nêu DLQ là `{tenant}.ops.dlq.v1`; PH-10 (BR-10-023, SDD §4.9) tạo DLQ riêng cho mỗi topic `{topicName}.dlq` và `DlqIngestor` nạp mọi topic khớp `^{tenant}\..*\.dlq$` vào bảng `dlq_entry` của PH-10. Hai tầng cùng tồn tại: DLQ của giao nhận sự kiện (PH-10) và DLQ của luồng PH-04 vào PH-18; trang này theo PH-10.
2. D02-06 §6.3 vẽ chặng "kéo" như một đường; SDD PH-10 §4.7 hiện thực kéo bằng lease và cursor (API-10-081, API-10-082) và cho thêm kiểu `PULL_KAFKA` cho bên nhận Kafka ngoài (BR-10-035, chỉ khi PA bật).
3. SAD §7.4.3 ghi bộ giao nhận "thử lại theo lịch, hết số lần chuyển DLQ để PH-18 xử lý lại"; SDD PH-10 §4.8 thêm chính sách `BLOCK` (tạm ngừng, không vào DLQ) bên cạnh `DEAD_LETTER`.
