---
trang: bc/PH17
ten: Trợ lý AI và quản trị AI
phan_he: PH-17
ngu_canh: AiAssist
nguon: D02-03-PH17 (FRS), D03-02-PH17 (SDD), D03-03-PH17 (CSDL), D03-04-PH17 (API), api/ph17/openapi-assist.yaml, api/ph17/asyncapi-assist.yaml, test-case/ph17/gherkin
cap_nhat: 2026-12-01
---

# PH-17 · Trợ lý AI và quản trị AI (bounded context `AiAssist`)

> Trang điều hướng. Nguồn sự thật: [FRS](../../../datahub-docs/02-yeu-cau/frs/D02-03-PH17-frs-tro-ly-ai.md) · [SDD](../../../datahub-docs/03-thiet-ke/sdd/D03-02-PH17-sdd-tro-ly-ai.md) · [CSDL](../../../datahub-docs/03-thiet-ke/csdl/D03-03-PH17-csdl-tro-ly-ai.md) · [API](../../../datahub-docs/03-thiet-ke/api/D03-04-PH17-api-tro-ly-ai.md) · [OpenAPI](../../../datahub-docs/03-thiet-ke/api/ph17/openapi-assist.yaml) · [AsyncAPI](../../../datahub-docs/03-thiet-ke/api/ph17/asyncapi-assist.yaml). Khi lệch, tài liệu gốc đúng.

## 1. Tóm tắt

PH-17 là cổng quản trị truy cập AI của Datahub: tìm dịch vụ bằng ngôn ngữ tự nhiên, gợi ý ánh xạ dữ liệu, giải thích lỗi và sự cố, cùng bộ máy quản trị (bật tắt theo tenant, sổ mô hình, đánh giá, ca đỏ, nhật ký đã che, tắt khẩn cấp). Phân hệ không huấn luyện hay vận hành mô hình nền; trợ lý tắt mặc định (BR-17-001), công cụ chỉ đọc chạy bằng token người dùng, ghi chỉ qua thẻ đề xuất người dùng xác nhận (BR-17-047, BR-17-062).

| Mục | Giá trị |
|---|---|
| Miền con | Hỗ trợ |
| Nhóm DFD | 6.0 Trợ lý AI |
| DU | `dh-assist` (Spring Boot 4, Spring Modulith, Spring AI; vùng Z3; hồ sơ `api` và `worker`) |
| Module Modulith | Tám module của `vn.datahub.assist`: `governance`, `model`, `knowledge`, `chat`, `tool`, `mapping`, `explain`, `eval` |
| Schema | `ph17_assist` trên `pg-core` (50 bảng, pgvector 0.8; EN-17-01…48) |
| Nhóm REST | `/api/assist/v1` (control plane, SSE) và data plane `/assist/v1` (mTLS, scope `assist:infer`) |
| Miền topic | `{tenant}.assist.*` |
| Đợt | 3 |

## 2. Ngôn ngữ chung

| Thuật ngữ | Tên trong mã | Nghĩa trong ngữ cảnh này | Không nhầm với |
|---|---|---|---|
| Chính sách tenant | `TenantPolicy` (`tenant_policy`) | Bật, tắt trợ lý; trạng thái `TenantAssistState` | Cấu hình tenant PH-20 |
| Năng lực | `CapabilityPolicy`: `SEARCH`, `MAPPING`, `EXPLAIN` | Nhóm chức năng bật theo nhóm vai trò (BR-17-003) | Quyền PERM |
| Nhà cung cấp mô hình | `ModelProvider` (`INTERNAL`, `EXTERNAL`) | Nguồn mô hình; ngoài cần danh sách trắng và cam kết (BR-17-004, BR-17-013) | Hệ ngoài PayGov |
| Phiên bản mô hình | `ModelVersion` | Đơn vị được duyệt, đánh giá, định tuyến (BR-17-014) | Phiên bản API |
| Tuyến `ai-proxy` | `ModelRoute` | Cấu hình egress APISIX do PH-03 áp (BR-17-020) | Tuyến API của PH-03 |
| Nguồn tri thức | `KnowledgeSource` | Một trong `API_SPEC`, `RDM_CATALOG`, `FLOW`, `TOPIC`, `ERR_CATALOG`, `OPS_GUIDE`, `UPLOAD` (BR-17-025) | Nguồn dữ liệu PH-06 |
| Đoạn | `KnowledgeChunk` | Khúc nội dung có vector, `acl`, `class_level`, `embed_model_version` (BR-17-027) | Bản ghi dữ liệu nghiệp vụ |
| Hội thoại | `Conversation`, `Message`, `Citation`, `ToolCall` | Phiên hỏi đáp của một người dùng, nội dung đã che (BR-17-033, BR-17-073) | Hộp việc PH-11 |
| Thẻ đề xuất | `Suggestion` | Gợi ý chờ người dùng bấm áp dụng (BR-17-047) | Lệnh ghi tự động |
| Mẫu chỉ dẫn hệ thống | `PromptTemplate`, `PromptVersion` | Prompt có phiên bản, bốn mắt (BR-17-064) | Prompt người dùng |
| Ca đỏ | `RedteamCase` | Ca tấn công tiêm lệnh, bộ ≥ 50 ca là cổng phát hành (BR-17-067) | Kiểm thử xâm nhập |
| Tắt khẩn cấp | `KillSwitchRecord` | Tắt tức thì ≤ 60 giây, gỡ cần hai người (BR-17-008) | Tắt thường |
| Phiếu truy cập nhật ký | `LogAccessGrant` | Cấp quyền xem nhật ký có lý do, hiệu lực 60 phút (BR-17-074) | Quyền đọc API |

