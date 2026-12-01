---
trang: bc/PH07
ten: Danh mục dùng chung
phan_he: PH-07
ngu_canh: ReferenceData
nguon: D02-03-PH07 FRS (§3.2, §4, BR-07, ERR-07), D03-02-PH07 SDD (§2 đến §4.4, §3.6, §13), D03-03-PH07 CSDL, D03-04-PH07 API, ph07/openapi-rdm.yaml, ph07/asyncapi-rdm.yaml, gherkin ph07; lát cắt mã datahub/spec/PH07 và datahub/services/dh-data
cap_nhat: 2026-12-01
---

# PH-07 · Danh mục dùng chung (bounded context `ReferenceData`)

> Trang điều hướng. Nguồn sự thật: [FRS](../../../datahub-docs/02-yeu-cau/frs/D02-03-PH07-frs-danh-muc.md) · [SDD](../../../datahub-docs/03-thiet-ke/sdd/D03-02-PH07-sdd-danh-muc.md) · [CSDL](../../../datahub-docs/03-thiet-ke/csdl/D03-03-PH07-csdl-danh-muc.md) · [API](../../../datahub-docs/03-thiet-ke/api/D03-04-PH07-api-danh-muc.md) · [OpenAPI](../../../datahub-docs/03-thiet-ke/api/ph07/openapi-rdm.yaml) · [AsyncAPI](../../../datahub-docs/03-thiet-ke/api/ph07/asyncapi-rdm.yaml). Khi lệch, tài liệu gốc đúng.

## 1. Tóm tắt

PH-07 (RDM, Reference Data Management) là nơi quản lý danh mục dùng chung của Datahub: danh mục quốc gia, danh mục toàn quốc `COMMON`, danh mục riêng của tỉnh, và danh mục `HYBRID` mở rộng danh mục gốc. Mỗi danh mục có **phiên bản bất biến** theo ảnh chụp, có hiệu lực theo ngày và qua duyệt bốn mắt. Phân hệ cũng giữ đơn vị hành chính (ĐVHC) hai cấp kèm lịch sử ba cấp, ánh xạ mã giữa danh mục và hệ thống mã ngoài, và là nguồn tra mã cho PH-06, PH-08 và các luồng PH-04.

| Mục | Giá trị |
|---|---|
| Miền con | Lõi |
| Nhóm DFD | 3.0 Dữ liệu dùng chung |
| DU | `dh-data` |
| Module Modulith, package | `rdm`, `vn.datahub.data.rdm.{api,events,internal}` |
| Schema | `ph07_rdm` (25 bảng, RLS mọi bảng có `tenant_id`) |
| Nhóm REST | `/api/rdm/v1` (quản trị và khai thác); `/api/platform/rdm/v1` (liên tenant, chỉ PH-20) |
| Miền topic | `{tenant}.rdm.{thực-thể}.{sự-kiện}.v1`; riêng ĐVHC `common.rdm.adminunit.reorganized.v1` |
| Đợt | W3 đến W6 (SDD §13.1); đây là phân hệ có lát cắt mã mẫu đầu tiên |
| Quy mô | 53 FR, BR-07-001…027 và 040, 041, API-07-001…079, 10 EVT (EVT-07-01…10) |

## 2. Ngôn ngữ chung

| Thuật ngữ | Tên trong mã | Nghĩa trong ngữ cảnh này | Không nhầm với |
|---|---|---|---|
| Nhóm danh mục | `catalog_group`, `CatalogGroup` (EN-07-01) | Cây phân loại danh mục, sâu ≤ 5 cấp | Danh mục |
| Danh mục | `catalog`, `Catalog` (EN-07-02) | Một tập mã tham chiếu; mã T-CODE duy nhất trong tenant | Domain dữ liệu chủ của PH-06 |
| Nguồn danh mục | `sourceType`: `LOCAL`, `NATIONAL`, `COMMON`, `HYBRID` | Ai được ghi: tỉnh, đồng bộ quốc gia, nền tảng, hay phủ lớp | Nguồn của PH-06 |
| Phiên bản | `catalog_version`, `CatalogVersion` (EN-07-03) | Ảnh chụp đầy đủ của danh mục; `PUBLISHED` bất biến (BR-07-006) | Phiên bản API |
| Thuộc tính động | `attribute_def`, `AttributeDef` (EN-07-04) | Lược đồ cột theo phiên bản; giá trị lưu jsonb ở `catalog_item.attrs` | Cột CSDL |
| Bản ghi | `catalog_item`, `CatalogItem` (EN-07-05) | Một mã trong một phiên bản; `ACTIVE` hoặc `DEPRECATED` kèm `replacedBy` | Bản ghi vàng PH-06 |
| Sự kiện sắp xếp | `item_succession`, `ItemSuccession` (EN-07-06) | Quan hệ kế thừa giữa mã ĐVHC cũ và mới, có căn cứ pháp lý | Sự kiện Kafka |
| Ngày hiệu lực | `effective_from`, `effective_to` | Khoảng `[from, to)` không chồng lấn giữa các phiên bản đã phát hành (BR-07-007) | Ngày phát hành |
| Danh mục gốc, dải mã địa phương | `extendsCatalogId`, `local_code_pattern` | Danh mục HYBRID mở rộng danh mục gốc, mã bổ sung phải khớp dải (BR-07-010) | Kế thừa lớp Java |
| Hệ thống mã ngoài, ánh xạ | `code_system`, `code_mapping` (EN-07-13, EN-07-14) | Bộ mã riêng của một HTTT và bảng nối sang mã chuẩn (BR-07-023) | Tích hợp ánh xạ trường của PH-04 |
| Lần đồng bộ | `sync_run` (EN-07-11) | Một lượt kéo danh mục quốc gia qua PH-14, tính khác biệt | Job đối sánh PH-06 |
| Quyền khai thác | `catalog_access_grant` (EN-07-15) | Cấp HTTT được dùng danh mục `RESTRICTED` (BR-07-019) | Quyền người dùng PERM |
| `COMMON`, `PLATFORM` | tenant ảo | `COMMON` chứa dữ liệu toàn quốc; `PLATFORM` là tenant được ghi vào `COMMON` | Tenant tỉnh |

