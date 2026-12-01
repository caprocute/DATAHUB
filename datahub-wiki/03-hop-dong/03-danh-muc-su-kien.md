# Danh mục sự kiện (AsyncAPI)

> Trang **sinh tự động** bằng `datahub-wiki/tools/sinh_wiki.py` từ hợp đồng trong `datahub-docs/03-thiet-ke/api/`. Không sửa tay; sửa hợp đồng gốc rồi chạy lại script.

Toàn hệ có **419 kênh** sự kiện. Cột "Bên nghe khai báo" lấy từ bảng sự kiện của D03-04 phân hệ phát; cột "Bên nhắc tới" là phân hệ có tài liệu nhắc mã sự kiện đó (dấu hiệu phụ thuộc, cần đối chiếu trước khi viết consumer). Quy ước topic, CloudEvents, outbox, tương thích ở [Nguyên tắc hợp đồng](01-nguyen-tac.md#3-hợp-đồng-sự-kiện).

## PH-01 · Kết nạp HTTT

Tệp: [asyncapi-onboarding.yaml](../../datahub-docs/03-thiet-ke/api/ph01/asyncapi-onboarding.yaml) (AsyncAPI 3.0.0).

| Mã | Topic | Tóm tắt | Bên nghe khai báo | Bên nhắc tới |
|---|---|---|---|---|
| EVT-01-01 | `{tenant}.connect.system.submitted.v1` | Hồ sơ được nộp hoặc nộp lại (FR-01-012). | PH-13, PH-18 | PH-18 |
| EVT-01-02 | `{tenant}.connect.review.decided.v1` | Bước thẩm định hoàn tất, phân công, tham vấn, trả bổ sung, phê duyệt hoặc từ chối (FR-01-013…018). | PH-13, PH-18 | PH-18 |
| EVT-01-03 | `{tenant}.connect.system.state-changed.v1` | Mọi chuyển trạng thái HTTT; ảnh chụp đối chiếu hằng giờ có `snapshot = true` (FR-01-037). Có hiệu lự | PH-02, PH-03, PH-04, PH-05, PH-10, PH-13 | PH-02, PH-04, PH-05, PH-10, PH-13, PH-15, PH-16 |
| EVT-01-04 | `{tenant}.connect.system.updated.v1` | Đổi thuộc tính: cấp độ ATTT, địa chỉ, IP, chủ quản, vai trò (FR-01-034). | PH-03, PH-04, PH-05, PH-10 | PH-04, PH-05, PH-10 |
| EVT-01-05 | `{tenant}.connect.credential.issued.v1` | Cấp định danh SANDBOX, PRODUCTION (FR-01-020, 024). Không có `secret_ref`, không có bí mật. | PH-03, PH-10, PH-13 | PH-18 |
| EVT-01-06 | `{tenant}.connect.credential.rotated.v1` | Bắt đầu, kết thúc xoay vòng; đăng ký khóa mới (FR-01-021, 025). | PH-03, PH-10 | — |
| EVT-01-07 | `{tenant}.connect.credential.revoked.v1` | Thu hồi, hết hạn, tự vô hiệu (FR-01-026, 027, 029, 036). `reversible` cho biết có bật lại được không | PH-03, PH-10, PH-13 | — |
| EVT-01-08 | `{tenant}.connect.credential.expiring.v1` | Còn 30, 14, 7 ngày tới hạn (FR-01-027). | PH-13, PH-18 | PH-18 |
| EVT-01-09 | `{tenant}.connect.handover.opened.v1` | Đầu mối mở liên kết bàn giao thành công (FR-01-022). | PH-13 | — |
| EVT-01-10 | `{tenant}.connect.handover.security-alert.v1` | Sai người mở liên kết, mở sai nhiều lần, liên kết bị khóa (FR-01-022). | PH-13 | — |
| EVT-01-11 | `{tenant}.connect.scope-ceiling.changed.v1` | Trần phạm vi tạo, mở rộng, thu hẹp, tạm ngừng, thu hồi (FR-01-018, 031, 035, 042, 043). PH-02 hủy đă | PH-02, PH-13 | PH-02, PH-04 |
| EVT-01-12 | `{tenant}.connect.access-review.completed.v1` | Kỳ rà soát quyền đóng (FR-01-042). | PH-13, PH-18 | PH-18 |
| EVT-01-13 | `{tenant}.connect.contact.changed.v1` | Thêm, sửa, thay thế, vô hiệu đầu mối. **Không kèm dữ liệu liên hệ cá nhân**, chỉ mã HTTT, loại, mã đ | PH-13, PH-18 | PH-18 |
| EVT-01-14 | `{tenant}.connect.directory.gap-detected.v1` | Phát hiện tổ chức thiếu đầu mối kỹ thuật (FR-01-046). | PH-13, PH-18 | PH-18 |
| EVT-01-15 | `{tenant}.connect.emergency-action.recorded.v1` | Thao tác khẩn của SO, xác nhận, quá hạn xác nhận (FR-01-032). Sự kiện an ninh. | PH-13 | PH-13 |

: Kênh sự kiện của PH-01

## PH-02 · Danh mục dịch vụ

Tệp: [asyncapi-catalog.yaml](../../datahub-docs/03-thiet-ke/api/ph02/asyncapi-catalog.yaml) (AsyncAPI 3.0.0).

| Mã | Topic | Tóm tắt | Bên nghe khai báo | Bên nhắc tới |
|---|---|---|---|---|
| EVT-02-01 | `{tenant}.catalog.api.registered.v1` | API được đăng ký. | — | PH-15 |
| EVT-02-02 | `{tenant}.catalog.api.updated.v1` | Đổi thông tin, phân loại, mức hiển thị, chủ quản, backend, SLA (kèm `changedFields`). | — | PH-15 |
| EVT-02-03 | `{tenant}.catalog.api.deleted.v1` | API bị xóa mềm. | — | PH-15 |
| EVT-02-04 | `{tenant}.catalog.version.submitted.v1` | Phiên bản gửi duyệt công bố. | — | PH-18 |
| EVT-02-05 | `{tenant}.catalog.version.published.v1` | Phiên bản sang `PUBLISHED` (gateway đã xác nhận nạp). | — | PH-15, PH-16 |
| EVT-02-06 | `{tenant}.catalog.version.state-changed.v1` | Tạm ngừng, tiếp tục, ngừng khuyến nghị, ngừng hẳn (kể cả phiên bản cũ bị thay thế). | — | PH-15, PH-16, PH-18 |
| EVT-02-07 | `{tenant}.catalog.version.spec-source-changed.v1` | Đặc tả nguồn URL thay đổi (PH-18 nhắc chủ dịch vụ). | — | PH-18 |
| EVT-02-08 | `{tenant}.catalog.plan.state-changed.v1` | Gói đổi trạng thái hoặc khai báo. | — | PH-15 |
| EVT-02-09 | `{tenant}.catalog.subscription.requested.v1` | Đăng ký sử dụng chờ duyệt. | — | PH-15, PH-18 |
| EVT-02-10 | `{tenant}.catalog.subscription.activated.v1` | Đăng ký được cấp phạm vi (consumer hợp lệ ở gateway). | — | PH-15 |
| EVT-02-11 | `{tenant}.catalog.subscription.state-changed.v1` | Từ chối, tạm ngừng, thu hồi, hủy, hết hạn. | — | PH-15 |
| EVT-02-12 | `{tenant}.catalog.change.notice-issued.v1` | Thông báo thay đổi đã phát cho bên khai thác. | — | PH-15, PH-18 |
| EVT-02-13 | `{tenant}.catalog.sla.period-closed.v1` | Chốt kỳ tuân thủ SLA (hằng tháng). | — | PH-16 |
| EVT-02-14 | `{tenant}.catalog.national-sync.state-changed.v1` | Trạng thái đồng bộ danh mục quốc gia đổi. | — | — |
| EVT-02-15 | `{tenant}.catalog.gateway.drift-detected.v1` | Phát hiện cấu hình gateway lệch với dữ liệu công bố. | — | PH-18 |
| EVT-02-16 | `{tenant}.catalog.review.overdue.v1` | Yêu cầu duyệt quá hạn (PH-18 nhắc và leo thang). | — | PH-18 |
| EVT-04-02 | `{tenant}.integration.flow.updated.v1` | Đồng bộ nhãn, chủ quản của luồng REST. | — | — |
| EVT-04-04 | `{tenant}.integration.version.approved.v1` | Phiên bản luồng đã duyệt; cập nhật khung route và đặc tả sinh từ luồng. | PH-18 | PH-18 |
| EVT-04-07 | `{tenant}.integration.deployment.status-changed.v1` | Bật, tắt luồng; PH-02 cập nhật `flowSyncStatus` và cảnh báo API công bố sinh từ luồng đã tắt. | PH-13, PH-18 | PH-16, PH-18 |
| EVT-10-01 | `{tenant}.event.topic.activated.v1` | Topic `ACTIVE`; PH-02 cập nhật bản sao `topic_replica` cho dịch vụ sự kiện. | PH-04, PH-05, PH-13, PH-16 | PH-15, PH-16 |
| EVT-10-03 | `{tenant}.event.topic.deprecated.v1` | Topic `DEPRECATED` kèm kế nhiệm, `sunsetAt`. | PH-04, PH-18 | PH-18 |
| EVT-10-04 | `{tenant}.event.topic.retired.v1` | Topic `RETIRED`; dịch vụ sự kiện hiện nhãn đã ngừng ở PH-10. | PH-04, PH-05, PH-13, PH-16 | PH-16 |

: Kênh sự kiện của PH-02

## PH-03 · Cổng API

Tệp: [asyncapi-gateway.yaml](../../datahub-docs/03-thiet-ke/api/ph03/asyncapi-gateway.yaml) (AsyncAPI 3.0.0).

| Mã | Topic | Tóm tắt | Bên nghe khai báo | Bên nhắc tới |
|---|---|---|---|---|
| EVT-03-01 | `{tenant}.gateway.snapshot.published.v1` | Ảnh chụp cấu hình được phát (FR-03-042). | PH-02, PH-13 | PH-02, PH-13, PH-18 |
| EVT-03-02 | `{tenant}.gateway.snapshot.rolled-back.v1` | Quay lui cấu hình bằng ảnh chụp mới (FR-03-044). | PH-02, PH-13 | — |
| EVT-03-03 | `{tenant}.gateway.route.state-changed.v1` | Route dừng, mở, tạm ngừng, SUNSET, RETIRED hoặc đổi cửa vào (FR-03-035, 036, 038, 047). | PH-02, PH-13, PH-15 | PH-02 |
| EVT-03-04 | `{tenant}.gateway.consumer.state-changed.v1` | Consumer tạo, đổi, tạm ngừng, gỡ (FR-03-046, 047). | PH-01, PH-13 | — |
| EVT-03-05 | `{tenant}.gateway.waf-exception.changed.v1` | Ngoại lệ WAF được đề nghị, duyệt, từ chối, thu hồi, hết hạn (FR-03-007). | PH-13 | — |
| EVT-03-06 | `{tenant}.gateway.waf-exception.expiring.v1` | Ngoại lệ WAF còn 7 ngày hết hạn (FR-03-007). | — | — |
| EVT-03-07 | `{tenant}.gateway.quota.threshold-reached.v1` | HTTT đạt 80% hoặc 100% hạn ngạch; tenant sắp chạm hạn mức (FR-03-022, 023). | PH-02 | PH-02 |
| EVT-03-08 | `{tenant}.gateway.certificate.expiring.v1` | Chứng thư biên còn dưới 30 ngày (FR-03-049). | PH-13 | — |
| EVT-03-09 | `{tenant}.gateway.security.alert-raised.v1` | Sự kiện an ninh, vận hành của gateway (FR-03-004, 005, 006, 013, 014, 026, 027, 031, 047, 053, 054). | PH-13 | — |
| EVT-03-10 | `{tenant}.gateway.tenant-redirect.changed.v1` | Chuyển tiếp tenant sáp nhập bắt đầu, kết thúc (FR-03-037). | PH-13, PH-20 | PH-20 |
| EVT-03-11 | `{tenant}.gateway.limit.changed.v1` | Hạn mức toàn tenant, ghi đè hạn mức hoặc tham số hạn mức đổi (FR-03-023, 024, 056). | PH-13, PH-20 | PH-20 |
| EVT-03-12 | `{tenant}.gateway.snapshot.rejected.v1` | Ảnh chụp bị từ chối khi kiểm tra hợp lệ, kèm danh sách lỗi (FR-03-040). | PH-02 | PH-02 |

: Kênh sự kiện của PH-03

## PH-04 · Lõi tích hợp và trình thiết kế luồng

Tệp: [asyncapi-integration.yaml](../../datahub-docs/03-thiet-ke/api/ph04/asyncapi-integration.yaml) (AsyncAPI 3.0.0).

| Mã | Topic | Tóm tắt | Bên nghe khai báo | Bên nhắc tới |
|---|---|---|---|---|
| EVT-04-01 | `{tenant}.integration.flow.created.v1` | Tạo luồng (FR-04-003, FR-04-005). | PH-13, PH-18 | PH-16, PH-18 |
| EVT-04-02 | `{tenant}.integration.flow.updated.v1` | Sửa thông tin luồng (FR-04-004). | PH-02 | PH-02 |
| EVT-04-03 | `{tenant}.integration.version.submitted.v1` | Gửi duyệt (FR-04-040). | PH-18 | PH-18 |
| EVT-04-04 | `{tenant}.integration.version.approved.v1` | Duyệt (FR-04-041). | PH-02, PH-18 | PH-02, PH-18 |
| EVT-04-05 | `{tenant}.integration.version.changes-requested.v1` | Yêu cầu sửa (FR-04-041). | PH-18 | PH-18 |
| EVT-04-06 | `{tenant}.integration.deployment.requested.v1` | Yêu cầu phát hành, nâng, quay lui, gỡ (FR-04-042, 044, 045, 006). | PH-13 | — |
| EVT-04-07 | `{tenant}.integration.deployment.status-changed.v1` | Trạng thái triển khai đổi. | PH-02, PH-13, PH-18 | PH-02, PH-16, PH-18 |
| EVT-04-08 | `{tenant}.integration.flow.runtime-state-changed.v1` | Tạm dừng, tiếp tục, dừng khẩn đã được xác nhận (FR-04-050). | PH-02, PH-13 | — |
| EVT-04-09 | `{tenant}.integration.flow.retired.v1` | Luồng đã gỡ (FR-04-006). | PH-02, PH-10 | PH-10, PH-16 |
| EVT-04-10 | `{tenant}.integration.testrun.completed.v1` | Lần chạy thử kết thúc (FR-04-030). | PH-18 | PH-18 |
| EVT-04-11 | `dh.integration.runtime.command.v1` | Lệnh điều khiển runtime có ký (ADR-065). Không qua outbox: dh-integration ghi trực tiếp sau khi lưu  | — | — |
| EVT-04-12 | `dh.integration.runtime.heartbeat.v1` | Nhịp tim mỗi 30 giây của bản sao runtime. | — | — |
| EVT-04-13 | `dh.integration.runtime.command-ack.v1` | Xác nhận lệnh của từng bản sao. | — | — |
| EVT-04-14 | `{tenant}.audit.connection-log.v1` | Nhật ký kết nối từ chặng audit (BR-04-002). Chủ quản topic: PH-13; giữ online 12 tháng, WORM 5 năm ở | PH-13 | PH-05 |

: Kênh sự kiện của PH-04

## PH-05 · Bộ điều hợp

Tệp: [asyncapi-adapter.yaml](../../datahub-docs/03-thiet-ke/api/ph05/asyncapi-adapter.yaml) (AsyncAPI 3.0.0).

| Mã | Topic | Tóm tắt | Bên nghe khai báo | Bên nhắc tới |
|---|---|---|---|---|
| EVT-05-01 | `{tenant}.adapter.connection.enabled.v1` | Giá trị môi trường được bật (FR-05-007). | — | — |
| EVT-05-02 | `{tenant}.adapter.connection.changed.v1` | Tham số không bí mật đổi ở giá trị đang bật (FR-05-006). | — | — |
| EVT-05-03 | `{tenant}.adapter.connection.secret-rotated.v1` | Bí mật mới có hiệu lực, hoặc kết thúc chuyển tiếp (FR-05-012). Không mang giá trị bí mật. | — | — |
| EVT-05-04 | `{tenant}.adapter.connection.state-changed.v1` | Tạm ngừng, tiếp tục, ngừng dùng kết nối; tắt môi trường (FR-05-007, 008). | — | — |
| EVT-05-05 | `{tenant}.adapter.connection.grant-changed.v1` | Cấp, thu hồi, hết hạn cấp kết nối (FR-05-009). | — | — |
| EVT-05-06 | `{tenant}.adapter.health.changed.v1` | Mức sức khỏe đổi sau chống dao động (FR-05-021). | — | PH-13 |
| EVT-05-07 | `{tenant}.adapter.adapter.version-approved.v1` | Phiên bản bộ điều hợp được duyệt, kèm Kamelet sinh (FR-05-044, 047). | — | — |
| EVT-05-08 | `{tenant}.adapter.adapter.state-changed.v1` | Tạm dừng, tiếp tục, ngừng dùng bộ điều hợp. | — | PH-16 |
| EVT-05-09 | `{tenant}.adapter.kamelet.published.v1` | Kamelet được duyệt. Kamelet dùng chung phát ở `common.adapter.kamelet.published.v1` (tenant = `commo | — | — |
| EVT-05-10 | `{tenant}.adapter.kamelet.lifecycle-changed.v1` | Ngừng khuyến nghị, thu hồi Kamelet (FR-05-058). | — | — |
| EVT-05-11 | `{tenant}.adapter.cdc.schema-changed.v1` | Phát hiện thay đổi lược đồ nguồn (FR-05-051). | — | PH-10 |
| EVT-05-12 | `{tenant}.adapter.cdc.state-changed.v1` | Trạng thái CDC đổi (FR-05-050). | — | — |
| EVT-05-13 | `{tenant}.cdc.{adapterCode}.{schema}.{table}.v1` | Bản ghi thay đổi Debezium (khung chuẩn, Avro qua Apicurio; lược đồ JSON tương đương ở đây). Topic do | — | — |
| EVT-05-14 | `{tenant}.adapter.db.access-recorded.v1` | Mỗi câu lệnh CSDL của luồng (FR-05-027). Không có câu lệnh đầy đủ, chỉ băm. | — | — |
| EVT-05-15 | `{tenant}.adapter.flow-account.changed.v1` | Cấp, thu hồi, hết hạn tài khoản CSDL cho luồng (FR-05-024, 028). | — | — |
| — | `{tenant}.adapter.probe.command.v1` | Lệnh kiểm tra, thăm dò gửi `probe-jvm` (SDD §4.4). Không có bí mật; worker tự đọc OpenBao. | — | — |
| — | `{tenant}.adapter.probe.result.v1` | Kết quả từng bước và kết quả cuối. | — | — |

: Kênh sự kiện của PH-05

## PH-06 · Dữ liệu chủ

Tệp: [asyncapi-mdm.yaml](../../datahub-docs/03-thiet-ke/api/ph06/asyncapi-mdm.yaml) (AsyncAPI 3.0.0).

| Mã | Topic | Tóm tắt | Bên nghe khai báo | Bên nhắc tới |
|---|---|---|---|---|
| EVT-06-01 | `{tenant}.mdm.golden.created.v1` | Tạo bản ghi vàng | PH-08 | PH-08 |
| EVT-06-02 | `{tenant}.mdm.golden.updated.v1` | Thuộc tính, liên kết đổi (kể cả đồng bộ, áp lại, sửa tay, hoàn tác) | PH-04, PH-08 | PH-08 |
| EVT-06-03 | `{tenant}.mdm.golden.merged.v1` | Hợp nhất | PH-08 | PH-08 |
| EVT-06-04 | `{tenant}.mdm.golden.split.v1` | Tách | PH-08 | PH-08 |
| EVT-06-05 | `{tenant}.mdm.golden.retired.v1` | Ngừng | — | — |
| EVT-06-06 | `{tenant}.mdm.golden.restored.v1` | Khôi phục từ `RETIRED` | — | — |
| EVT-06-07 | `{tenant}.mdm.candidate.ingested.v1` | Lô ứng viên được nhận (gộp, chỉ số lượng) | PH-08, PH-13 | — |
| EVT-06-08 | `{tenant}.mdm.steward.item-created.v1` | Mục hàng đợi mới | PH-13 | — |
| EVT-06-09 | `{tenant}.mdm.job.finished.v1` | Job kết thúc ở trạng thái cuối | PH-13, PH-18 | PH-18 |
| EVT-06-10 | `{tenant}.mdm.model.activated.v1` | Phiên bản mô hình domain `ACTIVE` | PH-04, PH-08 | PH-08 |
| EVT-06-11 | `{tenant}.mdm.ruleset.activated.v1` | Bộ quy tắc `ACTIVE` | PH-13 | — |
| EVT-06-12 | `{tenant}.mdm.national-sync.discrepancy-detected.v1` | Lượt đối chiếu có lệch mới | PH-13 | — |
| EVT-06-13 | `{tenant}.mdm.national-sync.paused.v1` | Đồng bộ tạm dừng hoặc tiếp tục | PH-13, PH-14 | — |
| EVT-06-14 | `{tenant}.mdm.xref.changed.v1` | Liên kết chéo được gỡ, chuyển | — | — |
| EVT-06-15 | `{tenant}.mdm.source-correction.requested.v1` | Yêu cầu sửa tại nguồn | PH-09 | — |

: Kênh sự kiện của PH-06

## PH-07 · Danh mục dùng chung

Tệp: [asyncapi-rdm.yaml](../../datahub-docs/03-thiet-ke/api/ph07/asyncapi-rdm.yaml) (AsyncAPI 3.0.0).

| Mã | Topic | Tóm tắt | Bên nghe khai báo | Bên nhắc tới |
|---|---|---|---|---|
| EVT-07-01 | `{tenant}.rdm.catalog.created.v1` | Phát khi: FR-07-003, FR-07-022, FR-07-038. | — | — |
| EVT-07-02 | `{tenant}.rdm.catalog.updated.v1` | Phát khi: FR-07-004, FR-07-008. | — | — |
| EVT-07-03 | `{tenant}.rdm.catalog.retired.v1` | Phát khi: FR-07-009. | — | PH-08 |
| EVT-07-04 | `{tenant}.rdm.catalog.submitted.v1` | Phát khi: FR-07-015. | — | — |
| EVT-07-05 | `{tenant}.rdm.catalog.published.v1` | Phát khi: FR-07-016, FR-07-037, FR-07-049. | — | PH-08, PH-16 |
| EVT-07-06 | `{tenant}.rdm.catalog.rejected.v1` | Phát khi: FR-07-015. | — | — |
| EVT-07-07 | `{tenant}.rdm.import.completed.v1` | Phát khi: FR-07-021, FR-07-022. | — | — |
| EVT-07-08 | `{tenant}.rdm.export.completed.v1` | Phát khi: FR-07-024. | — | — |
| EVT-07-09 | `{tenant}.rdm.sync.completed.v1` | Phát khi: FR-07-036, FR-07-037. | — | PH-16 |
| EVT-07-10 | `common.rdm.adminunit.reorganized.v1` | Phát khi: FR-07-016 (danh mục DVHC), FR-07-045. | — | PH-08, PH-20 |

: Kênh sự kiện của PH-07

## PH-08 · Chất lượng dữ liệu

Tệp: [asyncapi-dq.yaml](../../datahub-docs/03-thiet-ke/api/ph08/asyncapi-dq.yaml) (AsyncAPI 3.0.0).

| Mã | Topic | Tóm tắt | Bên nghe khai báo | Bên nhắc tới |
|---|---|---|---|---|
| EVT-08-01 | `{tenant}.dq.ruleset.activated.v1` | Phiên bản bộ quy tắc `ACTIVE` | PH-13 | — |
| EVT-08-02 | `{tenant}.dq.scan.completed.v1` | Lần đo `SUCCEEDED` hoặc `PARTIAL` (kèm `flags`, `score`, `verdict`) | PH-13, PH-18 | PH-13, PH-18 |
| EVT-08-03 | `{tenant}.dq.scan.failed.v1` | Lần đo `FAILED` | PH-13, PH-18 | PH-18 |
| EVT-08-04 | `{tenant}.dq.score.degraded.v1` | Điểm giảm ≥ `08.trend.degraded-alert` | PH-13 | — |
| EVT-08-05 | `{tenant}.dq.score.threshold-breached.v1` | Kết luận chuyển sang `FAIL` hoặc xuống dưới ngưỡng cảnh báo | PH-13, PH-16 | — |
| EVT-08-06 | `{tenant}.dq.finding.opened.v1` | Lần đo có lỗi mới (gộp theo lần đo: số lỗi mới theo mức, quy tắc) | PH-13 | — |
| EVT-08-07 | `{tenant}.dq.issue.created.v1` | Mở phiếu | PH-13 | — |
| EVT-08-08 | `{tenant}.dq.issue.status-changed.v1` | Phiếu đổi trạng thái, quá hạn, leo thang | PH-13 | — |
| EVT-08-09 | `{tenant}.dq.issue.verified.v1` | Phiếu `VERIFIED` | PH-13, PH-16 | — |
| EVT-08-10 | `{tenant}.dq.waiver.approved.v1` | Ngoại lệ `ACTIVE` | PH-13 | — |
| EVT-08-11 | `{tenant}.dq.report.published.v1` | Báo cáo `PUBLISHED` hoặc `WITHDRAWN` | PH-13, PH-16 | — |
| EVT-08-12 | `{tenant}.dq.alert.fired.v1` | Cảnh báo `FIRING` hoặc `RESOLVED` | PH-13 | — |
| EVT-08-13 | `{tenant}.dq.check.failed.v1` | Phút có kết luận `FAIL` trực tuyến (gộp theo phút, đối tượng, bên gọi) | PH-04, PH-13 | — |
| EVT-08-14 | `{tenant}.dq.kpi.published.v1` | Ảnh chụp đầy đủ mới, báo cáo công bố, chỉ số phiếu hằng ngày | PH-16 | PH-16 |
| EVT-06-01 | `{tenant}.mdm.golden.created.v1` | Gom `goldenId` cho lần đo tăng dần | — | — |
| EVT-06-02 | `{tenant}.mdm.golden.updated.v1` | Như trên | PH-04 | — |
| EVT-06-03 | `{tenant}.mdm.golden.merged.v1` | Như trên; lỗi của bản bị hợp nhất chuyển `RESOLVED` lý do `RECORD_REMOVED` | — | — |
| EVT-06-04 | `{tenant}.mdm.golden.split.v1` | Gom cả hai `goldenId` | — | — |
| EVT-06-10 | `{tenant}.mdm.model.activated.v1` | So lược đồ đối tượng `MDM_DOMAIN` | PH-04 | — |
| EVT-07-03 | `{tenant}.rdm.catalog.retired.v1` | Cảnh báo quy tắc `IN_RDM` trỏ danh mục ngừng | — | — |
| EVT-07-05 | `{tenant}.rdm.catalog.published.v1` | Đo tăng dần đối tượng có quy tắc trỏ danh mục và đối tượng `RDM_CATALOG` | — | PH-16 |
| EVT-07-10 | `common.rdm.adminunit.reorganized.v1` | Đo tăng dần mọi đối tượng có quy tắc `IN_RDM` với `DVHC` | — | PH-20 |

: Kênh sự kiện của PH-08

## PH-09 · Quyền riêng tư

Tệp: [asyncapi-privacy.yaml](../../datahub-docs/03-thiet-ke/api/ph09/asyncapi-privacy.yaml) (AsyncAPI 3.0.0).

| Mã | Topic | Tóm tắt | Bên nghe khai báo | Bên nhắc tới |
|---|---|---|---|---|
| EVT-09-01 | `{tenant}.privacy.classification.changed.v1` | Bên tiêu thụ: PH-02, PH-04, PH-06, PH-08, PH-13, PH-17. | PH-02, PH-04, PH-06, PH-08, PH-13, PH-17 | PH-08, PH-17 |
| EVT-09-02 | `{tenant}.privacy.classification.scan-finished.v1` | Bên tiêu thụ: PH-13, UI-09-04. | PH-13 | — |
| EVT-09-03 | `{tenant}.privacy.contract-level.changed.v1` | Bên tiêu thụ: PH-02, PH-03, PH-04, PH-10, PH-17. | PH-02, PH-03, PH-04, PH-10, PH-17 | PH-17 |
| EVT-09-04 | `{tenant}.privacy.activity.activated.v1` | Bên tiêu thụ: PH-13. | PH-13 | — |
| EVT-09-05 | `{tenant}.privacy.purpose-request.submitted.v1` | Bên tiêu thụ: PH-11 hoặc Việc của tôi, chủ quản dữ liệu. | PH-11 | — |
| EVT-09-06 | `{tenant}.privacy.purpose-grant.approved.v1` | Bên tiêu thụ: PH-02, PH-03, PH-12, HTTT yêu cầu. | PH-02, PH-03, PH-12 | — |
| EVT-09-07 | `{tenant}.privacy.purpose-grant.suspended.v1` | Bên tiêu thụ: PH-02, PH-03, PH-12. | PH-02, PH-03, PH-12 | PH-04, PH-14, PH-19 |
| EVT-09-08 | `{tenant}.privacy.purpose-grant.revoked.v1` | Bên tiêu thụ: PH-02, PH-03, PH-04, PH-12, PH-14. | PH-02, PH-03, PH-04, PH-12, PH-14 | PH-04 |
| EVT-09-09 | `{tenant}.privacy.purpose-grant.expired.v1` | Bên tiêu thụ: PH-02, PH-03, PH-12. | PH-02, PH-03, PH-12 | — |
| EVT-09-10 | `{tenant}.privacy.purpose-grant.expiring.v1` | Bên tiêu thụ: Thông báo cho HTTT và chủ quản. | — | — |
| EVT-09-11 | `{tenant}.privacy.bundle.published.v1` | Bên tiêu thụ: PH-12 (OPA), PH-03, PH-13. | PH-03, PH-12, PH-13 | — |
| EVT-09-12 | `{tenant}.privacy.mask-policy.activated.v1` | Bên tiêu thụ: PH-03, PH-04, PH-06, PH-14, PH-19. | PH-03, PH-04, PH-06, PH-14, PH-19 | PH-04 |
| EVT-09-13 | `{tenant}.privacy.usage.anomaly-detected.v1` | Bên tiêu thụ: PH-13, PH-18, SO. | PH-13, PH-18 | PH-18 |
| EVT-09-14 | `{tenant}.privacy.secret-label.blocked.v1` | Bên tiêu thụ: PH-13, PH-18, SO. | PH-13, PH-18 | PH-18 |
| EVT-09-15 | `{tenant}.privacy.reveal.granted.v1` | Bên tiêu thụ: PH-13, SO. | PH-13 | — |
| EVT-09-16 | `{tenant}.privacy.pseudonym-key.state-changed.v1` | Bên tiêu thụ: PH-13, PH-18. | PH-13, PH-18 | PH-18 |
| EVT-09-17 | `{tenant}.privacy.reidentification.executed.v1` | Bên tiêu thụ: PH-13, SO. | PH-13 | — |
| EVT-09-18 | `{tenant}.privacy.dataset.status-changed.v1` | Bên tiêu thụ: PH-17, PH-13. | PH-13, PH-17 | PH-17 |
| EVT-09-19 | `{tenant}.privacy.retention.task-finished.v1` | Bên tiêu thụ: PH-13, PH-18. | PH-13, PH-18 | PH-18 |
| EVT-09-20 | `{tenant}.privacy.legal-hold.changed.v1` | Bên tiêu thụ: PH-06, PH-13, PH-19. | PH-06, PH-13, PH-19 | — |
| EVT-09-21 | `{tenant}.privacy.crypto-shred.completed.v1` | Bên tiêu thụ: PH-20, PH-13. | PH-13, PH-20 | PH-20 |
| EVT-09-22 | `{tenant}.privacy.dsr.received.v1` | Bên tiêu thụ: PH-06, PH-19 (tác vụ), PH-13. | PH-06, PH-13, PH-19 | — |
| EVT-09-23 | `{tenant}.privacy.dsr.due-soon.v1` | Bên tiêu thụ: SO, Việc của tôi. | — | — |
| EVT-09-24 | `{tenant}.privacy.dsr.overdue.v1` | Bên tiêu thụ: SO, PH-13. | PH-13 | — |
| EVT-09-25 | `{tenant}.privacy.dsr.closed.v1` | Bên tiêu thụ: PH-06, PH-13. | PH-06, PH-13 | — |
| EVT-09-26 | `{tenant}.privacy.dsr.restriction-changed.v1` | Bên tiêu thụ: PH-06, PH-19, PH-14. | PH-06, PH-14, PH-19 | — |
| EVT-09-27 | `{tenant}.privacy.consent.given.v1` | Bên tiêu thụ: HTTT có tiện ích liên quan. | — | — |
| EVT-09-28 | `{tenant}.privacy.consent.withdrawn.v1` | Bên tiêu thụ: HTTT có tiện ích liên quan, PH-13. | PH-13 | — |
| EVT-09-29 | `{tenant}.privacy.dpia.review-due.v1` | Bên tiêu thụ: SO, Việc của tôi. | — | — |
| EVT-09-30 | `{tenant}.privacy.breach.recorded.v1` | Bên tiêu thụ: SO, PH-13, PH-18. | PH-13, PH-18 | PH-18 |
| EVT-09-31 | `{tenant}.privacy.breach.deadline-near.v1` | Bên tiêu thụ: SO, TA, PH-18. | PH-18 | PH-18 |
| EVT-09-32 | `{tenant}.privacy.breach.notified.v1` | Bên tiêu thụ: PH-13. | PH-13 | — |
| — | `{tenant}.privacy.audit.recorded.v1` | Bên tiêu thụ: PH-13. | — | — |

: Kênh sự kiện của PH-09

## PH-10 · Sự kiện

Tệp: [asyncapi-event.yaml](../../datahub-docs/03-thiet-ke/api/ph10/asyncapi-event.yaml) (AsyncAPI 3.0.0).

| Mã | Topic | Tóm tắt | Bên nghe khai báo | Bên nhắc tới |
|---|---|---|---|---|
| EVT-10-01 | `{tenant}.event.topic.activated.v1` | Topic sang `ACTIVE`. | PH-02, PH-04, PH-05, PH-13, PH-16 | PH-02, PH-15, PH-16 |
| EVT-10-02 | `{tenant}.event.topic.changed.v1` | Cấu hình topic, mức tương thích, trạng thái phiên bản lược đồ đổi. | PH-04, PH-13 | — |
| EVT-10-03 | `{tenant}.event.topic.deprecated.v1` | Topic sang `DEPRECATED` (kèm kế nhiệm, `sunsetAt`). | PH-02, PH-04, PH-18 | PH-02, PH-18 |
| EVT-10-04 | `{tenant}.event.topic.retired.v1` | Topic sang `RETIRED`. | PH-02, PH-04, PH-05, PH-13, PH-16 | PH-02, PH-16 |
| EVT-10-05 | `{tenant}.event.schema.version-enabled.v1` | Phiên bản lược đồ `ENABLED`. | PH-04, PH-05, PH-15 | — |
| EVT-10-06 | `{tenant}.event.publication.activated.v1` | Publication `ACTIVE`. | PH-04, PH-13, PH-16 | PH-16 |
| EVT-10-07 | `{tenant}.event.publication.state-changed.v1` | Tạm ngừng, tiếp tục, thu hồi publication. | PH-04, PH-13, PH-18 | PH-18 |
| EVT-10-08 | `{tenant}.event.subscription.activated.v1` | Subscription `ACTIVE`. | PH-04, PH-13 | — |
| EVT-10-09 | `{tenant}.event.subscription.state-changed.v1` | Tạm dừng, tiếp tục, tạm ngừng, thu hồi, đổi tham số có hiệu lực. | PH-04, PH-13, PH-18 | PH-18 |
| EVT-10-10 | `{tenant}.event.subscription.lag-alerted.v1` | `alertState` đổi mức (cả khi về `OK`). | PH-13, PH-18 | PH-18 |
| EVT-10-11 | `{tenant}.event.delivery.dead-lettered.v1` | Có mục DLQ mới (gộp 1 phút theo subscription). | PH-13, PH-18 | PH-18 |
| EVT-10-12 | `{tenant}.event.replay.completed.v1` | Lượt phát lại `COMPLETED`, `FAILED`, `CANCELLED`. | PH-13, PH-18 | PH-18 |
| EVT-10-13 | `{tenant}.event.signing-key.rotated.v1` | Xoay, thu hồi khóa ký. Không mang giá trị khóa. | PH-13 | — |
| EVT-10-14 | `{tenant}.event.compliance.violated.v1` | Vi phạm lược đồ của bên phát Kafka trực tiếp vượt ngưỡng trong 15 phút. | PH-13, PH-18 | PH-18 |
| EVT-10-15 | `{tenant}.event.migration.cut-over.v1` | Ánh xạ di trú chuyển hẳn hoặc quay lui. | PH-13, PH-18 | PH-18 |
| EVT-10-16 | `{tenant}.event.bridge.state-changed.v1` | Cầu nối di trú đổi trạng thái (`RUNNING`, `STOPPED`, `ERROR`, `EXPIRED`, `REJECTED`). | PH-13, PH-18 | PH-18 |
| — | `{tenant}.{domain}.{entity}.{eventName}.v{majorVersion}` | CloudEvents 1.0 nhị phân: thuộc tính ở tiêu đề `ce_*`, giá trị theo lược đồ Apicurio. | — | — |
| — | `{tenant}.{domain}.{entity}.{eventName}.v{majorVersion}.dlq` | Bản tin gốc nguyên vẹn (khóa, tiêu đề `ce_*`, giá trị) kèm tiêu đề `dh_dlq_*` (A.8). | — | — |
| — | `{endpointUrl}` | Thân là CloudEvents JSON có cấu trúc; `data` giải mã từ lược đồ. | — | — |
| — | `{endpointUrl}` | Không có thân. | — | — |

: Kênh sự kiện của PH-10

## PH-11 · Quy trình liên thông

Tệp: [asyncapi-bpm.yaml](../../datahub-docs/03-thiet-ke/api/ph11/asyncapi-bpm.yaml) (AsyncAPI 3.0.0).

| Mã | Topic | Tóm tắt | Bên nghe khai báo | Bên nhắc tới |
|---|---|---|---|---|
| EVT-11-01 | `{tenant}.bpm.model.published.v1` | EVT-11-01: model.published. Trường chính: `processKey`, `version`, `checksum`, `publishedBy`, `appro | PH-10, PH-13 | — |
| EVT-11-02 | `{tenant}.bpm.model.retired.v1` | EVT-11-02: model.retired. Trường chính: `processKey`, `version`, `status` (`DEPRECATED`, `RETIRED`), | PH-13 | — |
| EVT-11-03 | `{tenant}.bpm.instance.started.v1` | EVT-11-03: instance.started. Trường chính: `instanceId`, `processKey`, `version`, `businessKey`, `st | PH-13 | — |
| EVT-11-04 | `{tenant}.bpm.instance.step.completed.v1` | EVT-11-04: instance.step.completed. Trường chính: `instanceId`, `businessKey`, `elementId`, `publicN | — | — |
| EVT-11-05 | `{tenant}.bpm.instance.completed.v1` | EVT-11-05: instance.completed. Trường chính: `instanceId`, `businessKey`, `outcome` (`InstanceOutcom | PH-01, PH-07, PH-19 | PH-01 |
| EVT-11-06 | `{tenant}.bpm.instance.cancelled.v1` | EVT-11-06: instance.cancelled. Trường chính: `instanceId`, `businessKey`, `reason` (mã), `compensate | — | — |
| EVT-11-07 | `{tenant}.bpm.instance.suspended.v1` | EVT-11-07: instance.suspended. Trường chính: `instanceId`, `businessKey`, `state` (`SUSPENDED`, `RES | — | — |
| EVT-11-08 | `{tenant}.bpm.task.created.v1` | EVT-11-08: task.created. Trường chính: `taskId`, `instanceId`, `elementId`, `candidates`, `dueAt` | — | — |
| EVT-11-09 | `{tenant}.bpm.task.assigned.v1` | EVT-11-09: task.assigned. Trường chính: `taskId`, `assignee`, `delegatedFrom`, `via` (`CLAIM`, `TRAN | — | — |
| EVT-11-10 | `{tenant}.bpm.task.completed.v1` | EVT-11-10: task.completed. Trường chính: `taskId`, `decision`, `completedBy`, `dueResult` | PH-13 | — |
| EVT-11-11 | `{tenant}.bpm.task.due-soon.v1` | EVT-11-11: task.due-soon. Trường chính: `taskId` hoặc `instanceId`, `subject`, `dueAt` | — | — |
| EVT-11-12 | `{tenant}.bpm.task.overdue.v1` | EVT-11-12: task.overdue. Trường chính: `subject`, `id`, `dueAt`, `escalationLevel`, `action` | PH-13 | — |
| EVT-11-13 | `{tenant}.bpm.saga.compensation.started.v1` | EVT-11-13: saga.compensation.started. Trường chính: `sagaId`, `instanceId`, `trigger`, `stepCount` | PH-13 | — |
| EVT-11-14 | `{tenant}.bpm.saga.compensation.completed.v1` | EVT-11-14: saga.compensation.completed. Trường chính: `sagaId`, `status` = `SUCCEEDED` | PH-13 | — |
| EVT-11-15 | `{tenant}.bpm.saga.compensation.failed.v1` | EVT-11-15: saga.compensation.failed. Trường chính: `sagaId`, `manualSteps` | PH-13 | — |
| EVT-11-16 | `{tenant}.bpm.incident.opened.v1` | EVT-11-16: incident.opened. Trường chính: `incidentId`, `type`, `instanceId`, `elementId` | PH-13 | — |
| EVT-11-17 | `{tenant}.bpm.service.requested.v1` | EVT-11-17: service.requested. Trường chính: `commandId`, `intentCode`, `elementId`, `replyTopic`, `t | PH-04 | PH-04 |
| EVT-11-18 | `{tenant}.bpm.service.completed.v1` | EVT-11-18: service.completed. Trường chính: `commandId`, `output`, `completedAt` | PH-04 | PH-04 |
| EVT-11-19 | `{tenant}.bpm.service.failed.v1` | EVT-11-19: service.failed. Trường chính: `commandId`, `errorKind`, `errorCode`, `message`, `attempts | PH-04 | PH-04 |
| EVT-11-20 | `{tenant}.bpm.notification.requested.v1` | EVT-11-20: notification.requested. Trường chính: `templateCode`, `audience`, `channel`, `params` (kh | PH-03 | — |
| EVT-11-21 | `{tenant}.bpm.audit.recorded.v1` | EVT-11-21: audit.recorded. Trường chính: `action`, `objectType`, `objectId`, `actor`, `traceId`, `ha | PH-13 | — |

: Kênh sự kiện của PH-11

## PH-12 · Định danh và phân quyền

Tệp: [asyncapi-iam.yaml](../../datahub-docs/03-thiet-ke/api/ph12/asyncapi-iam.yaml) (AsyncAPI 3.0.0).

| Mã | Topic | Tóm tắt | Bên nghe khai báo | Bên nhắc tới |
|---|---|---|---|---|
| EVT-12-01 | `{tenant}.iam.user.created.v1` | Tài khoản được tạo hoặc nhập (FR-12-003, 009, 026). | — | PH-13 |
| EVT-12-02 | `{tenant}.iam.user.state-changed.v1` | Tài khoản đổi trạng thái hoặc đơn vị (FR-12-004, 005, 006, 008). | — | — |
| EVT-12-03 | `{tenant}.iam.user.role-changed.v1` | Gán, gỡ vai trò, đổi phạm vi hoặc hạn (FR-12-012, 013). | — | — |
| EVT-12-04 | `{tenant}.iam.user.credential-changed.v1` | Đổi mật khẩu, đăng ký hoặc đặt lại yếu tố thứ hai, liên kết VNeID. Không có giá trị bí mật. | — | — |
| EVT-12-05 | `{tenant}.iam.access.revoked.v1` | Thu hồi truy cập tức thời (FR-12-040); DU nhận ngay, APISIX kéo qua API-12-079. | — | — |
| EVT-12-06 | `{tenant}.iam.client.provisioned.v1` | Client được cấp (FR-12-030, 032). | — | — |
| EVT-12-07 | `{tenant}.iam.client.state-changed.v1` | Client tạm ngừng, tiếp tục, thu hồi (FR-12-008, 031). | — | — |
| EVT-12-08 | `{tenant}.iam.client.credential-changed.v1` | Chứng thư, khóa, bí mật, scope của client hoặc tài khoản dịch vụ đổi (FR-12-033, 034, 036, 037). | — | — |
| EVT-12-09 | `{tenant}.iam.policy.published.v1` | Phiên bản chính sách hoặc gói dữ liệu mới có hiệu lực (FR-12-051, 054). | — | — |
| EVT-12-10 | `{tenant}.iam.policy.revoked.v1` | Chính sách bị thu hồi hoặc gói bị quay lui (FR-12-055). | — | — |
| EVT-12-11 | `{tenant}.iam.grant.state-changed.v1` | Quyền có thời hạn đổi trạng thái (FR-12-017). Phát ở tenant bị truy cập. | — | — |
| EVT-12-12 | `{tenant}.iam.sod.exception-changed.v1` | Ngoại lệ tách nhiệm vụ đổi trạng thái (FR-12-013). | — | — |
| EVT-12-13 | `{tenant}.iam.realm.changed.v1` | Realm đổi trạng thái, xoay khóa ký, lệch cấu hình, đổi tham số bảo mật (FR-12-039, 041, 042, 043). | — | PH-20 |
| EVT-12-14 | `{tenant}.iam.alert.raised.v1` | Cảnh báo an ninh mới (FR-12-059). | — | — |
| EVT-12-15 | `{tenant}.iam.recert.completed.v1` | Chiến dịch rà soát quyền đóng (FR-12-018). | — | — |
| EVT-12-16 | `{tenant}.iam.auth.event-recorded.v1` | Sự kiện xác thực (đăng nhập, lỗi, đăng xuất, cấp token, làm mới) do Keycloak phát trực tiếp, không q | — | — |

: Kênh sự kiện của PH-12

## PH-13 · Giám sát và kiểm toán

Tệp: [asyncapi-giam-sat-kiem-toan.yaml](../../datahub-docs/03-thiet-ke/api/ph13/asyncapi-giam-sat-kiem-toan.yaml) (AsyncAPI 3.0.0).

| Mã | Topic | Tóm tắt | Bên nghe khai báo | Bên nhắc tới |
|---|---|---|---|---|
| EVT-13-01 | `{tenant}.obs.alert.fired.v1` | Cảnh báo sang `FIRING` (FR-13-044). | — | PH-18 |
| EVT-13-02 | `{tenant}.obs.alert.resolved.v1` | Cảnh báo sang `RESOLVED`, tự động hoặc thủ công (FR-13-044, 047). | — | PH-18 |
| EVT-13-03 | `{tenant}.obs.alert.escalated.v1` | Cảnh báo leo thang lên cấp mới hoặc hết cấp (FR-13-046). | — | PH-18 |
| EVT-13-04 | `{tenant}.obs.security-alert.raised.v1` | Cảnh báo an ninh phát hiện (FR-13-052); đề xuất tạm ngừng HTTT đi bằng API-01-089 của PH-01, không q | — | PH-18 |
| EVT-13-05 | `{tenant}.obs.audit.chain-broken.v1` | Phát hiện đứt chuỗi kiểm toán hoặc neo không khớp (FR-13-015). | — | PH-18 |
| EVT-13-06 | `{tenant}.obs.audit.anchor-created.v1` | Neo băm mới được ký (FR-13-012). | — | — |
| EVT-13-07 | `{tenant}.obs.audit.verification-completed.v1` | Kiểm tra toàn vẹn xong (FR-13-014). | — | PH-18 |
| EVT-13-08 | `{tenant}.obs.audit.export-ready.v1` | Gói bằng chứng sẵn sàng tải (FR-13-024). | — | — |
| EVT-13-09 | `{tenant}.obs.audit.reconciliation-mismatch.v1` | Đối chiếu số bản ghi theo DU lệch (FR-13-017). | — | PH-18 |
| EVT-13-10 | `{tenant}.obs.rule.changed.v1` | Luật cảnh báo, luật phát hiện, luật chuẩn hoặc tham số đổi (FR-13-042, 043, 051, 061). | — | PH-18 |
| EVT-13-11 | `{tenant}.obs.audit.partition-archived.v1` | Phân vùng kiểm toán được lưu trữ (FR-13-018). | — | PH-18 |
| EVT-13-12 | `{tenant}.obs.audit.cross-tenant-access.v1` | Mở phiên truy cập liên tenant (FR-13-025). Phát vào tenant bị truy cập. | — | — |
| EVT-13-13 | `{tenant}.obs.probe.failed.v1` | Kiểm tra tổng hợp thất bại liên tiếp (FR-13-008). | — | PH-18 |
| EVT-13-14 | `{tenant}.obs.capacity.warning.v1` | Số chuỗi hoặc dung lượng kho đạt 85% (FR-13-007, 061). | — | PH-18, PH-20 |
| — | `{tenant}.obs.audit.recorded.v1` | Bản ghi kiểm toán từ `dh-audit` của mọi DU (FR-13-010). Tenant `PLATFORM` dùng `platform.obs.audit.r | — | — |
| — | `{tenant}.obs.access.logged.v1` | Siêu dữ liệu lượt gọi từ plugin `kafka-logger` của APISIX (FR-13-006). | — | — |

: Kênh sự kiện của PH-13

## PH-14 · Kết nối quốc gia

Tệp: [asyncapi-national.yaml](../../datahub-docs/03-thiet-ke/api/ph14/asyncapi-national.yaml) (AsyncAPI 3.0.0).

| Mã | Topic | Tóm tắt | Bên nghe khai báo | Bên nhắc tới |
|---|---|---|---|---|
| EVT-14-01 | `{tenant}.national.platform.changed.v1` | Nền tảng đổi trạng thái, đổi bước xoay thông tin xác thực, vào hoặc ra `SECURITY_HOLD`. | — | PH-13, PH-16 |
| EVT-14-02 | `{tenant}.national.service.changed.v1` | Dịch vụ tạo, sửa, đổi nhãn đối chiếu, kích hoạt đặc tả, nhập từ hệ cũ. | — | — |
| EVT-14-03 | `{tenant}.national.routing.changed.v1` | Luật định tuyến đổi. | — | — |
| EVT-14-04 | `{tenant}.national.certificate.changed.v1` | Chứng thư hoặc neo tin cậy đổi trạng thái; chặn ký do chứng thư. | — | — |
| EVT-14-05 | `{tenant}.national.certificate.expiring.v1` | Chứng thư chạm mốc 60, 30, 7 ngày. | — | — |
| EVT-14-06 | `{tenant}.national.signature.incident-opened.v1` | Mở sự cố chữ ký. | — | — |
| EVT-14-07 | `{tenant}.national.quota.threshold-reached.v1` | Mức dùng hạn mức chạm 70%, 85%, 95%. | — | — |
| EVT-14-08 | `{tenant}.national.quota.changed.v1` | Hạn mức hoặc phân bổ đổi. | — | — |
| EVT-14-09 | `{tenant}.national.cache.invalidated.v1` | Đệm bị vô hiệu. | — | — |
| EVT-14-10 | `{tenant}.national.breaker.changed.v1` | Ngắt mạch đổi trạng thái hoặc hàng chờ tích lũy. | — | — |
| EVT-14-11 | `{tenant}.national.transaction.recorded.v1` | Một giao dịch quốc gia kết thúc (siêu dữ liệu, không nội dung). | — | PH-16 |
| EVT-14-12 | `{tenant}.national.sync.run-finished.v1` | Một phiên đồng bộ hoặc đối chiếu kết thúc. | — | PH-16 |
| EVT-14-13 | `{tenant}.national.inbound.changed.v1` | Điểm cuối chiều vào hoặc nguồn được phép đổi. | — | PH-03 |
| EVT-14-14 | `{tenant}.national.exposure.changed.v1` | Cung cấp lại tạo, sửa, gỡ. | — | — |
| EVT-14-15 | `{tenant}.national.health.changed.v1` | Mức sức khỏe nền tảng đổi. | — | — |
| EVT-14-16 | `{tenant}.national.anomaly.detected.v1` | Phát hiện khai thác bất thường hoặc xem nội dung vượt ngưỡng. | — | — |
| EVT-14-17 | `{tenant}.national.notification.received.v1` | Nhận thông báo thay đổi từ quốc gia. | — | — |
| — | `{tenant}.national.worker.command.v1` | Lệnh cho `worker` (`probe`, `cert.selftest`, `token.test`, `sync.run`, `spec.fetch`, `catalog.fetch` | — | — |
| — | `{tenant}.national.worker.result.v1` | Kết quả lệnh của `worker`, xử lý lũy đẳng theo `commandId`. | — | — |
| — | `{tenant}.national.quota.usage.v1` | Mức dùng hạn mức tổng hợp từ cổng, để ghi `quota_usage`. | — | — |

: Kênh sự kiện của PH-14

## PH-15 · Cổng nhà phát triển

Tệp: [asyncapi-portal.yaml](../../datahub-docs/03-thiet-ke/api/ph15/asyncapi-portal.yaml) (AsyncAPI 3.0.0).

| Mã | Topic | Tóm tắt | Bên nghe khai báo | Bên nhắc tới |
|---|---|---|---|---|
| EVT-15-01 | `{tenant}.portal.app.created.v1` | Ứng dụng sandbox được tạo. | PH-13 | — |
| EVT-15-02 | `{tenant}.portal.app.state-changed.v1` | Ứng dụng đổi trạng thái; PH-03 và `forward-auth` xóa bộ đệm. | PH-03, PH-13 | — |
| EVT-15-03 | `{tenant}.portal.credential.issued.v1` | Cấp thông tin xác thực sandbox; không mang bí mật. | PH-13 | — |
| EVT-15-04 | `{tenant}.portal.credential.rotated.v1` | Xoay vòng thông tin xác thực; bản cũ còn hiệu lực đến `graceUntil`. | PH-13 | — |
| EVT-15-05 | `{tenant}.portal.credential.revoked.v1` | Thu hồi hoặc hết hạn thông tin xác thực; `forward-auth` chặn trong ≤ 5 giây. | PH-03, PH-13 | — |
| EVT-15-06 | `{tenant}.portal.devaccount.registered.v1` | Tài khoản dh-dev tự đăng ký; đã xác minh thư, chờ duyệt. | PH-13 | — |
| EVT-15-07 | `{tenant}.portal.devaccount.state-changed.v1` | Tài khoản dh-dev đổi trạng thái. | PH-13 | — |
| EVT-15-08 | `{tenant}.portal.content.published.v1` | Trang nội dung được đăng sau duyệt bốn mắt. | PH-13 | — |
| EVT-15-09 | `{tenant}.portal.content.unpublished.v1` | Trang nội dung bị gỡ đăng. | PH-13 | — |
| EVT-15-10 | `{tenant}.portal.try.production-state-changed.v1` | Trạng thái thử production của một dịch vụ đổi. | PH-13 | — |
| EVT-15-11 | `{tenant}.portal.try.executed.v1` | Một lượt thử đã chạy; không mang thân yêu cầu hay phản hồi (BR-15-024). | PH-13 | — |
| EVT-15-12 | `{tenant}.portal.support.ticket-opened.v1` | Phiếu hỗ trợ hoặc hỏi đáp mới; PH-10 dùng cho dịch vụ sự kiện. | PH-10, PH-13 | — |
| EVT-15-13 | `{tenant}.portal.team.member-changed.v1` | Thành viên nhóm hoặc ứng dụng đổi; đúng một trong `teamCode`, `appCode`. | PH-13 | — |
| EVT-15-14 | `{tenant}.portal.sync.state-changed.v1` | Trạng thái đồng bộ danh mục với PH-02 đổi (kể cả `STALE` khi trễ > 900 giây). | PH-13 | — |
| EVT-02-01 | `{tenant}.catalog.api.registered.v1` | API được đăng ký; kích hoạt kéo gia tăng. | — | — |
| EVT-02-02 | `{tenant}.catalog.api.updated.v1` | Đổi thông tin, phân loại, mức hiển thị, chủ quản, SLA; `visibility` hoặc `portalPublished` đổi thì c | — | — |
| EVT-02-03 | `{tenant}.catalog.api.deleted.v1` | API bị xóa mềm; cổng gỡ khỏi bản sao và chỉ mục. | — | — |
| EVT-02-05 | `{tenant}.catalog.version.published.v1` | Phiên bản sang `PUBLISHED`; cổng nạp đặc tả. | — | PH-16 |
| EVT-02-06 | `{tenant}.catalog.version.state-changed.v1` | Tạm ngừng, tiếp tục, ngừng khuyến nghị, ngừng hẳn; cổng hiện banner `DEPRECATED`. | — | PH-16, PH-18 |
| EVT-02-08 | `{tenant}.catalog.plan.state-changed.v1` | Gói đổi trạng thái hoặc khai báo; cổng cập nhật danh sách gói. | — | — |
| EVT-02-09 | `{tenant}.catalog.subscription.requested.v1` | Đăng ký chờ duyệt; cổng chỉ làm mới bộ đệm đăng ký của người dùng, không phát lại (BR-15-014). | — | PH-18 |
| EVT-02-10 | `{tenant}.catalog.subscription.activated.v1` | Đăng ký được cấp phạm vi; cổng làm mới điều kiện thử production. | — | — |
| EVT-02-11 | `{tenant}.catalog.subscription.state-changed.v1` | Từ chối, tạm ngừng, thu hồi, hủy, hết hạn; cổng thu hồi quyền thử production nếu cần. | — | — |
| EVT-02-12 | `{tenant}.catalog.change.notice-issued.v1` | Thông báo thay đổi đã phát; cổng tra người theo dõi rồi ghi hộp thông báo. | — | PH-18 |

: Kênh sự kiện của PH-15

## PH-16 · Báo cáo chỉ tiêu và sổ kiến trúc

Tệp: [asyncapi-kpi.yaml](../../datahub-docs/03-thiet-ke/api/ph16/asyncapi-kpi.yaml) (AsyncAPI 3.0.0).

| Mã | Topic | Tóm tắt | Bên nghe khai báo | Bên nhắc tới |
|---|---|---|---|---|
| EVT-16-01 | `{tenant}.kpi.indicator.activated.v1` | Phiên bản định nghĩa `ACTIVE` | PH-13, PH-17 | — |
| EVT-16-02 | `{tenant}.kpi.indicator.retired.v1` | Chỉ tiêu ngừng, thay thế | PH-13, PH-17 | — |
| EVT-16-03 | `{tenant}.kpi.source.state-changed.v1` | Nguồn `ACTIVE`, `STALE`, `FAILED`, `PAUSED`, `RETIRED` | PH-13, PH-18 | PH-18 |
| EVT-16-04 | `{tenant}.kpi.manual-value.decided.v1` | Số liệu tay `ACCEPTED` hoặc `REJECTED` | PH-18 | PH-18 |
| EVT-16-05 | `{tenant}.kpi.period.computed.v1` | Lần tổng hợp kết thúc (kèm `completeness`, `flags`) | PH-13, PH-18 | PH-18 |
| EVT-16-06 | `{tenant}.kpi.indicator.status-changed.v1` | Chỉ tiêu chuyển `AT_RISK`, `OFF_TRACK` hoặc về `ON_TRACK` | PH-13 | — |
| EVT-16-07 | `{tenant}.kpi.report.submitted.v1` | Báo cáo gửi duyệt | PH-18 | PH-18 |
| EVT-16-08 | `{tenant}.kpi.report.published.v1` | Báo cáo `PUBLISHED` | PH-13, PH-17 | — |
| EVT-16-09 | `{tenant}.kpi.report.state-changed.v1` | `CHANGES_REQUESTED`, `SUPERSEDED`, `WITHDRAWN` | PH-13, PH-18 | PH-18 |
| EVT-16-10 | `{tenant}.kpi.arch-component.changed.v1` | Thành phần tạo, đổi vòng đời, phiên bản, `opsStatus` | PH-13, PH-15 | PH-15 |
| EVT-16-11 | `{tenant}.kpi.arch-compliance.assessed.v1` | Đánh giá `CONFIRMED`, miễn trừ, hết hạn miễn trừ | PH-13 | — |
| EVT-16-12 | `{tenant}.kpi.national-submission.state-changed.v1` | Gói quốc gia đổi trạng thái | PH-13, PH-14 | PH-14 |
| EVT-16-13 | `{tenant}.kpi.export.completed.v1` | Xuất xong hoặc lỗi | PH-13 | — |
| EVT-16-14 | `{tenant}.kpi.period.state-changed.v1` | Kỳ `CLOSED` (số chính thức sẵn sàng) hoặc `REOPENED` (số có thể đổi) | PH-13, PH-17, PH-18 | PH-10, PH-18 |
| EVT-01-03 | `{tenant}.connect.system.state-changed.v1` | Quan sát `ph01.httt.*` từ ảnh chụp giờ (KPI-01, 05); tự đăng ký thành phần `HTTT` | PH-02, PH-03, PH-04, PH-05, PH-10, PH-13 | PH-02, PH-04, PH-05, PH-10, PH-13, PH-15 |
| EVT-02-05 | `{tenant}.catalog.version.published.v1` | Quan sát số API công bố (`api-cong-bo`); đăng ký thành phần `API` | — | PH-15 |
| EVT-02-06 | `{tenant}.catalog.version.state-changed.v1` | Cập nhật vòng đời thành phần `API` | — | PH-15, PH-18 |
| EVT-02-13 | `{tenant}.catalog.sla.period-closed.v1` | Quan sát tỷ lệ API đạt SLA (`api-dat-sla-ty-le`) | — | — |
| EVT-04-01 | `{tenant}.integration.flow.created.v1` | Đăng ký thành phần `FLOW`; mốc đầu của thời gian xây luồng (KPI-06) | PH-13, PH-18 | PH-18 |
| EVT-04-07 | `{tenant}.integration.deployment.status-changed.v1` | Mốc cuối của thời gian xây luồng khi triển khai xong (KPI-06); cập nhật vòng đời `FLOW` | PH-02, PH-13, PH-18 | PH-02, PH-18 |
| EVT-04-09 | `{tenant}.integration.flow.retired.v1` | Chuyển thành phần `FLOW` sang `RETIRED` | PH-02, PH-10 | PH-10 |
| EVT-05-08 | `{tenant}.adapter.adapter.state-changed.v1` | Cập nhật vòng đời thành phần `ADAPTER` | — | — |
| EVT-07-05 | `{tenant}.rdm.catalog.published.v1` | Quan sát số danh mục quản lý tập trung (KPI-10) | — | PH-08 |
| EVT-07-09 | `{tenant}.rdm.sync.completed.v1` | Quan sát độ trễ đồng bộ danh mục quốc gia (KPI-11) | — | — |
| EVT-08-14 | `{tenant}.dq.kpi.published.v1` | Quan sát `diem-chat-luong-du-lieu`; khử trùng theo `snapshotId` | — | — |
| EVT-10-01 | `{tenant}.event.topic.activated.v1` | Đăng ký thành phần `TOPIC`; quan sát số topic | PH-02, PH-04, PH-05, PH-13 | PH-02, PH-15 |
| EVT-10-04 | `{tenant}.event.topic.retired.v1` | Chuyển thành phần `TOPIC` sang `RETIRED` | PH-02, PH-04, PH-05, PH-13 | PH-02 |
| EVT-10-06 | `{tenant}.event.publication.activated.v1` | Quan sát số publication | PH-04, PH-13 | — |
| EVT-14-01 | `{tenant}.national.platform.changed.v1` | Cập nhật thành phần `NATIONAL_LINK` | — | PH-13 |
| EVT-14-11 | `{tenant}.national.transaction.recorded.v1` | Quan sát giao dịch quốc gia | — | — |
| EVT-14-12 | `{tenant}.national.sync.run-finished.v1` | Quan sát độ trễ đồng bộ danh mục quốc gia (KPI-11) | — | — |
| EVT-19-07 | `{tenant}.payment.transaction.succeeded.v1` | Quan sát `giao-dich-thanh-toan-truc-tuyen` (lọc `isTest = true`) | — | — |

: Kênh sự kiện của PH-16

## PH-17 · Trợ lý AI

Tệp: [asyncapi-assist.yaml](../../datahub-docs/03-thiet-ke/api/ph17/asyncapi-assist.yaml) (AsyncAPI 3.0.0).

| Mã | Topic | Tóm tắt | Bên nghe khai báo | Bên nhắc tới |
|---|---|---|---|---|
| EVT-17-01 | `{tenant}.assist.config.changed.v1` | Bên tiêu thụ: `dh-assist` các bản sao, `dh-console`, PH-13. | PH-13 | PH-18 |
| EVT-17-02 | `{tenant}.assist.enablement.changed.v1` | Bên tiêu thụ: `dh-console` (ẩn hiện nút), PH-03, PH-13. | PH-03, PH-13 | — |
| EVT-17-03 | `{tenant}.assist.kill-switch.changed.v1` | Bên tiêu thụ: `dh-assist`, PH-03, PH-04, PH-11, PH-13. | PH-03, PH-04, PH-11, PH-13 | — |
| EVT-17-04 | `{tenant}.assist.policy-change.decided.v1` | Bên tiêu thụ: PH-13, Việc của tôi của người đề nghị. | PH-13 | — |
| EVT-17-05 | `{tenant}.assist.notice.published.v1` | Bên tiêu thụ: `dh-console` (yêu cầu xác nhận lại), PH-13. | PH-13 | — |
| EVT-17-06 | `{tenant}.assist.provider.state-changed.v1` | Bên tiêu thụ: PH-03, PH-13, SO. | PH-03, PH-13 | — |
| EVT-17-07 | `{tenant}.assist.model-version.state-changed.v1` | Bên tiêu thụ: PH-13, `dh-console`, SO. | PH-13 | — |
| EVT-17-08 | `{tenant}.assist.route.sync-requested.v1` | Bên tiêu thụ: PH-03. | PH-03 | — |
| EVT-17-09 | `{tenant}.assist.route.sync-completed.v1` | Bên tiêu thụ: `dh-assist`, PH-13. | PH-13 | — |
| EVT-17-10 | `{tenant}.assist.model.health-changed.v1` | Bên tiêu thụ: PH-13, TA, TO. | PH-13 | — |
| EVT-17-11 | `{tenant}.assist.breaker.state-changed.v1` | Bên tiêu thụ: PH-13, TO. | PH-13 | — |
| EVT-17-12 | `{tenant}.assist.quota.threshold-reached.v1` | Bên tiêu thụ: PH-13, TA. | PH-13 | — |
| EVT-17-13 | `{tenant}.assist.source.state-changed.v1` | Bên tiêu thụ: PH-13, UI-17-08. | PH-13 | — |
| EVT-17-14 | `{tenant}.assist.index.completed.v1` | Bên tiêu thụ: PH-13, UI-17-08. | PH-13 | — |
| EVT-17-15 | `{tenant}.assist.index.failed.v1` | Bên tiêu thụ: PH-13, TA, DS. | PH-13 | — |
| EVT-17-16 | `{tenant}.assist.index.purged.v1` | Bên tiêu thụ: PH-13, SO. | PH-13 | — |
| EVT-17-17 | `{tenant}.assist.upload.state-changed.v1` | Bên tiêu thụ: Việc của tôi của người duyệt, PH-13. | PH-13 | — |
| EVT-17-18 | `{tenant}.assist.suggestion.decided.v1` | Bên tiêu thụ: PH-13, bộ chỉ số chất lượng FR-17-053. | PH-13 | — |
| EVT-17-19 | `{tenant}.assist.guardrail.violation-detected.v1` | Bên tiêu thụ: PH-13, SO (cảnh báo). | PH-13 | — |
| EVT-17-20 | `{tenant}.assist.prompt.state-changed.v1` | Bên tiêu thụ: PH-13, `dh-assist`. | PH-13 | — |
| EVT-17-21 | `{tenant}.assist.eval.run-completed.v1` | Bên tiêu thụ: PH-13, người đề nghị. | PH-13 | — |
| EVT-17-22 | `{tenant}.assist.redteam.run-completed.v1` | Bên tiêu thụ: PH-13, SO, cổng phát hành. | PH-13 | — |
| EVT-17-23 | `{tenant}.assist.feedback.submitted.v1` | Bên tiêu thụ: PH-13, hàng xử lý UI-17-14. | PH-13 | — |
| EVT-17-24 | `{tenant}.assist.quality.alert-raised.v1` | Bên tiêu thụ: PH-13, TA, SO. | PH-13 | — |
| EVT-17-25 | `{tenant}.assist.log.access-granted.v1` | Bên tiêu thụ: PH-13. | PH-13 | — |
| EVT-17-26 | `{tenant}.assist.export.ready.v1` | Bên tiêu thụ: Người yêu cầu, PH-13. | PH-13 | — |
| EVT-17-27 | `{tenant}.assist.log.purged.v1` | Bên tiêu thụ: PH-13. | PH-13 | — |
| EVT-17-28 | `{tenant}.assist.process-suggestion.decided.v1` | Bên tiêu thụ: PH-13, bộ chỉ số chất lượng. | PH-13 | — |

: Kênh sự kiện của PH-17

## PH-18 · Vận hành và xử lý lỗi

Tệp: [asyncapi-ops.yaml](../../datahub-docs/03-thiet-ke/api/ph18/asyncapi-ops.yaml) (AsyncAPI 3.0.0).

| Mã | Topic | Tóm tắt | Bên nghe khai báo | Bên nhắc tới |
|---|---|---|---|---|
| EVT-18-01 | `{tenant}.ops.param.changed.v1` | FR-18-001, 002, 003, 004, 005, 006, 007, 008, 011, 069 | PH-13 | PH-10, PH-20 |
| EVT-18-02 | `{tenant}.ops.param.approval-requested.v1` | FR-18-004, 008 | PH-13 | — |
| EVT-18-03 | `{tenant}.ops.feature-flag.changed.v1` | FR-18-006, 009 | — | — |
| EVT-18-04 | `{tenant}.ops.egress.changed.v1` | FR-18-006, 010 | PH-13 | PH-13 |
| EVT-18-05 | `{tenant}.ops.dlq.received.v1` | FR-18-013, 014 | PH-13 | — |
| EVT-18-06 | `{tenant}.ops.dlq.poison-detected.v1` | FR-18-013, 015 | PH-13 | — |
| EVT-18-07 | `{tenant}.ops.dlq.state-changed.v1` | FR-18-023, 024, 027, 030, 031, 032 | PH-13, PH-17 | — |
| EVT-18-08 | `{tenant}.ops.dlq.threshold-crossed.v1` | FR-18-015, 018, 029, 033, 034, 047 | PH-13 | — |
| EVT-18-09 | `{tenant}.ops.replay.requested.v1` | FR-18-027, 029 | PH-04, PH-05, PH-06, PH-07, PH-08 | PH-04 |
| EVT-18-10 | `{tenant}.ops.replay-job.state-changed.v1` | FR-18-028, 029, 030 | PH-13 | — |
| EVT-18-11 | `{tenant}.ops.error-guide.changed.v1` | FR-18-025 | PH-17 | PH-17 |
| EVT-18-12 | `{tenant}.ops.notification.bounced.v1` | FR-18-040 | PH-01, PH-12, PH-13 | — |
| EVT-18-13 | `{tenant}.ops.notification.failed.v1` | FR-18-036, 040 | PH-13 | — |
| EVT-18-14 | `{tenant}.ops.task.state-changed.v1` | FR-18-043, 044 | PH-16 | — |
| EVT-18-15 | `{tenant}.ops.calendar.changed.v1` | FR-18-011, 045 | PH-01, PH-02, PH-09, PH-12, PH-16 | — |
| EVT-18-16 | `{tenant}.ops.maintenance-window.changed.v1` | FR-18-046 | PH-02, PH-04, PH-10, PH-15, PH-20 | PH-15 |
| EVT-18-17 | `{tenant}.ops.incident.opened.v1` | FR-18-047, 048 | PH-09, PH-13 | — |
| EVT-18-18 | `{tenant}.ops.incident.state-changed.v1` | FR-18-048, 050, 051 | PH-13, PH-16 | — |
| EVT-18-19 | `{tenant}.ops.backup.failed.v1` | FR-18-047, 052 | PH-13 | — |
| EVT-18-20 | `{tenant}.ops.restore-verification.completed.v1` | FR-18-053 | PH-13, PH-16 | — |
| EVT-18-21 | `{tenant}.ops.tenant-restore.state-changed.v1` | FR-18-054, 055 | PH-13, PH-20 | PH-20 |
| EVT-18-22 | `{tenant}.ops.tenant.restored.v1` | FR-18-055 | PH-10, PH-20 | — |
| EVT-18-23 | `{tenant}.ops.tenant-export.completed.v1` | FR-18-056 | PH-13, PH-20 | — |
| EVT-18-24 | `{tenant}.ops.merge-transfer.state-changed.v1` | FR-18-057 | PH-13, PH-20 | PH-20 |
| EVT-18-25 | `{tenant}.ops.migration.run-completed.v1` | FR-18-061, 062, 063 | PH-13, PH-16 | — |
| EVT-18-26 | `{tenant}.ops.migration.credential-reissue-required.v1` | FR-18-062, 065 | PH-01, PH-03 | — |
| EVT-18-27 | `{tenant}.ops.cutover.state-changed.v1` | FR-18-067, 068 | PH-03, PH-10, PH-13 | — |
| EVT-18-28 | `{tenant}.ops.report.published.v1` | FR-18-071 | PH-16 | — |
| EVT-18-29 | `{tenant}.ops.health.changed.v1` | FR-18-072 | PH-13 | — |
| — | `{tenant}.ops.dlq.v1` | Topic DLQ hạ tầng: PH-18 là chủ topic; nguồn ghi bản tin lỗi kèm header ngữ cảnh (bảng 4.1b), PH-18  | — | — |
| — | `{tenant}.event.delivery.dead-lettered.v1` | EVT-10-11: có mục DLQ tầng sự kiện mới (gộp 1 phút); PH-18 hiển thị chung (FR-18-017). Bên phát: PH- | — | — |
| — | `{tenant}.event.replay.completed.v1` | EVT-10-12: lượt phát lại của PH-10 kết thúc; cập nhật kết quả đề nghị (FR-18-030). Bên phát: PH-10.  | — | — |
| — | `{tenant}.event.migration.cut-over.v1` | EVT-10-15: ánh xạ di trú chuyển hẳn hoặc quay lui (FR-18-066). Bên phát: PH-10. Inbox khử trùng theo | — | — |
| — | `{tenant}.event.bridge.state-changed.v1` | EVT-10-16: cầu nối di trú đổi trạng thái (FR-18-066). Bên phát: PH-10. Inbox khử trùng theo `eventId | — | — |
| — | `{tenant}.obs.security-alert.raised.v1` | EVT-13-04: cảnh báo an ninh, mở sự cố (FR-18-047). Bên phát: PH-13. Inbox khử trùng theo `eventId`;  | — | — |
| — | `{tenant}.obs.audit.chain-broken.v1` | EVT-13-05: đứt chuỗi kiểm toán, mở sự cố (FR-18-047). Bên phát: PH-13. Inbox khử trùng theo `eventId | — | — |
| — | `platform.tenant.created.v1` | PH-20: tenant được tạo; ghi tham số mặc định, lịch mặc định, mẫu thông báo mặc định (FR-18-011, 045) | — | — |
| — | `platform.tenant.status-changed.v1` | PH-20: tenant đổi trạng thái; dừng tác vụ nền khi `SUSPENDED`, điều kiện khôi phục (FR-18-036, 055,  | — | — |
| — | `platform.tenant.merge-started.v1` | PH-20: bắt đầu sáp nhập; khóa tác vụ nặng khác của hai tenant (FR-18-057). Bên phát: PH-20. Inbox kh | — | — |
| — | `platform.tenant.export-ready.v1` | PH-20: gói xuất sẵn sàng khi ngừng tenant; đối chiếu với gói của PH-18 (FR-18-056). Bên phát: PH-20. | — | — |
| — | `platform.release.published.v1` | PH-20: phát hành mới; thông báo và tạo cửa sổ bảo trì (FR-18-036, 046). Bên phát: PH-20. Inbox khử t | — | — |
| — | `platform.tenant.upgrade-changed.v1` | PH-20: lịch nâng cấp tenant đổi; cập nhật cửa sổ bảo trì (FR-18-046). Bên phát: PH-20. Inbox khử trù | — | — |

: Kênh sự kiện của PH-18

## PH-19 · Thanh toán

Tệp: [asyncapi-payment.yaml](../../datahub-docs/03-thiet-ke/api/ph19/asyncapi-payment.yaml) (AsyncAPI 3.0.0).

| Mã | Topic | Tóm tắt | Bên nghe khai báo | Bên nhắc tới |
|---|---|---|---|---|
| EVT-19-01 | `{tenant}.payment.provider.status-changed.v1` | PH-13, PH-16. FR-19-005, 006, 010. | — | PH-18 |
| EVT-19-02 | `{tenant}.payment.provider.health-changed.v1` | PH-13, PH-18. FR-19-011. | — | PH-18 |
| EVT-19-03 | `{tenant}.payment.service.status-changed.v1` | HTTT đối tác, PH-16. FR-19-015, 016. | — | — |
| EVT-19-04 | `{tenant}.payment.partner.status-changed.v1` | PH-13, PH-03 (định tuyến strangler). FR-19-018, 066. | — | — |
| EVT-19-05 | `{tenant}.payment.transaction.created.v1` | PH-16, lớp dữ liệu dùng chung. FR-19-022. | — | — |
| EVT-19-06 | `{tenant}.payment.transaction.pending.v1` | PH-16. FR-19-024. | — | — |
| EVT-19-07 | `{tenant}.payment.transaction.succeeded.v1` | HTTT đối tác (webhook), PH-16, lớp dữ liệu dùng chung. FR-19-030, 031, 060. | — | PH-16 |
| EVT-19-08 | `{tenant}.payment.transaction.failed.v1` | HTTT đối tác (webhook), PH-16. FR-19-024, 030. | — | — |
| EVT-19-09 | `{tenant}.payment.transaction.cancelled.v1` | HTTT đối tác (webhook), PH-16. FR-19-026. | — | — |
| EVT-19-10 | `{tenant}.payment.transaction.expired.v1` | HTTT đối tác (webhook), PH-16. FR-19-027. | — | — |
| EVT-19-11 | `{tenant}.payment.refund.requested.v1` | PH-13, PH-16. FR-19-038. | — | — |
| EVT-19-12 | `{tenant}.payment.refund.decided.v1` | HTTT đối tác (webhook), PH-13. FR-19-039. | — | — |
| EVT-19-13 | `{tenant}.payment.refund.succeeded.v1` | HTTT đối tác (webhook), PH-16. FR-19-041, 060. | — | — |
| EVT-19-14 | `{tenant}.payment.refund.failed.v1` | HTTT đối tác (webhook), PH-13. FR-19-041. | — | — |
| EVT-19-15 | `{tenant}.payment.reconciliation.matched.v1` | PH-16, PH-13. FR-19-044. | — | — |
| EVT-19-16 | `{tenant}.payment.reconciliation.closed.v1` | HTTT đối tác, PH-16. FR-19-047, 048. | — | — |
| EVT-19-17 | `{tenant}.payment.discrepancy.detected.v1` | PH-13 (cảnh báo), PH-18. FR-19-031, 044. | — | PH-18 |
| EVT-19-18 | `{tenant}.payment.discrepancy.resolved.v1` | PH-13, PH-16. FR-19-046. | — | — |

: Kênh sự kiện của PH-19

## PH-20 · Quản trị tenant

Tệp: [asyncapi-ph20.yaml](../../datahub-docs/03-thiet-ke/api/ph20/asyncapi-ph20.yaml) (AsyncAPI 3.0.0).

| Mã | Topic | Tóm tắt | Bên nghe khai báo | Bên nhắc tới |
|---|---|---|---|---|
| EVT-20-01 | `platform.tenant.created.v1` | Phát sau bước `S05_BUCKETS` của saga khởi tạo (FR-20-008, tenant còn `PROVISIONING`) | PH-03, PH-04, PH-06, PH-10, PH-13, PH-18 | PH-10 |
| EVT-20-02 | `platform.tenant.provisioning-failed.v1` | Saga dừng `FAILED` | PH-13, PH-18 | — |
| EVT-20-03 | `platform.tenant.activated.v1` | Tenant `ACTIVE` | PH-16 | — |
| EVT-20-04 | `platform.tenant.status-changed.v1` | Mọi đổi trạng thái tenant (tạm ngừng, khôi phục, `MERGING`, `MERGED`, `DECOMMISSIONED`) | PH-01, PH-03, PH-04, PH-12, PH-13, PH-18, PH-19 | PH-10, PH-12 |
| EVT-20-05 | `platform.tenant.quota-changed.v1` | Hạn mức hợp đồng hoặc ghi đè đổi | PH-03, PH-04, PH-10, PH-12 | — |
| EVT-20-06 | `platform.tenant.quota-threshold-reached.v1` | Sử dụng chạm 80% hoặc 100% hạn mức | PH-13, PH-18 | — |
| EVT-20-07 | `platform.tenant.module-enabled.v1` | Bật phân hệ cho tenant | PH-11, PH-14, PH-15, PH-17, PH-19 | — |
| EVT-20-08 | `platform.tenant.module-disabled.v1` | Tắt hoặc tạm ngừng phân hệ cho tenant | PH-11, PH-14, PH-15, PH-17, PH-19 | — |
| EVT-20-09 | `platform.tenant.config-changed.v1` | Cấu hình nền tảng hoặc cài đặt tỉnh đổi, kèm số phiên bản cấu hình | PH-03, PH-12 | — |
| EVT-20-10 | `platform.tenant.merge-started.v1` | Sáp nhập được duyệt, bắt đầu chuyển dữ liệu | PH-18 | — |
| EVT-20-11 | `platform.tenant.merge-cutover.v1` | Tenant nguồn `MERGED`, chuyển tiếp lượt gọi bật | PH-01, PH-03, PH-12 | PH-12 |
| EVT-20-12 | `platform.tenant.merge-completed.v1` | Kết thúc sáp nhập | PH-03, PH-13, PH-16 | PH-13 |
| EVT-20-13 | `{tenant}.tenant.org.changed.v1` | Tổ chức tạo, sửa, ngừng, giải thể, có tổ chức kế thừa | PH-01, PH-06, PH-07, PH-08, PH-12, PH-16 | PH-01 |
| EVT-20-14 | `platform.release.published.v1` | Phiên bản sản phẩm sang `PREVIEW` hoặc `STABLE` | PH-18 | — |
| EVT-20-15 | `platform.tenant.upgrade-changed.v1` | Nâng cấp của một tenant đổi trạng thái | PH-13, PH-18 | — |
| EVT-20-16 | `platform.tenant.export-ready.v1` | Gói bàn giao dữ liệu sẵn sàng | PH-18 | — |
| EVT-07-10 | `common.rdm.adminunit.reorganized.v1` | Sinh đề xuất đồng bộ tổ chức (API-20-157) | — | PH-08 |
| EVT-12-13 | `{tenant}.iam.realm.changed.v1` | Cập nhật trạng thái realm trong registry | — | — |
| EVT-09-21 | `{tenant}.privacy.crypto-shred.completed.v1` | Ghi xác nhận xóa mật mã | PH-13 | — |
| EVT-13-14 | `{tenant}.obs.capacity.warning.v1` | Đưa vào kiểm tra sẵn sàng và bảng điều khiển | — | PH-18 |
| EVT-03-10 | `{tenant}.gateway.tenant-redirect.changed.v1` | Xác nhận chuyển tiếp đã bật hoặc tắt | PH-13 | — |
| EVT-03-11 | `{tenant}.gateway.limit.changed.v1` | Xác nhận hạn mức đã áp ở gateway | PH-13 | — |

: Kênh sự kiện của PH-20