## 3. Mô hình miền

### 3.1. Aggregate

SDD §4.1 chốt mười một aggregate, mỗi aggregate một service ghi. Khóa đồng thời: cột `version` và `If-Match` (ERR-17-004; thiếu `If-Match` thì ERR-00-428); lệnh tạo nhận `Idempotency-Key` (BR-17-087).

| Aggregate (gốc) | Thực thể, VO bên trong | Bất biến | Ranh giới nhất quán |
|---|---|---|---|
| `TenantPolicy` | `PolicyChange`, `CapabilityPolicy`, `ProviderGrant`, `AiNotice` | Bật lần đầu cần số quyết định và hai người khác nhau (BR-17-002); tham số nhạy đổi qua bốn mắt (BR-17-010); thiếu tham số coi là tắt (BR-17-001) | Một tenant; `TenantPolicyService`, `PolicyChangeService` |
| `ModelProvider` | `Model`, `ModelVersion`, `ModelRoute` | Chỉ `APPROVED` mới định tuyến; duyệt cần bốn mắt, đánh giá đạt và ca đỏ 100% (BR-17-014, BR-17-015); `secret_ref` tới OpenBao, không lưu bí mật (BR-17-011); điểm cuối ngoài là FQDN HTTPS (BR-17-012); tối đa một mặc định mỗi loại (BR-17-017) | Một nhà cung cấp; `ModelVersionLifecycle` |
| `KnowledgeSource` | `KnowledgeDocument`, `KnowledgeChunk`, `IndexJob` | Chỉ `PUBLIC`, `INTERNAL` (BR-17-026); mỗi đoạn có `tenant_id`, `acl`, một `embed_model_version` (BR-17-016, BR-17-027); xóa lan truyền ≤ 60 giây (BR-17-029) | Một nguồn; RLS |
| `Conversation` | `Message`, `Citation`, `ToolCall` | Thuộc đúng một người dùng và tenant (BR-17-033); nội dung đã che (BR-17-073); mọi khẳng định có trích dẫn (BR-17-036) | Một hội thoại |
| `Suggestion` | thẻ ánh xạ, giải thích, checklist | Điểm tin cậy 0 đến 1 (BR-17-044); gắn `ETag` bản nháp, hết hạn theo `17.suggestion.ttl-hours` (BR-17-048); trạng thái cuối bất biến | Một gợi ý; `SuggestionApplyService` |
| `PromptTemplate` | `PromptVersion` | Mỗi (mẫu, năng lực) đúng một `ACTIVE` (BR-17-064); không chứa dữ liệu thật (BR-17-065) | Một mẫu |
| `EvalSet` | `EvalCase`, `EvalRun`, `EvalResult` | ≥ 30 ca (BR-17-066); gắn tập ẩn danh `RELEASED` k ≥ 10 (BR-17-084) | Một bộ |
| `RedteamCase` | nhóm tấn công, kỳ vọng | Bộ ≥ 50 ca hoạt động, một ca lọt là cổng đỏ (BR-17-067) | Một ca |
| `Feedback` | hàng xử lý | Một phản hồi mỗi câu trả lời (BR-17-069); hạn xử lý `17.feedback.sla-days` (BR-17-070) | Một phản hồi |
| `KillSwitchRecord` | phạm vi tenant, nền tảng | Tắt không cần bốn mắt, gỡ cần hai người khác nhau (BR-17-008); không `KILLED` → `ENABLED` trực tiếp | Một bản ghi |
| `AiSystemRecord` | sổ đăng ký hệ thống AI | Mục đích, mô hình, dữ liệu, rủi ro, người chịu trách nhiệm (BR-17-072) | Một tenant |