## 3. Mô hình miền

### 3.1. Aggregate

SDD §3.6 chia hai aggregate lớn (`Catalog`, `CatalogVersion`) và các aggregate vận hành tham chiếu danh mục bằng id.

| Aggregate (gốc) | Thực thể, value object bên trong | Bất biến (BR) | Ranh giới nhất quán, khóa đồng thời |
|---|---|---|---|
| `Catalog` (EN-07-02) | Thông tin danh mục, `sourceType`, phân loại, `currentVersionId`, `extendsCatalogId` | Mã duy nhất trong tenant, không trùng `COMMON` đang dùng (BR-07-001); mã không đổi sau lần phát hành đầu (BR-07-040); tối đa một phiên bản mở (BR-07-005); không ngừng hiệu lực khi còn được tham chiếu hoặc là gốc HYBRID (BR-07-020); không chứa dữ liệu cá nhân (BR-07-025) | Một danh mục; khóa hàng danh mục khi tạo bản nháp; `If-Match` với `ETag` `W/"{version}"` |
| `CatalogVersion` (EN-07-03) | `AttributeDef` (EN-07-04), `CatalogItem` (EN-07-05), `ItemSuccession` (EN-07-06), `VersionReview` (EN-07-07) | `PUBLISHED` bất biến (BR-07-006); hiệu lực không chồng (BR-07-007); bốn mắt (BR-07-011); thay đổi phá vỡ hoặc vượt ngưỡng phải duyệt (BR-07-012, 026); lược đồ tương thích với giá trị hiện có (BR-07-013); mã bản ghi duy nhất, đã phát hành không xóa (BR-07-002, 003); cây không vòng, sâu ≤ 10 (BR-07-014) | Cả phiên bản là một ranh giới ghi; copy-on-write khi tạo bản nháp; trigger bất biến và `EXCLUDE USING gist` ở CSDL |
| `CatalogGroup` (EN-07-01) | Nhóm, `parentId`, `sortOrder` | Nhóm con cùng tenant với cha, sâu ≤ 5; chỉ xóa khi nhóm rỗng (ERR-07-037) | `If-Match`; mã nhóm không đổi |
| `ImportJob` (EN-07-08, EN-07-09, EN-07-19) | `import_row`, `file_object` | Nhập tất cả hoặc không (BR-07-015); xem trước hiệu lực 24 giờ và nháp chưa đổi (BR-07-016); chỉ phân tích khi quét mã độc `CLEAN` (BR-07-041) | Một tác vụ; hàng đợi trong CSDL; so `draft_lock_version` khi commit |
| `SyncSource` (EN-07-10) | `SyncRun` (EN-07-11), `SyncChange` (EN-07-12) | Danh mục `NATIONAL` chỉ đổi qua đồng bộ (BR-07-009); tự áp dụng chỉ khi không phá vỡ, không vượt ngưỡng (BR-07-017) | Khóa tư vấn theo `source_id` mỗi lần chạy |
| `CodeSystem` (EN-07-13) | `CodeMapping` (EN-07-14) | Một mã ngoài trỏ đúng một mã chuẩn trong khoảng hiệu lực giao nhau (BR-07-023); ánh xạ tạm có lý do (BR-07-024) | `ex_code_mapping_external` |
| `AccessGrant` (EN-07-15) | Phạm vi, hạn dùng | Danh mục `RESTRICTED` chỉ khai thác với quyền còn hiệu lực (BR-07-019) | Thay toàn bộ danh sách (`PUT`) |
| ĐVHC `AdminUnit` (EN-07-18) | Bảng chiếu từ bản ghi ĐVHC và sự kiện sắp xếp | Một mã không gán cho hai đơn vị trong hai khoảng giao nhau (BR-07-021); chuyển mã nhiều ứng viên thì trả danh sách (BR-07-022) | `ex_admin_unit_code` |

: Aggregate của PH-07

