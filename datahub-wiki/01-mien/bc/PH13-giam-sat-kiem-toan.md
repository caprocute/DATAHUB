---
trang: bc/PH13
ten: Giám sát và kiểm toán
phan_he: PH-13
ngu_canh: ObservabilityAudit
nguon: D02-03-PH13 (FRS), D03-02-PH13 (SDD §2.1, §2.3, §4.1, §8.1), D03-03-PH13 (CSDL §1, §3), D03-04-PH13 (API §4, §6), ph13/openapi-giam-sat-kiem-toan.yaml, ph13/asyncapi-giam-sat-kiem-toan.yaml, test-case/ph13/gherkin
cap_nhat: 2026-12-01
---

# PH-13 · Giám sát và kiểm toán (bounded context `ObservabilityAudit`)

> Trang điều hướng. Nguồn sự thật: [FRS](../../../datahub-docs/02-yeu-cau/frs/D02-03-PH13-frs-giam-sat-kiem-toan.md) · [SDD](../../../datahub-docs/03-thiet-ke/sdd/D03-02-PH13-sdd-giam-sat-kiem-toan.md) · [CSDL](../../../datahub-docs/03-thiet-ke/csdl/D03-03-PH13-csdl-giam-sat-kiem-toan.md) · [API](../../../datahub-docs/03-thiet-ke/api/D03-04-PH13-api-giam-sat-kiem-toan.md) · [OpenAPI](../../../datahub-docs/03-thiet-ke/api/ph13/openapi-giam-sat-kiem-toan.yaml) · [AsyncAPI](../../../datahub-docs/03-thiet-ke/api/ph13/asyncapi-giam-sat-kiem-toan.yaml). Khi lệch, tài liệu gốc đúng.

## 1. Tóm tắt

PH-13 gồm **hai đường dữ liệu không bao giờ gặp nhau** (ADR-011, ADR-031): đường quan sát (chỉ số, log, trace) chấp nhận lấy mẫu và mất một phần, lưu ngắn; đường kiểm toán không lấy mẫu, không chặn người dùng, ghi chuỗi băm theo tenant, neo ký hằng giờ và sao sang kho WORM. Đây là **miền con Chung (generic)**: đường quan sát là sản phẩm cấu hình sẵn (bộ LGTM), đường kiểm toán có lõi tự viết nhưng dựa vào WORM của kho đối tượng.

| Mục | Giá trị |
|---|---|
| Miền con | Chung (generic) |
| Nhóm DFD | 4.0 Nền tảng và vận hành |
| DU | `dh-platform` (hai module) + hạ tầng `dh-obs` (LGTM, Alertmanager, OTel Collector) + `dh-olap` (ClickHouse) |
| Module Modulith, package | `audit` và `observability` trong `vn.datahub.platform`; thư viện `dh-audit` nhúng ở mọi DU nguồn |
| Schema | `ph13_audit` (14 bảng) và `ph13_obs` (19 bảng) trên `pg-core`; ClickHouse `access_log` |
| Nhóm REST | `/api/audit/v1`, `/api/observability/v1`, `/api/platform/v1/tenants/{tenantCode}/…` |
| Miền topic | `{tenant}.obs.*` |
| Đợt | PD2 là chính; tích hợp PH-10 ở PD3; phần cuối (kiểm thử bảo mật, runbook) ở PD8 |

### Cái nào là sản phẩm có sẵn, cái nào là mô hình tự viết

| Năng lực | Sản phẩm có sẵn (cấu hình) | Tự viết |
|---|---|---|
| Thu thập, lưu chỉ số, log, trace | OpenTelemetry Collector (agent DaemonSet và gateway 3 bản sao), Mimir (có Ruler), Loki, Tempo, đa tenant theo OrgID | Cấu hình Collector: gắn tenant, che dữ liệu, lấy mẫu đuôi, danh sách nhãn cho phép (BR-13-026), quét dữ liệu cá nhân trong log |
| Bảng điều khiển | Grafana (CSDL `pg-infra`) | Quản lý bộ dashboard theo tenant (`dashboard_set`), đồng bộ sang Grafana (API-13-018) |
| Cảnh báo | Mimir Ruler đánh giá luật, Alertmanager gom nhóm, chống lặp | Vòng đời cảnh báo `Alert`, luật kèm runbook bắt buộc, lịch trực, leo thang, `alert-relay` độc lập cho mức Nghiêm trọng |
| Lượt gọi API | ClickHouse nhận từ `kafka-logger` của APISIX | Truy vấn, che, cách ly tenant |
| Kho WORM | Ceph RGW Object Lock chế độ tuân thủ, bucket `dh-worm-audit` | Bộ sao lô, xác minh băm, vòng đời phân vùng |
| Ký số | OpenBao `transit` (khóa `dh-audit-sign` không xuất được) | Neo băm ký hằng giờ, gói bằng chứng hai chữ ký |
| Chuỗi băm kiểm toán | Không có sản phẩm | **Toàn bộ mô hình `AuditChain`**: `seq` liền kề, `prev_hash`, `hash`, kiểm tra toàn vẹn, xử lý đứt chuỗi |
| Phát hiện bất thường an ninh | Không có sản phẩm | `DetectionRule` (bộ UC-SEC), `SecurityAlert`, đề xuất tạm ngừng HTTT |