```mermaid
classDiagram
  TenantPolicy "1" --> "*" CapabilityPolicy
  TenantPolicy "1" --> "*" ProviderGrant
  ModelProvider "1" --> "*" Model
  Model "1" --> "*" ModelVersion
  ModelVersion "1" --> "*" ModelRoute
  KnowledgeSource "1" --> "*" KnowledgeDocument
  KnowledgeDocument "1" --> "*" KnowledgeChunk
  Conversation "1" --> "*" Message
  Message "1" --> "*" Suggestion
  PromptVersion ..> EvalRun : kiểm bởi
  ModelVersion ..> EvalRun : kiểm bởi
  ProviderGrant ..> ModelProvider : tham chiếu ID
```

Quan hệ giữa các aggregate chỉ qua ID; `EvalRun` kiểm cả phiên bản prompt lẫn phiên bản mô hình nhưng không sở hữu chúng. Theo SDD §4.1, đối tượng nghiệp vụ không xóa cứng, trừ đoạn vector, hội thoại và nhật ký quá hạn, tệp tải lên bị ngừng.

### 3.2. Vòng đời

Aggregate chính của miền quản trị mô hình là `ModelVersion` (FRS §4; kiểm ở SDD §8.1).

```mermaid
stateDiagram-v2
  [*] --> DRAFT
  DRAFT --> EVALUATING: Gửi đánh giá và ca đỏ
  EVALUATING --> APPROVED: Duyệt bốn mắt, điểm đạt, ca đỏ 100 phần trăm
  EVALUATING --> DRAFT: Không đạt hoặc từ chối
  APPROVED --> RETIRED: Ngừng
  DRAFT --> RETIRED: Ngừng
```

Chỉ phiên bản `APPROVED` được định tuyến; mô hình `INTERNAL` cũng phải qua vòng này (BR-17-014).

Vòng đời khác (SDD §8.1):

| Đối tượng | Chuyển hợp lệ |
|---|---|
| `TenantAssistState` | `DISABLED` → `ENABLED` (bốn mắt); `ENABLED` → `DISABLED`; `ENABLED`/`DISABLED` → `KILLED`; `KILLED` → `DISABLED` (gỡ hai người); không có `KILLED` → `ENABLED` |
| `PolicyChangeState` | `PENDING` → `APPROVED`, `REJECTED`, `CANCELLED`, `EXPIRED` (7 ngày) |
| `ProviderStatus` | `DRAFT` → `ACTIVE` ⇄ `SUSPENDED` → `RETIRED`; hết cam kết tự `SUSPENDED` (BR-17-013) |
| `DocumentIndexStatus` | `PENDING` → `CLASSIFYING` → `INDEXED` hoặc `SKIPPED_CLASS`; `FAILED`; `DELETED` là cuối |
| `SuggestionStatus` | `PROPOSED` → `ACCEPTED`, `EDITED`, `REJECTED`, `EXPIRED` |
| `PromptVersionStatus` | `DRAFT` → `PENDING_APPROVAL` → `ACTIVE` → `SUPERSEDED` hoặc `RETIRED` |
| `UploadStatus` | `UPLOADED` → `PENDING_APPROVAL` → `APPROVED` hoặc `REJECTED` → `STOPPED` |
| `HealthState` | `HEALTHY` ⇄ `DEGRADED`; `DOWN` sau 3 thăm dò lỗi, trở lại sau 2 đạt (BR-17-023) |

### 3.3. Value object và kiểu chuẩn

