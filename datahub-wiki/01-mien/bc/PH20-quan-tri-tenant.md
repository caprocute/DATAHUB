---
trang: bc/PH20
ten: Quản trị tenant
phan_he: PH-20
ngu_canh: TenantAdministration
nguon: D02-03-PH20 (FRS), D03-02-PH20 (SDD), D03-03-PH20 (CSDL), D03-04-PH20 (API), api/ph20/openapi-platform.yaml, openapi-tenant.yaml, openapi-internal.yaml, asyncapi-ph20.yaml, test-case/ph20/gherkin
cap_nhat: 2026-12-01
---

# PH-20 · Quản trị tenant (bounded context `TenantAdministration`)

> Trang điều hướng. Nguồn sự thật: [FRS](../../../datahub-docs/02-yeu-cau/frs/D02-03-PH20-frs-quan-tri-tenant.md) · [SDD](../../../datahub-docs/03-thiet-ke/sdd/D03-02-PH20-sdd-quan-tri-tenant.md) · [CSDL](../../../datahub-docs/03-thiet-ke/csdl/D03-03-PH20-csdl-quan-tri-tenant.md) · [API](../../../datahub-docs/03-thiet-ke/api/D03-04-PH20-api-quan-tri-tenant.md) · OpenAPI [platform](../../../datahub-docs/03-thiet-ke/api/ph20/openapi-platform.yaml), [tenant](../../../datahub-docs/03-thiet-ke/api/ph20/openapi-tenant.yaml), [internal](../../../datahub-docs/03-thiet-ke/api/ph20/openapi-internal.yaml) · [AsyncAPI](../../../datahub-docs/03-thiet-ke/api/ph20/asyncapi-ph20.yaml). Khi lệch, tài liệu gốc đúng.

## 1. Tóm tắt

PH-20 biến Datahub từ "một bản cài cho một tỉnh" thành sản phẩm dùng chung cho nhiều tỉnh. Phân hệ khởi tạo tenant bằng saga tự động mười bảy bước (mục tiêu dưới một giờ, KPI-12, BR-20-041), giữ hạn mức và đo sử dụng, bật tắt phân hệ theo tenant, quản lý vòng đời (tạm ngừng, chấm dứt, khôi phục), sáp nhập tenant, danh mục tổ chức, phát hành và nâng cấp theo sóng. PH-20 là nguồn sự kiện nền tảng `platform.tenant.*` mà mọi phân hệ nghe, đặc biệt EVT-20-04 (đổi trạng thái) và EVT-20-07 (bật phân hệ).

| Mục | Giá trị |
|---|---|
| Miền con | Hỗ trợ |
| Nhóm DFD | 4.0 Nền tảng và vận hành |
| DU | `dh-platform` (control plane, namespace `dh-control`) |
| Module Modulith | `vn.datahub.platform.tenant` (15 thành phần) và `vn.datahub.platform.release` (2 thành phần), thêm `platform.shared` |
| Schema | `ph20_tenant` trên `pg-core` |
| Nhóm REST | `/api/platform/v1` (quản trị nền tảng), `/api/tenant/v1` (quản trị tỉnh), `/internal/tenant/v1` (phân hệ khác) |
| Miền topic | `platform.*` (nền tảng) và `{tenant}.tenant.*` (tổ chức) |
| Đợt | PH-20 mở sớm nhất, PD1 trong D04-03 |

## 2. Ngôn ngữ chung