## 2. Ngôn ngữ chung

| Thuật ngữ | Tên trong mã | Nghĩa trong ngữ cảnh này | Không nhầm với |
|---|---|---|---|
| Chuỗi kiểm toán | `AuditChain` | Mỗi tenant một chuỗi, kể cả tenant `PLATFORM`; chỉ `append` đổi đầu chuỗi (BR-13-017) | Log ứng dụng |
| Bản ghi kiểm toán | `AuditEvent` | Bản ghi bất biến, `hash = SHA-256(prev_hash ‖ JCS(bản ghi))` | Dòng log của Loki |
| Neo | `AuditAnchor` | Bản tóm tắt `{tenant, seq cuối, hash cuối, thời điểm}` ký hằng giờ, lưu ở ba nơi (BR-13-013) | Điểm kiểm tra của Kafka |
| Lô WORM | `WormBatch` | Dải `seq` liền kề sao sang kho Object Lock; `retainUntil` không rút ngắn (BR-13-020) | Bản sao lưu thường |
| Lượt xác minh | `Verification` | Kiểm tra toàn vẹn chuỗi theo lịch hoặc theo yêu cầu, chỉ đọc (BR-13-033) | Kiểm thử |
| Gói bằng chứng | `ExportRequest` | Tệp xuất ký số hai chữ ký; không ký được thì không xuất (BR-13-014) | Xuất báo cáo thường |
| Phân vùng kiểm toán | `AuditPartition` | Phân vùng tháng `OPEN → SEALED → ARCHIVED` | Phân vùng CSDL nói chung |
| Đứt chuỗi | `integrity = SUSPECT` | Chuỗi hoặc neo không khớp: sự cố Nghiêm trọng, hệ thống không tự sửa (BR-13-012) | Lỗi ghi tạm thời |
| Luật cảnh báo | `AlertRule`, `Runbook` | PromQL hoặc LogQL kèm runbook đủ năm mục, không có trạng thái nháp (BR-13-008) | Luật phát hiện UC-SEC |
| Cảnh báo | `Alert` | Một lần luật thỏa: `FIRING`, `ACKNOWLEDGED`, `SILENCED`, `RESOLVED` | Cảnh báo an ninh |
| Cảnh báo an ninh | `SecurityAlert`, `DetectionRule` | Phát hiện từ bản ghi kiểm toán; đóng cần kết luận (BR-13-024) | Cảnh báo hạ tầng |
| Mục tiêu SIEM | `SiemTarget` | Đích đẩy log đã loại dữ liệu cá nhân, ECS hoặc OCSF (BR-13-034) | Webhook thông báo |
| Phiên liên tenant | `cross-tenant-access` | Truy cập tenant khác có lý do, hạn mặc định 60 phút, ghi ở cả hai chuỗi (BR-13-018) | Quyền có thời hạn của PH-12 (nguồn cấp quyền) |
| Chuỗi hoạt động | active series | Số tổ hợp nhãn chỉ số, tối đa theo hạn mức (BR-13-026) | Số bản ghi log |

## 3. Mô hình miền

### 3.1. Aggregate

SDD §4.1 chia hai miền độc lập: **miền kiểm toán** có sáu aggregate quanh chuỗi của một tenant; **miền quan sát** có bốn aggregate (cảnh báo, luật, an ninh, đích SIEM).

| Aggregate (gốc) | Thực thể, VO bên trong (mã EN) | Bất biến (mã BR) | Ranh giới nhất quán, khóa đồng thời |
|---|---|---|---|
| `AuditChain` | `audit_chain` (EN-13-03), `AuditEvent` (EN-13-01), `AuditAnchor` (EN-13-02), `WormBatch` | BR-13-001 (không lấy mẫu), BR-13-002 (không sửa, xóa), BR-13-012, BR-13-017, BR-13-019 | `seq` liên tục không khoảng trống; `headSeq`, `headHash` bằng bản ghi cuối; `CLOSED` không nhận bản ghi (ERR-13-043); trigger `tg_audit_chain_guard`; `status` tách khỏi `integrity` |
| `Verification` | `audit_verification` (EN-13-04) | BR-13-033 (chỉ đọc) | Mỗi tenant một lượt `RUNNING` (ERR-13-032) |
| `ExportRequest` | `audit_export` (EN-13-05) | BR-13-014, BR-13-029 | Không hai yêu cầu cùng `scope_hash` đang chạy (ERR-13-025) |
| `Reconciliation` | `audit_reconciliation` (EN-13-06) | BR-13-001 (chênh lệch phải bằng 0) | Theo (DU, tenant, ngày `Asia/Ho_Chi_Minh`) |
| `AuditPartition` | `audit_partition` (EN-13-21) | BR-13-020 | `ARCHIVED` chỉ khi mọi lô WORM đủ, băm khớp (ERR-13-125) |
| `AlertRule` | `alert_rule` (EN-13-07), `Runbook` (EN-13-08) | BR-13-008, 009, 031, 032 | Luật `PLATFORM` tenant không sửa, tắt (ERR-13-019); không quá `13.alert.max-rules` luật |
| `Alert` | `alert` (EN-13-09), `alert_action` (EN-13-11), `alert_notification` (EN-13-10) | BR-13-021, 022, 023 | Khóa tự nhiên (`tenant`, `rule_code`, `fingerprint`); `version` + `If-Match` (ERR-13-007) |
| `DetectionRule` | `detection_rule` (EN-13-14) | BR-13-025 | Ngưỡng nới không quá 2 lần mặc định (ERR-13-024) |
| `SecurityAlert` | `security_alert` (EN-13-15), `incident_report` (EN-13-22) | BR-13-024 | Đóng cần một trong ba kết luận (ERR-13-023) |
| `SiemTarget` | `siem_target` (EN-13-16) | BR-13-034 | `purpose = AUTHORITY` tắt mặc định (ERR-13-039) |
| Cấu hình quan sát | `tenant_obs_config` (EN-13-19), `probe_definition` (EN-13-20), `dashboard_set` (EN-13-17), `saved_query` (EN-13-18), `notification_channel` (EN-13-13), `oncall_schedule` (EN-13-12) | BR-13-028, 031 | Lịch trực không hở, không chồng ca (ERR-13-034) |