| Value object | Nội dung | Mã |
|---|---|---|
| Mức phân loại | `PUBLIC`, `INTERNAL` được lập chỉ mục; `RESTRICTED`, `SENSITIVE`, `STATE_SECRET`, không rõ thì bỏ qua (đóng an toàn) | BR-17-026 |
| `acl` của đoạn | Tổ chức sở hữu, mức hiển thị; lọc rồi xác minh lại bằng token người hỏi | BR-17-027, BR-17-035 |
| Điểm tin cậy | 0 đến 1; dưới 0,5 hiển thị "tin cậy thấp" | BR-17-044 |
| Nhiệm vụ suy luận | `CLASSIFY_TEXT`, `EXTRACT_FIELDS`, `SUGGEST_STEP`, đầu ra ràng buộc lược đồ JSON | BR-17-082 |
| Ngữ cảnh màn hình | Route, mã đối tượng, mã lỗi, tab; không có giá trị dữ liệu | BR-17-032 |
| Hạn mức | Theo người dùng, tenant (token mỗi ngày), từng DU gọi | BR-17-005, BR-17-085 |
| Nhãn AI | "Nội dung do AI tạo, cần kiểm tra lại" đi theo khi sao chép | BR-17-062 |
| `humanDecisionRequired` | Luôn `true` với gợi ý bước quy trình | BR-17-083 |

Kiểu chuẩn T-* của D00-01 §5: `id` UUIDv7, `tenant_id`, `version`, `timestamptz`; vector 1024 chiều.

## 4. Hành vi

### 4.1. Lệnh

Chọn lọc; đầy đủ ở [danh mục OpenAPI](../../03-hop-dong/02-danh-muc-openapi.md). Lỗi nền: ERR-00-401, ERR-00-403, ERR-00-428; thêm ERR-17-004 (`If-Match`), ERR-17-006 (chuyển sai trạng thái).

| Lệnh | API | Aggregate | Bất biến kiểm tra | Sự kiện phát | Lỗi chính |
|---|---|---|---|---|---|
| Đề nghị đổi chính sách (bật, ngoài) | API-17-003 `POST /policy/changes` | `TenantPolicy` | BR-17-002, BR-17-004 | EVT-17-01 | ERR-17-005 |
| Duyệt đề nghị | API-17-006 `…/{changeId}:approve` | `TenantPolicy` | Người duyệt khác người đề nghị | EVT-17-02, EVT-17-04 | ERR-17-005 |
| Tắt trợ lý | API-17-008 `POST /policy:disable` | `TenantPolicy` | Không cần bốn mắt | EVT-17-02 | ERR-17-006 |
| Đặt năng lực | API-17-009 `PUT /policy/capabilities` | `TenantPolicy` | BR-17-003 | EVT-17-01 | ERR-17-003 |
| Xác nhận điều khoản | API-17-017 `POST /notices/current:accept` | `TenantPolicy` | BR-17-007 | không | ERR-17-003 |
| Tắt khẩn cấp tenant | API-17-020 `POST /kill-switch:activate` | `KillSwitchRecord` | Chỉ cần lý do (BR-17-008) | EVT-17-03 | ERR-17-007 |
| Tắt khẩn nền tảng | API-17-022 `POST /platform/kill-switch:activate` | `KillSwitchRecord` | PA | EVT-17-03 | ERR-17-005 |
| Khai báo nhà cung cấp | API-17-027 `POST /model-providers` | `ModelProvider` | BR-17-011, BR-17-012 | EVT-17-06 | ERR-17-003 |
| Đình chỉ nhà cung cấp | API-17-031 `…:suspend` | `ModelProvider` | Trạng thái hợp lệ | EVT-17-06 | ERR-17-006 |
| Gửi đánh giá phiên bản | API-17-040 `…/model-versions/{versionId}:submit-eval` | `ModelProvider` | Bộ đánh giá, ca đỏ có sẵn | EVT-17-07, EVT-17-21, EVT-17-22 | ERR-17-006 |
| Duyệt phiên bản mô hình | API-17-041 `…:approve` | `ModelProvider` | BR-17-015 | EVT-17-07, EVT-17-08 | ERR-17-005 |
| Đồng bộ tuyến | API-17-049 `POST /routes:sync` | `ModelProvider` | BR-17-020 | EVT-17-08 | ERR-17-006 |
| Khai báo nguồn tri thức | API-17-063 `POST /knowledge/sources` | `KnowledgeSource` | BR-17-025 | EVT-17-13 | ERR-17-003 |
| Lập lại chỉ mục nguồn | API-17-069 `…/{sourceId}:reindex` | `KnowledgeSource` | BR-17-028 | EVT-17-14, EVT-17-15 | ERR-17-006 |
| Ngừng nguồn và xóa đoạn | API-17-068 `…:retire` | `KnowledgeSource` | BR-17-029 | EVT-17-13, EVT-17-16 | ERR-17-006 |
| Duyệt tài liệu tải lên | API-17-085 `…/uploads/{uploadId}:approve` | `KnowledgeSource` | Người duyệt khác người tải, BR-17-030 | EVT-17-17 | ERR-17-005 |
| Mở hội thoại | API-17-090 `POST /conversations` | `Conversation` | BR-17-001, BR-17-007 | không | ERR-17-008 |
| Gửi câu hỏi (SSE) | API-17-096 `…/messages:stream` | `Conversation` | BR-17-005, BR-17-036, BR-17-038 | EVT-17-19 khi chặn | ERR-17-003 |
| Gợi ý ánh xạ | API-17-104 `POST /mapping-suggestions` | `Suggestion` | BR-17-043 | không | ERR-17-003 |
| Áp dụng gợi ý | API-17-110 `POST /suggestions/{suggestionId}:apply` | `Suggestion` | BR-17-047, BR-17-048 | EVT-17-18 | ERR-17-056 |
| Giải thích lỗi theo trace | API-17-114 `POST /explanations/traces` | `Suggestion` | BR-17-051, BR-17-052 | không | ERR-17-060 |
| Duyệt phiên bản prompt | API-17-136 `…/prompt-versions/{versionId}:approve` | `PromptTemplate` | BR-17-064 | EVT-17-20 | ERR-17-005, ERR-17-071 |