```mermaid
classDiagram
  class CatalogGroup
  class Catalog
  class CatalogVersion
  class CatalogItem
  class AttributeDef
  class ItemSuccession
  class ImportJob
  class SyncSource
  class CodeMapping
  class AccessGrant
  CatalogGroup "1" o-- "*" Catalog
  Catalog "1" *-- "1..*" CatalogVersion
  CatalogVersion "1" *-- "*" AttributeDef
  CatalogVersion "1" *-- "*" CatalogItem
  CatalogVersion "1" *-- "*" ItemSuccession
  Catalog "1" ..> "*" ImportJob : catalogId
  Catalog "1" ..> "0..1" SyncSource : catalogId
  Catalog "1" ..> "*" CodeMapping : catalogId
  Catalog "1" ..> "*" AccessGrant : catalogId
  Catalog "0..1" ..> "1" Catalog : extends HYBRID
```

Hình cho thấy `Catalog` sở hữu các phiên bản và `CatalogVersion` sở hữu thuộc tính, bản ghi, sự kiện sắp xếp; các aggregate vận hành chỉ trỏ tới danh mục bằng id.

### 3.2. Vòng đời

Phiên bản có hai trạng thái cuối `PUBLISHED` và `DISCARDED`, cả hai bất biến (SDD §4.4.1).

```mermaid
stateDiagram-v2
  [*] --> DRAFT: CREATE
  DRAFT --> DRAFT: EDIT
  DRAFT --> IN_REVIEW: SUBMIT khi hợp lệ
  DRAFT --> PUBLISHED: PUBLISH_DIRECT khi không cần duyệt
  DRAFT --> DISCARDED: DISCARD
  IN_REVIEW --> APPROVED: APPROVE bốn mắt
  IN_REVIEW --> DRAFT: REJECT hoặc WITHDRAW
  APPROVED --> PUBLISHED: PUBLISH bốn mắt, ngày hợp lệ
  APPROVED --> DRAFT: REJECT
  APPROVED --> IN_REVIEW: UNAPPROVE
```

Sơ đồ cho thấy người duyệt, phát hành phải khác người trình và khác người sửa lần cuối (BR-07-011, ERR-07-015); phát hành thẳng từ `DRAFT` chỉ khi danh mục không bắt buộc duyệt, không phá vỡ, không vượt ngưỡng (BR-07-026). Nhãn "đang hiệu lực", "sắp hiệu lực", "hết hiệu lực" được tính từ `effective_from`, `effective_to`, không phải trạng thái lưu.

Danh mục đi `DRAFT → ACTIVE → RETIRED`, xóa mềm khi còn `DRAFT`. Tác vụ nhập và lần đồng bộ có máy trạng thái riêng.

```mermaid
stateDiagram-v2
  [*] --> SCANNING: UPLOAD
  SCANNING --> PARSING: SCAN_CLEAN
  SCANNING --> FAILED: SCAN_INFECTED, SCAN_TIMEOUT
  PARSING --> VALIDATED: PARSED
  PARSING --> FAILED: PARSE_FAILED
  VALIDATED --> COMMITTING: COMMIT khi còn hạn, nháp chưa đổi
  COMMITTING --> COMMITTED: COMMITTED
  COMMITTING --> VALIDATED: COMMIT_FAILED
  VALIDATED --> EXPIRED: hết 24 giờ
  VALIDATED --> CANCELLED: CANCEL
```

Chỉ `VALIDATED` cho phép commit; lỗi giữa chừng đưa về `VALIDATED` để thử lại vì dữ liệu tạm còn (SDD §4.4.2). Lần đồng bộ: `RUNNING` → `NO_CHANGE`, `APPLIED` (tự áp dụng), `PENDING_CONFIRMATION` (có phá vỡ hoặc cần người) → `APPLIED` hoặc `REJECTED`, hoặc `FAILED` (SDD §4.4.3, ERR-07-029).

### 3.3. Value object và kiểu chuẩn

| Value object | Ghi chú |
|---|---|
| Mã T-CODE (danh mục) | Chuẩn hóa chữ hoa rồi kiểm `^[A-Z0-9][A-Z0-9_.-]{0,63}$` |
| Mã bản ghi | Duy nhất trong phiên bản, không phân biệt hoa thường, lưu chữ hoa (BR-07-002); mã đã phát hành không gán cho đối tượng khác (BR-07-040) |
| Khoảng hiệu lực | `[effective_from, effective_to)`, giờ Việt Nam; `effective_from` không sớm hơn hôm nay và không quá `07.rdm.max-future-effective-days`, trừ phiên bản `SYNC` hoặc `MIGRATION` (BR-07-027) |
| `AttrType` | Kiểu thuộc tính động, có `CATALOG_REF` tham chiếu danh mục khác, `queryable`, `uniqueInVersion`; sinh JSON Schema từ `attribute_def` (ADR-050) |
| Phân loại danh mục | `PUBLIC`, `RESTRICTED`…; không có mức Nhạy cảm (BR-07-025) |
| Truy vấn có cấu trúc (DSL) | AST JSON, chỉ lọc trên trường hệ thống và thuộc tính `queryable`, giới hạn 20 điều kiện, lồng 3 cấp (BR-07-018, ADR-054) |
| `Idempotency-Key` | 16 đến 128 ký tự, lưu 24 giờ theo (tenant, principal, API, key) với SHA-256 thân |