| Thuật ngữ | Tên trong mã | Nghĩa trong ngữ cảnh này | Không nhầm với |
|---|---|---|---|
| Tenant | `tenant` (EN-20-01, DD-01) | Một tỉnh hoặc đơn vị dùng riêng; mã và realm bất biến (BR-20-001) | Tenant kỹ thuật `PLATFORM`, `COMMON` |
| Tổ chức | `organization` (EN-20-02, DD-02) | Cây tổ chức trong tenant, có hiệu lực theo ngày (BR-20-027, BR-20-028) | Đơn vị hành chính ĐVHC của PH-07 |
| Saga khởi tạo | `provisioning_run`, `provisioning_step` | Chuỗi bước lũy đẳng `{runId}:{stepCode}`, mỗi bước có bù trừ (BR-20-005, ADR-200) | Quy trình PH-11 |
| Mẫu khởi tạo | `provisioning_template` | Gói cấu hình có phiên bản, bất biến sau phát hành (BR-20-042) | Mẫu thông báo PH-18 |
| Kiểm tra khói | `smoke_test_result` | Bộ ca kiểm nhanh, tenant chỉ `ACTIVE` khi đạt (BR-20-004) | Kiểm thử rò rỉ |
| Hạn mức hợp đồng | `tenant_quota` | Mức tài nguyên tối đa theo hợp đồng | Hạn mức PH-17 |
| Hạn mức hiệu lực | tính từ hợp đồng và ghi đè | Lớn hơn của hợp đồng và ghi đè còn hạn, không vượt trần (BR-20-013) | Hạn mức thực thi ở PH-03 |
| Phân hệ theo tenant | `tenant_module` | Bật hoặc tắt phân hệ, có phụ thuộc (BR-20-017) | Module Modulith |
| Lệch cấu hình | `config_drift` | Khác biệt giữa Git (trạng thái mong muốn) và thực tế (BR-20-010, ADR-201) | Phiên bản tham số PH-18 |
| Đề nghị vòng đời | `lifecycle_request` | `SUSPEND`, `RESUME`, `TERMINATE` có bốn mắt (BR-20-008) | Đề nghị phê duyệt PH-19 |
| Gói bàn giao | `data_export_package` | Dữ liệu tenant xuất theo phân hệ, có bản kê, chữ ký | Gói quốc gia PH-16 |
| Kế hoạch sáp nhập | `merge_plan` | Chuyển dữ liệu tenant nguồn sang đích (BR-20-022, ADR-202) | Sáp nhập tổ chức |
| Bên tham gia sáp nhập | `MergeParticipant` | Hợp đồng mỗi phân hệ xuất, nhập, kiểm đếm | Consumer Kafka |
| Phiên bản sản phẩm | `product_release` | SemVer, kênh `PREVIEW` rồi `STABLE` (BR-20-030, BR-20-031) | Phiên bản API |
| Sóng nâng cấp | `upgrade_wave` | Nâng cấp theo nhóm tenant, dừng khi lỗi vượt ngưỡng (BR-20-032, ADR-203) | Canary của PH-03 |

## 3. Mô hình miền

### 3.1. Aggregate

SDD §4.1 chốt mười một aggregate, mỗi aggregate một thành phần ghi. Khóa đồng thời: `version` và `If-Match`; mọi `POST` tạo nhận `Idempotency-Key`. Mã EN theo FRS (EN-20-01…37), khớp bảng CSDL.

| Aggregate (gốc) | Thực thể, VO bên trong | Bất biến | Ranh giới nhất quán |
|---|---|---|---|
| `Tenant` | `tenant_contact` (EN-20-03), `tenant_contract` (EN-20-04), `tenant_platform_config` (EN-20-05), `tenant_settings` (EN-20-06), `tenant_config_version` (EN-20-07), `config_drift` (EN-20-08), `tenant_quota` (EN-20-13), `quota_override` (EN-20-15), `quota_alert` (EN-20-17), `tenant_module` (EN-20-20), `tenant_feature_flag` (EN-20-21), `tenant_status_history` (EN-20-23) | Mã và realm bất biến, không tái cấp (BR-20-001); một ĐVHC cấp tỉnh có tối đa một tenant chưa ở trạng thái cuối (BR-20-002); `PLATFORM`, `COMMON` không đổi vòng đời (BR-20-003); cài đặt tỉnh chỉ chặt hơn nền tảng (BR-20-011); bật phân hệ cần phụ thuộc, phân hệ lõi không tắt (BR-20-017) | Một tenant; mọi chuyển trạng thái qua cổng `TenantTransitions.apply` |
| `ProvisioningRun` | `provisioning_step` (EN-20-11), `smoke_test_result` (EN-20-12) | Tối đa một lần chạy chưa kết thúc mỗi tenant (BR-20-006); bước hết thời hạn thì thử lại rồi `FAILED` (BR-20-007) | Một lần chạy; ShedLock |
| `ProvisioningTemplate` | phiên bản | Bất biến sau phát hành (BR-20-042) | Dữ liệu nền tảng |
| `LifecycleRequest` | quyết định | Bốn mắt (BR-20-008); lý do ≥ `20.lifecycle.reason-min-length` và mã phiếu (BR-20-009); chấm dứt cần `SUSPENDED`, gói bàn giao `DELIVERED`, hết thời gian nguội, hai PA (BR-20-019) | Một đề nghị |
| `ExportPackage` | `data_export_item` | Người duyệt chấm dứt khác người xác nhận gói (BR-20-008) | Một gói |
| `QuotaChangeRequest` | tham chiếu hạn mức | Hạ hạn mức cần duyệt, chỉ chặn cấp mới (BR-20-014); ghi đè ≤ `20.quota.override-max-days` (BR-20-015) | Một đề nghị |
| `MergePlan` | `merge_mapping` (EN-20-26), `merge_participant_run` (EN-20-27), `merge_conflict` (EN-20-28) | Nguồn, đích `ACTIVE` và `PROVINCE`; giữ `id` gốc, ghi `origin_tenant_id`, xung đột không ghi đè tự động (BR-20-022, BR-20-023); cutover cần mọi phân hệ `SUCCEEDED` (BR-20-024) | Một kế hoạch |
| `Organization` | `org_import_job` (EN-20-30), `cross_tenant_policy` (EN-20-29) | Mã duy nhất trong tenant, cây không chu trình, giải thể phải kế thừa (BR-20-027); chính sách liên tenant có thời hạn (BR-20-012) | Một tổ chức |
| `ProductRelease` | `release_component`, `tenant_release_subscription` (EN-20-32) | SemVer, ảnh ký cosign (BR-20-030); `STABLE` sau thời gian soak (BR-20-031) | Dữ liệu nền tảng |
| `UpgradePlan` | `upgrade_wave`, `tenant_upgrade` (EN-20-35), `maintenance_window` (EN-20-33) | Theo sóng, dừng khi lỗi vượt ngưỡng (BR-20-032); trong cửa sổ bảo trì (BR-20-033) | Một kế hoạch |
| `LeakTestRun` | kết quả | Chỉ chạy trên `T90`…`T99`; phát hiện là sự cố mức 1 (BR-20-038) | Một lần chạy |