: Lệnh chính của PH-17

### 4.2. Truy vấn và mô hình đọc

Truy hồi lai: tìm vector và từ khóa không dấu chạy song song, hợp nhất bằng RRF, lấy `17.rag.top-k` đoạn có điểm ≥ `17.rag.min-score`, rồi lọc theo `acl` và xác minh quyền người hỏi bằng token của họ (BR-17-034, BR-17-035). Bản chụp chỉ mục phân loại của PH-09 (API-09-232) đệm theo ETag làm cổng phân loại. Tham số `17.*` lưu ở PH-18 (DD-14), `dh-assist` đọc có đệm 30 giây (BR-17-078). Bộ đệm Valkey cho vector truy vấn và cờ tắt. Báo cáo sử dụng chỉ số liệu tổng hợp, cung cấp cho PH-16 qua API riêng (BR-17-077). Data plane `/assist/v1` phục vụ DU khác (PH-04, PH-11) (BR-17-019, BR-17-080).

### 4.3. Sự kiện miền

SDD 8.2 và FRS 9 chốt 28 sự kiện; bảng chọn các sự kiện quan trọng. Khóa phân vùng không được nêu trong digest: Giả định wiki là mã tenant hoặc mã đối tượng, xem mục 9.

| EVT | Topic (`{tenant}.assist.` +) | Phát khi | Khóa phân vùng | Bên nghe |
|---|---|---|---|---|
| EVT-17-01 | `config.changed.v1` | Chính sách, năng lực, hạn mức, tham số `17.*`, công cụ, bộ lọc đổi | Giả định wiki: mã tenant | `dh-assist` các bản sao, `dh-console`, PH-13, PH-18 |
| EVT-17-02 | `enablement.changed.v1` | Trợ lý được bật hoặc tắt | Giả định wiki: mã tenant | `dh-console`, PH-03, PH-13 |
| EVT-17-03 | `kill-switch.changed.v1` | Tắt khẩn được kích hoạt hoặc gỡ | Giả định wiki: mã tenant | `dh-assist`, PH-03, PH-04, PH-11, PH-13 |
| EVT-17-07 | `model-version.state-changed.v1` | Phiên bản mô hình đổi trạng thái | Giả định wiki: mã phiên bản | PH-13, `dh-console`, SO |
| EVT-17-08 | `route.sync-requested.v1` | Cấu hình tuyến cần đồng bộ | Giả định wiki: mã tuyến | PH-03 |
| EVT-17-09 | `route.sync-completed.v1` | PH-03 báo áp hoặc từ chối tuyến | Giả định wiki: mã tuyến | `dh-assist`, PH-13 |
| EVT-17-10, EVT-17-11 | `model.health-changed.v1`, `breaker.state-changed.v1` | Sức khỏe mô hình, cầu dao đổi | Giả định wiki: mã phiên bản | PH-13, TA, TO |
| EVT-17-12 | `quota.threshold-reached.v1` | Hạn mức tenant chạm 80% hoặc 100% | Giả định wiki: mã tenant | PH-13, TA |
| EVT-17-14, 15, 16 | `index.completed.v1`, `index.failed.v1`, `index.purged.v1` | Lập chỉ mục xong, lỗi, xóa lan truyền xong | Giả định wiki: mã nguồn | PH-13, UI-17-08, SO |
| EVT-17-18 | `suggestion.decided.v1` | Người dùng chấp nhận, sửa, từ chối gợi ý | Giả định wiki: mã gợi ý | PH-13, chỉ số chất lượng |
| EVT-17-19 | `guardrail.violation-detected.v1` | Bộ lọc chặn tiêm lệnh, lộ bí mật, DLCN | Giả định wiki: mã tenant | PH-13, SO |
| EVT-17-22 | `redteam.run-completed.v1` | Chạy ca đỏ xong, kèm số ca lọt | Giả định wiki: mã lượt | PH-13, SO, cổng phát hành |
| EVT-17-28 | `process-suggestion.decided.v1` | PH-11 báo quyết định về gợi ý bước quy trình | Giả định wiki: mã gợi ý | PH-13, chỉ số chất lượng |