Bảng hạ tầng không có mã EN: `audit_signing_key`, `audit_quarantine`, `audit_source_grant`, `audit_worm_batch`, `audit_anchor_publish`, `outbox`, `shedlock` (CSDL §3).

```mermaid
classDiagram
  class AuditChain
  class AuditEvent
  class AuditAnchor
  class WormBatch
  class Verification
  class ExportRequest
  class AuditPartition
  class AlertRule
  class Runbook
  class Alert
  class DetectionRule
  class SecurityAlert
  AuditChain "1" *-- "*" AuditEvent
  AuditChain "1" *-- "*" AuditAnchor
  AuditChain "1" *-- "*" WormBatch
  AuditChain "1" o-- "*" Verification
  AuditChain "1" o-- "*" ExportRequest
  AuditChain "1" o-- "*" AuditPartition
  AuditAnchor "1" ..> "0..1" WormBatch : công bố
  AlertRule "1" --> "1" Runbook
  AlertRule "1" o-- "*" Alert
  DetectionRule "1" o-- "*" SecurityAlert
```

Sơ đồ rút từ hai sơ đồ của SDD §4.1. `AuditChain` là aggregate gốc duy nhất được ghi: mọi bản ghi mới đi qua `append`; `AuditEvent` và `AuditAnchor` bất biến sau khi ghi. Miền kiểm toán và miền quan sát chỉ nối nhau bằng sự kiện ứng dụng bền (`ChainBrokenEvent`, kết quả đối chiếu), không import chéo (Modulith).

### 3.2. Vòng đời

Chuỗi kiểm toán: hai trục độc lập `status` (`OPEN`, `CLOSED`) và `integrity` (`OK`, `SUSPECT`) (SDD §8.1):

```mermaid
stateDiagram-v2
  [*] --> OK
  OK --> SUSPECT : kiểm tra FAILED, neo lệch hoặc TamperProbe
  SUSPECT --> OK : SO kết luận và lượt kiểm tra mới đạt trên đoạn sau điểm đứt
```

Chuỗi `OPEN` đang `SUSPECT` vẫn nhận bản ghi; chuỗi `CLOSED` vẫn có thể nghi vấn. Hệ thống không tự sửa, nối lại hay dựng lại chuỗi (BR-13-033); ngoại lệ duy nhất là FR-13-062, khôi phục sau sự cố mất dữ liệu (chốt 27/11/2026).

Cảnh báo (SDD §8.1):

```mermaid
stateDiagram-v2
  [*] --> FIRING : luật thỏa đủ forSeconds
  FIRING --> ACKNOWLEDGED : acknowledge, dừng leo thang
  FIRING --> SILENCED : silence (≤ 7 ngày, Nghiêm trọng ≤ 24 giờ)
  ACKNOWLEDGED --> SILENCED
  SILENCED --> FIRING : hết hạn mà điều kiện còn
  FIRING --> RESOLVED : resolve hoặc webhook resolved
  ACKNOWLEDGED --> RESOLVED
  SILENCED --> RESOLVED
```

Cảnh báo Nghiêm trọng chưa xác nhận sau 15 phút leo thang cấp 2, sau 30 phút cấp 3 (BR-13-022). Còn: phân vùng `OPEN → SEALED → ARCHIVED`; yêu cầu xuất `REQUESTED → RUNNING → READY | FAILED | CANCELLED`, `READY → EXPIRED` sau 7 ngày; `SecurityAlert` `NEW → ACKNOWLEDGED → CLOSED`; `AlertRule` `ACTIVE ⇄ DISABLED → RETIRED`; lượt xác minh `RUNNING → PASSED | FAILED`.

### 3.3. Value object và kiểu chuẩn