```mermaid
classDiagram
  Tenant "1" --> "*" TenantContact
  Tenant "1" --> "*" TenantContract
  Tenant "1" --> "*" TenantModule
  Tenant "1" --> "*" QuotaOverride
  ProvisioningRun "1" --> "*" ProvisioningStep
  ProvisioningRun ..> Tenant : mã tenant
  LifecycleRequest ..> Tenant : mã tenant
  MergePlan ..> Tenant : tenant nguồn và đích
  MergePlan "1" --> "*" MergeParticipantRun
  UpgradePlan "1" --> "*" TenantUpgrade
  TenantUpgrade ..> Tenant : mã tenant
  UpgradePlan ..> ProductRelease : phiên bản
```

Chỉ `Tenant` sở hữu bên trong; các aggregate còn lại tham chiếu tenant bằng mã.

### 3.2. Vòng đời

Aggregate chính là `Tenant` (FRS §4, DD-01; SDD §8.1 thêm hai chuyển `FAILED → DECOMMISSIONED`, `MERGING → ACTIVE`).

```mermaid
stateDiagram-v2
  [*] --> PROVISIONING: Khai báo
  PROVISIONING --> ACTIVE: Saga xong, kiểm tra khói đạt
  PROVISIONING --> FAILED: Bước lỗi hoặc quá hạn
  FAILED --> PROVISIONING: Thử lại
  FAILED --> DECOMMISSIONED: Bù trừ xong
  ACTIVE --> SUSPENDED: Tạm ngừng
  SUSPENDED --> ACTIVE: Khôi phục
  ACTIVE --> MERGING: Bắt đầu chuyển dữ liệu
  MERGING --> ACTIVE: Hủy trước cutover
  MERGING --> MERGED: Cutover
  SUSPENDED --> DECOMMISSIONED: Chấm dứt
  MERGED --> DECOMMISSIONED: Kết thúc sáp nhập
```

`DECOMMISSIONED` là cuối, dòng `tenant` không bị xóa, mã không tái cấp. `PROVISIONING` và `FAILED` trả ERR-20-101 ở data plane; `SUSPENDED` trả ERR-20-001; `MERGED` chỉ đọc, ghi trả ERR-20-115 (BR-20-026); `DECOMMISSIONED` trả ERR-20-102.

Các máy khác trong FRS §4: lần chạy saga, đề nghị vòng đời, hạn mức, kế hoạch sáp nhập, gói bàn giao, phiên bản sản phẩm, kế hoạch nâng cấp; xem sơ đồ trong FRS.

### 3.3. Value object và kiểu chuẩn

| Value object | Nội dung | Mã |
|---|---|---|
| Mã tenant, realm | Ví dụ `T68`, `PLATFORM`, `COMMON`; bất biến | BR-20-001 |
| Khóa bước saga | `{runId}:{stepCode}`, ví dụ bước `S05_BUCKETS`, `S15_MODULES`, `S17ActivateStep` | BR-20-005 |
| `QuotaResource` | Loại tài nguyên có hạn mức; hiệu lực = max(hợp đồng, ghi đè còn hạn), không vượt trần | BR-20-013 |
| Chế độ cách ly | Đổi một bậc mỗi lần, trong cửa sổ bảo trì; `DEDICATED_CLUSTER` chỉ khi bật | BR-20-040, BR-20-035 |
| Hiệu lực tổ chức | Từ ngày đến ngày; truy vấn `asOf` | BR-20-028 |
| SemVer | Phiên bản sản phẩm; kênh `PREVIEW`, `STABLE` | BR-20-030 |
| `declaredAt` | Mốc đo KPI-12 theo giờ làm việc | BR-20-041 |

Kiểu chuẩn T-* của D00-01 §5: `id` UUIDv7, `tenant_id`, `version`, `timestamptz`. Sự kiện qua outbox, không chứa dữ liệu cá nhân (BR-20-039).

## 4. Hành vi