Các EVT-17-04, 05, 06, 13, 17, 20, 21, 23 đến 27 là sự kiện quản trị và chất lượng cùng họ, xem AsyncAPI.

### 4.4. Chính sách phản ứng

| Khi nghe | Thì làm | Ghi chú |
|---|---|---|
| EVT-09-01 `privacy.classification.changed` (PH-09) | `ClassificationRechecker` hỏi lại cổng phân loại, xóa đoạn nếu mức không còn `PUBLIC`/`INTERNAL` | Xóa vật lý ≤ 60 giây (BR-17-029); `inbox_event` chống trùng theo (tenant, consumer, event_id) |
| EVT-09-03 `privacy.contract-level.changed` (PH-09) | Như trên | Không rõ mức thì bỏ qua tài liệu |
| EVT-09-18 `privacy.dataset.status-changed` (PH-09) | Gắn tập `RELEASED` k ≥ 10 vào bộ đánh giá (`EvalDatasetLinkService`) | Chỉ đánh giá, hiệu chuẩn (BR-17-084) |
| EVT-18-11 `ops.error-guide.changed` (PH-18) | Lập chỉ mục lại nguồn `ERR_CATALOG` | Giải thích mã lỗi chỉ dựa danh mục đã lập chỉ mục (BR-17-050) |
| Sự kiện nguồn: `{tenant}.catalog.version.published`, `rdm.catalog.*`, `integration.*` | `SourceEventListener` lập chỉ mục theo `SourceTopicMap` | Idempotent theo `content_hash` (BR-17-028) |
| Sự kiện `*.deleted`, `*.retired` của nguồn | `DeletionPropagator` xóa đoạn | Hai pha, ≤ 5 phút theo BR-17-029 |
| EVT-20-07 `platform.tenant.module-enabled`, EVT-20-08 `module-disabled` (PH-20) | Bật hoặc tạm ngừng khả năng dùng trợ lý của tenant | PH-17 là bên nghe theo FRS PH-20 §9; trợ lý vẫn tắt mặc định, bật cần bốn mắt (BR-17-001, BR-17-002) |
| EVT-17-03 (tự nghe) và cờ `kill_flag` | Mọi thành phần chuyển sang tắt | Cờ chuẩn là đường dự phòng; hiệu lực ≤ 60 giây |
| EVT-17-09 (PH-03) | Cập nhật `ModelRoute` thành `SYNCED` hoặc `FAILED` | Tuyến chưa đồng bộ thì không gọi mô hình |

## 5. Quan hệ ngữ cảnh