| VO | Ghi chú |
|---|---|
| `hash`, `prevHash`, `seq` | `SHA-256(prev_hash ‖ JCS(bản ghi không gồm hash))`, `seq` liên tục theo tenant |
| HMAC khóa nghiệp vụ | Số định danh chỉ lưu `HMAC-SHA256` theo khóa `dh-{tenant}-audit-hmac` (BR-13-005) |
| `Severity` (`CRITICAL`, `WARNING`, `INFO`) | Phân theo triệu chứng người dùng (BR-13-009) |
| `Verdict` | Ba kết luận đóng cảnh báo an ninh: sự cố thật, báo nhầm, chấp nhận rủi ro (BR-13-024) |
| `Resolution` | `FIXED`, `NO_ACTION`, `EXTERNAL` kèm nguyên nhân, hành động, kết quả (BR-13-023) |
| Nhãn chỉ số | Chỉ nhãn trong danh sách cho phép; cấm `trace_id`, `user_id`, `client_ip`; tối đa 250.000 chuỗi theo FRS (BR-13-026) |
| `_unattributed` | Tenant gán khi dữ liệu quan sát thiếu nhãn, chỉ vai trò nền tảng xem (BR-13-027) |
| Phân loại dữ liệu | `SENSITIVE` không bao giờ ở dạng rõ trong log, trace, chỉ số, bản ghi kiểm toán (BR-13-011, 035); DD-08 |

Kiểu chuẩn T-* của D00-01 §5 dùng cho mã tenant, thời điểm.

## 4. Hành vi

### 4.1. Lệnh

Hai đường: kiểm toán (`/api/audit/v1`) và quan sát (`/api/observability/v1`). Đa số đường kiểm toán là **đọc**; ghi vào chuỗi chỉ qua tiếp nhận Kafka, không có API ghi cho người dùng.

| Lệnh | API | Aggregate | Bất biến kiểm tra | Sự kiện phát | Lỗi chính |
|---|---|---|---|---|---|
| Ghi lô bản ghi dự phòng (DU gọi) | API-13-089 `POST /api/audit/v1/internal/records:batch` | `AuditChain` | BR-13-001, 003, 017; chuỗi chưa đóng | không | ERR-13-043, 044, ERR-13-101…105 (runtime) |
| Tra cứu nhật ký kiểm toán | API-13-074 `POST /api/audit/v1/records:search` | `AuditChain` (đọc, tự ghi vết) | BR-13-006, 007, 029 | EVT-13-12 khi liên tenant | ERR-13-012, 028, 029, 031 |
| Yêu cầu kiểm tra toàn vẹn | API-13-077 `POST /api/audit/v1/verifications` | `Verification` | BR-13-033 | EVT-13-07 | ERR-13-008, 028, 032 |
| Yêu cầu xuất bằng chứng ký số | API-13-082 `POST /api/audit/v1/exports` | `ExportRequest` | BR-13-007, 014, 029 | EVT-13-08 | ERR-13-012, 013, 025, 028 |
| Khởi tạo quan sát và chuỗi cho tenant mới | API-13-072 `POST /api/platform/v1/tenants/{tenantCode}/observability:provision` | `AuditChain`, cấu hình | Lũy đẳng theo `Idempotency-Key` | EVT-13-10 | ERR-13-037, 042 |
| Đóng chuỗi khi tenant ngừng hoặc sáp nhập | API-13-073 `…/audit-chain:close` | `AuditChain` | Có neo cuối `final` | EVT-13-06 | ERR-13-043 |
| Xác nhận, đóng cảnh báo, tạm ẩn | API-13-032 `:acknowledge`, API-13-033 `:resolve`, API-13-034 `:silence` | `Alert` | BR-13-021, 023 | EVT-13-02 (khi `RESOLVED`) | ERR-13-020, 021, 022 |
| Tạo, sửa, tắt, bật luật cảnh báo | API-13-036, API-13-038, API-13-040 `:disable`, API-13-041 `:enable`; thử API-13-039 `:test` | `AlertRule` | BR-13-008, 031, 032 | EVT-13-10 | ERR-13-017, 018, 019 |
| Tạo runbook | API-13-043, API-13-044 | `AlertRule` | Đủ năm mục | EVT-13-10 | ERR-13-017 |
| Lịch trực, kênh thông báo | API-13-046, API-13-049, thử API-13-051 | cấu hình | BR-13-022 (≥ hai kênh khác loại với mức Nghiêm trọng) | không | ERR-13-033, 034 |
| Tinh chỉnh luật phát hiện | API-13-055 `PATCH /detection-rules/{ruleCode}` | `DetectionRule` | BR-13-025 | EVT-13-10 | ERR-13-024, 028 |
| Tiếp nhận, đóng cảnh báo an ninh | API-13-058 `:acknowledge`, API-13-059 `:close` | `SecurityAlert` | BR-13-024 | EVT-13-04 phát lúc tạo | ERR-13-020, 023 |
| Đề xuất tạm ngừng HTTT | API-13-060 `:propose-suspension` (gọi API-01-089 của PH-01) | `SecurityAlert` | Cần lý do, xác thực lại | không (đi qua PH-01) | ERR-13-008, 028 |
| Mục tiêu SIEM | API-13-062, 063, thử API-13-064 | `SiemTarget` | BR-13-034 | EVT-13-10 | ERR-13-039 |
| Sinh báo cáo sự cố | API-13-065 `POST /incident-reports:generate` | `SecurityAlert` | Cần lý do | không | ERR-13-008 |
| Đặt tham số, hạn mức | API-13-071 `PATCH /settings` | cấu hình | Lưu giữ ≥ 3 năm | EVT-13-10 | ERR-13-040, 041 |
| Nhận cảnh báo từ Alertmanager | API-13-090 `POST /internal/alertmanager:webhook` | `Alert` | Nhãn `tenant`, `rule_code` hợp lệ | EVT-13-01 | ERR-13-044 |