### 4.1. Lệnh

Chọn lọc; đầy đủ ở [danh mục OpenAPI](../../03-hop-dong/02-danh-muc-openapi.md). Dải lỗi ERR-20-001…118.

| Lệnh | API | Aggregate | Bất biến kiểm tra | Sự kiện phát | Lỗi chính |
|---|---|---|---|---|---|
| Khai báo tenant | API-20-002 `POST /api/platform/v1/tenants` | `Tenant` | BR-20-001, BR-20-002 | EVT-20-01 sau bước `S05_BUCKETS` | ERR-20-001 |
| Chạy saga khởi tạo | API-20-013 `…/tenants/{tenantCode}/provisioning-runs` | `ProvisioningRun` | BR-20-006, BR-20-042 | EVT-20-01, EVT-20-02 khi lỗi | ERR-20-101 |
| Thử lại saga | API-20-017 `…/provisioning-runs/{runId}:retry` | `ProvisioningRun` | BR-20-007 | EVT-20-04 | ERR-20-101 |
| Bù trừ, hủy khởi tạo | API-20-020 `…:compensate`, API-20-021 `…:cancel` | `ProvisioningRun` | BR-20-005 | EVT-20-04 | ERR-20-101 |
| Kích hoạt và bàn giao | API-20-023 `…/tenants/{tenantCode}:activate` | `Tenant` | BR-20-004 kiểm tra khói đạt | EVT-20-03, EVT-20-04 | ERR-20-101 |
| Phát hành mẫu khởi tạo | API-20-031 `…/versions/{version}:publish` | `ProvisioningTemplate` | BR-20-042 | không | ERR-20-001 |
| Sửa cấu hình nền tảng | API-20-040 `PUT …/tenants/{tenantCode}/platform-config` | `Tenant` | BR-20-010, BR-20-011 | EVT-20-09 | ERR-00-428 |
| Đề nghị đổi cách ly | API-20-047 `…/isolation-changes` | `LifecycleRequest` | BR-20-008, BR-20-040 | EVT-20-09 | ERR-20-001 |
| Duyệt đổi hạn mức | API-20-052 `…/quota-change-requests/{requestId}:approve` | `QuotaChangeRequest` | BR-20-008, BR-20-014 | EVT-20-05 | ERR-20-001 |
| Ghi đè hạn mức | API-20-054 `…/quota-overrides` | `Tenant` | BR-20-015 | EVT-20-05 | ERR-20-001 |
| Bật phân hệ | API-20-065 `…/modules/{moduleCode}:enable` | `Tenant` | BR-20-017 | EVT-20-07 | ERR-20-001 |
| Tắt hoặc tạm ngừng phân hệ | API-20-066 `…:disable`, API-20-067 `…:suspend` | `Tenant` | BR-20-003, BR-20-018 | EVT-20-08 | ERR-20-001 |
| Lập đề nghị vòng đời | API-20-071 `…/tenants/{tenantCode}/lifecycle-requests` | `LifecycleRequest` | BR-20-009 | không | ERR-20-001 |
| Duyệt đề nghị vòng đời | API-20-076 `…/lifecycle-requests/{requestId}:approve` | `LifecycleRequest` | BR-20-008, BR-20-019 | không | ERR-20-001 |
| Thực hiện đề nghị | API-20-079 `…:execute` | `Tenant` | BR-20-019, BR-20-020, BR-20-021 | EVT-20-04 | ERR-20-102 |
| Yêu cầu gói bàn giao | API-20-080 `…/tenants/{tenantCode}/export-packages` | `ExportPackage` | BR-20-008 | EVT-20-16 | ERR-20-001 |
| Duyệt kế hoạch sáp nhập | API-20-091 `…/merge-plans/{mergePlanId}:approve` | `MergePlan` | BR-20-022, bốn mắt | không | ERR-20-001 |
| Bắt đầu chuyển dữ liệu | API-20-098 `…/merge-plans/{mergePlanId}:start` | `MergePlan` | BR-20-023 | EVT-20-10, EVT-20-04 | ERR-20-001 |
| Cutover | API-20-106 `…/merge-plans/{mergePlanId}:cutover` | `MergePlan` | BR-20-024, BR-20-025 | EVT-20-11, EVT-20-04 | ERR-20-115 |
| Kết thúc sáp nhập | API-20-108 `…:complete` | `MergePlan` | BR-20-025 | EVT-20-12, EVT-20-04 | ERR-20-001 |
| Tạo tổ chức | API-20-144 `POST /api/tenant/v1/organizations` | `Organization` | BR-20-027 | EVT-20-13 | ERR-20-001 |
| Giải thể tổ chức | API-20-149 `…/organizations/{orgCode}:dissolve` | `Organization` | BR-20-027 | EVT-20-13 | ERR-20-001 |
| Đưa phiên bản lên STABLE | API-20-114 `…/releases/{releaseVersion}:promote` | `ProductRelease` | BR-20-031 | EVT-20-14 | ERR-20-001 |
| Lập kế hoạch nâng cấp | API-20-118 `…/releases/{releaseVersion}/upgrade-plans` | `UpgradePlan` | BR-20-032, BR-20-033 | EVT-20-15 | ERR-20-001 |
| Chạy kiểm thử rò rỉ | API-20-132 `POST /api/platform/v1/leak-tests` | `LeakTestRun` | BR-20-038 | không | ERR-20-001 |
| Phân hệ báo bước saga | API-20-166 `POST /internal/tenant/v1/provisioning-runs/{runId}/steps/{stepCode}:report` | `ProvisioningRun` | BR-20-005 lũy đẳng | EVT-20-04 khi xong | ERR-20-001 |
| Phân hệ báo tiến độ sáp nhập | API-20-167 `…/merge-plans/{mergePlanId}/participants/{module}:report` | `MergePlan` | BR-20-023 | không | ERR-20-001 |