Kiểu chuẩn T-* ở D00-01 §5; ở đây dùng T-CODE cho mã danh mục.

## 4. Hành vi

### 4.1. Lệnh

| Lệnh | API | Aggregate | Bất biến kiểm tra | Sự kiện phát | Lỗi chính (ERR) |
|---|---|---|---|---|---|
| Tạo danh mục kèm bản nháp 1 | API-07-002 | `Catalog`, `CatalogVersion` | BR-07-001, 009, 025 | EVT-07-01 | ERR-07-002, 003, 036 |
| Cập nhật thông tin danh mục | API-07-004 | `Catalog` | BR-07-009 | EVT-07-02 | ERR-07-003, 018, 031 |
| Ngừng hiệu lực danh mục | API-07-006 | `Catalog` | BR-07-020 | EVT-07-03 | ERR-07-032, 031 |
| Tạo bản nháp từ phiên bản hiện hành | API-07-012 | `CatalogVersion` | BR-07-005 | không | ERR-07-005, 003 |
| Thêm, sửa thuộc tính trên nháp | API-07-023, API-07-024 | `CatalogVersion` | BR-07-013, 025 | không | ERR-07-014, 036 |
| Thêm, sửa bản ghi trên nháp | API-07-027, API-07-028 | `CatalogVersion` | BR-07-002, 010, 014 | không | ERR-07-008, 010, 011, 012 |
| Ngừng dùng bản ghi, ghi mã thay thế | API-07-029 | `CatalogVersion` | BR-07-003, 004 | không | ERR-07-013 |
| Nhập lô qua API | API-07-031 | `CatalogVersion` | BR-07-015 | không | ERR-07-022, 026 |
| Trình duyệt | API-07-017 | `CatalogVersion` | Hợp lệ toàn phiên bản, BR-07-007, 027 | EVT-07-04 | ERR-07-009, 017 |
| Duyệt, từ chối | API-07-018, API-07-019 | `CatalogVersion` | BR-07-011 | EVT-07-06 khi từ chối | ERR-07-015, 004 |
| Phát hành | API-07-020 | `CatalogVersion` | BR-07-006, 007, 011, 012, 026, 027 | EVT-07-05; EVT-07-10 nếu ĐVHC có sự kiện sắp xếp | ERR-07-015, 016, 017 |
| Hủy bản nháp | API-07-015 | `CatalogVersion` | BR-07-006 | không | ERR-07-004 |
| Tải tệp và tạo tác vụ nhập | API-07-033 | `ImportJob` | BR-07-041 | EVT-07-07 khi xong | ERR-07-019 |
| Ghi kết quả nhập (pha 2) | API-07-036 | `ImportJob` | BR-07-015, 016 | EVT-07-07 | ERR-07-020, 021 |
| Xuất phiên bản | API-07-038 | `ImportJob` (loại `EXPORT`) | BR-07-004 | EVT-07-08 | ERR-07-006 |
| Ghi sự kiện sắp xếp ĐVHC | API-07-053 | `CatalogVersion` | BR-07-021 | EVT-07-10 khi phát hành | ERR-07-035 |
| Chạy đồng bộ, xác nhận, từ chối | API-07-058, API-07-061, API-07-062 | `SyncSource` | BR-07-017 | EVT-07-09 | ERR-07-028, 029 |
| Ghi lô ánh xạ | API-07-068 | `CodeSystem` | BR-07-023, 024 | không | ERR-07-033, 034 |
| Thay danh sách quyền khai thác | API-07-079 | `AccessGrant` | BR-07-019 | không | ERR-07-030 |
| Nạp gói danh mục nền cho tenant | API-07-073 (PH-20 gọi) | `Catalog` | BR-07-009 | EVT-07-01 | ERR-07-003 |

: Lệnh chính của PH-07 (danh mục đầy đủ ở [danh mục OpenAPI](../../03-hop-dong/02-danh-muc-openapi.md))

Nhóm danh mục (API-07-008…010) đã có lát cắt mã, xem mục 8.

### 4.2. Truy vấn và mô hình đọc

Khai thác có 31 truy vấn GET và hai lệnh đọc dạng POST: tra lô (API-07-043, tối đa 500 mã), truy vấn DSL (API-07-047), chuyển ĐVHC (API-07-051), chuyển mã (API-07-070). Tham số `at` chọn phiên bản đã phát hành có `effective_from ≤ at < effective_to`; bản nháp không bao giờ được trả (BR-07-008). Bản ghi `DEPRECATED` vẫn trả kèm `status`, `replacedBy` (BR-07-004). Hạ tầng đọc gồm bộ đệm hai tầng (con trỏ phiên bản hiệu lực và nội dung) cùng ảnh chụp JSON, CSV nén ở Garage sinh sau commit phát hành (ADR-051, ADR-053); `dh-runtime` tra cứu trong luồng bằng ảnh chụp và EVT-07-05. Giao diện Java cho module cùng DU là `RdmLookupApi` (chỉ đọc, qua bộ đệm) và `RdmApi` (liệt kê). Phân trang quản trị `page`, `size` ≤ 200; khai thác `cursor`, `limit` ≤ 1000.