Danh mục đầy đủ ở [danh mục OpenAPI](../../03-hop-dong/02-danh-muc-openapi.md).

### 4.2. Truy vấn và mô hình đọc

- Thu thập quan sát không đi qua API: OTLP, Prometheus, `filelog` về Collector rồi vào Mimir, Loki, Tempo. Truy vấn qua **cổng truy vấn** cách ly tenant (SDD §4.13): `logs:search` API-13-019, `access-logs:search` API-13-025, `metrics:query` API-13-067 cho PH-16.
- Liên kết chỉ số, trace, log, kiểm toán bằng `trace_id` (FR-13-029); chẩn đoán vẫn chạy khi một nguồn lỗi.
- Truy vấn kiểm toán: bảng chỉ-thêm phân vùng tháng, 12 tháng trực tuyến, lịch sử theo đối tượng cho tab "Lịch sử" (FR-13-022), tối đa 1 triệu bản ghi một lần tra (BR-13-029). Mọi lượt tra cứu bản thân là bản ghi kiểm toán (BR-13-006); không ghi vết được thì từ chối (fail-closed).
- Chỉ số thiếu dữ liệu hiển thị "Chưa có dữ liệu", không hiển thị 0 (BR-13-016).
- Chẩn đoán cho PH-18 qua `DiagnosticsApi`, số liệu cho PH-16 qua `MetricsSummaryApi`.

### 4.3. Sự kiện miền

| EVT | Topic | Phát khi | Khóa phân vùng | Bên nghe (PH) |
|---|---|---|---|---|
| EVT-13-01 | `{tenant}.obs.alert.fired.v1` | Cảnh báo sang `FIRING` | `alertId` | PH-18, trung tâm thông báo |
| EVT-13-02 | `{tenant}.obs.alert.resolved.v1` | Cảnh báo `RESOLVED` | `alertId` | PH-18, trung tâm thông báo |
| EVT-13-03 | `{tenant}.obs.alert.escalated.v1` | Leo thang cấp mới | `alertId` | PH-18 |
| EVT-13-04 | `{tenant}.obs.security-alert.raised.v1` | Cảnh báo an ninh phát hiện | `alertId` | PH-18, bộ xuất SIEM |
| EVT-13-05 | `{tenant}.obs.audit.chain-broken.v1` | Đứt chuỗi hoặc neo không khớp | `tenantId` | PH-18, bộ xuất SIEM |
| EVT-13-06 | `{tenant}.obs.audit.anchor-created.v1` | Neo mới được ký | `anchorId` | Bộ xuất SIEM |
| EVT-13-07 | `{tenant}.obs.audit.verification-completed.v1` | Kiểm tra toàn vẹn xong | `verificationId` | PH-18, UI-13-14 |
| EVT-13-08 | `{tenant}.obs.audit.export-ready.v1` | Gói bằng chứng sẵn sàng | `exportId` | Thông báo của người yêu cầu |
| EVT-13-09 | `{tenant}.obs.audit.reconciliation-mismatch.v1` | Đối chiếu số bản ghi lệch | `duCode` | PH-18, DU nguồn |
| EVT-13-10 | `{tenant}.obs.rule.changed.v1` | Luật hoặc tham số đổi | `ruleCode` | module `observability` (nạp Ruler), PH-18 |
| EVT-13-11 | `{tenant}.obs.audit.partition-archived.v1` | Lưu trữ phân vùng | `month` | PH-18 |
| EVT-13-12 | `{tenant}.obs.audit.cross-tenant-access.v1` | Mở phiên liên tenant (phát vào tenant bị truy cập) | `sessionId` | Thông báo quản trị tỉnh bị truy cập, SIEM |
| EVT-13-13 | `{tenant}.obs.probe.failed.v1` | Kiểm tra tổng hợp thất bại liên tiếp | `probeCode` | PH-18 |
| EVT-13-14 | `{tenant}.obs.capacity.warning.v1` | Chuỗi hoặc dung lượng đạt 85% | `resource` | PH-20, PH-18 |

Hai topic **đầu vào** chưa có mã EVT, vì là kênh nội bộ: `{tenant}.obs.audit.recorded.v1` (từ `dh-audit` của DU nguồn, mang `dh-du`, `dh-kid`, `dh-mac`; giữ 7 ngày) và `{tenant}.obs.access.logged.v1` (từ plugin `kafka-logger` của APISIX; giữ 3 ngày). Đứt chuỗi dùng lưu giữ 30 ngày.

### 4.4. Chính sách phản ứng