: Lệnh chính của PH-20

Giả định wiki: cột lỗi dùng ERR-20-001 (đã định nghĩa trong FRS) làm mã mặc định cho nhóm lỗi nghiệp vụ; ERR-20-101, 102, 115 theo mô tả trạng thái tenant ở FRS §4; tra FRS để lấy mã đúng cho từng lệnh.

### 4.2. Truy vấn và mô hình đọc

Registry tenant cho phân hệ khác (FR-20-065) đệm tại bên dùng ≤ `20.registry.cache-seconds`, tổ chức ≤ 24 giờ; EVT-20-04 vô hiệu đệm (BR-20-036). API đọc tổ chức hàng loạt API-20-171 `POST /internal/tenant/v1/organizations:lookup` (tối đa 500 mã). Trạng thái phân hệ cho menu và giao diện (FR-20-037). Ảnh chụp sử dụng hằng giờ `usage_snapshot` phân vùng theo tháng cho hạn mức và báo cáo sử dụng (ADR-204). Bảng điều khiển đa tenant cho PA, PO (FR-20-067). Git `dh-tenant-config` là trạng thái mong muốn, CSDL chỉ giữ bản chiếu và phiên bản (BR-20-010, ADR-201). Tham số `20.*` đăng ký ở PH-18 và áp ≤ 60 giây (BR-20-037). Các phân hệ không đọc CSDL `ph20_tenant`.

### 4.3. Sự kiện miền

Sự kiện nền tảng đi topic `platform.*`; chỉ tổ chức đi topic theo tenant. Bảng đủ 16 sự kiện (FRS §9).

| EVT | Topic | Phát khi | Khóa phân vùng | Bên nghe |
|---|---|---|---|---|
| EVT-20-01 | `platform.tenant.created.v1` | Sau bước `S05_BUCKETS` của saga | Giả định wiki: mã tenant | PH-10, PH-03, PH-04, PH-06, PH-13, PH-18 |
| EVT-20-02 | `platform.tenant.provisioning-failed.v1` | Saga `FAILED` | Giả định wiki: mã tenant | PH-13, PH-18 |
| EVT-20-03 | `platform.tenant.activated.v1` | Tenant `ACTIVE` | Giả định wiki: mã tenant | Mọi DU, PH-16 |
| EVT-20-04 | `platform.tenant.status-changed.v1` | Mọi đổi trạng thái tenant | Giả định wiki: mã tenant | PH-01, PH-03, PH-04, PH-10, PH-12, PH-13, PH-18, PH-19 |
| EVT-20-05 | `platform.tenant.quota-changed.v1` | Hạn mức đổi | Giả định wiki: mã tenant | PH-03, PH-04, PH-10, PH-12 |
| EVT-20-06 | `platform.tenant.quota-threshold-reached.v1` | Chạm 80% hoặc 100% | Giả định wiki: mã tenant | PH-13, PH-18 |
| EVT-20-07 | `platform.tenant.module-enabled.v1` | Bật phân hệ | Giả định wiki: mã tenant | Phân hệ được bật (PH-19, PH-17, PH-11, PH-14, PH-15) |
| EVT-20-08 | `platform.tenant.module-disabled.v1` | Tắt, tạm ngừng phân hệ | Giả định wiki: mã tenant | Phân hệ bị tắt (PH-19, PH-17, PH-11, PH-14, PH-15) |
| EVT-20-09 | `platform.tenant.config-changed.v1` | Cấu hình, cài đặt tỉnh đổi | Giả định wiki: mã tenant | PH-03, PH-12, `dh-console` |
| EVT-20-10 | `platform.tenant.merge-started.v1` | Bắt đầu chuyển dữ liệu | Giả định wiki: mã kế hoạch | Phân hệ có dữ liệu, PH-18 |
| EVT-20-11 | `platform.tenant.merge-cutover.v1` | Nguồn `MERGED`, chuyển tiếp bật | Giả định wiki: mã kế hoạch | PH-03, PH-12, PH-01 |
| EVT-20-12 | `platform.tenant.merge-completed.v1` | Kết thúc sáp nhập | Giả định wiki: mã kế hoạch | PH-13, PH-16, PH-03 |
| EVT-20-13 | `{tenant}.tenant.org.changed.v1` | Tổ chức tạo, sửa, ngừng, giải thể | Giả định wiki: mã tổ chức | PH-01, PH-06, PH-07, PH-08, PH-12, PH-16 |
| EVT-20-14 | `platform.release.published.v1` | Phiên bản sang `PREVIEW` hoặc `STABLE` | Giả định wiki: phiên bản | PH-18 |
| EVT-20-15 | `platform.tenant.upgrade-changed.v1` | Nâng cấp một tenant đổi trạng thái | Giả định wiki: mã tenant | PH-13, PH-18 |
| EVT-20-16 | `platform.tenant.export-ready.v1` | Gói bàn giao sẵn sàng | Giả định wiki: mã gói | PH-18 |