### 4.3. Sự kiện miền

Ghi bằng outbox cùng giao dịch, Debezium chuyển lên Kafka; khóa là `aggregate_id` dạng `{tenant}:{catalogCode}`; topic 6 phân vùng (AsyncAPI). Danh mục `COMMON` dùng đoạn tenant `common`.

| EVT | Topic | Phát khi | Khóa phân vùng | Bên nghe (PH) |
|---|---|---|---|---|
| EVT-07-01 | `{tenant}.rdm.catalog.created.v1` | Tạo danh mục | `{tenant}:{catalogCode}` | PH-13 (kiểm toán); đăng ký HYBRID (Q07-35) |
| EVT-07-02 | `{tenant}.rdm.catalog.updated.v1` | Đổi thông tin danh mục | `{tenant}:{catalogCode}` | PH-13 |
| EVT-07-03 | `{tenant}.rdm.catalog.retired.v1` | Ngừng hiệu lực | `{tenant}:{catalogCode}` | PH-08 |
| EVT-07-04 | `{tenant}.rdm.catalog.submitted.v1` | Trình duyệt | `{tenant}:{catalogCode}` | PH-11 (hộp Việc của tôi) |
| EVT-07-05 | `{tenant}.rdm.catalog.published.v1` | Phát hành phiên bản | `{tenant}:{catalogCode}` | PH-08, PH-16, PH-11, `dh-runtime` (làm mới ảnh chụp) |
| EVT-07-06 | `{tenant}.rdm.catalog.rejected.v1` | Từ chối, rút lại, thu hồi | `{tenant}:{catalogCode}` | PH-11 |
| EVT-07-07 | `{tenant}.rdm.import.completed.v1` | Tác vụ nhập kết thúc | mã tác vụ | PH-13 |
| EVT-07-08 | `{tenant}.rdm.export.completed.v1` | Tác vụ xuất kết thúc | mã tác vụ | PH-13 |
| EVT-07-09 | `{tenant}.rdm.sync.completed.v1` | Đồng bộ kết thúc, trừ `NO_CHANGE` | `{tenant}:{catalogCode}` | PH-16, PH-11 |
| EVT-07-10 | `common.rdm.adminunit.reorganized.v1` | Phát hành ĐVHC kèm sự kiện sắp xếp | `common:{catalogCode}` | PH-08, PH-20 |

: Sự kiện miền của PH-07

Giả định wiki: cột "Bên nghe" lấy từ SDD §2.3, các phân hệ nhắc EVT-07-xx trong tài liệu của mình (PH-08, PH-16, PH-20) và AsyncAPI; ngoại trừ các dòng đó, PH-13 nhận mọi sự kiện kiểm toán qua thư viện chung (FR-07-050).

### 4.4. Chính sách phản ứng

| Khi nghe | Thì làm | Ghi chú |
|---|---|---|
| Đổi tham số `07.rdm.*` từ PH-18 | Nạp lại `RdmParamProvider` | Sự kiện thay đổi tham số, đọc qua REST nội bộ có bộ đệm |
| Lịch tự chuyển hiệu lực | `EffectiveScheduler` đổi con trỏ phiên bản hiệu lực và vô hiệu bộ đệm | Chạy trong module, không phải sự kiện ngoài |
| Lịch đồng bộ hoặc API-07-058 | `SyncRunner` kéo danh mục qua PH-14, tính khác biệt | Gọi REST nội bộ qua PH-14 (ADR-057); chưa nghe Kafka của PH-14 |
| `POST /tenants/{tenantId}:seed` từ PH-20 | `TenantSeeder` nạp gói nền | Lệnh đồng bộ, không phải sự kiện |
| EVT-07-01 (nội bộ) | Cập nhật bảng đăng ký mở rộng HYBRID | Hiện thực Q07-35, cần xác nhận |

Mọi consumer trong hệ chống trùng bằng `ce_id`; ghi của người dùng chống lặp bằng `Idempotency-Key` và `If-Match`.

## 5. Quan hệ ngữ cảnh