| Khi nghe | Thì làm | Ghi chú |
|---|---|---|
| `{tenant}.obs.audit.recorded.v1` | Kiểm chữ ký và `audit_source_grant`, kiểm lược đồ `audit-event.v1`, gán `seq`, `prev_hash`, `hash`, cam kết vào bảng chỉ-thêm | Xác nhận offset sau cam kết (BR-13-004); trùng `id` bỏ qua (ERR-13-102); sai đưa vào cách ly (ERR-13-101, 103, 104, 105) |
| `{tenant}.obs.access.logged.v1` | ClickHouse đọc bằng bảng động cơ Kafka | Chỉ nhận dòng có `tenant_id` khớp tiền tố topic (ERR-13-104 cho bản ghi kiểm toán) |
| Webhook Alertmanager `firing`, `resolved` | Tạo hoặc đóng `Alert`, gửi thông báo theo lịch trực | Mức Nghiêm trọng đi cả kênh `alert-relay` độc lập |
| `ChainBrokenEvent` nội bộ, EVT-13-05 | Đặt `integrity = SUSPECT`, báo SO, phát cảnh báo Nghiêm trọng | Không tự sửa (BR-13-012) |
| EVT-12-01, EVT-12-xx của PH-12 (nguồn kiểm toán), EVT-11-21, EVT-14-xx | Nhận như nguồn kiểm toán và phát hiện UC-SEC | Giả định wiki: PH-12, PH-11 đẩy kiểm toán qua `dh-audit`, EVT-11-21 là bản tương đương theo miền của PH-11 |
| Bản ghi hành động `PII.REVEAL`, hoàn tiền, tra cứu có mục đích (PH-14, PH-19, PH-09) | Luật phát hiện UC-SEC-10, 11, 14 | `AnomalyDetector` |
| Tenant mới (PH-20) | `observability:provision`: chuỗi, cấu hình, dashboard, luật chuẩn | Sổ bước S1…S6 trong `tenant_obs_config` |

## 5. Quan hệ ngữ cảnh

PH-13 **hạ nguồn của mọi BC** về dữ liệu (nhận kiểm toán, quan sát) nhưng không được chặn luồng nghiệp vụ (BR-13-015).

| BC liên quan | Hướng | Kiểu quan hệ DDD | Qua | Ghi chú |
|---|---|---|---|---|
| Mọi DU nguồn | Thượng nguồn | **Published Language** (lược đồ `audit-event.v1`, OTLP) + Open Host Service (thư viện `dh-audit`) | `{tenant}.obs.audit.recorded.v1`, API-13-089 dự phòng | Bản ghi chỉ rời hộp thư đi khi Kafka `acks=all` xác nhận (BR-13-004) |
| [PH-12 Định danh và phân quyền](PH12-dinh-danh-phan-quyen.md) | Hai chiều | Conformist (quyền `PERM-13-*`, xác thực lại phiên) | `PermissionApi`, `StepUpApi`; EVT-12-*; API-12-038 | Nhật ký quyết định ở Loki; PH-12 là nguồn kiểm toán |
| [PH-20 Quản trị tenant](PH20-quan-tri-tenant.md) | Hạ nguồn của PH-20 | Customer–Supplier | API-13-072, 073, EVT-13-14 | Khởi tạo, đóng chuỗi |
| [PH-18 Vận hành](PH18-van-hanh.md) | Hạ nguồn | Customer–Supplier | EVT-13-01…05, 07, 09, 10, 11, 13, 14; `DiagnosticsApi`, `NotificationApi` | PH-13 gọi gửi thư, SMS của PH-18; PH-18 gọi ngữ cảnh chẩn đoán |
| [PH-16 Báo cáo chỉ tiêu](PH16-bao-cao-chi-tieu.md) | Hạ nguồn | Customer–Supplier | API-13-067 (scope `obs:metrics-read`) | Số liệu thô chỉ tiêu |
| [PH-01 Kết nạp HTTT](PH01-ket-nap-httt.md) | Hạ nguồn | Customer–Supplier | API-01-089 (scope `onboarding:suspension-proposal`) | Đề xuất tạm ngừng HTTT; PH-01 tạo việc khẩn cho SO |
| [PH-10 Sự kiện](PH10-su-kien.md) | Hai chiều | Open Host Service | Cấp phát topic bằng GitOps (ADR-072), lag qua Mimir | Topic `{tenant}.obs.*` |
| [PH-03 Cổng API](PH03-cong-api.md) | Thượng nguồn | Published Language | Plugin `kafka-logger`, chỉ số `dh_connect_config_revision`, EVT-03-01 | Siêu dữ liệu lượt gọi, bảng nút gateway |
| [PH-14 Kết nối quốc gia](PH14-ket-noi-quoc-gia.md), [PH-19](PH19-thanh-toan.md), [PH-09](PH09-quyen-rieng-tu.md) | Thượng nguồn | Published Language | `dh-audit`; API-14-058, EVT-14-01 | Nguồn của luật UC-SEC |

Xem [bản đồ ngữ cảnh](../02-ban-do-ngu-canh.md).

## 6. Hợp đồng