Sự kiện qua outbox cùng giao dịch, Debezium chuyển lên Kafka (CC-TX-03); bên nghe chống trùng bằng `ce_id`, và `ce_dhtenant` ghi tenant bị ảnh hưởng.

### 4.4. Chính sách phản ứng

PH-20 nghe ít sự kiện vì nó là nguồn; phần lớn là báo cáo tiến độ qua API.

| Khi nghe | Thì làm | Ghi chú |
|---|---|---|
| EVT-07-10 `common.rdm.adminunit.reorganized` (PH-07) | Tạo đề xuất đồng bộ tổ chức theo ĐVHC | Chỉ tạo đề xuất, không tự áp (BR-20-029); quyết định qua API-20-158 |
| EVT-12-13 `iam.realm.changed` (PH-12) | Cập nhật trạng thái bước định danh của saga hoặc cutover | Chuyển định danh ở bước `IDENTITY_TRANSFER` (BR-20-024) |
| EVT-09-21 `privacy.crypto-shred.completed` (PH-09) | Ghi nhận xóa mật mã xong khi chấm dứt | Xóa mật mã chỉ sau bàn giao, không đảo ngược (BR-20-020) |
| EVT-13-14 `obs.capacity.warning` (PH-13) | Ghi nhận cảnh báo dung lượng cho báo cáo sử dụng | Giả định wiki: dùng làm đầu vào `usage_snapshot` |
| EVT-03-10, EVT-03-11 (PH-03) | Đối chiếu chuyển hướng tenant và giới hạn thực thi | PH-20 không tự thực thi hạn mức (BR-20-013) |
| Báo cáo bước qua API-20-166 từ PH-10, PH-19… | Cập nhật `provisioning_step`, chạy bước kế | Lũy đẳng `{runId}:{stepCode}`; quá hạn thì thử lại hoặc `FAILED` (BR-20-007) |
| EVT-18-21 `tenant-restore.state-changed`, EVT-18-24 `merge-transfer.state-changed` (PH-18) | Cập nhật tiến độ khôi phục, chuyển sáp nhập | PH-20 điều phối, PH-18 chạy chuyển dữ liệu (ADR-202, BR-18-045) |
| EVT-18-01 `ops.param.changed` (PH-18) | Làm mới tham số `20.*` | Áp ≤ 60 giây |

## 5. Quan hệ ngữ cảnh

| BC liên quan | Hướng | Kiểu DDD | Qua | Ghi chú |
|---|---|---|---|---|
| Mọi phân hệ | Hạ nguồn | Open Host Service + Published Language (`platform.tenant.*`, registry) | EVT-20-01…16, API-20-171 | Mọi DU nghe EVT-20-03, EVT-20-04 |
| PH-18 Vận hành | Hai chiều | Customer–Supplier và Shared Kernel (tham số, khôi phục, sáp nhập) | API-18-030, API-18-150, API-18-152, EVT-18-01, EVT-18-21, EVT-18-24 | PH-20 ghi mặc định tham số, điều phối sáp nhập |
| PH-12 Định danh | Hai chiều | Customer–Supplier | API-12-003, API-12-045…046, API-12-080…085, EVT-12-13 | Tạo realm, chuyển định danh sáp nhập |
| PH-03 Cổng API | Hạ nguồn | Customer–Supplier | API, EVT-03-10, EVT-03-11, EVT-20-05 | Thực thi hạn mức, chuyển tiếp lượt gọi |
| PH-09 Quyền riêng tư | Hai chiều | Customer–Supplier | API-09-159, API-09-160, API-09-161, EVT-09-21 | KEK tenant, xóa mật mã |
| PH-07 Danh mục | Thượng nguồn | Conformist | API-07-073, EVT-07-10 | ĐVHC |
| PH-13 Giám sát kiểm toán | Hai chiều | Customer–Supplier | API-13-072, API-13-073, EVT-13-14, EVT-20-06 | Kiểm toán thao tác, cảnh báo |
| PH-16 Báo cáo chỉ tiêu | Hạ nguồn | Customer–Supplier | API-16-030, EVT-20-03, EVT-20-12, EVT-20-13 | KPI-12 từ `declaredAt` đến `ACTIVE` (BR-20-041) |
| PH-19 Thanh toán, PH-17, PH-11, PH-14, PH-15 | Hạ nguồn | Customer–Supplier | EVT-20-07, EVT-20-08, API-20-166 | Phân hệ được bật báo bước `S15_MODULES` |
| PH-10 Sự kiện | Hạ nguồn | Customer–Supplier | API-20-166, EVT-20-01, EVT-20-04 | Tạo topic cho tenant |
| PH-01 Kết nạp | Hạ nguồn | Customer–Supplier | EVT-20-13 | Tổ chức và đầu mối HTTT |
| Kho Git `dh-tenant-config`, cụm đích | Thượng nguồn | Anticorruption Layer | Gói cấu hình, `clusters` | Git là trạng thái mong muốn (ADR-201) |