| BC liên quan | Hướng | Kiểu quan hệ DDD | Qua | Ghi chú |
|---|---|---|---|---|
| PH-06 Dữ liệu chủ | Hạ nguồn | Open Host Service + Published Language | `RdmLookupApi`, EVT-07-05, 10 | Chuẩn hóa địa chỉ theo ĐVHC; PH-07 không biết PH-06 |
| PH-08 Chất lượng dữ liệu | Hạ nguồn | Open Host Service + Published Language | `RdmLookupApi`, EVT-07-03, 05, 10 | Kiểm tra mã theo danh mục |
| PH-14 Kết nối quốc gia | Thượng nguồn | Anticorruption Layer (`NdxpNormalizer`) | API-14-079…083 | Nguồn danh mục quốc gia; PH-07 không gọi NDXP trực tiếp |
| PH-20 Quản trị tenant | Hai chiều | Customer–Supplier | API-07-073, EVT-07-10 | PH-20 gọi seed; PH-20 tiêu thụ sự kiện sắp xếp ĐVHC; PH-07 gọi PH-20 xác nhận `owner_org_id` |
| PH-01 Kết nạp HTTT | Thượng nguồn | Conformist | REST nội bộ có bộ đệm | Kiểm tra `member_system_id` cho `code_system`, `catalog_access_grant` |
| PH-16 Báo cáo chỉ tiêu | Hạ nguồn | Published Language | EVT-07-05, 09 | Lấy danh mục cho chiều báo cáo |
| PH-04 Tích hợp | Hạ nguồn | Published Language | Ảnh chụp Garage, EVT-07-05 | Tra cứu trong luồng (ADR-053) |
| PH-11 Quy trình | Hạ nguồn | Customer–Supplier | EVT-07-04…06 | Tạo, đóng việc chờ duyệt |
| PH-13 Giám sát, kiểm toán | Hạ nguồn | Published Language | Sự kiện kiểm toán | FR-07-050 |
| PH-18 Vận hành | Thượng nguồn | Conformist | Tham số `07.rdm.*` | Đọc qua REST và sự kiện đổi tham số |

Xem [bản đồ ngữ cảnh](../02-ban-do-ngu-canh.md). PH-07 là thượng nguồn của gần như mọi BC khác nên giữ hợp đồng ổn định: thay đổi lược đồ sự kiện phải tương thích `BACKWARD`.

## 6. Hợp đồng

- OpenAPI: [`ph07/openapi-rdm.yaml`](../../../datahub-docs/03-thiet-ke/api/ph07/openapi-rdm.yaml); gốc `/api/rdm/v1` và `/api/platform/rdm/v1` (chỉ PH-20).
- AsyncAPI: [`ph07/asyncapi-rdm.yaml`](../../../datahub-docs/03-thiet-ke/api/ph07/asyncapi-rdm.yaml), 10 kênh. HTTT ngoài cụm đăng ký qua PH-10, không nối thẳng Kafka.
- Dải lỗi ERR-07-001…048 (RFC 9457, `code` `ERR-07-nnn`, `type` `https://datahub.gov.vn/problems/rdm/{slug}`).
- Quy tắc riêng: lệnh tạo trả `201` kèm `Location`, `ETag`, nhận `Idempotency-Key` (gửi lại cùng thân trả `Idempotent-Replayed: true`, khác thân ERR-07-022); sửa và xóa bắt buộc `If-Match` (thiếu ERR-07-040, lệch ERR-07-018); hành động hậu tố `:{hành-động}`; thân có trường lạ trả 422 ERR-07-009 (chống gán hàng loạt); tenant khác luôn 404, danh mục `COMMON` mà tỉnh sửa trả 403 ERR-07-003.
- Phân quyền: PERM-07-read, create, update, submit, publish, export (D02-08); `publish` tách khỏi `submit` để giữ bốn mắt.

## 7. Kiểm thử hướng miền

### 7.1. Đặc tả aggregate

```gherkin
# language: vi
Tính năng: Phiên bản danh mục giữ bất biến

  @BR-07-005 @FR-07-011
  Kịch bản: Mỗi danh mục chỉ có một phiên bản mở
    Biết danh mục "LOAI_GIAY_TO" của tenant T68 đã có bản nháp phiên bản 2
    Khi người dùng "TA" gửi lệnh tạo bản nháp mới
    Thì hệ thống trả lỗi ERR-07-005 và không tạo phiên bản

  @BR-07-011 @FR-07-015
  Kịch bản: Người trình không được tự duyệt
    Biết bản nháp đã được "ds01" trình và ở trạng thái "IN_REVIEW"
    Khi chính "ds01" gửi lệnh duyệt
    Thì hệ thống trả lỗi ERR-07-015 và phiên bản vẫn "IN_REVIEW"

  @BR-07-006 @FR-07-016
  Kịch bản: Phiên bản đã phát hành là bất biến
    Biết phiên bản 1 của danh mục "DAN_TOC" ở trạng thái "PUBLISHED"
    Khi người dùng sửa một bản ghi của phiên bản 1
    Thì hệ thống trả lỗi ERR-07-004 và dữ liệu không đổi

  @BR-07-007 @BR-07-027 @FR-07-016
  Kịch bản: Ngày hiệu lực phải sau phiên bản trước
    Biết phiên bản 1 có hiệu lực từ 2026-01-01
    Khi người duyệt phát hành phiên bản 2 với ngày hiệu lực 2025-12-31
    Thì hệ thống trả lỗi ERR-07-017 và không phát EVT-07-05

  @BR-07-003 @FR-07-012
  Kịch bản: Không xóa bản ghi đã từng phát hành
    Biết mã "KINH" đã xuất hiện ở phiên bản đã phát hành
    Khi người dùng xóa mã "KINH" trên bản nháp mới
    Thì hệ thống trả lỗi ERR-07-013 và gợi ý ngừng dùng kèm mã thay thế

  @BR-07-009 @FR-07-008
  Kịch bản: Tỉnh không sửa được danh mục quốc gia
    Biết danh mục "GIOI_TINH" có nguồn "NATIONAL" và tôi là "TA" của tenant T68
    Khi tôi gửi lệnh tạo bản nháp mới
    Thì hệ thống trả lỗi ERR-07-003
```