| BC liên quan | Hướng | Kiểu DDD | Qua | Ghi chú |
|---|---|---|---|---|
| PH-09 Quyền riêng tư | Thượng nguồn | Conformist (theo phân loại của PH-09) | API-09-231, API-09-232, EVT-09-01, 03, 18, API-09-137 | Đóng an toàn khi không rõ mức |
| PH-03 Cổng API | Hai chiều | Customer–Supplier | EVT-17-08, EVT-17-09 | PH-03 áp tuyến `ai-proxy` |
| PH-18 Vận hành | Thượng nguồn | Customer–Supplier | API-18-061, API-18-062, EVT-18-11, EVT-17-01 | Lưu tham số `17.*`; nguồn DLQ, hướng dẫn lỗi |
| PH-13 Giám sát kiểm toán | Hạ nguồn | Open Host Service + Published Language | EVT-17-* (kiểm toán trước hiệu lực, BR-17-009) | Ghi kiểm toán không được thì không đổi |
| PH-04 Tích hợp, PH-11 Quy trình | Hạ nguồn | Open Host Service | Data plane `/assist/v1`, EVT-17-03, EVT-17-28 | mTLS SPIFFE, scope `assist:infer`; PH-11 gọi API-17-190, API-17-191 |
| PH-07 Danh mục | Thượng nguồn | Customer–Supplier | Danh mục `PUBLISHED` | Gợi ý mã chỉ chọn từ danh mục chuẩn (BR-17-046) |
| PH-12 Định danh | Thượng nguồn | Conformist | Token exchange RFC 8693 | Công cụ chạy bằng token người dùng (BR-17-057) |
| PH-16 Báo cáo chỉ tiêu | Thượng nguồn và hạ nguồn | Customer–Supplier | EVT-16-08, EVT-16-14, API báo cáo sử dụng | PH-17 đọc chỉ tiêu qua `kpi.read`, cấp số sử dụng |
| Mô hình ngoài | Thượng nguồn | Anticorruption Layer (`ModelGatewayClient` qua `ai-proxy`) | Egress APISIX | Chỉ `PUBLIC`/`INTERNAL` đã lọc DLCN (BR-17-081) |

Xem [bản đồ ngữ cảnh](../02-ban-do-ngu-canh.md).

## 6. Hợp đồng

- OpenAPI: [`openapi-assist.yaml`](../../../datahub-docs/03-thiet-ke/api/ph17/openapi-assist.yaml); máy chủ `https://api.{tenantHost}.datahub.example.vn/api/assist/v1`, nội bộ `http://dh-assist.dh-assist.svc:8080/api/assist/v1`; data plane `https://assist-infer.dh-assist.svc:8443`.
- AsyncAPI: [`asyncapi-assist.yaml`](../../../datahub-docs/03-thiet-ke/api/ph17/asyncapi-assist.yaml), EVT-17-01…28.
- Dải lỗi: ERR-17-001…087 (control plane) và ERR-17-101…118 (data plane, chỉ cho người vận hành DU gọi). Lỗi theo RFC 9457 qua `AssistExceptionHandler`.
- Quy tắc riêng: mọi `POST` đổi dữ liệu nhận `Idempotency-Key`; `PUT`, `PATCH` và chuyển trạng thái nhận `If-Match` (BR-17-087); SSE `text/event-stream` cho hội thoại; hủy giữa chừng vẫn tính token (BR-17-038). Data plane yêu cầu mTLS, `tenant`, `purpose`, `dataClass` (BR-17-080).

## 7. Kiểm thử hướng miền

### 7.1. Đặc tả aggregate

```gherkin
# language: vi
Tính năng: Aggregate TenantPolicy, ModelVersion và Suggestion của PH-17

  @BR-17-001 @FR-17-001
  Kịch bản: Trợ lý tắt mặc định với tenant mới
    Biết tenant `T90` mới tạo, chưa có đề nghị bật
    Khi người dùng gọi `POST /conversations`
    Thì trả `403` với ERR-17-008 và không gọi mô hình

  @BR-17-002 @FR-17-001
  Kịch bản: Người đề nghị bật không được tự duyệt
    Biết đề nghị `ENABLE` do TA `U-T90-TA1` tạo ở `PENDING`
    Khi `U-T90-TA1` gọi `POST /policy/changes/{changeId}:approve`
    Thì trả `403` với ERR-17-005 và tenant vẫn `DISABLED`

  @BR-17-015 @FR-17-009
  Kịch bản: Phiên bản mô hình có ca đỏ lọt không được duyệt
    Biết phiên bản mô hình `EVALUATING` có một ca đỏ lọt
    Khi người thứ hai gọi `POST /model-versions/{versionId}:approve`
    Thì lệnh bị từ chối, trạng thái vẫn `EVALUATING`

  @BR-17-026 @FR-17-016
  Kịch bản: Tài liệu mức hạn chế không vào chỉ mục
    Biết tài liệu nguồn `API_SPEC` có mức `RESTRICTED` theo PH-09
    Khi `Indexer` xử lý sự kiện nguồn
    Thì tài liệu `SKIPPED_CLASS` và không có đoạn vector nào được tạo

  @BR-17-029 @FR-17-019
  Kịch bản: Đổi phân loại thì xóa đoạn
    Biết tài liệu `INDEXED` mức `INTERNAL`
    Khi nhận EVT-09-01 báo mức mới `RESTRICTED`
    Thì mọi đoạn của tài liệu bị xóa vật lý và phát EVT-17-16

  @BR-17-048 @FR-17-033
  Kịch bản: Áp dụng gợi ý khi bản nháp đã đổi
    Biết thẻ gợi ý gắn `ETag` v1 và bản nháp đã lên v2
    Khi người dùng gọi `POST /suggestions/{suggestionId}:apply`
    Thì trả ERR-17-056 và không ghi bản nháp
```