- OpenAPI: [`openapi-giam-sat-kiem-toan.yaml`](../../../datahub-docs/03-thiet-ke/api/ph13/openapi-giam-sat-kiem-toan.yaml). Ba nhóm đường: `/api/audit/v1`, `/api/observability/v1`, `/api/platform/v1/tenants/…`.
- AsyncAPI: [`asyncapi-giam-sat-kiem-toan.yaml`](../../../datahub-docs/03-thiet-ke/api/ph13/asyncapi-giam-sat-kiem-toan.yaml): 14 sự kiện cộng hai topic đầu vào.
- ERR: dải `ERR-13-001…044` trả qua API; `ERR-13-101…126` là lỗi runtime (cách ly, ký, đứt chuỗi, cảnh báo hệ thống) hiện ở chỉ số và UI-13-13, UI-13-14. `ERR-13-007` (412) cho `If-Match`; `ERR-13-037` cho `Idempotency-Key` khác nội dung.
- Scope máy: `obs:metrics-read` (PH-16), `obs:diagnostics-read` (PH-18), `obs:tenant-provision` (PH-20), `audit:write`; 8 `PERM-13-*` cho người dùng (D02-08).
- Quy tắc riêng: truy vấn kiểm toán bắt buộc lý do 10 đến 500 ký tự (BR-13-007); xuất bằng chứng cần xác thực lại phiên (ERR-13-028), liên kết tải hết hạn sau 15 phút (BR-13-029); `size` tối đa 200 (ERR-13-038); lệnh người dùng mang `If-Match`, tạo mang `Idempotency-Key`.

## 7. Kiểm thử hướng miền

### 7.1. Đặc tả aggregate

```gherkin
# language: vi
Tính năng: Giám sát và kiểm toán (mức aggregate)

  @BR-13-002 @BR-13-019 @FR-13-011
  Kịch bản: Chuỗi kiểm toán chỉ thêm, không sửa
    Biết chuỗi kiểm toán của tenant T90 có `seq` đến 1000
    Khi vai trò ứng dụng thử `UPDATE` bản ghi `seq = 500`
    Thì CSDL từ chối và chuỗi không đổi

  @BR-13-012 @BR-13-033 @FR-13-015
  Kịch bản: Đứt chuỗi là sự cố Nghiêm trọng, không tự sửa
    Biết lượt kiểm tra toàn vẹn của tenant T91 tìm thấy `hash` lệch ở `seq = 742`
    Khi lượt kiểm tra kết thúc
    Thì chuỗi `integrity = SUSPECT`, phát EVT-13-05 và cảnh báo Nghiêm trọng
    Và hệ thống không nối lại hay dựng lại chuỗi

  @BR-13-003 @FR-13-016
  Kịch bản: Không ghi vết được thì từ chối thao tác dữ liệu Nhạy cảm
    Biết hộp thư đi của DU nguồn đầy và Kafka không xác nhận `acks=all`
    Khi một thao tác chạm dữ liệu Nhạy cảm
    Thì DU từ chối phục vụ thao tác đó

  @BR-13-007 @FR-13-020
  Kịch bản: Tra kiểm toán bắt buộc lý do
    Biết kiểm toán viên `au.t68.01` đã xác thực lại phiên
    Khi gọi `POST /records:search` với lý do 5 ký tự
    Thì trả ERR-13-012 và không có bản ghi nào được trả về

  @BR-13-014 @FR-13-024
  Kịch bản: Gói bằng chứng không ký được thì không xuất
    Biết OpenBao `transit` ngừng
    Khi yêu cầu xuất bằng chứng của tenant T90 chạy
    Thì `ExportRequest` thành `FAILED`, ERR-13-026 và không để lại tệp chưa ký

  @BR-13-008 @FR-13-042
  Kịch bản: Luật cảnh báo thiếu runbook không lưu được
    Biết `ta.t68.01` tạo luật `CHAM-API-01` với runbook thiếu mục "khi nào báo cấp trên"
    Khi gọi `POST /alert-rules`
    Thì trả 422 ERR-13-017

  @BR-13-021 @FR-13-047
  Kịch bản: Tạm ẩn cảnh báo Nghiêm trọng tối đa 24 giờ
    Biết cảnh báo Nghiêm trọng `FIRING`
    Khi tạm ẩn 48 giờ
    Thì trả 422 ERR-13-021
```

### 7.2. Kiểm thử hợp đồng

| Cặp (bên dùng → bên cung cấp) | Kiểu | Điều kiện đạt |
|---|---|---|
| DU nguồn (`dh-audit`) → PH-13 (`audit.recorded.v1`) | Apicurio BACKWARD cho `audit-event.v1` + Pact message (cặp rủi ro cao) | Chỉ thêm trường tùy chọn; `dh-mac` hợp lệ; bản ghi trùng, sai tenant vào cách ly |
| APISIX (`kafka-logger`) → PH-13 (`access.logged.v1`) | Apicurio BACKWARD | Dòng đủ `tenant_id` |
| PH-13 → PH-18, PH-20, SIEM (EVT-13-*) | Apicurio BACKWARD + Spectral, oasdiff (CI-5) | Không phá vỡ trong `v1` |
| PH-16 → PH-13 (API-13-067) | Pact HTTP | Truy vấn tổng hợp trả đúng cho scope `obs:metrics-read` |
| PH-13 → PH-01 (API-01-089) | Pact HTTP | Đề xuất tạm ngừng tạo việc khẩn cho SO |
| PH-13 → SIEM, kênh thông báo ngoài | Microcks hoặc WireMock giả lập | Dữ liệu đẩy đã loại dữ liệu cá nhân, ECS hoặc OCSF |
| Toàn vẹn chuỗi | Kiểm tra tính chất (không phải hợp đồng) | Chèn, sửa, xóa một bản ghi luôn bị phát hiện ở lượt kiểm tra kế tiếp |