Lát cắt mẫu đã có kịch bản chạy được cho nhóm danh mục (mục 8).

### 7.2. Kiểm thử hợp đồng

| Cặp (bên dùng → bên cung cấp) | Kiểu | Điều kiện đạt |
|---|---|---|
| PH-06, PH-08 → PH-07 (`RdmLookupApi`) | Spring Modulith test | Chỉ dùng `rdm::api`, không chạm `internal` |
| Lược đồ EVT-07-01…10 | Apicurio BACKWARD | Tương thích ngược, có `ce_dhtenant`, khóa `{tenant}:{catalogCode}` |
| PH-20 → PH-07 (API-07-073) | Pact HTTP | Seed idempotent theo `Idempotency-Key` |
| PH-07 → PH-14 (API-14-079…083) | Microcks/WireMock giả lập NDXP | Khác biệt, phá vỡ, tự áp dụng đúng BR-07-017 |
| OpenAPI | Spectral + oasdiff | Không thay đổi phá vỡ so với bản đã khóa |

### 7.3. Kịch bản sẵn có

[`05-kiem-thu/test-case/ph07/gherkin/`](../../../datahub-docs/05-kiem-thu/test-case/ph07/gherkin/): 29 tệp TS-07-01…29 và một tệp nghiệm thu tương đương hệ Aita. Tiêu biểu: TS-07-02 (nhóm danh mục, đã viết lại thành chạy được ở lát cắt), TS-07-07 (trình, duyệt, phát hành), TS-07-08 (nhập tệp), TS-07-15 (đồng bộ quốc gia), TS-07-17 (ĐVHC), TS-07-19 (rò rỉ chéo tenant), TS-07-25 (bộ đệm, ảnh chụp, chịu lỗi). Chú ý: tệp nguồn có bước văn xuôi, chưa chạy trực tiếp được (xem SS-07-quyết định ở mục 8).

## 8. Bắt đầu phát triển

PH-07 là phân hệ **đã có lát cắt mã mẫu** F-07-010 (quản lý nhóm danh mục, API-07-007…010); các phân hệ khác bắt chước cấu trúc và quy ước của nó thay vì tự nghĩ lại.

**Nơi nằm.**

| Thành phần | Đường dẫn |
|---|---|
| Hiến chương tác nhân viết mã | `datahub/AGENTS.md` |
| Gói đặc tả máy đọc | `datahub/spec/PH07/` (`goi.yaml`, `tom-tat.md`, `san-sang.md`, `features.json` 53 tính năng, `lat-cat/F-07-010.openapi.yaml`, `gherkin/F-07-010.feature`, `ddl-kiem/`, `tien-do.md`) |
| Backend | `datahub/services/dh-data`, package `vn.datahub.data.{shared,rdm}` |
| Công cụ cổng | `datahub/tools/` (`g1_dac_ta.py`, `cong.sh`, `g5_bao_mat.sh`) |

**Cấu trúc đã dùng trong mã** (`vn.datahub.data.rdm`): `package-info.java` với `@ApplicationModule`; `api/` (`CatalogGroupQueries`, `CatalogGroupView`) cho module khác; `events/` (còn trống, chưa có sự kiện công bố); `internal/` gồm thực thể `CatalogGroup` (kế thừa `TenantScopedEntity`, đổi trạng thái qua phương thức nghiệp vụ), `CatalogGroupService` (mỗi phương thức public là một giao dịch, tenant đặt đầu giao dịch bởi `TenantJpaTransactionManager`), `GroupRules`, `GroupTree`, lệnh `CreateGroupCommand`, `UpdateGroupCommand`, `CatalogGroupRepository`, `Ph07Error`, và `internal/web/` (`CatalogGroupController`, các `*Request`, `GroupPatchParser`). Nhân dùng chung nằm ở `shared.{security,web,persistence,audit}`: `TenantContext`, `ETags`, `ProblemWriter`, `IdempotencyStore`, `AuditRecorder`, `UuidV7`. Ba bài học của mẫu: tenant lấy từ JWT đã xác minh, đặt biến phiên `app.tenant_id` ở đầu mỗi giao dịch, RLS lọc theo đó; mọi lệnh ghi thành công để lại đúng một dòng outbox kiểm toán trong cùng giao dịch; kiểm thử rò rỉ chéo tenant là bắt buộc (SS-07-07).