Xem [bản đồ ngữ cảnh](../02-ban-do-ngu-canh.md).

## 6. Hợp đồng

- OpenAPI: [`openapi-platform.yaml`](../../../datahub-docs/03-thiet-ke/api/ph20/openapi-platform.yaml) (`/api/platform/v1`, cho PA, PO), [`openapi-tenant.yaml`](../../../datahub-docs/03-thiet-ke/api/ph20/openapi-tenant.yaml) (`/api/tenant/v1`, cho tỉnh), [`openapi-internal.yaml`](../../../datahub-docs/03-thiet-ke/api/ph20/openapi-internal.yaml) (`/internal/tenant/v1`, cho phân hệ; máy chủ nội bộ `http://dh-platform.dh-control.svc:8080`); tệp [`openapi-ph20.yaml`](../../../datahub-docs/03-thiet-ke/api/ph20/openapi-ph20.yaml) gộp ba nhóm.
- AsyncAPI: [`asyncapi-ph20.yaml`](../../../datahub-docs/03-thiet-ke/api/ph20/asyncapi-ph20.yaml), EVT-20-01…16.
- Dải lỗi: ERR-20-001…118; riêng ERR-20-101 (đang khởi tạo hoặc lỗi), ERR-20-102 (đã chấm dứt), ERR-20-115 (tenant `MERGED` chỉ đọc).
- Quy tắc riêng: lệnh tạo nhận `Idempotency-Key`, sửa dùng `If-Match`; tenant của lời gọi lấy từ token, riêng nhóm `platform` do PA, PO thao tác trên tenant khác nên cần lý do và mã phiếu (BR-20-009); phản hồi chuyển tiếp sáp nhập mang header `Deprecation`, `Sunset` (BR-20-025); lô tra tổ chức tối đa 500 mã.

## 7. Kiểm thử hướng miền

### 7.1. Đặc tả aggregate

```gherkin
# language: vi
Tính năng: Aggregate Tenant, ProvisioningRun và MergePlan của PH-20

  @BR-20-002 @FR-20-001
  Kịch bản: Mỗi ĐVHC cấp tỉnh chỉ có một tenant chưa ở trạng thái cuối
    Biết ĐVHC `T90-DVHC` đã có tenant `T90` ở `ACTIVE`
    Khi PA gọi `POST /api/platform/v1/tenants` với cùng ĐVHC
    Thì lệnh bị từ chối và không tạo tenant mới

  @BR-20-006 @FR-20-008
  Kịch bản: Mỗi tenant tối đa một lần chạy saga chưa kết thúc
    Biết tenant `T91` có lần chạy saga `RUNNING`
    Khi PA gọi `POST …/tenants/T91/provisioning-runs`
    Thì lệnh bị từ chối vì còn lần chạy chưa kết thúc

  @BR-20-004 @FR-20-013
  Kịch bản: Chỉ ACTIVE khi kiểm tra khói đạt
    Biết saga của tenant `T91` đã xong nhưng kiểm tra khói có ca không đạt
    Khi PA gọi `POST …/tenants/T91:activate`
    Thì tenant không chuyển `ACTIVE` và EVT-20-03 không phát

  @BR-20-005 @FR-20-011
  Kịch bản: Bước saga lỗi thì bù trừ ngược
    Biết saga của tenant `T92` có bước 6 `FAILED` sau khi bước 1 đến 5 xong
    Khi PA gọi `POST …/provisioning-runs/{runId}:compensate`
    Thì các bước đã xong được bù theo thứ tự ngược và tenant `DECOMMISSIONED`

  @BR-20-017 @FR-20-034
  Kịch bản: Bật phân hệ khi phụ thuộc chưa bật
    Biết phân hệ B phụ thuộc phân hệ A và A chưa bật ở tenant `T91`
    Khi PA gọi `POST …/modules/B:enable`
    Thì lệnh bị từ chối và không phát EVT-20-07

  @BR-20-026 @FR-20-051
  Kịch bản: Tenant MERGED chỉ đọc
    Biết tenant nguồn `T92` đã `MERGED` sang `T91`
    Khi người dùng ghi dữ liệu vào `T92`
    Thì trả lỗi ERR-20-115 và dữ liệu không đổi
```