### 7.3. Kịch bản sẵn có

[`test-case/ph13/gherkin`](../../../datahub-docs/05-kiem-thu/test-case/ph13/gherkin/) có 42 tệp. Tiêu biểu: TS-13-01 thu thập chỉ số, log, trace và lấy mẫu; TS-13-10 lưu giữ, lưu trữ phân vùng và tự kiểm toán; TS-13-14 báo cáo truy cập liên tenant; TS-13-15 tra log tập trung; TS-13-24 luật cảnh báo, runbook và bộ luật chuẩn; TS-13-30 phát hiện bất thường và xử lý cảnh báo an ninh; TS-13-38 hiệu năng, tải và quy mô.

## 8. Bắt đầu phát triển

- Module: `vn.datahub.platform.audit` (API, bộ tiếp nhận, chuỗi băm, neo, WORM, kiểm tra toàn vẹn, xuất, tra cứu) và `vn.datahub.platform.observability` (cổng truy vấn, dashboard, luật, cảnh báo, lịch trực, phát hiện bất thường, SIEM, khởi tạo tenant). `observability` chỉ import `audit.api`; `audit` không import `observability`. Thư viện `dh-audit` (outbox, Debezium, Kafka) tách riêng; kho cấu hình `dh-obs` (GitOps).
- Ba vai trò chạy `api`, `ingest`, `jobs`; vai trò CSDL `ph13_app` (chỉ `INSERT` trên bảng kiểm toán), `ph13_verify`, `ph13_archive` cấp động (BR-13-019).
- ADR: ADR-011, ADR-031 (chuỗi băm theo tenant, neo ký hằng giờ, WORM, thời hạn lưu), ADR-072 (cấp topic bằng GitOps), ADR-012 (OpenBao).
- Task đầu: `TK-SPEC-13-001`, `TK-SPEC-13-002`, `TK-DB-13-001` đến `TK-DB-13-009`, `TK-BE-13-000` (khung module), `TK-SEC-13-001` (Rego `PERM-13-*`), `TK-BE-13-001` đến `TK-BE-13-009` (thu thập quan sát), `TK-BE-13-010` (tiếp nhận kiểm toán), `TK-BE-13-011` (chuỗi băm), `TK-BE-13-012` (neo), `TK-BE-13-013` (WORM), `TK-BE-13-014` (kiểm tra toàn vẹn), `TK-INT-13-001` (tích hợp PH-01), `TK-INT-13-002` (PH-10, PD3).
- Cổng CI: CI-5 (hợp đồng), ArchUnit cho Modulith, kiểm thử hỗn loạn tắt PH-13 và Kafka (đối chiếu số lượng phải bằng 0, BR-13-001).

## 9. Giả định và điểm cần đồng bộ

- Giả định wiki: "Chung (generic)" áp dụng cho PH-13 ở phần đường quan sát (LGTM, Alertmanager, OTel); lõi chuỗi băm kiểm toán là mô hình tự viết, có tính chất của miền con Lõi về mặt tuân thủ. Phân loại của wiki giữ "Chung" theo brief.
- Giả định wiki: PH-11 phát `{tenant}.bpm.audit.recorded.v1` (EVT-11-21, PH-13 tiêu thụ theo SDD PH-11 §8.2) còn SDD PH-13 §2.1 chỉ nêu topic `{tenant}.obs.audit.recorded.v1`; hai topic cùng mục đích cần đồng bộ giữa D03-02-PH11 và D03-02-PH13 (cách nạp: `dh-audit` hay topic riêng của PH).
- Hai topic `{tenant}.obs.audit.recorded.v1`, `{tenant}.obs.access.logged.v1` chưa có mã EVT.
- Lệch nhỏ: FRS BR-13-026 ghi "tối đa 250.000" chuỗi hoạt động (bị cắt trong tóm tắt), cần đọc nguyên văn khi hiện thực.
- Lệch mã lỗi If-Match: `ERR-13-007` (412) trong khi D00-04 §4 có lỗi nền `ERR-00-412`.
- Số bảng: CSDL §1 nêu 33 bảng cho 22 EN (mười một bảng hạ tầng thêm); bảng liệt kê dùng 14 bảng cho `ph13_audit`, 19 cho `ph13_obs`.
- Câu hỏi mở theo dõi: Q13-12 (đã chốt 27/11/2026, PH-01 tạo việc khẩn), Q13-24 (bộ nhận nhịp tim `Watchdog` ngoài cụm).