**Kiểm thử mẫu.** Đơn vị (`GroupRulesTest`, `GroupTreeTest`, `ETagsTest`), tích hợp với Testcontainers PostgreSQL 18 (`GroupApiIT`, `RlsIT`, `CrossTenantLeakIT`), Cucumber tiếng Việt (`GroupSteps`, 14 kịch bản), ArchUnit (`ArchitectureTest`: biên module, thực thể và repository ở `internal`, không native query, mọi controller có phân quyền), Playwright E2E cho `/du-lieu/danh-muc`. Số liệu báo cáo ở `tien-do.md`: 47 đơn vị, 40 tích hợp, JaCoCo dòng `rdm` 97,6%.

**Quyết định áp dụng cho cả hệ** (SS-07-xx ở `san-sang.md`, thắng tài liệu khác tới đợt đồng bộ cuối): SS-07-04 (lỗi vòng, độ sâu, trùng mã nhóm cùng ERR-07-039 với `errors[].code`), SS-07-06 (lỗi kiểm tra trường 422 ERR-07-009 kể cả thân sai kiểu), SS-07-07 (không dựa vào lỗi CSDL khi quên tenant), SS-07-08 (kiểm toán ghi vào outbox), SS-07-13 (trường lạ 422 `UNKNOWN_FIELD`).

**Mở rộng cho phần còn lại của PH-07.** SDD §3.1 đặt cây đích với các gói `catalog`, `version`, `item`, `attribute`, `importexport`, `query`, `distribution`, `sync`, `mapping`, `adminunit`, `migration` dưới `internal/`; lát cắt hiện để phẳng trong `internal/`, tách gói khi thêm tính năng. Lộ trình SDD §13.1: W3 khung, soạn, duyệt, phát hành, tra cứu cơ bản (FR-07-001…019, 026, 027); W4 bộ đệm, ảnh chụp, nhập xuất, DSL, sự kiện; W5 đồng bộ, ĐVHC, ánh xạ, HYBRID, quyền khai thác, seed; W6 di trú Aita, kiểm toán, tham số.

ADR liên quan: ADR-001, 003, 004, 006, 008, 013 (nền); ADR-050 (jsonb thuộc tính động), 051 (phiên bản ảnh chụp bất biến), 052 (COMMON và HYBRID), 053 (bộ đệm hai tầng), 054 (DSL), 055 (ĐVHC kế thừa), 056 (nhập tệp hai pha), 057 (đồng bộ qua PH-14), 058 (máy trạng thái duyệt nội bộ).

Task đầu tiên (D04-03): TK-SPEC-07-001 (gói đặc tả), TK-SPEC-07-002 (khóa hợp đồng), TK-SPEC-07-003 (DDL và Liquibase), TK-DB-07-001 (khung schema, RLS phiên), TK-DB-07-002 (bảng `catalog_group`, `catalog`, `catalog_version`, `attribute_def`, `catalog_item`), TK-SEC-07-001 (chính sách PERM-07-*). Lane khác theo [danh sách task](../../../datahub-docs/04-lap-trinh/D04-03-01-danh-sach-task.md) (`grep "TK-BE-07-"`). Cổng: G1 đặc tả, G2 đến G4 (`mvn verify`, `npm run check`, E2E), G5 bảo mật (`datahub/tools/cong.sh PH07`); cổng CI-1…9 của D04-02 áp dụng khi lên CI.

## 9. Giả định và điểm cần đồng bộ

- Giả định wiki: cột "Bên nghe" mục 4.3 và chính sách phản ứng mục 4.4 tổng hợp từ SDD §2.3 và các phân hệ nhắc EVT-07-xx; AsyncAPI chỉ ghi chủ đề, không ghi bên nghe.
- Lệch: SDD §3.6 (bảng bất biến) gán BR-07-002 cho mã cha và BR-07-003, 004 cho lược đồ, trong khi FRS định nghĩa BR-07-002 là mã bản ghi duy nhất, BR-07-003 là không xóa bản ghi đã phát hành, BR-07-004 là `DEPRECATED` vẫn tra cứu, BR-07-014 là phân cấp, BR-07-013 là lược đồ. Trang này theo FRS.
- Lệch: SDD §3.1 đặt mã ở `apps/data/src/main/java` và dùng chữ `vn.lgsp` ở §13.1 cho mã W2; lát cắt thực tế ở `datahub/services/dh-data` với package `vn.datahub.data`.
- Lệch: đường dẫn sự kiện `WITHDRAW` đã đóng ở Q07-34 (25/11/2026) dùng API-07-017 với `action = WITHDRAW` và API-07-018 với `action = UNAPPROVE`, không thêm API; tài liệu cũ hơn có thể còn ghi `withdraw: true`.
- Lệch: FRS ghi xóa mềm nhóm danh mục, DDL không có `deleted_at`; quyết định SS-07-05 xóa hẳn, câu hỏi mở SS-07-Q3.
- Lệch: OpenAPI đề xuất `PERM-07-configure` chưa có ở D02-08; theo SS-07-03 dùng `PERM-07-create` và `PERM-07-update`.
- Chưa chốt: Q07-33 (phiên bản 1 của danh mục không bắt buộc duyệt có phải duyệt hay không; tạm coi thay đổi 100%), Q07-37 (tên claim `member_system_id`), FR-07-039 (đề xuất bổ sung lên NDXP) để sau W6.