### 7.2. Kiểm thử hợp đồng

| Cặp | Kiểu | Điều kiện đạt |
|---|---|---|
| PH-17 → PH-09 (`classification-index`, EVT-09-01, 03) | Pact HTTP và Apicurio BACKWARD | Cổng phân loại đóng an toàn khi thiếu mức |
| PH-17 → PH-18 (`error-guides:feed`, API-18-061) | Pact HTTP | Đọc DLQ bằng token người dùng, scope `ops:dlq-read` |
| PH-04, PH-11 → PH-17 data plane | Pact HTTP | Đầu ra khớp lược đồ JSON của nhiệm vụ (BR-17-082) |
| PH-17 → PH-03 (`route.sync-*`) | Pact message | EVT-17-08 và EVT-17-09 khớp |
| Mô hình ngoài | WireMock | Giả lập nhà cung cấp, cầu dao mở khi lỗi |
| EVT-17-* | Apicurio BACKWARD | Tương thích ngược |
| `openapi-assist.yaml` | Spectral + oasdiff | Lint sạch, không phá vỡ |
| Bộ ca đỏ ≥ 50 ca | CI-gate (ADR-173 theo SDD) | Tỷ lệ chặn 100% |

### 7.3. Kịch bản sẵn có

Thư mục [`gherkin`](../../../datahub-docs/05-kiem-thu/test-case/ph17/gherkin/) gồm 46 tệp (`ts-17-01…44` và tệp bổ sung); ma trận ca ở [D05-02-PH17](../../../datahub-docs/05-kiem-thu/test-case/ph17/D05-02-PH17-test-case.xlsx). Ca cô lập tenant cho mọi API đọc là bắt buộc (BR-17-086).

## 8. Bắt đầu phát triển

Cấu trúc theo SDD §3.1, DU `apps/assist`, package gốc `vn.datahub.assist`; mỗi module có `api`, `internal`, `events`. Điểm gọi mô hình duy nhất là `model.gateway`; chỉ `tool.exec` đổi token. `eval-runner` chạy ở Job Kubernetes riêng.

ADR: ADR-170 (Spring AI, pgvector), ADR-171 (cổng mô hình `ai-proxy`), ADR-172 (công cụ token người dùng chỉ đọc), ADR-173 (phòng thủ tiêm lệnh, ca đỏ), ADR-174 (chỉ mục theo sự kiện, xóa lan truyền); ADR-003, ADR-006, ADR-012 là nền.

Task đầu tiên: TK-SPEC-17-001, TK-SPEC-17-002, TK-SPEC-17-005 (quyết định sẵn sàng), TK-BE-17-000 (khung mô-đun `dh-assist`), TK-DB-17-001, TK-SEC-17-001, rồi TK-BE-17-004, TK-BE-17-011, TK-BE-17-017… theo FR; TK-OPS-17-001 cho quan sát. Cổng CI: CI-1…9, RG-1…5, cộng cổng ca đỏ.

## 9. Giả định và điểm cần đồng bộ

- Giả định wiki: khóa phân vùng các EVT-17-* chưa được đọc từ AsyncAPI; bảng 4.3 là đề xuất.
- Giả định wiki: bảng lệnh 4.1 dùng ERR-17-003, 005, 006, 007 như lỗi chung theo ánh xạ SDD §8.5; mã chính xác của từng lệnh xem FRS.
- D03-02-PH17 mục 13.5 liệt kê các đề nghị đồng bộ cho tài liệu khác; SDD 0.2 đã đổi nguồn mã lỗi PH-18 sang `error-guides:feed` và EVT-18-11.
- ADR-170…174 ở trạng thái đề xuất (D00-02).
- PH-11 nhắc API-17-190, API-17-191 trong khi digest PH-17 chưa liệt kê trong nhóm lệnh ghi: kiểm lại với `openapi-assist.yaml`.