### 7.2. Kiểm thử hợp đồng

| Cặp (dùng → cung cấp) | Kiểu | Điều kiện đạt |
|---|---|---|
| Mọi DU → EVT-20-01…16 | Apicurio BACKWARD | Lược đồ sự kiện nền tảng tương thích ngược |
| PH-10, PH-19… → PH-20 (`provisioning-runs/…:report`) | Pact HTTP | Báo bước lũy đẳng đúng khóa `{runId}:{stepCode}` |
| PH-18 → PH-20 (`merge-plans/…/participants/{module}:report`) | Pact HTTP | Báo tiến độ sáp nhập khớp hợp đồng bên tham gia |
| PH-20 → PH-18 (`seed-defaults`, `merge-transfers`) | Pact HTTP | Ghi mặc định chỉ thêm khóa chưa có |
| PH-20 → PH-12 (tạo realm, chuyển định danh) | Pact HTTP | Realm theo mã tenant |
| Phân hệ → `organizations:lookup` | Pact HTTP | Lô ≤ 500 mã |
| Cụm đích, Git | Testcontainers, WireMock | Đối chiếu lệch cấu hình |
| Ba tệp OpenAPI, AsyncAPI | Spectral, oasdiff | Lint sạch, không phá vỡ |
| Cách ly tenant | Kiểm thử rò rỉ trên `T90`…`T99` | Không rò rỉ chéo (BR-20-038) |

### 7.3. Kịch bản sẵn có

Thư mục [`gherkin`](../../../datahub-docs/05-kiem-thu/test-case/ph20/gherkin/): 45 tệp. Ma trận ca trong thư mục [`ph20`](../../../datahub-docs/05-kiem-thu/test-case/ph20/).

## 8. Bắt đầu phát triển

Cấu trúc theo SDD §3.1: `vn.datahub.platform.tenant` gồm các thành phần như `TenantService`, `TenantTransitions` (cổng chuyển trạng thái duy nhất), `ProvisioningOrchestrator`, `StepExecutor`, `StepWatchdog`, `RunCompensator`, `LifecycleService`, `SuspendExecutor`, `TerminateExecutor`, `MergeCoordinator`, `CutoverService`; `vn.datahub.platform.release` cho phiên bản và nâng cấp; mã dùng chung ở `platform.shared` (outbox, inbox, kiểm toán). Mô-đun khác chỉ import `tenant.api`.

ADR: ADR-200 (saga tự xây trên PostgreSQL), ADR-201 (Git là trạng thái mong muốn), ADR-202 (sáp nhập qua hợp đồng bên tham gia), ADR-203 (kênh STABLE, PREVIEW, nâng cấp theo sóng), ADR-204 (ảnh chụp sử dụng hằng giờ, hạn mức hiệu lực); ADR-003 (RLS).

Task đầu tiên: TK-SPEC-20-001, TK-SPEC-20-002, TK-DB-20-001, TK-DB-20-002, TK-SEC-20-001, TK-BE-20-000 (khung mô-đun), TK-BE-20-001 (khai báo tenant). PH-20 bắt đầu ở PD1 nên là phân hệ đầu cần xong khung. Cổng CI: CI-1…9, RG-1…5, cộng kiểm thử rò rỉ tenant.

## 9. Giả định và điểm cần đồng bộ

- Giả định wiki: khóa phân vùng các EVT-20-* chưa thấy trong FRS §9 (bảng có cột chủ đề và bên nghe); đề xuất mã tenant, cần xác nhận với `asyncapi-ph20.yaml`.
- Giả định wiki: bảng 4.1 dùng ERR-20-001 làm mã mặc định, chỉ có ERR-20-101, 102, 115 gắn trạng thái tenant; tra FRS cho từng lệnh.
- Giả định wiki: PH-20 dùng EVT-13-14 làm đầu vào số liệu dung lượng; digest chỉ nêu PH-20 nhắc sự kiện này.
- SDD §8.1 thêm hai chuyển (`FAILED → DECOMMISSIONED`, `MERGING → ACTIVE`) so với sáu trạng thái của D03-10 mục 5.1, ghi ở Phụ lục A; FRS đã khớp.
- ADR-200…204 ở trạng thái đề xuất (D00-02).
