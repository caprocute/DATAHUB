---
ma_tai_lieu: D04-03-01
ten: Danh sách task phát triển theo phân hệ và lane
phien_ban: 0.1
ngay: 2026-11-29
trang_thai: Dự thảo
nguoi_doc: Trưởng nhóm kỹ thuật, kỹ sư, người điều phối phiên AI, kiểm thử viên
mo_ta: Phụ lục của D04-03 liệt kê từng task phát triển với dẫn chiếu, phụ thuộc, phase và cỡ, sinh tự động từ bộ tài liệu thiết kế.
tai_lieu_lien_quan: D04-03 Kế hoạch phát triển theo lane; D02-05 Backlog; D04-02 Quy trình kỹ thuật
---

# D04-03-01 · Danh sách task phát triển theo phân hệ và lane

## Tóm tắt cho hội đồng thẩm định

**Mục tiêu.** Liệt kê đủ 3492 task phát triển của Datahub, mỗi task vừa một phiên làm việc (người hoặc AI) với ngữ cảnh nhỏ, có dẫn chiếu tới yêu cầu và thiết kế, có cột phụ thuộc để làm đúng thứ tự và không phải làm lại.

**Phạm vi.** Toàn bộ 20 phân hệ và phần nền dùng chung, chia theo chín phase PD0…PD8 và mười một lane. Cách đặt mã, luật sinh phụ thuộc và cách dùng ở D04-03.

**Căn cứ.** FRS 20 phân hệ và SRS (FR-00), D02-05 backlog, OpenAPI và DDL của các tập thiết kế, tập màn hình D03-06, tập test case D05-02, quy trình kỹ thuật D04-02.

**Những điểm hội đồng cần lưu ý.** (1) Phụ lục sinh tự động bằng `04-lap-trinh/ke-hoach/tools/sinh_ke_hoach.py`; khi tài liệu thiết kế đổi thì chạy lại, không sửa tay. (2) Cột Phụ thuộc đã rút gọn bắc cầu: chỉ ghi phụ thuộc trực tiếp không suy ra được từ phụ thuộc khác; danh sách đầy đủ ở cột `phu_thuoc_day_du` của tệp CSV. (3) Bảng tính `ke-hoach/D04-03-task.xlsx` và `ke-hoach/D04-03-task.csv` chứa cùng dữ liệu để nạp công cụ quản lý.

## Giới thiệu tài liệu

### Mục đích

Cho người điều phối chọn task kế tiếp và cho phiên làm việc biết đọc gì, làm gì, xong khi nào.

### Phạm vi

Mọi task của D04-03, nhóm theo phân hệ (chương 1 là phần nền dùng chung), trong mỗi phân hệ nhóm theo lane.

### Người đọc

Trưởng nhóm kỹ thuật, kỹ sư, người điều phối phiên AI, kiểm thử viên; hội đồng thẩm định chỉ cần phần Tóm tắt.

### Thuật ngữ và chữ viết tắt

Theo D04-03 mục Thuật ngữ: task, lane, phase, cấp, cỡ S/M/L, mở khóa.

### Tài liệu tham chiếu

D04-03 (luật sinh, mã task), D02-05 (story, epic, wave), D04-02 (cổng CI), D05-01 (cổng RG).

### Cấu trúc tài liệu

Chương 1 là task nền (mã `TK-*-00-*`), chương 2 đến 21 là PH-01 đến PH-20. Mỗi bảng có các cột: Mã, Phase, Tên, Dẫn chiếu, Phụ thuộc (trực tiếp), Cỡ, Cấp (vị trí trên chuỗi phụ thuộc toàn kế hoạch).

## 1. Phần nền dùng chung

Phần nền gồm task viết tay (số 1xx) và task sinh: thành phần design system (`TK-DS-00-2nn` nguyên tử, `3nn` phức hợp), mẫu màn (`4nn`), và hành vi dùng chung FR-00 (`TK-BE-00-0nn`, `TK-FE-00-0nn`, số theo FR-00).

### 1.1. Đặc tả máy đọc và hợp đồng (SPEC)

Lane SPEC có 6 task ở PD0; cổng kiểm chính G1, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SPEC-00-101 | PD0 | Tổng quát hóa bộ công cụ gói đặc tả cho 20 phân hệ | K-GOI-DAC-TA; datahub/spec/PH07; datahub/tools | TK-INF-00-101 | M | 2 |
| TK-SPEC-00-102 | PD0 | Cổng G1 đặc tả cho mọi spec/PHnn trong CI | TU-VAN §cổng G1; build/tools/chay_ddl.py, kiem_tra_gherkin.mjs | TK-SPEC-00-101, TK-INF-00-105 | S | 3 |
| TK-SPEC-00-103 | PD0 | Harness phiên AI: khởi tạo, viết mã, đánh giá | TU-VAN-phat-trien-100-AI; datahub/AGENTS.md §7; datahub/spec/PH07/so-do-lat-cat.md | TK-SPEC-00-101 | M | 3 |
| TK-SPEC-00-104 | PD0 | Dọn lỗi tài liệu còn ghi ngoại lệ trước khi khóa hợp đồng | build/tools/kiem_tra_ma.py; D00-03-01 | — | M | 1 |
| TK-SPEC-00-105 | PD0 | Hợp đồng dùng chung contracts/common | D00-04 §4 (Lỗi REST, Lỗi nền ERR-00, Topic, CloudEvents); D04-01 CC-ERR, CC-TX | TK-SPEC-00-104 | M | 2 |
| TK-SPEC-00-106 | PD0 | Chuỗi sinh mã từ hợp đồng | D04-01 CC-GEN-02, CC-FE-05; datahub/web/packages/api-client | TK-SPEC-00-105 | M | 3 |

: Task lane SPEC của phần nền

### 1.2. Hạ tầng và DevOps (INF)

Lane INF có 13 task ở PD0, PD1, PD6, PD7; cổng kiểm chính CI-7, CI-8, RG-1. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-INF-00-101 | PD0 | Bố cục cây mã datahub/ cho cả 8 DU | datahub/AGENTS.md §4; D04-01 §3; D04-02 §5.2, §8.2; D03-01 §4.3 | — | M | 1 |
| TK-INF-00-102 | PD0 | Cổng CI-1 và CI-2 dạng workflow tái dùng theo đường dẫn | D04-02 §6.1 CI-1, CI-2; NFR-00-054 | TK-INF-00-101 | M | 2 |
| TK-INF-00-103 | PD0 | Cổng CI-3 kiểm thử tích hợp và rò rỉ tenant | D04-02 §6.1 CI-3; D04-01 CC-TEST-01, 03; FR-00-011 | TK-INF-00-102 | M | 3 |
| TK-INF-00-104 | PD0 | Cổng CI-4 độ phủ và CI-6 giao diện | D04-02 §6.1 CI-4, CI-6; NFR-00-053, NFR-00-045 | TK-INF-00-102 | S | 3 |
| TK-INF-00-105 | PD0 | Cổng CI-5 hợp đồng | D04-02 §6.1 CI-5; D04-01 CC-API-01…04; NFR-00-055 | TK-INF-00-101 | M | 2 |
| TK-INF-00-106 | PD0 | Cổng CI-7, CI-8, CI-9 | D04-02 §6.1 CI-7…9, §10; datahub/tools/g5_bao_mat.sh | TK-INF-00-102 | M | 3 |
| TK-INF-00-107 | PD0 | Môi trường phát triển cục bộ (compose) | D03-09 §môi trường DEV; D04-02 §8.2; ADR-003…006, ADR-012 | TK-INF-00-101 | M | 2 |
| TK-INF-00-108 | PD0 | Nền K8s: Kustomize/Helm cho DU, namespace, vùng mạng | D03-09; D03-07 SEC-10…19 | TK-INF-00-101 | L | 2 |
| TK-INF-00-109 | PD0 | GitOps Argo CD, kho cấu hình và Kyverno | D04-02 §10; ADR-068; D03-09 | TK-INF-00-108, TK-INF-00-106 | M | 4 |
| TK-INF-00-110 | PD0 | Renovate và chính sách ghim phiên bản | D04-02 §8; Q354 | TK-INF-00-101 | S | 2 |
| TK-INF-00-111 | PD1 | Môi trường DEV và TEST dùng chung | D03-09; D05-01 RG-1 | TK-INF-00-109, TK-OPS-00-101 | M | 5 |
| TK-INF-00-112 | PD6 | Môi trường STAGING, PERF, PROD và DR tỉnh thí điểm | D03-09; ADR-034; D05-01 RG-3 | TK-INF-00-111 | L | 6 |
| TK-INF-00-130 | PD7 | Bàn giao mã nguồn sang GitLab on-prem | Q353; D04-02 | TK-OPS-00-121 | M | 8 |

: Task lane INF của phần nền

### 1.3. Bảo mật và phân quyền (SEC)

Lane SEC có 9 task ở PD1, PD6; cổng kiểm chính CI-2, CI-7, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SEC-00-101 | PD1 | Keycloak: realm theo tenant, client, chính sách mật khẩu và phiên | ADR-006; D03-07 SEC-20…29; TCVN 14423:2026 | TK-INF-00-107 | M | 3 |
| TK-SEC-00-102 | PD1 | OPA: khung bundle và quy ước Rego PERM-* | ADR-006; D02-08; D04-01 CC-SEC-08 | TK-INF-00-102 | M | 3 |
| TK-SEC-00-103 | PD1 | OpenBao: khóa theo tenant, ký, mã hóa cột | ADR-012; D03-07 SEC-30…39; D00-04 §4 (khóa OpenBao) | TK-INF-00-107 | M | 3 |
| TK-SEC-00-104 | PD1 | APISIX + Coraza: lớp biên ngoài và cổng trong | ADR-005, ADR-033; D03-07 SEC-10…19 | TK-INF-00-108 | M | 3 |
| TK-SEC-00-105 | PD1 | Ma trận phân quyền thành bộ kiểm thử sinh | D02-08; D04-01 CC-TEST-04 | TK-SEC-00-102, TK-SPEC-00-106 | M | 4 |
| TK-SEC-00-106 | PD1 | Danh mục kiểm tra review bảo mật và đa tenant vào mẫu PR | D04-02 §5.2, §5.4, §5.5; TU-VAN §G6 | TK-INF-00-101 | S | 2 |
| TK-SEC-00-110 | PD6 | Kiểm thử xâm nhập độc lập | D03-07; D05-01 | TK-QA-00-110, TK-SEC-06-002, TK-SEC-08-002, TK-SEC-09-002, TK-SEC-11-002, TK-SEC-15-002, TK-SEC-16-002, TK-SEC-17-002, TK-SEC-19-002 | L | 26 |
| TK-SEC-00-111 | PD6 | Bằng chứng hồ sơ cấp độ 3 | D03-08; D03-07 SEC-01…99; ADR-030 | TK-SEC-00-110 | M | 27 |
| TK-SEC-00-112 | PD6 | Bằng chứng đánh giá tác động dữ liệu cá nhân | PH-09; Luật BVDLCN 91/2025 | TK-SEC-00-110 | M | 27 |

: Task lane SEC của phần nền

### 1.4. Backend và API (BE)

Lane BE có 57 task ở PD1; cổng kiểm chính CI-1…CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-BE-00-101 | PD1 | dh-kernel-web: lỗi RFC 9457, mã ERR, tương quan yêu cầu | D04-01 CC-ERR-01…04, CC-TX-04; D00-04 §4 | TK-SPEC-00-105, TK-INF-00-102 | M | 3 |
| TK-BE-00-102 | PD1 | dh-kernel-security: JWT, ngữ cảnh tenant, kiểm quyền | D04-01 CC-GEN-03, CC-SEC-08, CC-TX-02; FR-00-010 | TK-BE-00-101, TK-SEC-00-101, TK-SEC-00-102 | M | 4 |
| TK-BE-00-103 | PD1 | dh-kernel-persistence: RLS theo giao dịch, khóa lạc quan, Liquibase | D04-01 CC-TX-02, CC-SQL-11; D00-01 §5; datahub/spec/PH07/san-sang.md SS-07-07 | TK-BE-00-101 | M | 4 |
| TK-BE-00-104 | PD1 | dh-kernel-idempotency | D04-01 CC-TX-05, 06 | TK-BE-00-103 | S | 5 |
| TK-BE-00-105 | PD1 | dh-kernel-messaging: outbox, inbox, CloudEvents trên Kafka | ADR-004; D00-04 §4 (Topic, CloudEvents, DLQ); D03-01 §7.4.3 | TK-BE-00-103, TK-INF-00-107 | L | 5 |
| TK-BE-00-106 | PD1 | dh-kernel-audit: ghi kiểm toán chuẩn | FR-00 nhóm E; D04-01 CC-LOG-01, 04; D03-07 SEC-60…67 | TK-BE-00-105 | M | 6 |
| TK-BE-00-107 | PD1 | dh-kernel-param: khách kho tham số | ADR-180; BR-18-006; D00-04 §3.1 (Tham số cấu hình) | TK-BE-00-101 | S | 4 |
| TK-BE-00-108 | PD1 | dh-kernel-test: bộ kiểm thử dùng chung | D04-01 CC-TEST-03, 04; D00-04 §3.1 (Tenant); bài học gitleaks lát cắt PH-07 | TK-BE-00-102, TK-BE-00-103, TK-SEC-00-105 | M | 5 |
| TK-BE-00-109 | PD1 | dh-kernel-observability | D04-01 CC-LOG-01…04; D03-09 (quan sát) | TK-BE-00-101 | S | 4 |
| TK-BE-00-110 | PD1 | dh-kernel-file: lưu tệp đối tượng | D00-04 §4 (bucket); Q306, Q347 | TK-BE-00-103 | S | 5 |
| TK-BE-00-111 | PD1 | Khung Camel Quarkus cho dh-runtime | ADR-002, ADR-061; D03-01 §4.3 dh-runtime | TK-BE-00-105, TK-BE-00-109 | L | 6 |
| TK-BE-00-121 | PD1 | Khung DU dh-connect (PH-01, 02, 03, 15 phần máy chủ) | D03-01 §4.3 dh-connect | TK-BE-00-102, TK-BE-00-106, TK-BE-00-109, TK-INF-00-108 | S | 7 |
| TK-BE-00-122 | PD1 | Khung DU dh-integration (PH-04, 05, 10, 14 control plane) | D03-01 §4.3 dh-integration; D04-02 tóm tắt (4) | TK-BE-00-121, TK-INF-00-109 | S | 8 |
| TK-BE-00-123 | PD1 | Khung DU dh-runtime | D03-01 §4.3 dh-runtime | TK-BE-00-111, TK-INF-00-109 | S | 7 |
| TK-BE-00-124 | PD1 | Tách nhân dùng chung khỏi dh-data | datahub/services/dh-data; datahub/spec/PH07 | TK-BE-00-108, TK-BE-00-121 | M | 8 |
| TK-BE-00-125 | PD1 | Khung DU dh-platform (PH-11, 12, 13, 16, 18, 20) | D03-01 §4.3 dh-platform | TK-BE-00-121 | S | 8 |
| TK-BE-00-126 | PD1 | Khung DU dh-portal, dh-payment, dh-assist | D03-01 §4.3; Q340 | TK-BE-00-121 | S | 8 |
| TK-BE-00-001 | PD1 | FR-00-001 Đăng nhập một lần qua Keycloak (phía máy chủ, thư viện nhân) | FR-00-001; US-00-001; EP-00-A | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110, TK-INT-00-102 | L | 7 |
| TK-BE-00-002 | PD1 | FR-00-002 Bắt buộc xác thực hai yếu tố cho vai trò quản trị, duyệt (phía máy chủ, thư viện nhân) | FR-00-002; US-00-002; EP-00-A | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | M | 7 |
| TK-BE-00-003 | PD1 | FR-00-003 Tự khóa phiên khi không thao tác (phía máy chủ, thư viện nhân) | FR-00-003; US-00-003; EP-00-A | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | S | 7 |
| TK-BE-00-004 | PD1 | FR-00-004 Chọn và đổi tenant làm việc (phía máy chủ, thư viện nhân) | FR-00-004; US-00-004; EP-00-A | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | S | 7 |
| TK-BE-00-005 | PD1 | FR-00-005 Xem và thu hồi phiên đăng nhập của mình (phía máy chủ, thư viện nhân) | FR-00-005; US-00-005; EP-00-A | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | S | 7 |
| TK-BE-00-010 | PD1 | FR-00-010 Gắn bản ghi với tenant từ ngữ cảnh xác thực (phía máy chủ, thư viện nhân) | FR-00-010; US-00-010; EP-00-B | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | S | 7 |
| TK-BE-00-011 | PD1 | FR-00-011 Không rò rỉ dữ liệu giữa các tenant (phía máy chủ, thư viện nhân) | FR-00-011; US-00-011; EP-00-B | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | S | 7 |
| TK-BE-00-012 | PD1 | FR-00-012 Truy cập liên tenant có lý do và kiểm toán (phía máy chủ, thư viện nhân) | FR-00-012; US-00-012; EP-00-B | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | S | 7 |
| TK-BE-00-020 | PD1 | FR-00-020 Tìm kiếm từ khóa không phân biệt hoa thường và dấu (phía máy chủ, thư viện nhân) | FR-00-020; US-00-020; EP-00-C | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | S | 7 |
| TK-BE-00-021 | PD1 | FR-00-021 Phân trang phía máy chủ (phía máy chủ, thư viện nhân) | FR-00-021; US-00-021; EP-00-C | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | S | 7 |
| TK-BE-00-022 | PD1 | FR-00-022 Sắp xếp và giữ trạng thái danh sách trên URL (phía máy chủ, thư viện nhân) | FR-00-022; US-00-022; EP-00-C | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | S | 7 |
| TK-BE-00-023 | PD1 | FR-00-023 Bộ lọc nâng cao nhiều giá trị và khoảng thời gian (phía máy chủ, thư viện nhân) | FR-00-023; US-00-023; EP-00-C | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | S | 7 |
| TK-BE-00-024 | PD1 | FR-00-024 Lưu bộ lọc thường dùng (phía máy chủ, thư viện nhân) | FR-00-024; US-00-024; EP-00-C | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | S | 7 |
| TK-BE-00-030 | PD1 | FR-00-030 Xuất Excel và CSV theo bộ lọc hiện tại (phía máy chủ, thư viện nhân) | FR-00-030; US-00-030; EP-00-D | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | S | 7 |
| TK-BE-00-031 | PD1 | FR-00-031 Xuất lớn chạy nền, có hạn tải (phía máy chủ, thư viện nhân) | FR-00-031; US-00-031; EP-00-D | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | S | 7 |
| TK-BE-00-032 | PD1 | FR-00-032 Nhập tệp có xem trước, ghi tất cả hoặc không (phía máy chủ, thư viện nhân) | FR-00-032; US-00-032; EP-00-D | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | L | 7 |
| TK-BE-00-033 | PD1 | FR-00-033 Cung cấp tệp mẫu nhập (phía máy chủ, thư viện nhân) | FR-00-033; US-00-033; EP-00-D | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | S | 7 |
| TK-BE-00-034 | PD1 | FR-00-034 Che trường Nhạy cảm trong dữ liệu xuất (phía máy chủ, thư viện nhân) | FR-00-034; US-00-034; EP-00-D | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | S | 7 |
| TK-BE-00-040 | PD1 | FR-00-040 Phạm vi thao tác phải ghi kiểm toán (phía máy chủ, thư viện nhân) | FR-00-040; US-00-040; EP-00-E | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | S | 7 |
| TK-BE-00-041 | PD1 | FR-00-041 Nội dung bắt buộc của bản ghi kiểm toán (phía máy chủ, thư viện nhân) | FR-00-041; US-00-041; EP-00-E | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | S | 7 |
| TK-BE-00-042 | PD1 | FR-00-042 Nhật ký không sửa, không xóa, có chuỗi băm (phía máy chủ, thư viện nhân) | FR-00-042; US-00-042; EP-00-E | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | S | 7 |
| TK-BE-00-043 | PD1 | FR-00-043 Tab "Lịch sử" trên màn chi tiết đối tượng (phía máy chủ, thư viện nhân) | FR-00-043; US-00-043; EP-00-E | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | S | 7 |
| TK-BE-00-050 | PD1 | FR-00-050 Xác nhận và lý do cho thao tác phá hủy, ảnh hưởng vận hành (phía máy chủ, thư viện nhân) | FR-00-050; US-00-050; EP-00-F | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | S | 7 |
| TK-BE-00-051 | PD1 | FR-00-051 Xóa mềm và khôi phục (phía máy chủ, thư viện nhân) | FR-00-051; US-00-051; EP-00-F | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | M | 7 |
| TK-BE-00-052 | PD1 | FR-00-052 Phát hiện xung đột khi hai người sửa cùng đối tượng (phía máy chủ, thư viện nhân) | FR-00-052; US-00-052; EP-00-F | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | S | 7 |
| TK-BE-00-053 | PD1 | FR-00-053 Nhãn trạng thái thống nhất và hành động theo trạng thái (phía máy chủ, thư viện nhân) | FR-00-053; US-00-053; EP-00-F | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | S | 7 |
| TK-BE-00-054 | PD1 | FR-00-054 Thao tác chạy lâu chạy nền, có tiến độ (phía máy chủ, thư viện nhân) | FR-00-054; US-00-054; EP-00-F | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | S | 7 |
| TK-BE-00-060 | PD1 | FR-00-060 Trung tâm thông báo trong ứng dụng (phía máy chủ, thư viện nhân) | FR-00-060; US-00-060; EP-00-G | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | S | 7 |
| TK-BE-00-061 | PD1 | FR-00-061 Chọn kênh nhận theo loại thông báo (phía máy chủ, thư viện nhân) | FR-00-061; US-00-061; EP-00-G | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110, TK-INT-00-104 | S | 7 |
| TK-BE-00-062 | PD1 | FR-00-062 Thư thông báo chỉ chứa liên kết, không chứa dữ liệu (phía máy chủ, thư viện nhân) | FR-00-062; US-00-062; EP-00-G | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110, TK-INT-00-104 | S | 7 |
| TK-BE-00-070 | PD1 | FR-00-070 Hộp "Việc của tôi" tổng hợp từ mọi phân hệ (phía máy chủ, thư viện nhân) | FR-00-070; US-00-070; EP-00-H | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | S | 7 |
| TK-BE-00-071 | PD1 | FR-00-071 Nguyên tắc bốn mắt: người tạo không tự duyệt (phía máy chủ, thư viện nhân) | FR-00-071; US-00-071; EP-00-H | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | S | 7 |
| TK-BE-00-072 | PD1 | FR-00-072 Ý kiến bắt buộc khi duyệt, lý do bắt buộc khi từ chối (phía máy chủ, thư viện nhân) | FR-00-072; US-00-072; EP-00-H | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | M | 7 |
| TK-BE-00-080 | PD1 | FR-00-080 Thông báo lỗi tiếng Việt, có mã lỗi và mã truy vết (phía máy chủ, thư viện nhân) | FR-00-080; US-00-080; EP-00-I | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | S | 7 |
| TK-BE-00-081 | PD1 | FR-00-081 Hiển thị lỗi kiểm tra hợp lệ tại trường (phía máy chủ, thư viện nhân) | FR-00-081; US-00-081; EP-00-I | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | S | 7 |
| TK-BE-00-082 | PD1 | FR-00-082 Trợ giúp theo ngữ cảnh liên kết tới HDSD (phía máy chủ, thư viện nhân) | FR-00-082; US-00-082; EP-00-I | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | S | 7 |
| TK-BE-00-090 | PD1 | FR-00-090 Di trú dữ liệu của hệ cũ (phía máy chủ, thư viện nhân) | FR-00-090; US-00-090; EP-00-I | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | S | 7 |
| TK-BE-00-091 | PD1 | FR-00-091 Sửa lỗi thiết kế dữ liệu cũ khi di trú (phía máy chủ, thư viện nhân) | FR-00-091; US-00-091; EP-00-I | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | S | 7 |
| TK-BE-00-092 | PD1 | FR-00-092 Báo cáo đối chiếu sau mỗi lần di trú (phía máy chủ, thư viện nhân) | FR-00-092; US-00-092; EP-00-I | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | S | 7 |
| TK-BE-00-093 | PD1 | FR-00-093 Không di trú nguyên trạng thông tin xác thực (phía máy chủ, thư viện nhân) | FR-00-093; US-00-093; EP-00-I | TK-BE-00-106, TK-BE-00-104, TK-BE-00-107, TK-BE-00-108, TK-BE-00-109, TK-BE-00-110 | S | 7 |

: Task lane BE của phần nền

### 1.5. Design system (DS)

Lane DS có 150 task ở PD1; cổng kiểm chính CI-6, CI-9. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-DS-00-101 | PD1 | Design token thành biến CSS và theme antd v6 | D03-05-02; ADR-020; D04-01 CC-FE-13 | TK-INF-00-101 | M | 2 |
| TK-DS-00-102 | PD1 | Vật liệu Liquid Glass | D03-05-01; ADR-020 | TK-DS-00-101 | M | 3 |
| TK-DS-00-103 | PD1 | Biểu tượng Lucide và gói i18n vi-VN | ADR-022; D04-01 CC-FE-10 | TK-DS-00-101 | S | 3 |
| TK-DS-00-104 | PD1 | Storybook, kiểm thử thành phần và axe | D03-05-03 §2.1; D04-01 CC-FE-11 | TK-DS-00-101, TK-INF-00-104 | S | 4 |
| TK-DS-00-201 | PD1 | Thành phần CMP-Button | D03-05-03 mục CMP-Button CMP-Button | TK-DS-00-102, TK-DS-00-103, TK-DS-00-104 | S | 5 |
| TK-DS-00-202 | PD1 | Thành phần CMP-IconButton | D03-05-03 mục CMP-IconButton CMP-IconButton | TK-DS-00-201 | S | 6 |
| TK-DS-00-203 | PD1 | Thành phần CMP-Link | D03-05-03 mục CMP-Link CMP-Link | TK-DS-00-201 | S | 6 |
| TK-DS-00-204 | PD1 | Thành phần CMP-CopyButton | D03-05-03 mục CMP-CopyButton CMP-CopyButton | TK-DS-00-202 | S | 7 |
| TK-DS-00-205 | PD1 | Thành phần CMP-Icon | D03-05-03 mục CMP-Icon CMP-Icon | TK-DS-00-202 | S | 7 |
| TK-DS-00-206 | PD1 | Thành phần CMP-Text | D03-05-03 mục CMP-Text CMP-Text | TK-DS-00-204 | S | 8 |
| TK-DS-00-207 | PD1 | Thành phần CMP-Heading | D03-05-03 mục CMP-Heading CMP-Heading | TK-DS-00-206 | S | 9 |
| TK-DS-00-208 | PD1 | Thành phần CMP-Kbd | D03-05-03 mục CMP-Kbd CMP-Kbd | TK-DS-00-102, TK-DS-00-103, TK-DS-00-104 | S | 5 |
| TK-DS-00-209 | PD1 | Thành phần CMP-CodeText | D03-05-03 mục CMP-CodeText CMP-CodeText | TK-DS-00-204 | S | 8 |
| TK-DS-00-210 | PD1 | Thành phần CMP-Divider | D03-05-03 mục CMP-Divider CMP-Divider | TK-DS-00-102, TK-DS-00-103, TK-DS-00-104 | S | 5 |
| TK-DS-00-211 | PD1 | Thành phần CMP-StatusTag | D03-05-03 mục CMP-StatusTag CMP-StatusTag | TK-DS-00-102, TK-DS-00-103, TK-DS-00-104 | S | 5 |
| TK-DS-00-212 | PD1 | Thành phần CMP-Tag | D03-05-03 mục CMP-Tag CMP-Tag | TK-DS-00-202, TK-DS-00-211 | S | 7 |
| TK-DS-00-213 | PD1 | Thành phần CMP-Badge | D03-05-03 mục CMP-Badge CMP-Badge | TK-DS-00-211 | S | 6 |
| TK-DS-00-214 | PD1 | Thành phần CMP-StatusDot | D03-05-03 mục CMP-StatusDot CMP-StatusDot | TK-DS-00-211 | S | 6 |
| TK-DS-00-215 | PD1 | Thành phần CMP-Avatar | D03-05-03 mục CMP-Avatar CMP-Avatar | TK-DS-00-102, TK-DS-00-103, TK-DS-00-104 | S | 5 |
| TK-DS-00-216 | PD1 | Thành phần CMP-AvatarGroup | D03-05-03 mục CMP-AvatarGroup CMP-AvatarGroup | TK-DS-00-215 | S | 6 |
| TK-DS-00-217 | PD1 | Thành phần CMP-Spinner | D03-05-03 mục CMP-Spinner CMP-Spinner | TK-DS-00-102, TK-DS-00-103, TK-DS-00-104 | S | 5 |
| TK-DS-00-218 | PD1 | Thành phần CMP-Skeleton | D03-05-03 mục CMP-Skeleton CMP-Skeleton | TK-DS-00-217 | S | 6 |
| TK-DS-00-219 | PD1 | Thành phần CMP-ProgressBar | D03-05-03 mục CMP-ProgressBar CMP-ProgressBar | TK-DS-00-102, TK-DS-00-103, TK-DS-00-104 | S | 5 |
| TK-DS-00-220 | PD1 | Thành phần CMP-Tooltip | D03-05-03 mục CMP-Tooltip CMP-Tooltip | TK-DS-00-202, TK-DS-00-208 | S | 7 |
| TK-DS-00-221 | PD1 | Thành phần CMP-SaveIndicator | D03-05-03 mục CMP-SaveIndicator CMP-SaveIndicator | TK-DS-00-205, TK-DS-00-217, TK-DS-00-206 | S | 9 |
| TK-DS-00-222 | PD1 | Thành phần CMP-Input | D03-05-03 mục CMP-Input CMP-Input | TK-DS-00-205 | S | 8 |
| TK-DS-00-223 | PD1 | Thành phần CMP-SecretField | D03-05-03 mục CMP-SecretField CMP-SecretField | TK-DS-00-204 | S | 8 |
| TK-DS-00-224 | PD1 | Thành phần CMP-TextArea | D03-05-03 mục CMP-TextArea CMP-TextArea | TK-DS-00-208 | S | 6 |
| TK-DS-00-225 | PD1 | Thành phần CMP-NumberInput | D03-05-03 mục CMP-NumberInput CMP-NumberInput | TK-DS-00-102, TK-DS-00-103, TK-DS-00-104 | S | 5 |
| TK-DS-00-226 | PD1 | Thành phần CMP-Select | D03-05-03 mục CMP-Select CMP-Select | TK-DS-00-217, TK-DS-00-212 | S | 8 |
| TK-DS-00-227 | PD1 | Thành phần CMP-TreeSelect | D03-05-03 mục CMP-TreeSelect CMP-TreeSelect | TK-DS-00-226 | S | 9 |
| TK-DS-00-228 | PD1 | Thành phần CMP-Checkbox | D03-05-03 mục CMP-Checkbox CMP-Checkbox | TK-DS-00-102, TK-DS-00-103, TK-DS-00-104 | S | 5 |
| TK-DS-00-229 | PD1 | Thành phần CMP-Radio | D03-05-03 mục CMP-Radio CMP-Radio | TK-DS-00-102, TK-DS-00-103, TK-DS-00-104 | S | 5 |
| TK-DS-00-230 | PD1 | Thành phần CMP-Switch | D03-05-03 mục CMP-Switch CMP-Switch | TK-DS-00-102, TK-DS-00-103, TK-DS-00-104 | S | 5 |
| TK-DS-00-231 | PD1 | Thành phần CMP-SegmentedControl | D03-05-03 mục CMP-SegmentedControl CMP-SegmentedControl | TK-DS-00-229 | S | 6 |
| TK-DS-00-232 | PD1 | Thành phần CMP-DatePicker | D03-05-03 mục CMP-DatePicker CMP-DatePicker | TK-DS-00-102, TK-DS-00-103, TK-DS-00-104 | S | 5 |
| TK-DS-00-233 | PD1 | Thành phần CMP-DateRangePicker | D03-05-03 mục CMP-DateRangePicker CMP-DateRangePicker | TK-DS-00-232 | S | 6 |
| TK-DS-00-234 | PD1 | Thành phần CMP-Upload | D03-05-03 mục CMP-Upload CMP-Upload | TK-DS-00-202, TK-DS-00-219, TK-DS-00-214 | S | 7 |
| TK-DS-00-235 | PD1 | Thành phần CMP-RadioCard | D03-05-03 mục CMP-RadioCard CMP-RadioCard | TK-DS-00-228, TK-DS-00-205, TK-DS-00-231 | S | 8 |
| TK-DS-00-236 | PD1 | Thành phần CMP-CronPicker | D03-05-03 mục CMP-CronPicker CMP-CronPicker | TK-DS-00-228, TK-DS-00-232, TK-DS-00-222, TK-DS-00-225, TK-DS-00-231, TK-DS-00-226 | S | 9 |
| TK-DS-00-237 | PD1 | Thành phần CMP-ExpressionField | D03-05-03 mục CMP-ExpressionField CMP-ExpressionField | TK-DS-00-226 | S | 9 |
| TK-DS-00-238 | PD1 | Thành phần CMP-SecretRefField | D03-05-03 mục CMP-SecretRefField CMP-SecretRefField | TK-DS-00-209, TK-DS-00-223, TK-DS-00-226 | S | 9 |
| TK-DS-00-239 | PD1 | Thành phần CMP-ResourceSelect | D03-05-03 mục CMP-ResourceSelect CMP-ResourceSelect | TK-DS-00-226, TK-DS-00-214 | S | 9 |
| TK-DS-00-240 | PD1 | Thành phần CMP-RangeSlider | D03-05-03 mục CMP-RangeSlider CMP-RangeSlider | TK-DS-00-233, TK-DS-00-225 | S | 7 |
| TK-DS-00-241 | PD1 | Thành phần CMP-TimeRangePicker | D03-05-03 mục CMP-TimeRangePicker CMP-TimeRangePicker | TK-DS-00-236, TK-DS-00-233 | S | 10 |
| TK-DS-00-242 | PD1 | Thành phần CMP-Timestamp | D03-05-03 mục CMP-Timestamp CMP-Timestamp | TK-DS-00-220 | S | 8 |
| TK-DS-00-243 | PD1 | Thành phần CMP-Duration | D03-05-03 mục CMP-Duration CMP-Duration | TK-DS-00-102, TK-DS-00-103, TK-DS-00-104 | S | 5 |
| TK-DS-00-244 | PD1 | Thành phần CMP-Money | D03-05-03 mục CMP-Money CMP-Money | TK-DS-00-102, TK-DS-00-103, TK-DS-00-104 | S | 5 |
| TK-DS-00-245 | PD1 | Thành phần CMP-Identifier | D03-05-03 mục CMP-Identifier CMP-Identifier | TK-DS-00-209 | S | 9 |
| TK-DS-00-246 | PD1 | Thành phần CMP-MaskedValue | D03-05-03 mục CMP-MaskedValue CMP-MaskedValue | TK-DS-00-238 | S | 10 |
| TK-DS-00-301 | PD1 | Thành phần CMP-FormField | D03-05-04 mục CMP-FormField CMP-FormField | TK-DS-00-232, TK-DS-00-222, TK-DS-00-226, TK-DS-00-220 | M | 9 |
| TK-DS-00-302 | PD1 | Thành phần CMP-Form | D03-05-04 mục CMP-Form CMP-Form | TK-DS-00-102, TK-DS-00-103, TK-DS-00-104 | M | 5 |
| TK-DS-00-303 | PD1 | Thành phần CMP-SearchField | D03-05-04 mục CMP-SearchField CMP-SearchField | TK-DS-00-208, TK-DS-00-217 | M | 6 |
| TK-DS-00-304 | PD1 | Thành phần CMP-FilterBar | D03-05-04 mục CMP-FilterBar CMP-FilterBar | TK-DS-00-213, TK-DS-00-303, TK-DS-00-212 | M | 8 |
| TK-DS-00-305 | PD1 | Thành phần CMP-Breadcrumb | D03-05-04 mục CMP-Breadcrumb CMP-Breadcrumb | TK-DS-00-218 | M | 7 |
| TK-DS-00-306 | PD1 | Thành phần CMP-PageHeader | D03-05-04 mục CMP-PageHeader CMP-PageHeader | TK-DS-00-305, TK-DS-00-207, TK-DS-00-245, TK-DS-00-211 | M | 10 |
| TK-DS-00-307 | PD1 | Thành phần CMP-Tabs | D03-05-04 mục CMP-Tabs CMP-Tabs | TK-DS-00-213, TK-DS-00-231 | M | 7 |
| TK-DS-00-308 | PD1 | Thành phần CMP-Pagination | D03-05-04 mục CMP-Pagination CMP-Pagination | TK-DS-00-102, TK-DS-00-103, TK-DS-00-104 | M | 5 |
| TK-DS-00-309 | PD1 | Thành phần CMP-Alert | D03-05-04 mục CMP-Alert CMP-Alert | TK-DS-00-204 | M | 8 |
| TK-DS-00-310 | PD1 | Thành phần CMP-Banner | D03-05-04 mục CMP-Banner CMP-Banner | TK-DS-00-102, TK-DS-00-103, TK-DS-00-104 | M | 5 |
| TK-DS-00-311 | PD1 | Thành phần CMP-Toast | D03-05-04 mục CMP-Toast CMP-Toast | TK-DS-00-102, TK-DS-00-103, TK-DS-00-104 | M | 5 |
| TK-DS-00-312 | PD1 | Thành phần CMP-Notification | D03-05-04 mục CMP-Notification CMP-Notification | TK-DS-00-242 | M | 9 |
| TK-DS-00-313 | PD1 | Thành phần CMP-EmptyState | D03-05-04 mục CMP-EmptyState CMP-EmptyState | TK-DS-00-102, TK-DS-00-103, TK-DS-00-104 | M | 5 |
| TK-DS-00-314 | PD1 | Thành phần CMP-ResultPage | D03-05-04 mục CMP-ResultPage CMP-ResultPage | TK-DS-00-102, TK-DS-00-103, TK-DS-00-104 | M | 5 |
| TK-DS-00-315 | PD1 | Thành phần CMP-Card | D03-05-04 mục CMP-Card CMP-Card | TK-DS-00-202 | M | 7 |
| TK-DS-00-316 | PD1 | Thành phần CMP-KpiCard | D03-05-04 mục CMP-KpiCard CMP-KpiCard | TK-DS-00-315, TK-DS-00-211 | M | 8 |
| TK-DS-00-317 | PD1 | Thành phần CMP-DescriptionList | D03-05-04 mục CMP-DescriptionList CMP-DescriptionList | TK-DS-00-302, TK-DS-00-245, TK-DS-00-246, TK-DS-00-244, TK-DS-00-242 | M | 11 |
| TK-DS-00-318 | PD1 | Thành phần CMP-Tree | D03-05-04 mục CMP-Tree CMP-Tree | TK-DS-00-102, TK-DS-00-103, TK-DS-00-104 | M | 5 |
| TK-DS-00-319 | PD1 | Thành phần CMP-Transfer | D03-05-04 mục CMP-Transfer CMP-Transfer | TK-DS-00-228 | M | 6 |
| TK-DS-00-320 | PD1 | Thành phần CMP-Chart | D03-05-04 mục CMP-Chart CMP-Chart | TK-DS-00-315, TK-DS-00-231, TK-DS-00-220 | M | 8 |
| TK-DS-00-321 | PD1 | Thành phần CMP-Modal | D03-05-04 mục CMP-Modal CMP-Modal | TK-DS-00-302 | M | 6 |
| TK-DS-00-322 | PD1 | Thành phần CMP-Drawer | D03-05-04 mục CMP-Drawer CMP-Drawer | TK-DS-00-313, TK-DS-00-211 | M | 6 |
| TK-DS-00-323 | PD1 | Thành phần CMP-ConfirmDialog | D03-05-04 mục CMP-ConfirmDialog CMP-ConfirmDialog | TK-DS-00-321 | M | 7 |
| TK-DS-00-324 | PD1 | Thành phần CMP-ReasonDialog | D03-05-04 mục CMP-ReasonDialog CMP-ReasonDialog | TK-DS-00-321, TK-DS-00-226, TK-DS-00-224 | M | 9 |
| TK-DS-00-325 | PD1 | Thành phần CMP-Popover | D03-05-04 mục CMP-Popover CMP-Popover | TK-DS-00-220 | M | 8 |
| TK-DS-00-326 | PD1 | Thành phần CMP-DropdownMenu | D03-05-04 mục CMP-DropdownMenu CMP-DropdownMenu | TK-DS-00-208, TK-DS-00-226 | M | 9 |
| TK-DS-00-327 | PD1 | Thành phần CMP-SessionTimeoutDialog | D03-05-04 mục CMP-SessionTimeoutDialog CMP-SessionTimeoutDialog | TK-DS-00-321, TK-DS-00-219 | M | 7 |
| TK-DS-00-328 | PD1 | Thành phần CMP-DataTable | D03-05-04 mục CMP-DataTable CMP-DataTable | TK-DS-00-309, TK-DS-00-215, TK-DS-00-310, TK-DS-00-323, TK-DS-00-317, TK-DS-00-326, TK-DS-00-313, TK-DS-00-304, TK-DS-00-312, TK-DS-00-308, TK-DS-00-324, TK-DS-00-218 | M | 12 |
| TK-DS-00-329 | PD1 | Thành phần CMP-BulkActionBar | D03-05-04 mục CMP-BulkActionBar CMP-BulkActionBar | TK-DS-00-321 | M | 7 |
| TK-DS-00-330 | PD1 | Thành phần CMP-CodeEditor | D03-05-04 mục CMP-CodeEditor CMP-CodeEditor | TK-DS-00-328 | M | 13 |
| TK-DS-00-331 | PD1 | Thành phần CMP-JsonViewer | D03-05-04 mục CMP-JsonViewer CMP-JsonViewer | TK-DS-00-330, TK-DS-00-318 | M | 14 |
| TK-DS-00-332 | PD1 | Thành phần CMP-LogViewer | D03-05-04 mục CMP-LogViewer CMP-LogViewer | TK-DS-00-331, TK-DS-00-214 | M | 15 |
| TK-DS-00-333 | PD1 | Thành phần CMP-DiffViewer | D03-05-04 mục CMP-DiffViewer CMP-DiffViewer | TK-DS-00-309, TK-DS-00-323 | M | 9 |
| TK-DS-00-334 | PD1 | Thành phần CMP-Steps | D03-05-04 mục CMP-Steps CMP-Steps | TK-DS-00-102, TK-DS-00-103, TK-DS-00-104 | M | 5 |
| TK-DS-00-335 | PD1 | Thành phần CMP-ApprovalPanel | D03-05-04 mục CMP-ApprovalPanel CMP-ApprovalPanel | TK-DS-00-309, TK-DS-00-315, TK-DS-00-324, TK-DS-00-334 | M | 10 |
| TK-DS-00-336 | PD1 | Thành phần CMP-JobProgress | D03-05-04 mục CMP-JobProgress CMP-JobProgress | TK-DS-00-312 | M | 10 |
| TK-DS-00-337 | PD1 | Thành phần CMP-AuditTrail | D03-05-04 mục CMP-AuditTrail CMP-AuditTrail | TK-DS-00-328, TK-DS-00-333 | M | 13 |
| TK-DS-00-338 | PD1 | Thành phần CMP-Timeline | D03-05-04 mục CMP-Timeline CMP-Timeline | TK-DS-00-335, TK-DS-00-337 | M | 14 |
| TK-DS-00-339 | PD1 | Thành phần CMP-FlowCanvas | D03-05-04 mục CMP-FlowCanvas CMP-FlowCanvas | TK-DS-00-309, TK-DS-00-329 | M | 9 |
| TK-DS-00-340 | PD1 | Thành phần CMP-FlowNode | D03-05-04 mục CMP-FlowNode CMP-FlowNode | TK-DS-00-243 | M | 6 |
| TK-DS-00-341 | PD1 | Thành phần CMP-GroupNode | D03-05-04 mục CMP-GroupNode CMP-GroupNode | TK-DS-00-102, TK-DS-00-103, TK-DS-00-104 | M | 5 |
| TK-DS-00-342 | PD1 | Thành phần CMP-StickyNote | D03-05-04 mục CMP-StickyNote CMP-StickyNote | TK-DS-00-224 | M | 7 |
| TK-DS-00-343 | PD1 | Thành phần CMP-NodePalette | D03-05-04 mục CMP-NodePalette CMP-NodePalette | TK-DS-00-303, TK-DS-00-226 | M | 9 |
| TK-DS-00-344 | PD1 | Thành phần CMP-Inspector | D03-05-04 mục CMP-Inspector CMP-Inspector | TK-DS-00-236, TK-DS-00-237, TK-DS-00-321, TK-DS-00-239, TK-DS-00-238, TK-DS-00-230, TK-DS-00-307, TK-DS-00-224 | M | 10 |
| TK-DS-00-345 | PD1 | Thành phần CMP-CanvasControls | D03-05-04 mục CMP-CanvasControls CMP-CanvasControls | TK-DS-00-326 | M | 10 |
| TK-DS-00-346 | PD1 | Thành phần CMP-Minimap | D03-05-04 mục CMP-Minimap CMP-Minimap | TK-DS-00-102, TK-DS-00-103, TK-DS-00-104 | M | 5 |
| TK-DS-00-347 | PD1 | Thành phần CMP-QuickInsert | D03-05-04 mục CMP-QuickInsert CMP-QuickInsert | TK-DS-00-325, TK-DS-00-303 | M | 9 |
| TK-DS-00-348 | PD1 | Thành phần CMP-DesignerToolbar | D03-05-04 mục CMP-DesignerToolbar CMP-DesignerToolbar | TK-DS-00-216, TK-DS-00-326, TK-DS-00-221, TK-DS-00-231 | M | 10 |
| TK-DS-00-349 | PD1 | Thành phần CMP-EntityRail | D03-05-04 mục CMP-EntityRail CMP-EntityRail | TK-DS-00-213 | M | 7 |
| TK-DS-00-350 | PD1 | Thành phần CMP-BottomPanel | D03-05-04 mục CMP-BottomPanel CMP-BottomPanel | TK-DS-00-332, TK-DS-00-307, TK-DS-00-338 | M | 16 |
| TK-DS-00-351 | PD1 | Thành phần CMP-Splitter | D03-05-04 mục CMP-Splitter CMP-Splitter | TK-DS-00-102, TK-DS-00-103, TK-DS-00-104 | M | 5 |
| TK-DS-00-352 | PD1 | Thành phần CMP-AppShell | D03-05-04 mục CMP-AppShell CMP-AppShell | TK-DS-00-310, TK-DS-00-322, TK-DS-00-327 | M | 8 |
| TK-DS-00-353 | PD1 | Thành phần CMP-Topbar | D03-05-04 mục CMP-Topbar CMP-Topbar | TK-DS-00-213, TK-DS-00-306 | M | 11 |
| TK-DS-00-354 | PD1 | Thành phần CMP-Sidebar | D03-05-04 mục CMP-Sidebar CMP-Sidebar | TK-DS-00-213 | M | 7 |
| TK-DS-00-355 | PD1 | Thành phần CMP-TenantSwitcher | D03-05-04 mục CMP-TenantSwitcher CMP-TenantSwitcher | TK-DS-00-245, TK-DS-00-325, TK-DS-00-324, TK-DS-00-303 | M | 10 |
| TK-DS-00-356 | PD1 | Thành phần CMP-UserMenu | D03-05-04 mục CMP-UserMenu CMP-UserMenu | TK-DS-00-215, TK-DS-00-326, TK-DS-00-231 | M | 10 |
| TK-DS-00-357 | PD1 | Thành phần CMP-CommandPalette | D03-05-04 mục CMP-CommandPalette CMP-CommandPalette | TK-DS-00-321 | M | 7 |
| TK-DS-00-358 | PD1 | Thành phần CMP-NotificationCenter | D03-05-04 mục CMP-NotificationCenter CMP-NotificationCenter | TK-DS-00-312, TK-DS-00-325, TK-DS-00-307 | M | 10 |
| TK-DS-00-359 | PD1 | Thành phần CMP-BackgroundTaskTray | D03-05-04 mục CMP-BackgroundTaskTray CMP-BackgroundTaskTray | TK-DS-00-213, TK-DS-00-336, TK-DS-00-325 | M | 11 |
| TK-DS-00-360 | PD1 | Thành phần CMP-ShortcutSheet | D03-05-04 mục CMP-ShortcutSheet CMP-ShortcutSheet | TK-DS-00-321, TK-DS-00-356 | M | 11 |
| TK-DS-00-361 | PD1 | Thành phần CMP-FullscreenBar | D03-05-04 mục CMP-FullscreenBar CMP-FullscreenBar | TK-DS-00-102, TK-DS-00-103, TK-DS-00-104 | M | 5 |
| TK-DS-00-362 | PD1 | Thành phần CMP-StatusBar | D03-05-04 mục CMP-StatusBar CMP-StatusBar | TK-DS-00-213, TK-DS-00-221 | M | 10 |
| TK-DS-00-363 | PD1 | Thành phần CMP-EditableTable | D03-05-04 mục CMP-EditableTable CMP-EditableTable | TK-DS-00-228, TK-DS-00-328, TK-DS-00-232, TK-DS-00-333, TK-DS-00-222, TK-DS-00-225, TK-DS-00-239, TK-DS-00-362 | M | 13 |
| TK-DS-00-364 | PD1 | Thành phần CMP-KeyValueEditor | D03-05-04 mục CMP-KeyValueEditor CMP-KeyValueEditor | TK-DS-00-363, TK-DS-00-237 | M | 14 |
| TK-DS-00-365 | PD1 | Thành phần CMP-DynamicForm | D03-05-04 mục CMP-DynamicForm CMP-DynamicForm | TK-DS-00-363, TK-DS-00-229, TK-DS-00-234 | M | 14 |
| TK-DS-00-366 | PD1 | Thành phần CMP-SchemaTree | D03-05-04 mục CMP-SchemaTree CMP-SchemaTree | TK-DS-00-318 | M | 6 |
| TK-DS-00-367 | PD1 | Thành phần CMP-TreeGrid | D03-05-04 mục CMP-TreeGrid CMP-TreeGrid | TK-DS-00-339 | M | 10 |
| TK-DS-00-368 | PD1 | Thành phần CMP-DiffTable | D03-05-04 mục CMP-DiffTable CMP-DiffTable | TK-DS-00-328, TK-DS-00-333, TK-DS-00-231 | M | 13 |
| TK-DS-00-369 | PD1 | Thành phần CMP-VersionTimeline | D03-05-04 mục CMP-VersionTimeline CMP-VersionTimeline | TK-DS-00-338 | M | 15 |
| TK-DS-00-370 | PD1 | Thành phần CMP-DependencyGraph | D03-05-04 mục CMP-DependencyGraph CMP-DependencyGraph | TK-DS-00-339, TK-DS-00-214 | M | 10 |
| TK-DS-00-371 | PD1 | Thành phần CMP-CommentThread | D03-05-04 mục CMP-CommentThread CMP-CommentThread | TK-DS-00-322, TK-DS-00-338 | M | 15 |
| TK-DS-00-372 | PD1 | Thành phần CMP-DecisionPanel | D03-05-04 mục CMP-DecisionPanel CMP-DecisionPanel | TK-DS-00-335, TK-DS-00-228, TK-DS-00-323 | M | 11 |
| TK-DS-00-373 | PD1 | Thành phần CMP-EnvCard | D03-05-04 mục CMP-EnvCard CMP-EnvCard | TK-DS-00-315, TK-DS-00-243, TK-DS-00-336, TK-DS-00-214 | M | 11 |
| TK-DS-00-374 | PD1 | Thành phần CMP-EmbeddedDashboard | D03-05-04 mục CMP-EmbeddedDashboard CMP-EmbeddedDashboard | TK-DS-00-320 | M | 9 |
| TK-DS-00-375 | PD1 | Thành phần CMP-Wizard | D03-05-04 mục CMP-Wizard CMP-Wizard | TK-DS-00-315, TK-DS-00-317, TK-DS-00-336, TK-DS-00-334 | M | 12 |
| TK-DS-00-376 | PD1 | Thành phần CMP-TraceWaterfall | D03-05-04 mục CMP-TraceWaterfall CMP-TraceWaterfall | TK-DS-00-243, TK-DS-00-367 | M | 11 |
| TK-DS-00-377 | PD1 | Thành phần CMP-HealthGrid | D03-05-04 mục CMP-HealthGrid CMP-HealthGrid | TK-DS-00-315, TK-DS-00-214 | M | 8 |
| TK-DS-00-378 | PD1 | Thành phần CMP-RunbookPanel | D03-05-04 mục CMP-RunbookPanel CMP-RunbookPanel | TK-DS-00-315, TK-DS-00-207, TK-DS-00-224 | M | 10 |
| TK-DS-00-379 | PD1 | Thành phần CMP-IntegrityBadge | D03-05-04 mục CMP-IntegrityBadge CMP-IntegrityBadge | TK-DS-00-309, TK-DS-00-211, TK-DS-00-220 | M | 9 |
| TK-DS-00-380 | PD1 | Thành phần CMP-ScoreMeter | D03-05-04 mục CMP-ScoreMeter CMP-ScoreMeter | TK-DS-00-316, TK-DS-00-219 | M | 9 |
| TK-DS-00-381 | PD1 | Thành phần CMP-RetrySchedulePreview | D03-05-04 mục CMP-RetrySchedulePreview CMP-RetrySchedulePreview | TK-DS-00-309, TK-DS-00-320, TK-DS-00-243 | M | 9 |
| TK-DS-00-382 | PD1 | Thành phần CMP-MarkdownViewer | D03-05-04 mục CMP-MarkdownViewer CMP-MarkdownViewer | TK-DS-00-204 | M | 8 |
| TK-DS-00-383 | PD1 | Thành phần CMP-TocNav | D03-05-04 mục CMP-TocNav CMP-TocNav | TK-DS-00-322 | M | 7 |
| TK-DS-00-384 | PD1 | Thành phần CMP-AssistantPanel | D03-05-04 mục CMP-AssistantPanel CMP-AssistantPanel | TK-DS-00-348, TK-DS-00-368, TK-DS-00-322, TK-DS-00-382, TK-DS-00-325 | M | 14 |
| TK-DS-00-385 | PD1 | Thành phần CMP-CheckResult | D03-05-04 mục CMP-CheckResult CMP-CheckResult | TK-DS-00-315, TK-DS-00-330, TK-DS-00-322, TK-DS-00-243, TK-DS-00-336 | M | 14 |
| TK-DS-00-386 | PD1 | Thành phần CMP-Calendar | D03-05-04 mục CMP-Calendar CMP-Calendar | TK-DS-00-232, TK-DS-00-325, TK-DS-00-338 | M | 15 |
| TK-DS-00-401 | PD1 | Mẫu màn PTN-01 Danh sách | D03-06-00 §4 PTN-01 | TK-FE-00-101, TK-DS-00-329, TK-DS-00-328, TK-DS-00-233, TK-DS-00-322, TK-DS-00-316, TK-DS-00-306, TK-DS-00-325, TK-DS-00-231 | M | 13 |
| TK-DS-00-402 | PD1 | Mẫu màn PTN-02 Chi tiết | D03-06-00 §4 PTN-02 | TK-FE-00-101, TK-DS-00-331, TK-DS-00-306, TK-DS-00-307, TK-DS-00-338 | M | 15 |
| TK-DS-00-403 | PD1 | Mẫu màn PTN-03 Biểu mẫu trang | D03-06-00 §4 PTN-03 | TK-FE-00-101, TK-DS-00-315, TK-DS-00-330, TK-DS-00-301, TK-DS-00-225, TK-DS-00-306, TK-DS-00-230 | M | 14 |
| TK-DS-00-404 | PD1 | Mẫu màn PTN-04 Biểu mẫu nhanh (Drawer/Modal) | D03-06-00 §4 PTN-04 | TK-FE-00-101, TK-DS-00-323, TK-DS-00-322, TK-DS-00-301, TK-DS-00-324, TK-DS-00-223 | M | 10 |
| TK-DS-00-405 | PD1 | Mẫu màn PTN-05 Wizard | D03-06-00 §4 PTN-05 | TK-FE-00-101, TK-DS-00-315, TK-DS-00-328, TK-DS-00-336, TK-DS-00-314, TK-DS-00-334, TK-DS-00-234 | M | 13 |
| TK-DS-00-406 | PD1 | Mẫu màn PTN-06 Dashboard | D03-06-00 §4 PTN-06 | TK-FE-00-101, TK-DS-00-320, TK-DS-00-328, TK-DS-00-316, TK-DS-00-306 | M | 13 |
| TK-DS-00-407 | PD1 | Mẫu màn PTN-07 Designer (canvas) | D03-06-00 §4 PTN-07 | TK-FE-00-101, TK-DS-00-333, TK-DS-00-339, TK-DS-00-340, TK-DS-00-344, TK-DS-00-332, TK-DS-00-343 | M | 16 |
| TK-DS-00-408 | PD1 | Mẫu màn PTN-08 Cây + bảng (master–detail) | D03-06-00 §4 PTN-08 | TK-FE-00-101, TK-DS-00-213, TK-DS-00-317, TK-DS-00-322, TK-DS-00-303, TK-DS-00-318, TK-DS-00-227 | M | 12 |
| TK-DS-00-409 | PD1 | Mẫu màn PTN-09 Nhập dữ liệu có xem trước | D03-06-00 §4 PTN-09 | TK-FE-00-101, TK-DS-00-328, TK-DS-00-336, TK-DS-00-314, TK-DS-00-231, TK-DS-00-334, TK-DS-00-234 | M | 13 |
| TK-DS-00-410 | PD1 | Mẫu màn PTN-10 Hộp việc và duyệt | D03-06-00 §4 PTN-10 | TK-FE-00-101, TK-DS-00-307, TK-DS-00-338 | M | 15 |
| TK-DS-00-411 | PD1 | Mẫu màn PTN-11 Giám sát thời gian thực và tra log | D03-06-00 §4 PTN-11 | TK-FE-00-101, TK-DS-00-320, TK-DS-00-233, TK-DS-00-332, TK-DS-00-230 | M | 16 |
| TK-DS-00-412 | PD1 | Mẫu màn PTN-12 Cài đặt | D03-06-00 §4 PTN-12 | TK-FE-00-101, TK-DS-00-315, TK-DS-00-236, TK-DS-00-306, TK-DS-00-324, TK-DS-00-303, TK-DS-00-238, TK-DS-00-230, TK-DS-00-307, TK-DS-00-311 | M | 11 |
| TK-DS-00-413 | PD1 | Mẫu màn PTN-13 Trang lỗi và trạng thái hệ thống | D03-06-00 §4 PTN-13 | TK-FE-00-101, TK-DS-00-309, TK-DS-00-352, TK-DS-00-207, TK-DS-00-245, TK-DS-00-235, TK-DS-00-314, TK-DS-00-242 | M | 10 |
| TK-DS-00-414 | PD1 | Mẫu màn PTN-14 Tài liệu cổng nhà phát triển | D03-06-00 §4 PTN-14 | TK-FE-00-101, TK-DS-00-322, TK-DS-00-243, TK-DS-00-331, TK-DS-00-231 | M | 15 |

: Task lane DS của phần nền

### 1.6. Giao diện màn hình (FE)

Lane FE có 38 task ở PD1; cổng kiểm chính CI-4, CI-6, CI-9. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-FE-00-101 | PD1 | Khung ứng dụng dh-console | D03-06-00 §2.3, §2.4; D04-01 CC-FE-14 | TK-DS-00-102, TK-DS-00-103 | M | 4 |
| TK-FE-00-102 | PD1 | Đăng nhập OIDC PKCE và quản lý phiên trên giao diện | FR-00 nhóm A; SEC-21; D04-01 CC-FE (không localStorage) | TK-FE-00-101, TK-SEC-00-101 | M | 5 |
| TK-FE-00-103 | PD1 | Lớp gọi API và hiển thị lỗi | D04-01 CC-FE-05, 07, 08 | TK-FE-00-101, TK-SPEC-00-106 | M | 5 |
| TK-FE-00-104 | PD1 | Ngữ cảnh tenant và quyền trên giao diện | FR-00 nhóm B, F; D03-06-00 §3 | TK-FE-00-102 | S | 6 |
| TK-FE-00-105 | PD1 | Khung ứng dụng dh-portal (cổng nhà phát triển) | D03-06-00 §4.17 PTN-14; D03-01 §4.3 dh-portal | TK-FE-00-101 | S | 5 |
| TK-FE-00-001 | PD1 | FR-00-001 Đăng nhập một lần qua Keycloak (phía giao diện) | FR-00-001; US-00-001; Trang đăng nhập của Keycloak theo giao diện tenant; khung ứng dụng D03-06-00 §2.4 (liên kết sâu, quay về sau đăng nhập); trang lỗi PTN-13; luồng OIDC theo SEC-2 | TK-FE-00-103, TK-FE-00-104, TK-BE-00-001, TK-DS-00-413 | M | 11 |
| TK-FE-00-002 | PD1 | FR-00-002 Bắt buộc xác thực hai yếu tố cho vai trò quản trị, duyệt (phía giao diện) | FR-00-002; US-00-002; Trang đăng ký và nhập yếu tố thứ hai của Keycloak; mục "Bảo mật tài khoản" trong Cài đặt cá nhân (PTN-12). | TK-FE-00-103, TK-FE-00-104, TK-BE-00-002, TK-DS-00-412 | M | 12 |
| TK-FE-00-003 | PD1 | FR-00-003 Tự khóa phiên khi không thao tác (phía giao diện) | FR-00-003; US-00-003; Hộp thoại cảnh báo và màn khóa của khung ứng dụng (D03-06-00 §3); tham số phiên ở Cài đặt tenant (PTN-12). | TK-FE-00-103, TK-FE-00-104, TK-BE-00-003, TK-DS-00-412 | S | 12 |
| TK-FE-00-004 | PD1 | FR-00-004 Chọn và đổi tenant làm việc (phía giao diện) | FR-00-004; US-00-004; `CMP-TenantSwitcher` và quy tắc đổi tenant ở D03-06-00 §2.11; xác định tenant từ token ở D03-10 §3. | TK-FE-00-103, TK-FE-00-104, TK-BE-00-004, TK-DS-00-355 | S | 11 |
| TK-FE-00-005 | PD1 | FR-00-005 Xem và thu hồi phiên đăng nhập của mình (phía giao diện) | FR-00-005; US-00-005; Menu tài khoản và trang "Phiên đăng nhập" ở D03-06-00 §2.10 (danh sách theo PTN-01). | TK-FE-00-103, TK-FE-00-104, TK-BE-00-005, TK-DS-00-401 | S | 14 |
| TK-FE-00-011 | PD1 | FR-00-011 Không rò rỉ dữ liệu giữa các tenant (phía giao diện) | FR-00-011; US-00-011; Mọi màn và mọi API; bộ kiểm thử ở D05-01. | TK-FE-00-103, TK-FE-00-104, TK-BE-00-011 | S | 8 |
| TK-FE-00-020 | PD1 | FR-00-020 Tìm kiếm từ khóa không phân biệt hoa thường và dấu (phía giao diện) | FR-00-020; US-00-020; PTN-01 (D03-06-00 §4.4); tham số `q` ở D03-06-00 §2.4. | TK-FE-00-103, TK-FE-00-104, TK-BE-00-020, TK-DS-00-401 | S | 14 |
| TK-FE-00-021 | PD1 | FR-00-021 Phân trang phía máy chủ (phía giao diện) | FR-00-021; US-00-021; PTN-01; tham số `trang`, `co` ở D03-06-00 §2.4; phân trang `page`/`size` ở D00-04 §4. | TK-FE-00-103, TK-FE-00-104, TK-BE-00-021, TK-DS-00-401 | S | 14 |
| TK-FE-00-022 | PD1 | FR-00-022 Sắp xếp và giữ trạng thái danh sách trên URL (phía giao diện) | FR-00-022; US-00-022; PTN-01; tham số `sap-xep` ở D03-06-00 §2.4. | TK-FE-00-103, TK-FE-00-104, TK-BE-00-022, TK-DS-00-401 | S | 14 |
| TK-FE-00-023 | PD1 | FR-00-023 Bộ lọc nâng cao nhiều giá trị và khoảng thời gian (phía giao diện) | FR-00-023; US-00-023; PTN-01; `CMP-FilterBar`; tham số lọc ở D03-06-00 §2.4. | TK-FE-00-103, TK-FE-00-104, TK-BE-00-023, TK-DS-00-401 | S | 14 |
| TK-FE-00-024 | PD1 | FR-00-024 Lưu bộ lọc thường dùng (phía giao diện) | FR-00-024; US-00-024; PTN-01; "Bộ lọc đã lưu" trong menu tài khoản (D03-06-00 §2.10); tham số `bo-loc` ở D03-06-00 §2.4. | TK-FE-00-103, TK-FE-00-104, TK-BE-00-024, TK-DS-00-401 | S | 14 |
| TK-FE-00-030 | PD1 | FR-00-030 Xuất Excel và CSV theo bộ lọc hiện tại (phía giao diện) | FR-00-030; US-00-030; PTN-01 (nút "Xuất" ở thanh công cụ danh sách); API xuất của từng phân hệ theo D03-04. | TK-FE-00-103, TK-FE-00-104, TK-BE-00-030, TK-DS-00-401 | S | 14 |
| TK-FE-00-031 | PD1 | FR-00-031 Xuất lớn chạy nền, có hạn tải (phía giao diện) | FR-00-031; US-00-031; PTN-01; `CMP-JobProgress`; trung tâm thông báo ở D03-06-00 §2.9. | TK-FE-00-103, TK-FE-00-104, TK-BE-00-031, TK-DS-00-401, TK-DS-00-336 | S | 14 |
| TK-FE-00-032 | PD1 | FR-00-032 Nhập tệp có xem trước, ghi tất cả hoặc không (phía giao diện) | FR-00-032; US-00-032; PTN-09 (D03-06-00 §4.12); route `/nhap`. | TK-FE-00-103, TK-FE-00-104, TK-BE-00-032, TK-DS-00-409 | M | 14 |
| TK-FE-00-033 | PD1 | FR-00-033 Cung cấp tệp mẫu nhập (phía giao diện) | FR-00-033; US-00-033; PTN-09 bước 1. | TK-FE-00-103, TK-FE-00-104, TK-BE-00-033, TK-DS-00-409 | S | 14 |
| TK-FE-00-034 | PD1 | FR-00-034 Che trường Nhạy cảm trong dữ liệu xuất (phía giao diện) | FR-00-034; US-00-034; PTN-01 (hộp thoại xuất); `CMP-ReasonDialog`. | TK-FE-00-103, TK-FE-00-104, TK-BE-00-034, TK-DS-00-401 | S | 14 |
| TK-FE-00-040 | PD1 | FR-00-040 Phạm vi thao tác phải ghi kiểm toán (phía giao diện) | FR-00-040; US-00-040; Không có màn riêng; tra cứu ở PH-13; thiết kế ở D03-07 §7. | TK-FE-00-103, TK-FE-00-104, TK-BE-00-040 | S | 8 |
| TK-FE-00-043 | PD1 | FR-00-043 Tab "Lịch sử" trên màn chi tiết đối tượng (phía giao diện) | FR-00-043; US-00-043; PTN-02 (D03-06-00 §4.5), `CMP-Timeline`, `CMP-DiffViewer`; route `/{ma}/lich-su`. | TK-FE-00-103, TK-FE-00-104, TK-BE-00-043, TK-DS-00-402 | S | 16 |
| TK-FE-00-050 | PD1 | FR-00-050 Xác nhận và lý do cho thao tác phá hủy, ảnh hưởng vận hành (phía giao diện) | FR-00-050; US-00-050; `CMP-ConfirmDialog`, `CMP-ReasonDialog` (D03-05-04); hành vi dùng chung D03-06-00 §4.3. | TK-FE-00-103, TK-FE-00-104, TK-BE-00-050, TK-DS-00-323, TK-DS-00-324 | S | 10 |
| TK-FE-00-051 | PD1 | FR-00-051 Xóa mềm và khôi phục (phía giao diện) | FR-00-051; US-00-051; PTN-01 (bộ lọc "Đã xóa"); API xóa `DELETE` và hành động `:restore` theo quy ước ở D00-04 §4. | TK-FE-00-103, TK-FE-00-104, TK-BE-00-051, TK-DS-00-401 | M | 14 |
| TK-FE-00-052 | PD1 | FR-00-052 Phát hiện xung đột khi hai người sửa cùng đối tượng (phía giao diện) | FR-00-052; US-00-052; PTN-03 (D03-06-00 §4.6), `CMP-DiffViewer`; quy ước `If-Match` ở D03-04. | TK-FE-00-103, TK-FE-00-104, TK-BE-00-052, TK-DS-00-403, TK-DS-00-333 | S | 15 |
| TK-FE-00-053 | PD1 | FR-00-053 Nhãn trạng thái thống nhất và hành động theo trạng thái (phía giao diện) | FR-00-053; US-00-053; Bảng trạng thái chuẩn D03-06-00 §4.2; `CMP-StatusTag`. | TK-FE-00-103, TK-FE-00-104, TK-BE-00-053, TK-DS-00-211 | S | 8 |
| TK-FE-00-054 | PD1 | FR-00-054 Thao tác chạy lâu chạy nền, có tiến độ (phía giao diện) | FR-00-054; US-00-054; `CMP-JobProgress`; tab "Tác vụ nền" của trung tâm thông báo (D03-06-00 §2.9). | TK-FE-00-103, TK-FE-00-104, TK-BE-00-054, TK-DS-00-336 | S | 11 |
| TK-FE-00-060 | PD1 | FR-00-060 Trung tâm thông báo trong ứng dụng (phía giao diện) | FR-00-060; US-00-060; `CMP-NotificationCenter`; D03-06-00 §2.9; lịch sử theo PTN-01. | TK-FE-00-103, TK-FE-00-104, TK-BE-00-060, TK-DS-00-401, TK-DS-00-358 | S | 14 |
| TK-FE-00-061 | PD1 | FR-00-061 Chọn kênh nhận theo loại thông báo (phía giao diện) | FR-00-061; US-00-061; Cài đặt cá nhân PTN-12 (D03-06-00 §4.15). | TK-FE-00-103, TK-FE-00-104, TK-BE-00-061, TK-DS-00-412 | S | 12 |
| TK-FE-00-062 | PD1 | FR-00-062 Thư thông báo chỉ chứa liên kết, không chứa dữ liệu (phía giao diện) | FR-00-062; US-00-062; Mẫu thư do PH-18 quản lý; giao diện IF-09. | TK-FE-00-103, TK-FE-00-104, TK-BE-00-062 | S | 8 |
| TK-FE-00-070 | PD1 | FR-00-070 Hộp "Việc của tôi" tổng hợp từ mọi phân hệ (phía giao diện) | FR-00-070; US-00-070; PTN-10 (D03-06-00 §4.13); route `/viec-cua-toi`; D03-06-00 §2.8. | TK-FE-00-103, TK-FE-00-104, TK-BE-00-070, TK-DS-00-410 | S | 16 |
| TK-FE-00-071 | PD1 | FR-00-071 Nguyên tắc bốn mắt: người tạo không tự duyệt (phía giao diện) | FR-00-071; US-00-071; PTN-10; `CMP-ApprovalPanel`. | TK-FE-00-103, TK-FE-00-104, TK-BE-00-071, TK-DS-00-410 | S | 16 |
| TK-FE-00-072 | PD1 | FR-00-072 Ý kiến bắt buộc khi duyệt, lý do bắt buộc khi từ chối (phía giao diện) | FR-00-072; US-00-072; PTN-10; `CMP-ApprovalPanel`, `CMP-ReasonDialog`. | TK-FE-00-103, TK-FE-00-104, TK-BE-00-072, TK-DS-00-410 | M | 16 |
| TK-FE-00-080 | PD1 | FR-00-080 Thông báo lỗi tiếng Việt, có mã lỗi và mã truy vết (phía giao diện) | FR-00-080; US-00-080; Vi văn bản D03-06-00 §5.5; trang lỗi PTN-13; chuẩn lỗi D03-04 §6. | TK-FE-00-103, TK-FE-00-104, TK-BE-00-080, TK-DS-00-413 | S | 11 |
| TK-FE-00-081 | PD1 | FR-00-081 Hiển thị lỗi kiểm tra hợp lệ tại trường (phía giao diện) | FR-00-081; US-00-081; PTN-03 (D03-06-00 §4.6), PTN-04, PTN-05. | TK-FE-00-103, TK-FE-00-104, TK-BE-00-081, TK-DS-00-403, TK-DS-00-404, TK-DS-00-405 | S | 15 |
| TK-FE-00-082 | PD1 | FR-00-082 Trợ giúp theo ngữ cảnh liên kết tới HDSD (phía giao diện) | FR-00-082; US-00-082; Tiêu đề trang của khung ứng dụng (D03-06-00 §5.4); HDSD D06-02. | TK-FE-00-103, TK-FE-00-104, TK-BE-00-082 | S | 8 |
| TK-FE-00-090 | PD1 | FR-00-090 Di trú dữ liệu của hệ cũ (phía giao diện) | FR-00-090; US-00-090; Công cụ di trú của PH-18 (PTN-05 cho cấu hình, PTN-11 cho theo dõi). | TK-FE-00-103, TK-FE-00-104, TK-BE-00-090, TK-DS-00-405, TK-DS-00-411 | S | 17 |

: Task lane FE của phần nền

### 1.7. Tích hợp giữa phân hệ và hệ ngoài (INT)

Lane INT có 7 task ở PD1; cổng kiểm chính CI-3, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-INT-00-101 | PD1 | Giả lập Nền tảng chia sẻ dữ liệu quốc gia (NDXP, Agent Node) và CSDL quốc gia | PH-14; NĐ 278/2025 | TK-INF-00-107 | M | 3 |
| TK-INT-00-102 | PD1 | Giả lập VNeID | PH-12; PH-15 | TK-INF-00-107 | S | 3 |
| TK-INT-00-103 | PD1 | Giả lập PayGov và ngân hàng | PH-19; LGC-PAY | TK-INF-00-107 | M | 3 |
| TK-INT-00-104 | PD1 | Giả lập thư điện tử và SMS | FR-00 nhóm G | TK-INF-00-107 | S | 3 |
| TK-INT-00-105 | PD1 | Giả lập mô hình ngôn ngữ | PH-17 | TK-INF-00-107 | S | 3 |
| TK-INT-00-106 | PD1 | HTTT giả nhiều giao thức | PH-04, PH-05 | TK-INF-00-107 | M | 3 |
| TK-INT-00-107 | PD1 | Nguồn CDC Debezium mẫu | PH-05, PH-10 | TK-INF-00-107 | S | 3 |

: Task lane INT của phần nền

### 1.8. Kiểm thử và đánh giá (QA)

Lane QA có 9 task ở PD1, PD6, PD7; cổng kiểm chính CI-9, RG-2, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-QA-00-101 | PD1 | Khung E2E Playwright và dữ liệu kiểm thử | D05-01; D04-02 CI-9 | TK-INF-00-106, TK-FE-00-102 | M | 6 |
| TK-QA-00-102 | PD1 | Bước Cucumber dùng chung tiếng Việt | D02-05 backlog/gherkin; datahub/AGENTS.md §3 | TK-BE-00-108 | M | 6 |
| TK-QA-00-103 | PD1 | Khung kiểm thử hiệu năng k6 | NFR-20-005; D05-01 (hiệu năng) | TK-INF-00-107 | S | 3 |
| TK-QA-00-110 | PD6 | Kiểm thử tích hợp hệ thống ba luồng chính | D03-01 §7.4; D05-01 RG-2, RG-3 | TK-INF-00-112, TK-QA-01-99, TK-QA-02-99, TK-QA-03-99, TK-QA-04-99, TK-QA-05-99, TK-QA-07-99, TK-QA-10-99, TK-QA-12-99, TK-QA-13-99, TK-QA-14-99, TK-QA-18-99, TK-QA-20-99 | L | 25 |
| TK-QA-00-111 | PD6 | Kiểm thử hiệu năng toàn hệ | NFR-00; NFR-20-005; D02-01 GĐ-01…07 | TK-QA-00-110, TK-QA-00-103 | L | 26 |
| TK-QA-00-120 | PD7 | Viết D05-03 Kế hoạch kiểm thử hiệu năng | Dàn ý D05-03; quy tắc viết sau khi có mã | TK-QA-00-111 | M | 27 |
| TK-QA-00-121 | PD7 | Viết D05-04 Kế hoạch kiểm thử bảo mật | Dàn ý D05-04 | TK-SEC-00-110 | M | 27 |
| TK-QA-00-122 | PD7 | Viết D05-05 Kế hoạch UAT | D05-02 (UAT-nn); D05-01 RG-4 | TK-QA-00-110 | M | 26 |
| TK-QA-00-123 | PD7 | Chạy UAT tại tỉnh thí điểm | D05-01 RG-4 | TK-QA-00-122, TK-OPS-00-110 | L | 27 |

: Task lane QA của phần nền

### 1.9. Vận hành, quan sát, tài liệu vận hành (OPS)

Lane OPS có 8 task ở PD1, PD6, PD7; cổng kiểm chính RG-4. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-OPS-00-101 | PD1 | Ngăn quan sát LGTM | D03-09 (quan sát); PH-13 | TK-INF-00-108 | M | 3 |
| TK-OPS-00-102 | PD1 | Sao lưu, khôi phục và WORM | ADR-034; Q306, Q341, Q347; D03-09 | TK-INF-00-108 | M | 3 |
| TK-OPS-00-110 | PD6 | Diễn tập DR và khôi phục tenant | ADR-034; D03-09 TPH-n | TK-INF-00-112, TK-OPS-00-102 | M | 7 |
| TK-OPS-00-120 | PD7 | Viết D06-01 Kế hoạch di trú và cắt chuyển | Dàn ý D06-01 | TK-MIG-00-103 | M | 20 |
| TK-OPS-00-121 | PD7 | Viết D06-02 Hướng dẫn cài đặt | Dàn ý D06-02 | TK-INF-00-112 | M | 7 |
| TK-OPS-00-122 | PD7 | Viết D06-03 Hướng dẫn vận hành | Dàn ý D06-03 | TK-OPS-00-110 | M | 8 |
| TK-OPS-00-123 | PD7 | Viết D06-04 Hướng dẫn sử dụng | Dàn ý D06-04 | TK-QA-00-110 | L | 26 |
| TK-OPS-00-124 | PD7 | Viết D06-05 Tài liệu đào tạo | Dàn ý D06-05 | TK-OPS-00-123 | M | 27 |

: Task lane OPS của phần nền

### 1.10. Di trú hệ cũ (MIG)

Lane MIG có 8 task ở PD3, PD6, PD7; cổng kiểm chính RG-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-MIG-00-101 | PD3 | Khung di trú dữ liệu hệ cũ | D01-02 (strangler); D03-03 mục ánh xạ hệ cũ; D05-01 RG-5 | TK-BE-00-103, TK-INF-00-111 | M | 6 |
| TK-MIG-00-102 | PD6 | Định tuyến song song hệ cũ và hệ mới (strangler) | D01-02 (cắt chuyển); ADR-005 | TK-SEC-00-104, TK-INF-00-112 | M | 7 |
| TK-MIG-00-103 | PD6 | Diễn tập di trú hai lần tại tỉnh thí điểm | D05-01 RG-5 | TK-MIG-00-102, TK-MIG-01-001, TK-MIG-02-001, TK-MIG-03-001, TK-MIG-04-001, TK-MIG-05-001, TK-MIG-07-001, TK-MIG-10-001, TK-MIG-12-001, TK-MIG-19-001 | M | 19 |
| TK-MIG-00-110 | PD7 | Cắt chuyển khối Bus và Productivity Tooling khỏi hệ cũ | D05-01 RG-5; D01-02 (cắt chuyển); PH-04, 05 | TK-QA-00-123, TK-OPS-00-120 | M | 28 |
| TK-MIG-00-111 | PD7 | Cắt chuyển khối Hub Pulsar khỏi hệ cũ | D05-01 RG-5; D01-02 (cắt chuyển); PH-10 | TK-QA-00-123, TK-OPS-00-120 | M | 28 |
| TK-MIG-00-112 | PD7 | Cắt chuyển khối API Management khỏi hệ cũ | D05-01 RG-5; D01-02 (cắt chuyển); PH-01, 02, 03 | TK-QA-00-123, TK-OPS-00-120 | M | 28 |
| TK-MIG-00-113 | PD7 | Cắt chuyển khối Danh mục dùng chung Aita khỏi hệ cũ | D05-01 RG-5; D01-02 (cắt chuyển); PH-07 | TK-QA-00-123, TK-OPS-00-120 | M | 28 |
| TK-MIG-00-114 | PD7 | Cắt chuyển khối Thanh toán PayGov khỏi hệ cũ | D05-01 RG-5; D01-02 (cắt chuyển); PH-19 | TK-QA-00-123, TK-OPS-00-120 | M | 28 |

: Task lane MIG của phần nền

## 2. PH-01 · dh-connect

Phân hệ có 145 task, phase chính PD2; theo lane: SPEC 5, DB 9, SEC 3, BE 61, FE 18, INT 4, QA 41, OPS 3, MIG 1.

### 2.1. Đặc tả máy đọc và hợp đồng (SPEC)

Lane SPEC có 5 task ở PD0; cổng kiểm chính G1, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SPEC-01-001 | PD0 | Gói đặc tả PH-01: goi.yaml, tóm tắt, AGENTS.md phân hệ | K-GOI-DAC-TA; D02-03-PH01; D03-02-PH01 | TK-SPEC-00-101, TK-SPEC-00-104 | S | 3 |
| TK-SPEC-01-002 | PD0 | Khóa hợp đồng PH-01: OpenAPI và AsyncAPI sạch lint | D03-04-PH01; 03-thiet-ke/api/ph01/ | TK-SPEC-01-001, TK-SPEC-00-105, TK-SPEC-00-102 | M | 4 |
| TK-SPEC-01-003 | PD0 | DDL PH-01 chạy được và changelog Liquibase | D03-03-PH01; 03-thiet-ke/csdl/ph01/ | TK-SPEC-01-001, TK-SPEC-00-102 | S | 4 |
| TK-SPEC-01-004 | PD0 | features.json và Gherkin chạy được PH-01 | D02-05 backlog/gherkin/us-01.feature; D05-02-PH01 | TK-SPEC-01-002, TK-SPEC-01-003 | M | 5 |
| TK-SPEC-01-005 | PD0 | Quyết định sẵn sàng PH-01 (san-sang.md) | Câu hỏi mở các tập PH01; datahub/spec/PH07/san-sang.md (mẫu) | TK-SPEC-01-004 | S | 6 |

: Task lane SPEC của PH-01

### 2.2. Cơ sở dữ liệu và lớp truy cập dữ liệu (DB)

Lane DB có 9 task ở PD2; cổng kiểm chính CI-2, CI-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-DB-01-001 | PD2 | Khung schema PH-01: vai, schema, hàm dùng chung, RLS phiên | D03-03-PH01 chương 1, 4 | TK-BE-01-000 | S | 9 |
| TK-DB-01-002 | PD2 | Bảng member_system, technical_profile, contact, attachment, template | D03-03-PH01 (bảng member_system, technical_profile, contact…); tệp 01-0010-member.sql; phục vụ FR-01-001… | TK-DB-01-001 | M | 10 |
| TK-DB-01-003 | PD2 | Bảng state_history, emergency_action, change_request | D03-03-PH01 (bảng state_history, emergency_action, change_request); tệp 01-0010-member.sql; phục vụ FR-01-012… | TK-DB-01-002 | S | 11 |
| TK-DB-01-004 | PD2 | Bảng data_demand, scope_ceiling, review_step | D03-03-PH01 (bảng data_demand, scope_ceiling, review_step); tệp 01-0020-demand-review.sql; phục vụ FR-01-007… | TK-DB-01-003 | S | 12 |
| TK-DB-01-005 | PD2 | Bảng app_credential, handover, sandbox_test | D03-03-PH01 (bảng app_credential, handover, sandbox_test); tệp 01-0030-credential.sql; phục vụ FR-01-020… | TK-DB-01-002 | S | 11 |
| TK-DB-01-006 | PD2 | Bảng provisioning_saga, saga_step, enforcement_task | D03-03-PH01 (bảng provisioning_saga, saga_step, enforcement_task); tệp 01-0031-saga.sql; phục vụ FR-01-004… | TK-DB-01-005 | S | 12 |
| TK-DB-01-007 | PD2 | Bảng access_review_cycle, review_confirmation, access_review_item, legacy_import_job | D03-03-PH01 (bảng access_review_cycle, review_confirmation, access_review_item…); tệp 01-0040-review-cycle.sql; phục vụ FR-01-039… | TK-DB-01-004 | M | 13 |
| TK-DB-01-008 | PD2 | Bảng outbox, inbox, notify_outbox, idempotency_record, shedlock | D03-03-PH01 (bảng outbox, inbox, notify_outbox…); tệp 01-0050-infra.sql; phục vụ FR-01-003… | TK-DB-01-001 | M | 10 |
| TK-DB-01-090 | PD2 | Dữ liệu khởi tạo, quyền vai CSDL, kiểm cách ly toàn schema PH-01 | D03-03-PH01 chương 4, 5; 03-thiet-ke/csdl/ph01/test | TK-DB-01-006, TK-DB-01-007, TK-DB-01-008 | S | 14 |

: Task lane DB của PH-01

### 2.3. Bảo mật và phân quyền (SEC)

Lane SEC có 3 task ở PD2, PD4; cổng kiểm chính CI-2, CI-7, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SEC-01-001 | PD2 | Chính sách quyền PH-01: vai trò Keycloak, Rego PERM-01-* | D02-08 (PH-01); D03-07 | TK-SEC-00-105, TK-SPEC-01-002 | S | 5 |
| TK-SEC-01-002 | PD2 | Kiểm thử bảo mật PH-01 | D05-01; D05-02-PH01 (ca bảo mật); D03-07 | TK-BE-01-001, TK-BE-01-002, TK-BE-01-003, TK-BE-01-004, TK-BE-01-005, TK-BE-01-006, TK-BE-01-007, TK-BE-01-008, TK-BE-01-009, TK-BE-01-010, TK-BE-01-011, TK-BE-01-014-2, TK-BE-01-015, TK-BE-01-016, TK-BE-01-017, TK-BE-01-018, TK-BE-01-019, TK-BE-01-020-2, TK-BE-01-021-2, TK-BE-01-022-2, TK-BE-01-023, TK-BE-01-024, TK-BE-01-025-2, TK-BE-01-026, TK-BE-01-027, TK-BE-01-028, TK-BE-01-030, TK-BE-01-031-2, TK-BE-01-032-2, TK-BE-01-033, TK-BE-01-034, TK-BE-01-035, TK-BE-01-037, TK-BE-01-038, TK-BE-01-054, TK-BE-01-041, TK-BE-01-042, TK-BE-01-045, TK-BE-01-046, TK-BE-01-048, TK-BE-01-049, TK-BE-01-050, TK-FE-01-01, TK-FE-01-02, TK-FE-01-03, TK-FE-01-04, TK-FE-01-05, TK-FE-01-06, TK-FE-01-07, TK-FE-01-08, TK-FE-01-09, TK-FE-01-10, TK-FE-01-11, TK-FE-01-12, TK-FE-01-13, TK-FE-01-14, TK-FE-01-15, TK-FE-01-16 | M | 20 |
| TK-SEC-01-003 | PD4 | Kiểm thử bảo mật PH-01 (phần PD4) | D05-01; D05-02-PH01 (ca bảo mật); D03-07 | TK-BE-01-036, TK-BE-01-044, TK-BE-01-047, TK-BE-01-051, TK-FE-01-17 | M | 20 |

: Task lane SEC của PH-01

### 2.4. Backend và API (BE)

Lane BE có 61 task ở PD2, PD4; cổng kiểm chính CI-1…CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-BE-01-000 | PD2 | Khung mô-đun PH-01 trong dh-connect | D03-02-PH01; D04-01 §3.2 | TK-BE-00-121, TK-SPEC-01-005, TK-BE-00-001, TK-BE-00-002, TK-BE-00-003, TK-BE-00-004, TK-BE-00-005, TK-BE-00-010, TK-BE-00-011, TK-BE-00-012, TK-BE-00-020, TK-BE-00-021, TK-BE-00-022, TK-BE-00-023, TK-BE-00-024, TK-BE-00-030, TK-BE-00-031, TK-BE-00-032, TK-BE-00-033, TK-BE-00-034, TK-BE-00-040, TK-BE-00-041, TK-BE-00-042, TK-BE-00-043, TK-BE-00-050, TK-BE-00-051, TK-BE-00-052, TK-BE-00-053, TK-BE-00-054, TK-BE-00-060, TK-BE-00-061, TK-BE-00-062, TK-BE-00-070, TK-BE-00-071, TK-BE-00-072, TK-BE-00-080, TK-BE-00-081, TK-BE-00-082, TK-BE-00-090, TK-BE-00-091, TK-BE-00-092, TK-BE-00-093 | S | 8 |
| TK-BE-01-001 | PD2 | FR-01-001 Liệt kê, tìm kiếm, lọc HTTT thành viên | FR-01-001; US-01-001; EP-01-A; API-01-001 | TK-SEC-01-001, TK-DB-01-002 | S | 11 |
| TK-BE-01-002 | PD2 | FR-01-002 Xem chi tiết HTTT thành viên | FR-01-002; US-01-002; EP-01-A; API-01-002, API-01-003 | TK-SEC-01-001, TK-DB-01-002 | M | 11 |
| TK-BE-01-003 | PD2 | FR-01-003 Tạo hồ sơ kết nạp nháp | FR-01-003; US-01-003; EP-01-A; API-01-004; EVT-01-03 | TK-SEC-01-001, TK-DB-01-002, TK-DB-01-008 | L | 11 |
| TK-BE-01-004 | PD2 | FR-01-004 Sửa hồ sơ nháp, tự lưu | FR-01-004; US-01-004; EP-01-A; API-01-005 | TK-SEC-01-001, TK-DB-01-006 | M | 13 |
| TK-BE-01-005 | PD2 | FR-01-005 Đính kèm, xem, xóa tài liệu hồ sơ | FR-01-005; US-01-005; EP-01-A; API-01-006, API-01-007, API-01-008, API-01-009 | TK-SEC-01-001, TK-DB-01-002 | M | 11 |
| TK-BE-01-006 | PD2 | FR-01-006 Khai hồ sơ năng lực kỹ thuật và đề xuất nhóm HTTT | FR-01-006; US-01-006; EP-01-A; API-01-010, API-01-011 | TK-SEC-01-001, TK-DB-01-002, TK-INT-00-107 | S | 11 |
| TK-BE-01-007 | PD2 | FR-01-007 Khai nhu cầu khai thác kèm căn cứ pháp lý | FR-01-007; US-01-007; EP-01-A; API-01-012, API-01-013 | TK-SEC-01-001, TK-DB-01-004 | M | 13 |
| TK-BE-01-008 | PD2 | FR-01-008 Quản lý đầu mối liên hệ của HTTT | FR-01-008; US-01-008; EP-01-A; API-01-014, API-01-015, API-01-016, API-01-017; EVT-01-13 | TK-SEC-01-001, TK-DB-01-006, TK-DB-01-008 | L | 13 |
| TK-BE-01-009 | PD2 | FR-01-009 Xóa hồ sơ nháp và rút hồ sơ đã nộp | FR-01-009; US-01-009; EP-01-A; API-01-018, API-01-019; EVT-01-03 | TK-SEC-01-001, TK-DB-01-002, TK-DB-01-008 | M | 11 |
| TK-BE-01-010 | PD2 | FR-01-010 Cung cấp mẫu văn bản và hướng dẫn kết nạp | FR-01-010; US-01-010; EP-01-A; API-01-020, API-01-021 | TK-SEC-01-001, TK-DB-01-002 | S | 11 |
| TK-BE-01-011 | PD2 | FR-01-011 Kiểm tra hợp lệ hồ sơ trước khi nộp | FR-01-011; US-01-011; EP-01-B; API-01-022 | TK-BE-01-012 | M | 13 |
| TK-BE-01-012 | PD2 | FR-01-012 Nộp hồ sơ kết nạp | FR-01-012; US-01-012; EP-01-B; API-01-023; EVT-01-01, EVT-01-03 | TK-SEC-01-001, TK-DB-01-003, TK-DB-01-008 | L | 12 |
| TK-BE-01-013 | PD2 | FR-01-013 Thẩm định kỹ thuật và xác nhận nhóm HTTT | FR-01-013; US-01-013; EP-01-B; API-01-024; EVT-01-02 | TK-SEC-01-001, TK-DB-01-004 | L | 13 |
| TK-BE-01-014 | PD2 | FR-01-014 Thẩm định căn cứ pháp lý và ATTT theo từng mục · phần 1 luồng chính | FR-01-014; US-01-014; EP-01-B; API-01-025; EVT-01-02 | TK-SEC-01-001, TK-DB-01-004 | L | 13 |
| TK-BE-01-014-2 | PD2 | FR-01-014 Thẩm định căn cứ pháp lý và ATTT theo từng mục · phần 2 nhánh và ngoại lệ | FR-01-014; US-01-014; EP-01-B; API-01-025; EVT-01-02 | TK-BE-01-014 | M | 14 |
| TK-BE-01-015 | PD2 | FR-01-015 Đánh giá tác động tới hạn mức dữ liệu quốc gia | FR-01-015; US-01-015; EP-01-B; API-01-026 | TK-BE-01-013 | S | 14 |
| TK-BE-01-016 | PD2 | FR-01-016 Phân công, theo dõi hạn thẩm định, tham vấn | FR-01-016; US-01-016; EP-01-B; API-01-027, API-01-028, API-01-029, API-01-030; EVT-01-02 | TK-DB-01-004, TK-BE-01-012 | L | 13 |
| TK-BE-01-017 | PD2 | FR-01-017 Trả bổ sung và nộp lại hồ sơ | FR-01-017; US-01-017; EP-01-B; API-01-031; EVT-01-02, EVT-01-03 | TK-SEC-01-001, TK-DB-01-004 | M | 13 |
| TK-BE-01-018 | PD2 | FR-01-018 Phê duyệt hoặc từ chối kết nạp | FR-01-018; US-01-018; EP-01-B; API-01-032, API-01-033; EVT-01-02, EVT-01-03, EVT-01-11 | TK-SEC-01-001, TK-DB-01-004, TK-DB-01-008 | L | 13 |
| TK-BE-01-019 | PD2 | FR-01-019 Theo dõi tiến độ hồ sơ | FR-01-019; US-01-019; EP-01-B; API-01-034 | TK-SEC-01-001, TK-DB-01-002 | M | 11 |
| TK-BE-01-020 | PD2 | FR-01-020 Cấp định danh SANDBOX sau phê duyệt (saga) · phần 1 luồng chính | FR-01-020; US-01-020; EP-01-C; API-01-035, API-01-036, API-01-087; EVT-01-05, EVT-01-03 | TK-SEC-01-001, TK-DB-01-006, TK-DB-01-008 | L | 13 |
| TK-BE-01-020-2 | PD2 | FR-01-020 Cấp định danh SANDBOX sau phê duyệt (saga) · phần 2 nhánh và ngoại lệ | FR-01-020; US-01-020; EP-01-C; API-01-035, API-01-036, API-01-087; EVT-01-05, EVT-01-03 | TK-BE-01-020 | M | 14 |
| TK-BE-01-021 | PD2 | FR-01-021 Đăng ký khóa công khai hoặc yêu cầu ký chứng thư · phần 1 luồng chính | FR-01-021; US-01-021; EP-01-C; API-01-037, API-01-038; EVT-01-05, EVT-01-06 | TK-DB-01-006, TK-BE-01-025 | L | 13 |
| TK-BE-01-021-2 | PD2 | FR-01-021 Đăng ký khóa công khai hoặc yêu cầu ký chứng thư · phần 2 nhánh và ngoại lệ | FR-01-021; US-01-021; EP-01-C; API-01-037, API-01-038; EVT-01-05, EVT-01-06 | TK-BE-01-021 | M | 14 |
| TK-BE-01-022 | PD2 | FR-01-022 Bàn giao thông tin xác thực một lần · phần 1 luồng chính | FR-01-022; US-01-022; EP-01-C; API-01-039, API-01-040, API-01-041; EVT-01-09, EVT-01-10 | TK-SEC-01-001, TK-DB-01-003, TK-DB-01-005 | L | 12 |
| TK-BE-01-022-2 | PD2 | FR-01-022 Bàn giao thông tin xác thực một lần · phần 2 nhánh và ngoại lệ | FR-01-022; US-01-022; EP-01-C; API-01-039, API-01-040, API-01-041; EVT-01-09, EVT-01-10 | TK-BE-01-022 | M | 13 |
| TK-BE-01-023 | PD2 | FR-01-023 Kiểm thử kết nối ở SANDBOX | FR-01-023; US-01-023; EP-01-C; API-01-042, API-01-043 | TK-SEC-01-001, TK-DB-01-005 | M | 12 |
| TK-BE-01-024 | PD2 | FR-01-024 Kích hoạt môi trường thật (PRODUCTION) | FR-01-024; US-01-024; EP-01-C; API-01-044; EVT-01-03, EVT-01-05 | TK-SEC-01-001, TK-DB-01-003, TK-DB-01-006, TK-DB-01-008 | L | 13 |
| TK-BE-01-025 | PD2 | FR-01-025 Xoay vòng thông tin xác thực · phần 1 luồng chính | FR-01-025; US-01-025; EP-01-C; API-01-045, API-01-046; EVT-01-06 | TK-SEC-01-001, TK-DB-01-005 | L | 12 |
| TK-BE-01-025-2 | PD2 | FR-01-025 Xoay vòng thông tin xác thực · phần 2 nhánh và ngoại lệ | FR-01-025; US-01-025; EP-01-C; API-01-045, API-01-046; EVT-01-06 | TK-BE-01-025 | M | 13 |
| TK-BE-01-026 | PD2 | FR-01-026 Thu hồi định danh ứng dụng | FR-01-026; US-01-026; EP-01-C; API-01-047; EVT-01-07 | TK-BE-01-031, TK-BE-01-032 | L | 14 |
| TK-BE-01-027 | PD2 | FR-01-027 Nhắc hạn và tự hết hạn định danh | FR-01-027; US-01-027; EP-01-C; API-01-048; EVT-01-07, EVT-01-08 | TK-SEC-01-001, TK-DB-01-005, TK-DB-01-008 | M | 12 |
| TK-BE-01-028 | PD2 | FR-01-028 Xem danh sách định danh của HTTT | FR-01-028; US-01-028; EP-01-C; API-01-049, API-01-050 | TK-SEC-01-001, TK-DB-01-005 | S | 12 |
| TK-BE-01-029 | PD2 | FR-01-029 Tạm ngừng HTTT | FR-01-029; US-01-029; EP-01-D; API-01-051; EVT-01-03, EVT-01-07 | TK-DB-01-006, TK-BE-01-043 | L | 15 |
| TK-BE-01-030 | PD2 | FR-01-030 Khôi phục HTTT | FR-01-030; US-01-030; EP-01-D; API-01-052; EVT-01-03 | TK-BE-01-032 | L | 14 |
| TK-BE-01-031 | PD2 | FR-01-031 Chấm dứt tư cách thành viên · phần 1 luồng chính | FR-01-031; US-01-031; EP-01-D; API-01-053, API-01-059; EVT-01-03, EVT-01-07, EVT-01-11 | TK-SEC-01-001, TK-DB-01-003, TK-DB-01-006, TK-DB-01-008 | L | 13 |
| TK-BE-01-031-2 | PD2 | FR-01-031 Chấm dứt tư cách thành viên · phần 2 nhánh và ngoại lệ | FR-01-031; US-01-031; EP-01-D; API-01-053, API-01-059; EVT-01-03, EVT-01-07, EVT-01-11 | TK-BE-01-031 | M | 14 |
| TK-BE-01-032 | PD2 | FR-01-032 Thu hồi, tạm ngừng khẩn cấp bởi Cán bộ ATTT · phần 1 luồng chính | FR-01-032; US-01-032; EP-01-D; API-01-054, API-01-055; EVT-01-15, EVT-01-03, EVT-01-07 | TK-DB-01-003, TK-DB-01-006, TK-DB-01-008, TK-BE-01-053 | L | 13 |
| TK-BE-01-032-2 | PD2 | FR-01-032 Thu hồi, tạm ngừng khẩn cấp bởi Cán bộ ATTT · phần 2 nhánh và ngoại lệ | FR-01-032; US-01-032; EP-01-D; API-01-054, API-01-055; EVT-01-15, EVT-01-03, EVT-01-07 | TK-BE-01-032 | M | 14 |
| TK-BE-01-033 | PD2 | FR-01-033 Phân tích tác động phụ thuộc trước khi tạm ngừng, chấm dứt | FR-01-033; US-01-033; EP-01-D; API-01-056 | TK-BE-01-029, TK-BE-01-031 | S | 16 |
| TK-BE-01-034 | PD2 | FR-01-034 Đề nghị thay đổi hồ sơ HTTT đã kết nạp theo mức duyệt | FR-01-034; US-01-034; EP-01-D; API-01-057, API-01-058, API-01-059; EVT-01-04 | TK-SEC-01-001, TK-DB-01-003, TK-DB-01-008 | L | 12 |
| TK-BE-01-035 | PD2 | FR-01-035 Đề nghị mở rộng trần phạm vi khai thác | FR-01-035; US-01-035; EP-01-D; API-01-059, API-01-060; EVT-01-11 | TK-SEC-01-001, TK-DB-01-004, TK-DB-01-008 | M | 13 |
| TK-BE-01-036 | PD4 | FR-01-036 Tự tạm ngừng định danh không hoạt động | FR-01-036; US-01-036; EP-01-D; API-01-061; EVT-01-07 | TK-SEC-01-001, TK-DB-01-005, TK-DB-01-008 | M | 12 |
| TK-BE-01-037 | PD2 | FR-01-037 Đồng bộ trạng thái HTTT tới phân hệ khác | FR-01-037; US-01-037; EP-01-D; API-01-062; EVT-01-03, EVT-01-04, EVT-01-11 | TK-SEC-01-001, TK-DB-01-003, TK-DB-01-006, TK-DB-01-008, TK-SPEC-10-002, TK-INT-00-107 | L | 13 |
| TK-BE-01-038 | PD2 | FR-01-038 Cung cấp bản sao đọc HTTT cho phân hệ khác | FR-01-038; US-01-038; EP-01-D; API-01-063, API-01-064 | TK-SEC-01-001, TK-DB-01-002, TK-DB-01-008, TK-SPEC-10-002 | S | 11 |
| TK-BE-01-053 | PD2 | FR-01-053 Tiếp nhận đề xuất tạm ngừng HTTT từ PH-13, tạo việc khẩn cho SO | FR-01-053; US-01-053; EP-01-D; API-01-089, API-01-054 | TK-SEC-01-001, TK-DB-01-001, TK-SPEC-13-002 | L | 10 |
| TK-BE-01-054 | PD2 | FR-01-054 Tạo sẵn đề nghị đổi chủ quản HTTT khi tổ chức giải thể, sáp nhập | FR-01-054; US-01-054; EP-01-D; API-01-058, API-01-059; EVT-01-04 | TK-SEC-01-001, TK-DB-01-001, TK-SPEC-20-002 | M | 10 |
| TK-BE-01-039 | PD2 | FR-01-039 Mở kỳ rà soát quyền định kỳ | FR-01-039; US-01-039; EP-01-E; API-01-065, API-01-066, API-01-067 | TK-SEC-01-001, TK-DB-01-007, TK-DB-01-008 | M | 14 |
| TK-BE-01-040 | PD2 | FR-01-040 Tổng hợp mức sử dụng từng phạm vi | FR-01-040; US-01-040; EP-01-E; API-01-068 | TK-BE-01-039 | S | 15 |
| TK-BE-01-041 | PD2 | FR-01-041 Gửi xác nhận cho đơn vị chủ quản và theo dõi phản hồi | FR-01-041; US-01-041; EP-01-E; API-01-069, API-01-070, API-01-071 | TK-BE-01-040 | M | 16 |
| TK-BE-01-042 | PD2 | FR-01-042 Xử lý kết quả rà soát: thu hẹp, thu hồi phạm vi | FR-01-042; US-01-042; EP-01-E; API-01-072; EVT-01-11, EVT-01-12 | TK-SEC-01-001, TK-DB-01-007, TK-SPEC-12-002 | M | 14 |
| TK-BE-01-043 | PD2 | FR-01-043 Kiểm tra hiệu lực căn cứ pháp lý | FR-01-043; US-01-043; EP-01-E; API-01-073; EVT-01-11 | TK-SEC-01-001, TK-DB-01-007, TK-DB-01-008, TK-SPEC-12-002 | M | 14 |
| TK-BE-01-044 | PD4 | FR-01-044 Báo cáo rà soát quyền | FR-01-044; US-01-044; EP-01-E; API-01-074, API-01-075, API-01-088 | TK-SEC-01-001, TK-DB-01-007 | S | 14 |
| TK-BE-01-045 | PD2 | FR-01-045 Tra cứu danh bạ đầu mối trong phạm vi cơ quan nhà nước | FR-01-045; US-01-045; EP-01-F; API-01-076, API-01-077 | TK-SEC-01-001, TK-DB-01-002 | S | 11 |
| TK-BE-01-046 | PD2 | FR-01-046 Cảnh báo tổ chức thiếu đầu mối và nhắc cập nhật | FR-01-046; US-01-046; EP-01-F; API-01-078; EVT-01-14 | TK-SEC-01-001, TK-DB-01-002, TK-DB-01-008 | M | 11 |
| TK-BE-01-047 | PD4 | FR-01-047 Xuất danh bạ đầu mối | FR-01-047; US-01-047; EP-01-F; API-01-079, API-01-088 | TK-SEC-01-001, TK-DB-01-002 | S | 11 |
| TK-BE-01-048 | PD2 | FR-01-048 Nhập HTTT từ hệ cũ | FR-01-048; US-01-048; EP-01-G; API-01-080, API-01-081, API-01-082 | TK-SEC-01-001, TK-DB-01-007 | L | 14 |
| TK-BE-01-049 | PD2 | FR-01-049 Tham số phân hệ theo tenant | FR-01-049; US-01-049; EP-01-G; API-01-083, API-01-084 | TK-SEC-01-001, TK-DB-01-001 | M | 10 |
| TK-BE-01-050 | PD2 | FR-01-050 Xuất danh sách HTTT thành viên | FR-01-050; US-01-050; EP-01-G; API-01-085, API-01-088 | TK-SEC-01-001, TK-DB-01-002 | S | 11 |
| TK-BE-01-051 | PD4 | FR-01-051 Thống kê kết nạp và thời gian xử lý | FR-01-051; US-01-051; EP-01-G; API-01-086 | TK-SEC-01-001, TK-DB-01-001 | M | 10 |

: Task lane BE của PH-01

### 2.5. Giao diện màn hình (FE)

Lane FE có 18 task ở PD2, PD4; cổng kiểm chính CI-4, CI-6, CI-9. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-FE-01-00 | PD2 | Khung tính năng PH-01 trên dh-console | D03-06-PH01 (danh sách màn); D03-06-00 §2.3 | TK-SPEC-01-002, TK-FE-00-001, TK-FE-00-002, TK-FE-00-003, TK-FE-00-004, TK-FE-00-005, TK-FE-00-011, TK-FE-00-020, TK-FE-00-021, TK-FE-00-022, TK-FE-00-023, TK-FE-00-024, TK-FE-00-030, TK-FE-00-031, TK-FE-00-032, TK-FE-00-033, TK-FE-00-034, TK-FE-00-040, TK-FE-00-043, TK-FE-00-050, TK-FE-00-051, TK-FE-00-052, TK-FE-00-053, TK-FE-00-054, TK-FE-00-060, TK-FE-00-061, TK-FE-00-062, TK-FE-00-070, TK-FE-00-071, TK-FE-00-072, TK-FE-00-080, TK-FE-00-081, TK-FE-00-082, TK-FE-00-090 | S | 18 |
| TK-FE-01-01 | PD2 | UI-01-01 Biểu mẫu kết nạp | UI-01-01; FR-01-003, FR-01-004, FR-01-005, FR-01-006, FR-01-007, FR-01-008, FR-01-010, FR-01-011, FR-01-012, FR-01-017 | TK-FE-01-00, TK-SPEC-01-005, TK-DS-00-363, TK-DS-00-203, TK-DS-00-375 | M | 19 |
| TK-FE-01-02 | PD2 | UI-01-02 Tiến độ hồ sơ | UI-01-02; FR-01-007, FR-01-009, FR-01-017, FR-01-019 | TK-FE-01-00, TK-SPEC-01-005, TK-DS-00-243, TK-DS-00-203 | S | 19 |
| TK-FE-01-03 | PD2 | UI-01-03 Danh sách HTTT thành viên | UI-01-03; FR-01-001, FR-01-050 | TK-FE-01-00, TK-SPEC-01-005, TK-DS-00-359 | S | 19 |
| TK-FE-01-04 | PD2 | UI-01-04 Chi tiết HTTT thành viên | UI-01-04; FR-01-002, FR-01-008, FR-01-009, FR-01-028, FR-01-029, FR-01-034, FR-01-035, FR-01-036, FR-01-054 | TK-FE-01-00, TK-SPEC-01-005, TK-DS-00-370, TK-DS-00-203, TK-DS-00-369 | S | 19 |
| TK-FE-01-05 | PD2 | UI-01-05 Hàng đợi thẩm định | UI-01-05; FR-01-016 | TK-FE-01-00, TK-SPEC-01-005, TK-DS-00-243, TK-DS-00-239 | S | 19 |
| TK-FE-01-06 | PD2 | UI-01-06 Thẩm định hồ sơ (siêu chi tiết) | UI-01-06; FR-01-001, FR-01-003, FR-01-004, FR-01-005, FR-01-013, FR-01-014, FR-01-015, FR-01-016, FR-01-017, FR-01-035 | TK-FE-01-00, TK-SPEC-01-005, TK-DS-00-203, TK-DS-00-360 | M | 19 |
| TK-FE-01-07 | PD2 | UI-01-07 Duyệt kết nạp | UI-01-07; FR-01-006, FR-01-018, FR-01-020, FR-01-034, FR-01-054 | TK-FE-01-00, TK-SPEC-01-005, TK-DS-00-371, TK-DS-00-368 | S | 19 |
| TK-FE-01-08 | PD2 | UI-01-08 Định danh ứng dụng | UI-01-08; FR-01-020, FR-01-021, FR-01-025, FR-01-026, FR-01-027, FR-01-028, FR-01-036 | TK-FE-01-00, TK-SPEC-01-005 | S | 19 |
| TK-FE-01-09 | PD2 | UI-01-09 Bàn giao thông tin xác thực | UI-01-09; FR-01-009, FR-01-022, FR-01-025 | TK-FE-01-00, TK-SPEC-01-005, TK-DS-00-203 | M | 19 |
| TK-FE-01-10 | PD2 | UI-01-10 Kiểm thử SANDBOX và kích hoạt | UI-01-10; FR-01-010, FR-01-023, FR-01-024 | TK-FE-01-00, TK-SPEC-01-005, TK-DS-00-243, TK-DS-00-203 | S | 19 |
| TK-FE-01-11 | PD2 | UI-01-11 Vòng đời và xử lý khẩn | UI-01-11; FR-01-011, FR-01-012, FR-01-026, FR-01-029, FR-01-030, FR-01-031, FR-01-032, FR-01-033, FR-01-053 | TK-FE-01-00, TK-SPEC-01-005, TK-DS-00-370 | S | 19 |
| TK-FE-01-12 | PD2 | UI-01-12 Rà soát quyền định kỳ | UI-01-12; FR-01-013, FR-01-039, FR-01-040, FR-01-041, FR-01-042, FR-01-043, FR-01-044 | TK-FE-01-00, TK-SPEC-01-005 | S | 19 |
| TK-FE-01-13 | PD2 | UI-01-13 Xác nhận của đơn vị | UI-01-13; FR-01-013, FR-01-041 | TK-FE-01-00, TK-SPEC-01-005 | S | 19 |
| TK-FE-01-14 | PD2 | UI-01-14 Danh bạ đầu mối | UI-01-14; FR-01-015, FR-01-045, FR-01-046, FR-01-047 | TK-FE-01-00, TK-SPEC-01-005 | S | 19 |
| TK-FE-01-15 | PD2 | UI-01-15 Nhập HTTT từ hệ cũ | UI-01-15; FR-01-048 | TK-FE-01-00, TK-SPEC-01-005, TK-DS-00-375 | S | 19 |
| TK-FE-01-16 | PD2 | UI-01-16 Tham số kết nạp | UI-01-16; FR-01-049 | TK-FE-01-00, TK-SPEC-01-005, TK-DS-00-364 | S | 19 |
| TK-FE-01-17 | PD4 | UI-01-17 Thống kê kết nạp | UI-01-17; FR-01-015, FR-01-051 | TK-FE-01-00, TK-SPEC-01-005, TK-DS-00-406 | S | 19 |

: Task lane FE của PH-01

### 2.6. Tích hợp giữa phân hệ và hệ ngoài (INT)

Lane INT có 4 task ở PD2, PD3; cổng kiểm chính CI-3, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-INT-01-001 | PD3 | Tích hợp PH-01 với PH-10: FR-01-037, FR-01-038 | FR-01-037; FR-01-038; tham chiếu FR-10-026, FR-10-029 | TK-BE-01-037, TK-BE-10-029, TK-BE-01-038, TK-BE-10-026 | M | 14 |
| TK-INT-01-002 | PD2 | Tích hợp PH-01 với PH-12: FR-01-042, FR-01-043 | FR-01-042; FR-01-043; tham chiếu API-12-068 | TK-BE-01-042, TK-BE-12-036, TK-BE-01-043 | M | 15 |
| TK-INT-01-003 | PD2 | Tích hợp PH-01 với PH-13: FR-01-053 | FR-01-053; tham chiếu API-13-060, FR-13-053 | TK-BE-01-053, TK-BE-13-053 | M | 16 |
| TK-INT-01-004 | PD2 | Tích hợp PH-01 với PH-20: FR-01-054 | FR-01-054; tham chiếu EVT-20-13, FR-20-054 | TK-BE-01-054, TK-BE-20-054, TK-BE-20-053 | M | 13 |

: Task lane INT của PH-01

### 2.7. Kiểm thử và đánh giá (QA)

Lane QA có 41 task ở PD2, PD4; cổng kiểm chính CI-9, RG-2, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-QA-01-01 | PD2 | TS-01-01 Danh sách, chi tiết, lịch sử và xuất HTTT thành viên | TS-01-01; TC-01-001…006; FR-01-001, FR-01-002, FR-01-050; UI-01-03, UI-01-04 | TK-QA-00-101, TK-QA-00-102, TK-BE-01-001, TK-BE-01-002, TK-BE-01-050, TK-FE-01-03, TK-FE-01-04 | M | 20 |
| TK-QA-01-02 | PD2 | TS-01-02 Tạo hồ sơ nháp, sửa có tự lưu, mẫu văn bản | TS-01-02; TC-01-007…013; FR-01-003, FR-01-004, FR-01-010, FR-01-014; UI-01-01 | TK-QA-00-101, TK-QA-00-102, TK-BE-01-003, TK-BE-01-004, TK-BE-01-010, TK-BE-01-014-2, TK-FE-01-01 | M | 20 |
| TK-QA-01-03 | PD2 | TS-01-03 Hồ sơ năng lực kỹ thuật và đề xuất nhóm HTTT | TS-01-03; TC-01-014…016; FR-01-006; UI-01-01 | TK-QA-00-101, TK-QA-00-102, TK-BE-01-006, TK-FE-01-01 | M | 20 |
| TK-QA-01-04 | PD2 | TS-01-04 Nhu cầu khai thác, căn cứ pháp lý và tài liệu đính kèm | TS-01-04; TC-01-017…022; FR-01-005, FR-01-007, FR-01-011; UI-01-01 | TK-QA-00-101, TK-QA-00-102, TK-BE-01-005, TK-BE-01-007, TK-BE-01-011, TK-FE-01-01 | M | 20 |
| TK-QA-01-05 | PD2 | TS-01-05 Quản lý đầu mối liên hệ | TS-01-05; TC-01-023…026; FR-01-008; UI-01-01, UI-01-04 | TK-QA-00-101, TK-QA-00-102, TK-BE-01-008, TK-FE-01-01, TK-FE-01-04 | M | 20 |
| TK-QA-01-06 | PD2 | TS-01-06 Kiểm tra hợp lệ và nộp hồ sơ | TS-01-06; TC-01-027…032; FR-01-002, FR-01-006, FR-01-011, FR-01-012; UI-01-01 | TK-QA-00-101, TK-QA-00-102, TK-BE-01-002, TK-BE-01-006, TK-BE-01-011, TK-FE-01-01 | M | 20 |
| TK-QA-01-07 | PD2 | TS-01-07 Theo dõi tiến độ, rút hồ sơ, xóa nháp | TS-01-07; TC-01-033…037; FR-01-009, FR-01-019; UI-01-02, UI-01-04 | TK-QA-00-101, TK-QA-00-102, TK-BE-01-009, TK-BE-01-019, TK-FE-01-02, TK-FE-01-04 | M | 20 |
| TK-QA-01-08 | PD2 | TS-01-08 Phân công, theo dõi hạn thẩm định, tham vấn | TS-01-08; TC-01-038…040; FR-01-016; UI-01-05, UI-01-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-01-016, TK-FE-01-05, TK-FE-01-06 | M | 20 |
| TK-QA-01-09 | PD2 | TS-01-09 Thẩm định kỹ thuật và tác động hạn mức dữ liệu quốc gia | TS-01-09; TC-01-041…043; FR-01-013, FR-01-015; UI-01-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-01-015, TK-FE-01-06 | M | 20 |
| TK-QA-01-10 | PD2 | TS-01-10 Thẩm định căn cứ pháp lý và ATTT theo từng mục | TS-01-10; TC-01-044…046; FR-01-014; UI-01-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-01-014-2, TK-FE-01-06 | M | 20 |
| TK-QA-01-11 | PD2 | TS-01-11 Trả bổ sung và nộp lại hồ sơ | TS-01-11; TC-01-047…048; FR-01-012, FR-01-017; UI-01-02, UI-01-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-01-012, TK-BE-01-017, TK-FE-01-02, TK-FE-01-06 | M | 20 |
| TK-QA-01-12 | PD2 | TS-01-12 Phê duyệt hoặc từ chối kết nạp | TS-01-12; TC-01-049…051; FR-01-018; UI-01-07 | TK-QA-00-101, TK-QA-00-102, TK-BE-01-018, TK-FE-01-07 | M | 20 |
| TK-QA-01-13 | PD2 | TS-01-13 Cấp định danh SANDBOX (saga) | TS-01-13; TC-01-052…054; FR-01-004, FR-01-016, FR-01-020; UI-01-08 | TK-QA-00-101, TK-QA-00-102, TK-BE-01-004, TK-BE-01-016, TK-BE-01-020-2, TK-FE-01-08 | M | 20 |
| TK-QA-01-14 | PD2 | TS-01-14 Đăng ký khóa công khai hoặc ký chứng thư | TS-01-14; TC-01-055…056; FR-01-021; UI-01-08 | TK-QA-00-101, TK-QA-00-102, TK-BE-01-021-2, TK-FE-01-08 | M | 20 |
| TK-QA-01-15 | PD2 | TS-01-15 Bàn giao thông tin xác thực một lần | TS-01-15; TC-01-057…063; FR-01-009, FR-01-010, FR-01-022; UI-01-09 | TK-QA-00-101, TK-QA-00-102, TK-BE-01-009, TK-BE-01-010, TK-BE-01-022-2, TK-FE-01-09 | M | 20 |
| TK-QA-01-16 | PD2 | TS-01-16 Kiểm thử kết nối ở SANDBOX | TS-01-16; TC-01-064…066; FR-01-016, FR-01-023; UI-01-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-01-016, TK-BE-01-023, TK-FE-01-10 | M | 20 |
| TK-QA-01-17 | PD2 | TS-01-17 Kích hoạt môi trường thật (PRODUCTION) | TS-01-17; TC-01-067…069; FR-01-024; UI-01-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-01-024, TK-FE-01-10 | M | 20 |
| TK-QA-01-18 | PD2 | TS-01-18 Xoay vòng thông tin xác thực | TS-01-18; TC-01-070…072; FR-01-025; UI-01-08, UI-01-09 | TK-QA-00-101, TK-QA-00-102, TK-BE-01-025-2, TK-FE-01-08, TK-FE-01-09 | M | 20 |
| TK-QA-01-19 | PD2 | TS-01-19 Danh sách, thu hồi, nhắc hạn, tự vô hiệu định danh · phần PD2 | TS-01-19; TC-01-073…076; FR-01-008, FR-01-026, FR-01-027, FR-01-028; UI-01-04, UI-01-08, UI-01-11 | TK-QA-00-101, TK-QA-00-102, TK-BE-01-008, TK-BE-01-026, TK-BE-01-027, TK-BE-01-028, TK-FE-01-04, TK-FE-01-08, TK-FE-01-11 | M | 20 |
| TK-QA-01-19-2 | PD4 | TS-01-19 Danh sách, thu hồi, nhắc hạn, tự vô hiệu định danh · phần PD4 | TS-01-19; TC-01-073…076; FR-01-036; UI-01-04, UI-01-08, UI-01-11 | TK-BE-01-036, TK-QA-01-19 | M | 21 |
| TK-QA-01-20 | PD2 | TS-01-20 Tạm ngừng, khôi phục HTTT và phân tích tác động | TS-01-20; TC-01-077…082; FR-01-008, FR-01-029, FR-01-030, FR-01-033; UI-01-11 | TK-QA-00-101, TK-QA-00-102, TK-BE-01-008, TK-BE-01-030, TK-BE-01-033, TK-FE-01-11 | M | 20 |
| TK-QA-01-21 | PD2 | TS-01-21 Chấm dứt tư cách thành viên | TS-01-21; TC-01-083…085; FR-01-031; UI-01-11 | TK-QA-00-101, TK-QA-00-102, TK-BE-01-031-2, TK-FE-01-11 | M | 20 |
| TK-QA-01-22 | PD2 | TS-01-22 Thu hồi, tạm ngừng khẩn cấp bởi Cán bộ ATTT | TS-01-22; TC-01-086…149; FR-01-008, FR-01-032, FR-01-033, FR-01-053; UI-01-11 | TK-QA-00-101, TK-QA-00-102, TK-BE-01-008, TK-BE-01-032-2, TK-BE-01-033, TK-FE-01-11 | M | 20 |
| TK-QA-01-23 | PD2 | TS-01-23 Đề nghị thay đổi hồ sơ và mở rộng trần phạm vi | TS-01-23; TC-01-089…151; FR-01-034, FR-01-035, FR-01-054; UI-01-04, UI-01-06, UI-01-07 | TK-QA-00-101, TK-QA-00-102, TK-BE-01-034, TK-BE-01-035, TK-BE-01-054, TK-FE-01-04, TK-FE-01-06, TK-FE-01-07 | M | 20 |
| TK-QA-01-24 | PD2 | TS-01-24 Đồng bộ trạng thái và bản sao đọc cho phân hệ khác | TS-01-24; TC-01-093…095; FR-01-021, FR-01-037, FR-01-038 | TK-QA-00-101, TK-QA-00-102, TK-BE-01-021-2, TK-BE-01-037, TK-BE-01-038 | M | 15 |
| TK-QA-01-25 | PD2 | TS-01-25 Rà soát quyền: mở kỳ, mức sử dụng, hiệu lực căn cứ | TS-01-25; TC-01-096…098; FR-01-039, FR-01-040, FR-01-043; UI-01-12 | TK-QA-00-101, TK-QA-00-102, TK-BE-01-040, TK-BE-01-043, TK-FE-01-12 | M | 20 |
| TK-QA-01-26 | PD2 | TS-01-26 Xác nhận của đơn vị, xử lý kết quả và báo cáo rà soát · phần PD2 | TS-01-26; TC-01-099…103; FR-01-041, FR-01-042; UI-01-12, UI-01-13 | TK-QA-00-101, TK-QA-00-102, TK-BE-01-041, TK-BE-01-042, TK-FE-01-12, TK-FE-01-13 | M | 20 |
| TK-QA-01-26-2 | PD4 | TS-01-26 Xác nhận của đơn vị, xử lý kết quả và báo cáo rà soát · phần PD4 | TS-01-26; TC-01-099…103; FR-01-044; UI-01-12, UI-01-13 | TK-BE-01-044, TK-QA-01-26 | M | 21 |
| TK-QA-01-27 | PD2 | TS-01-27 Danh bạ đầu mối · phần PD2 | TS-01-27; TC-01-104…107; FR-01-045, FR-01-046; UI-01-14 | TK-QA-00-101, TK-QA-00-102, TK-BE-01-045, TK-BE-01-046, TK-FE-01-14 | M | 20 |
| TK-QA-01-27-2 | PD4 | TS-01-27 Danh bạ đầu mối · phần PD4 | TS-01-27; TC-01-104…107; FR-01-047; UI-01-14 | TK-BE-01-047, TK-QA-01-27 | M | 21 |
| TK-QA-01-28 | PD2 | TS-01-28 Nhập HTTT từ hệ cũ, tham số phân hệ, thống kê · phần PD2 | TS-01-28; TC-01-108…112; FR-01-009, FR-01-048, FR-01-049; UI-01-15, UI-01-16, UI-01-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-01-009, TK-BE-01-048, TK-BE-01-049, TK-FE-01-15, TK-FE-01-16 | M | 20 |
| TK-QA-01-28-2 | PD4 | TS-01-28 Nhập HTTT từ hệ cũ, tham số phân hệ, thống kê · phần PD4 | TS-01-28; TC-01-108…112; FR-01-051; UI-01-15, UI-01-16, UI-01-17 | TK-BE-01-051, TK-FE-01-17, TK-QA-01-28 | M | 21 |
| TK-QA-01-29 | PD2 | TS-01-29 Không lộ bí mật | TS-01-29; TC-01-113…116; FR-01-009, FR-01-010, FR-01-011, FR-01-020, FR-01-021, FR-01-022, FR-01-025, FR-01-026… | TK-QA-00-101, TK-QA-00-102, TK-BE-01-009, TK-BE-01-010, TK-BE-01-011, TK-BE-01-020-2, TK-BE-01-021-2, TK-BE-01-022-2, TK-BE-01-025-2, TK-BE-01-026, TK-BE-01-050 | M | 15 |
| TK-QA-01-30 | PD2 | TS-01-30 Cách ly tenant và RLS | TS-01-30; TC-01-117…120; FR-01-002, FR-01-005, FR-01-008, FR-01-011, FR-01-019, FR-01-023, FR-01-028 | TK-QA-00-101, TK-QA-00-102, TK-BE-01-002, TK-BE-01-005, TK-BE-01-008, TK-BE-01-011, TK-BE-01-019, TK-BE-01-023, TK-BE-01-028 | M | 14 |
| TK-QA-01-31 | PD2 | TS-01-31 Phân quyền và tách nhiệm | TS-01-31; TC-01-121…124; FR-01-001, FR-01-003, FR-01-012, FR-01-016, FR-01-018, FR-01-024, FR-01-025, FR-01-029… | TK-QA-00-101, TK-QA-00-102, TK-BE-01-001, TK-BE-01-003, TK-BE-01-016, TK-BE-01-018, TK-BE-01-024, TK-BE-01-025-2, TK-BE-01-029, TK-BE-01-031-2, TK-BE-01-037, TK-BE-01-038 | M | 16 |
| TK-QA-01-32 | PD2 | TS-01-32 Hiệu năng, tải và quy mô | TS-01-32; TC-01-125…130; FR-01-001, FR-01-002, FR-01-003, FR-01-004, FR-01-008, FR-01-017, FR-01-020, FR-01-021… | TK-QA-00-101, TK-QA-00-102, TK-BE-01-001, TK-BE-01-002, TK-BE-01-003, TK-BE-01-004, TK-BE-01-008, TK-BE-01-017, TK-BE-01-020-2, TK-BE-01-021-2, TK-BE-01-029, TK-BE-01-032-2, TK-BE-01-037, TK-BE-01-045 | M | 16 |
| TK-QA-01-33 | PD2 | TS-01-33 Chịu lỗi, cách ly sự cố, kiểm toán, cảnh báo, lưu giữ | TS-01-33; TC-01-131…143; FR-01-006, FR-01-007, FR-01-012, FR-01-013, FR-01-014, FR-01-015, FR-01-016, FR-01-018…; UI-01-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-01-006, TK-BE-01-007, TK-BE-01-014-2, TK-BE-01-015, TK-BE-01-016, TK-BE-01-018, TK-BE-01-019, TK-BE-01-020-2, TK-BE-01-022-2, TK-BE-01-023, TK-BE-01-024, TK-BE-01-026, TK-BE-01-027, TK-BE-01-029, TK-BE-01-031-2, TK-BE-01-032-2, TK-BE-01-037, TK-BE-01-040, TK-BE-01-042 | M | 16 |
| TK-QA-01-34 | PD2 | TS-01-34 Truy cập và giao diện | TS-01-34; TC-01-135…138; FR-01-001, FR-01-002, FR-01-009, FR-01-014, FR-01-016, FR-01-018, FR-01-022, FR-01-041; UI-01-01, UI-01-02, UI-01-03, UI-01-04, UI-01-05, UI-01-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-01-001, TK-BE-01-002, TK-BE-01-009, TK-BE-01-014-2, TK-BE-01-016, TK-BE-01-018, TK-BE-01-022-2, TK-BE-01-041, TK-FE-01-01, TK-FE-01-02, TK-FE-01-03, TK-FE-01-04, TK-FE-01-05, TK-FE-01-06, TK-FE-01-07, TK-FE-01-08, TK-FE-01-09, TK-FE-01-10, TK-FE-01-11, TK-FE-01-12, TK-FE-01-13, TK-FE-01-14, TK-FE-01-15, TK-FE-01-16 | M | 20 |
| TK-QA-01-35 | PD2 | TS-01-35 Hợp đồng API, máy trạng thái, nhận lặp và đồng thời | TS-01-35; TC-01-139…141; FR-01-009, FR-01-012, FR-01-018, FR-01-019, FR-01-024, FR-01-029, FR-01-030, FR-01-031 | TK-QA-00-101, TK-QA-00-102, TK-BE-01-009, TK-BE-01-012, TK-BE-01-018, TK-BE-01-019, TK-BE-01-024, TK-BE-01-029, TK-BE-01-030, TK-BE-01-031-2 | M | 16 |
| TK-QA-01-99 | PD2 | Chuẩn bị UAT và hồi quy PH-01 | D05-02-PH01 (UAT); D05-01 RG-2 | TK-QA-01-01, TK-QA-01-02, TK-QA-01-03, TK-QA-01-04, TK-QA-01-05, TK-QA-01-06, TK-QA-01-07, TK-QA-01-08, TK-QA-01-09, TK-QA-01-10, TK-QA-01-11, TK-QA-01-12, TK-QA-01-13, TK-QA-01-14, TK-QA-01-15, TK-QA-01-16, TK-QA-01-17, TK-QA-01-18, TK-QA-01-19, TK-QA-01-20, TK-QA-01-21, TK-QA-01-22, TK-QA-01-23, TK-QA-01-24, TK-QA-01-25, TK-QA-01-26, TK-QA-01-27, TK-QA-01-28, TK-QA-01-29, TK-QA-01-30, TK-QA-01-31, TK-QA-01-32, TK-QA-01-33, TK-QA-01-34, TK-QA-01-35, TK-SEC-01-002 | S | 21 |
| TK-QA-01-98 | PD4 | Chuẩn bị UAT và hồi quy PH-01 (phần PD4) | D05-02-PH01 (UAT); D05-01 RG-2 | TK-QA-01-19-2, TK-QA-01-26-2, TK-QA-01-27-2, TK-QA-01-28-2, TK-SEC-01-003 | S | 22 |

: Task lane QA của PH-01

### 2.8. Vận hành, quan sát, tài liệu vận hành (OPS)

Lane OPS có 3 task ở PD2, PD4; cổng kiểm chính RG-4. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-OPS-01-001 | PD2 | Quan sát PH-01: metric, dashboard, cảnh báo | NFR-01; D03-09 | TK-BE-01-000, TK-OPS-00-101 | S | 9 |
| TK-OPS-01-002 | PD2 | Runbook và tham số vận hành PH-01 | D02-03-PH01 mục 8.2; D03-09 | TK-BE-01-001, TK-BE-01-002, TK-BE-01-003, TK-BE-01-004, TK-BE-01-005, TK-BE-01-006, TK-BE-01-007, TK-BE-01-008, TK-BE-01-009, TK-BE-01-010, TK-BE-01-011, TK-BE-01-014-2, TK-BE-01-015, TK-BE-01-016, TK-BE-01-017, TK-BE-01-018, TK-BE-01-019, TK-BE-01-020-2, TK-BE-01-021-2, TK-BE-01-022-2, TK-BE-01-023, TK-BE-01-024, TK-BE-01-025-2, TK-BE-01-026, TK-BE-01-027, TK-BE-01-028, TK-BE-01-030, TK-BE-01-031-2, TK-BE-01-032-2, TK-BE-01-033, TK-BE-01-034, TK-BE-01-035, TK-BE-01-037, TK-BE-01-038, TK-BE-01-054, TK-BE-01-041, TK-BE-01-042, TK-BE-01-045, TK-BE-01-046, TK-BE-01-048, TK-BE-01-049, TK-BE-01-050, TK-OPS-01-001 | S | 17 |
| TK-OPS-01-003 | PD4 | Runbook và tham số vận hành PH-01 (phần PD4) | D02-03-PH01 mục 8.2; D03-09 | TK-BE-01-036, TK-BE-01-044, TK-BE-01-047, TK-BE-01-051, TK-OPS-01-001 | S | 15 |

: Task lane OPS của PH-01

### 2.9. Di trú hệ cũ (MIG)

Lane MIG có 1 task ở PD3; cổng kiểm chính RG-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-MIG-01-001 | PD3 | Di trú dữ liệu hệ cũ sang PH-01: APIM (Application, Subscription) | D03-03-PH01 (ánh xạ hệ cũ); D00-03 (LGC) | TK-MIG-00-101, TK-DB-01-090 | M | 15 |

: Task lane MIG của PH-01

## 3. PH-02 · dh-connect

Phân hệ có 148 task, phase chính PD2; theo lane: SPEC 5, DB 14, SEC 3, BE 67, FE 18, INT 2, QA 35, OPS 3, MIG 1.

### 3.1. Đặc tả máy đọc và hợp đồng (SPEC)

Lane SPEC có 5 task ở PD0; cổng kiểm chính G1, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SPEC-02-001 | PD0 | Gói đặc tả PH-02: goi.yaml, tóm tắt, AGENTS.md phân hệ | K-GOI-DAC-TA; D02-03-PH02; D03-02-PH02 | TK-SPEC-00-101, TK-SPEC-00-104 | S | 3 |
| TK-SPEC-02-002 | PD0 | Khóa hợp đồng PH-02: OpenAPI và AsyncAPI sạch lint | D03-04-PH02; 03-thiet-ke/api/ph02/ | TK-SPEC-02-001, TK-SPEC-00-105, TK-SPEC-00-102 | M | 4 |
| TK-SPEC-02-003 | PD0 | DDL PH-02 chạy được và changelog Liquibase | D03-03-PH02; 03-thiet-ke/csdl/ph02/ | TK-SPEC-02-001, TK-SPEC-00-102 | S | 4 |
| TK-SPEC-02-004 | PD0 | features.json và Gherkin chạy được PH-02 | D02-05 backlog/gherkin/us-02.feature; D05-02-PH02 | TK-SPEC-02-002, TK-SPEC-02-003 | M | 5 |
| TK-SPEC-02-005 | PD0 | Quyết định sẵn sàng PH-02 (san-sang.md) | Câu hỏi mở các tập PH02; datahub/spec/PH07/san-sang.md (mẫu) | TK-SPEC-02-004 | S | 6 |

: Task lane SPEC của PH-02

### 3.2. Cơ sở dữ liệu và lớp truy cập dữ liệu (DB)

Lane DB có 14 task ở PD2; cổng kiểm chính CI-2, CI-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-DB-02-001 | PD2 | Khung schema PH-02: vai, schema, hàm dùng chung, RLS phiên | D03-03-PH02 chương 1, 4 | TK-BE-02-000 | S | 9 |
| TK-DB-02-002 | PD2 | Bảng category, code_registry, api, api_tag, api_version | D03-03-PH02 (bảng category, code_registry, api…); tệp 02-0010-catalog.sql; phục vụ FR-02-001… | TK-DB-02-001 | M | 10 |
| TK-DB-02-003 | PD2 | Bảng api_spec, api_operation, api_search_doc, context_path_reservation, api_owner_transfer | D03-03-PH02 (bảng api_spec, api_operation, api_search_doc…); tệp 02-0010-catalog.sql; phục vụ FR-02-002… | TK-DB-02-002 | M | 11 |
| TK-DB-02-004 | PD2 | Bảng diff_result | D03-03-PH02 (bảng diff_result); tệp 02-0010-catalog.sql; phục vụ FR-02-004… | TK-DB-02-001 | S | 10 |
| TK-DB-02-005 | PD2 | Bảng lint_rule, lint_rule_override, lint_finding, backend, plan | D03-03-PH02 (bảng lint_rule, lint_rule_override, lint_finding…); tệp 02-0020-lint-backend-plan.sql; phục vụ FR-02-012… | TK-DB-02-003 | M | 12 |
| TK-DB-02-006 | PD2 | Bảng plan_operation_scope | D03-03-PH02 (bảng plan_operation_scope); tệp 02-0020-lint-backend-plan.sql; phục vụ FR-02-029 | TK-DB-02-005 | S | 13 |
| TK-DB-02-007 | PD2 | Bảng subscription, subscription_state_history, version_state_history, grant_job, review_request | D03-03-PH02 (bảng subscription, subscription_state_history, version_state_history…); tệp 02-0030-lifecycle.sql; phục vụ FR-02-017… | TK-DB-02-005 | M | 13 |
| TK-DB-02-008 | PD2 | Bảng version_contributor, review_decision, deprecation_reminder | D03-03-PH02 (bảng version_contributor, review_decision, deprecation_reminder); tệp 02-0030-lifecycle.sql; phục vụ FR-02-034… | TK-DB-02-007 | S | 14 |
| TK-DB-02-009 | PD2 | Bảng change_notice, change_notice_recipient, sla_commitment, sla_maintenance_window, sla_period | D03-03-PH02 (bảng change_notice, change_notice_recipient, sla_commitment…); tệp 02-0040-publish-sla-sync.sql; phục vụ FR-02-015… | TK-DB-02-002 | M | 11 |
| TK-DB-02-010 | PD2 | Bảng usage_daily, national_sync_record, national_sync_run, config_epoch, config_change_log | D03-03-PH02 (bảng usage_daily, national_sync_record, national_sync_run…); tệp 02-0040-publish-sla-sync.sql; phục vụ FR-02-017… | TK-DB-02-002 | M | 11 |
| TK-DB-02-011 | PD2 | Bảng publish_job, gateway_drift | D03-03-PH02 (bảng publish_job, gateway_drift); tệp 02-0040-publish-sla-sync.sql; phục vụ FR-02-020… | TK-DB-02-002 | S | 11 |
| TK-DB-02-012 | PD2 | Bảng async_operation, pending_command, inbox_event, outbox_event, idempotency_record | D03-03-PH02 (bảng async_operation, pending_command, inbox_event…); tệp 02-0050-platform.sql; phục vụ FR-02-009… | TK-DB-02-001 | M | 10 |
| TK-DB-02-013 | PD2 | Bảng job_lease, import_session, legacy_id_map | D03-03-PH02 (bảng job_lease, import_session, legacy_id_map); tệp 02-0050-platform.sql; phục vụ FR-02-038… | TK-DB-02-001 | S | 10 |
| TK-DB-02-090 | PD2 | Dữ liệu khởi tạo, quyền vai CSDL, kiểm cách ly toàn schema PH-02 | D03-03-PH02 chương 4, 5; 03-thiet-ke/csdl/ph02/test | TK-DB-02-004, TK-DB-02-006, TK-DB-02-008, TK-DB-02-009, TK-DB-02-010, TK-DB-02-011, TK-DB-02-012, TK-DB-02-013 | S | 15 |

: Task lane DB của PH-02

### 3.3. Bảo mật và phân quyền (SEC)

Lane SEC có 3 task ở PD2, PD4; cổng kiểm chính CI-2, CI-7, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SEC-02-001 | PD2 | Chính sách quyền PH-02: vai trò Keycloak, Rego PERM-02-* | D02-08 (PH-02); D03-07 | TK-SEC-00-105, TK-SPEC-02-002 | S | 5 |
| TK-SEC-02-002 | PD2 | Kiểm thử bảo mật PH-02 | D05-01; D05-02-PH02 (ca bảo mật); D03-07 | TK-BE-02-001, TK-BE-02-002, TK-BE-02-003, TK-BE-02-004, TK-BE-02-005, TK-BE-02-006, TK-BE-02-007, TK-BE-02-008, TK-BE-02-010-2, TK-BE-02-012, TK-BE-02-013, TK-BE-02-014, TK-BE-02-015, TK-BE-02-018, TK-BE-02-019, TK-BE-02-020, TK-BE-02-021, TK-BE-02-023, TK-BE-02-025, TK-BE-02-026, TK-BE-02-027, TK-BE-02-028, TK-BE-02-029, TK-BE-02-032, TK-BE-02-033, TK-BE-02-034-2, TK-BE-02-040, TK-BE-02-043, TK-BE-02-044, TK-BE-02-045, TK-BE-02-046-2, TK-BE-02-048, TK-BE-02-049, TK-BE-02-050, TK-BE-02-051, TK-BE-02-053, TK-BE-02-054, TK-BE-02-056, TK-BE-02-057, TK-BE-02-059, TK-BE-02-061-2, TK-BE-02-062, TK-FE-02-01, TK-FE-02-02, TK-FE-02-03, TK-FE-02-04, TK-FE-02-05, TK-FE-02-06, TK-FE-02-07, TK-FE-02-08, TK-FE-02-09, TK-FE-02-10, TK-FE-02-11, TK-FE-02-12, TK-FE-02-13, TK-FE-02-14, TK-FE-02-15, TK-FE-02-16, TK-FE-02-17 | M | 20 |
| TK-SEC-02-003 | PD4 | Kiểm thử bảo mật PH-02 (phần PD4) | D05-01; D05-02-PH02 (ca bảo mật); D03-07 | TK-BE-02-009, TK-BE-02-052, TK-BE-02-058, TK-BE-02-060 | M | 15 |

: Task lane SEC của PH-02

### 3.4. Backend và API (BE)

Lane BE có 67 task ở PD2, PD4; cổng kiểm chính CI-1…CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-BE-02-000 | PD2 | Khung mô-đun PH-02 trong dh-connect | D03-02-PH02; D04-01 §3.2 | TK-BE-00-121, TK-SPEC-02-005, TK-BE-00-001, TK-BE-00-002, TK-BE-00-003, TK-BE-00-004, TK-BE-00-005, TK-BE-00-010, TK-BE-00-011, TK-BE-00-012, TK-BE-00-020, TK-BE-00-021, TK-BE-00-022, TK-BE-00-023, TK-BE-00-024, TK-BE-00-030, TK-BE-00-031, TK-BE-00-032, TK-BE-00-033, TK-BE-00-034, TK-BE-00-040, TK-BE-00-041, TK-BE-00-042, TK-BE-00-043, TK-BE-00-050, TK-BE-00-051, TK-BE-00-052, TK-BE-00-053, TK-BE-00-054, TK-BE-00-060, TK-BE-00-061, TK-BE-00-062, TK-BE-00-070, TK-BE-00-071, TK-BE-00-072, TK-BE-00-080, TK-BE-00-081, TK-BE-00-082, TK-BE-00-090, TK-BE-00-091, TK-BE-00-092, TK-BE-00-093 | S | 8 |
| TK-BE-02-001 | PD2 | FR-02-001 Liệt kê API trong danh mục, lọc, sắp xếp | FR-02-001; US-02-001; EP-02-A; API-02-001 | TK-SEC-02-001, TK-DB-02-002 | S | 11 |
| TK-BE-02-002 | PD2 | FR-02-002 Xem chi tiết API | FR-02-002; US-02-002; EP-02-A; API-02-002, API-02-090, API-02-091 | TK-SEC-02-001, TK-DB-02-003 | M | 12 |
| TK-BE-02-003 | PD2 | FR-02-003 Tìm kiếm toàn văn danh mục | FR-02-003; US-02-003; EP-02-A; API-02-003 | TK-SEC-02-001, TK-DB-02-003 | S | 12 |
| TK-BE-02-004 | PD2 | FR-02-004 Cung cấp danh mục cho HTTT khai thác và cổng nhà phát triển theo mức hiển thị | FR-02-004; US-02-004; EP-02-A; API-02-004, API-02-005, API-02-081 | TK-SEC-02-001, TK-DB-02-002, TK-DB-02-004 | M | 11 |
| TK-BE-02-005 | PD2 | FR-02-005 Xem đường dẫn sử dụng và mẫu gọi API | FR-02-005; US-02-005; EP-02-A; API-02-006 | TK-BE-02-024 | S | 14 |
| TK-BE-02-006 | PD2 | FR-02-006 Tải đặc tả OpenAPI đã công bố | FR-02-006; US-02-006; EP-02-A; API-02-007 | TK-SEC-02-001, TK-DB-02-003 | S | 12 |
| TK-BE-02-007 | PD2 | FR-02-007 Phân loại và gắn thẻ API | FR-02-007; US-02-007; EP-02-A; API-02-008; EVT-02-02 | TK-SEC-02-001, TK-DB-02-002 | L | 11 |
| TK-BE-02-008 | PD2 | FR-02-008 Quản lý bộ phân loại và thẻ | FR-02-008; US-02-008; EP-02-A; API-02-009, API-02-010, API-02-011, API-02-012; EVT-02-02 | TK-SEC-02-001, TK-DB-02-002 | M | 11 |
| TK-BE-02-009 | PD4 | FR-02-009 Hiển thị dịch vụ sự kiện (topic) trong danh mục | FR-02-009; US-02-009; EP-02-A; API-02-013 | TK-SEC-02-001, TK-DB-02-012, TK-SPEC-10-002 | S | 11 |
| TK-BE-02-010 | PD2 | FR-02-010 Đăng ký API mới bằng trình hướng dẫn · phần 1 luồng chính | FR-02-010; US-02-010; EP-02-B; API-02-014; EVT-02-01 | TK-SEC-02-001, TK-DB-02-002 | L | 11 |
| TK-BE-02-010-2 | PD2 | FR-02-010 Đăng ký API mới bằng trình hướng dẫn · phần 2 nhánh và ngoại lệ | FR-02-010; US-02-010; EP-02-B; API-02-014; EVT-02-01 | TK-BE-02-010 | M | 12 |
| TK-BE-02-011 | PD2 | FR-02-011 Nạp đặc tả OpenAPI từ tệp, nội dung dán hoặc URL | FR-02-011; US-02-011; EP-02-B; API-02-015; EVT-02-07 | TK-DB-02-003, TK-BE-02-010 | L | 12 |
| TK-BE-02-012 | PD2 | FR-02-012 Đồng bộ lại đặc tả từ URL nguồn, phát hiện thay đổi | FR-02-012; US-02-012; EP-02-B; API-02-016, API-02-095; EVT-02-07 | TK-SEC-02-001, TK-DB-02-005, TK-DB-02-012 | M | 13 |
| TK-BE-02-013 | PD2 | FR-02-013 Tự đăng ký API từ luồng REST của PH-04 | FR-02-013; US-02-013; EP-02-B; API-02-017; EVT-02-01, EVT-02-02 | TK-SEC-02-001, TK-DB-02-002, TK-DB-02-012, TK-SPEC-04-002 | L | 11 |
| TK-BE-02-014 | PD2 | FR-02-014 Sửa thông tin API và đặc tả khi còn bản nháp | FR-02-014; US-02-014; EP-02-B; API-02-018; EVT-02-02 | TK-SEC-02-001, TK-DB-02-003 | L | 12 |
| TK-BE-02-015 | PD2 | FR-02-015 Cung cấp mẫu đặc tả và quy ước viết API | FR-02-015; US-02-015; EP-02-B; API-02-019 | TK-SEC-02-001, TK-DB-02-009 | S | 12 |
| TK-BE-02-016 | PD2 | FR-02-016 Kiểm tra đặc tả lớp 1: chuẩn OpenAPI 3.1 | FR-02-016; US-02-016; EP-02-C; API-02-020, API-02-021 | TK-BE-02-011, TK-BE-02-034 | M | 16 |
| TK-BE-02-017 | PD2 | FR-02-017 Kiểm tra đặc tả lớp 2: quy ước nền tảng | FR-02-017; US-02-017; EP-02-C; API-02-020, API-02-021, API-02-092 | TK-DB-02-009, TK-DB-02-010, TK-BE-02-016 | M | 17 |
| TK-BE-02-018 | PD2 | FR-02-018 Quét bí mật và dữ liệu cá nhân thật trong đặc tả | FR-02-018; US-02-018; EP-02-C; API-02-020, API-02-021, API-02-093, API-02-094 | TK-BE-02-017 | M | 18 |
| TK-BE-02-019 | PD2 | FR-02-019 Kiểm tra đặc tả không lưu (xem trước khi gõ) | FR-02-019; US-02-019; EP-02-C; API-02-022 | TK-SEC-02-001, TK-DB-02-005 | S | 13 |
| TK-BE-02-020 | PD2 | FR-02-020 Phát hiện API trùng chức năng | FR-02-020; US-02-020; EP-02-C; API-02-023 | TK-SEC-02-001, TK-DB-02-005, TK-DB-02-011 | S | 13 |
| TK-BE-02-021 | PD2 | FR-02-021 Quản lý bộ luật kiểm tra quy ước | FR-02-021; US-02-021; EP-02-C; API-02-024, API-02-025 | TK-SEC-02-001, TK-DB-02-005 | M | 13 |
| TK-BE-02-022 | PD2 | FR-02-022 Khai báo backend của API | FR-02-022; US-02-022; EP-02-D; API-02-026, API-02-027, API-02-029; EVT-02-02 | TK-SEC-02-001, TK-DB-02-005 | L | 13 |
| TK-BE-02-023 | PD2 | FR-02-023 Cấu hình cân bằng tải, thời gian chờ, thử lại, kiểm tra sức khỏe backend | FR-02-023; US-02-023; EP-02-D; API-02-028; EVT-02-02 | TK-BE-02-022 | M | 14 |
| TK-BE-02-024 | PD2 | FR-02-024 Quản lý context-path và kiểm tra trùng | FR-02-024; US-02-024; EP-02-D; API-02-018, API-02-030 | TK-SEC-02-001, TK-DB-02-005 | M | 13 |
| TK-BE-02-025 | PD2 | FR-02-025 Xem sức khỏe backend | FR-02-025; US-02-025; EP-02-D; API-02-031 | TK-SEC-02-001, TK-DB-02-005 | S | 13 |
| TK-BE-02-026 | PD2 | FR-02-026 Sinh khung route cho PH-04 từ đặc tả | FR-02-026; US-02-026; EP-02-D; API-02-032, API-02-095; EVT-02-02 | TK-SEC-02-001, TK-DB-02-005, TK-DB-02-012, TK-SPEC-04-002 | L | 13 |
| TK-BE-02-027 | PD2 | FR-02-027 Tạo gói sử dụng: thông tin và điều kiện truy cập | FR-02-027; US-02-027; EP-02-E; API-02-033, API-02-034, API-02-035, API-02-096; EVT-02-08 | TK-BE-02-030 | L | 17 |
| TK-BE-02-028 | PD2 | FR-02-028 Chọn kiểu xác thực của gói | FR-02-028; US-02-028; EP-02-E; API-02-036 | TK-SEC-02-001, TK-DB-02-005 | M | 13 |
| TK-BE-02-029 | PD2 | FR-02-029 Khai báo hạn mức và đường dẫn cho phép của gói | FR-02-029; US-02-029; EP-02-E; API-02-036; EVT-02-08 | TK-SEC-02-001, TK-DB-02-006 | L | 14 |
| TK-BE-02-030 | PD2 | FR-02-030 Công bố gói (STAGING sang PUBLISHED) | FR-02-030; US-02-030; EP-02-E; API-02-037, API-02-044, API-02-045; EVT-02-08 | TK-BE-02-035 | L | 16 |
| TK-BE-02-031 | PD2 | FR-02-031 Ngừng khuyến nghị gói | FR-02-031; US-02-031; EP-02-E; API-02-038, API-02-096, API-02-044; EVT-02-08, EVT-02-12 | TK-SEC-02-001, TK-DB-02-005 | L | 13 |
| TK-BE-02-032 | PD2 | FR-02-032 Đóng gói | FR-02-032; US-02-032; EP-02-E; API-02-041, API-02-039; EVT-02-08 | TK-SEC-02-001, TK-DB-02-005 | M | 13 |
| TK-BE-02-033 | PD2 | FR-02-033 Sao chép gói sang phiên bản mới | FR-02-033; US-02-033; EP-02-E; API-02-040; EVT-02-08 | TK-DB-02-005, TK-BE-02-042 | M | 13 |
| TK-BE-02-034 | PD2 | FR-02-034 Gửi duyệt công bố API · phần 1 luồng chính | FR-02-034; US-02-034; EP-02-F; API-02-042, API-02-043; EVT-02-04 | TK-SEC-02-001, TK-DB-02-008 | L | 15 |
| TK-BE-02-034-2 | PD2 | FR-02-034 Gửi duyệt công bố API · phần 2 nhánh và ngoại lệ | FR-02-034; US-02-034; EP-02-F; API-02-042, API-02-043; EVT-02-04 | TK-BE-02-034 | M | 16 |
| TK-BE-02-035 | PD2 | FR-02-035 Duyệt hoặc từ chối công bố (bốn mắt) | FR-02-035; US-02-035; EP-02-F; API-02-044, API-02-098, API-02-045, API-02-046; EVT-02-05, EVT-02-06, EVT-02-08, EVT-02-11 | TK-SEC-02-001, TK-DB-02-008 | L | 15 |
| TK-BE-02-036 | PD2 | FR-02-036 Công bố API ra gateway và danh mục | FR-02-036; US-02-036; EP-02-F; API-02-047, API-02-082; EVT-02-05, EVT-02-06, EVT-02-12 | TK-DB-02-010, TK-DB-02-011, TK-BE-02-035 | L | 16 |
| TK-BE-02-037 | PD2 | FR-02-037 Tạm ngừng và tiếp tục API | FR-02-037; US-02-037; EP-02-F; API-02-048, API-02-049; EVT-02-06, EVT-02-12 | TK-SEC-02-001, TK-DB-02-007, TK-DB-02-011 | L | 14 |
| TK-BE-02-038 | PD2 | FR-02-038 Ngừng khuyến nghị API có lộ trình | FR-02-038; US-02-038; EP-02-F; API-02-044, API-02-050; EVT-02-06, EVT-02-12 | TK-SEC-02-001, TK-DB-02-008, TK-DB-02-013 | L | 15 |
| TK-BE-02-039 | PD2 | FR-02-039 Ngừng hẳn API | FR-02-039; US-02-039; EP-02-F; API-02-044, API-02-051; EVT-02-06, EVT-02-12 | TK-SEC-02-001, TK-DB-02-007, TK-DB-02-013 | L | 14 |
| TK-BE-02-040 | PD2 | FR-02-040 Xóa API | FR-02-040; US-02-040; EP-02-F; API-02-052; EVT-02-03 | TK-SEC-02-001, TK-DB-02-002 | L | 11 |
| TK-BE-02-041 | PD2 | FR-02-041 Đặt mức hiển thị, công bố và gỡ khỏi cổng nhà phát triển | FR-02-041; US-02-041; EP-02-F; API-02-053; EVT-02-02 | TK-SEC-02-001, TK-DB-02-007 | L | 14 |
| TK-BE-02-042 | PD2 | FR-02-042 Tạo phiên bản mới | FR-02-042; US-02-042; EP-02-F; API-02-054; EVT-02-02 | TK-SEC-02-001, TK-DB-02-002 | L | 11 |
| TK-BE-02-043 | PD2 | FR-02-043 So sánh phiên bản và phân loại thay đổi phá vỡ | FR-02-043; US-02-043; EP-02-F; API-02-055 | TK-DB-02-004, TK-DB-02-012, TK-BE-02-034 | L | 16 |
| TK-BE-02-044 | PD2 | FR-02-044 Phân tích tác động của thay đổi tới bên khai thác | FR-02-044; US-02-044; EP-02-F; API-02-056 | TK-SEC-02-001, TK-DB-02-002, TK-DB-02-004 | M | 11 |
| TK-BE-02-045 | PD2 | FR-02-045 Chuyển chủ quản API | FR-02-045; US-02-045; EP-02-F; API-02-057; EVT-02-02 | TK-SEC-02-001, TK-DB-02-003 | L | 12 |
| TK-BE-02-046 | PD2 | FR-02-046 Gửi đăng ký sử dụng API · phần 1 luồng chính | FR-02-046; US-02-046; EP-02-G; API-02-058; EVT-02-09 | TK-SEC-02-001, TK-DB-02-007 | L | 14 |
| TK-BE-02-046-2 | PD2 | FR-02-046 Gửi đăng ký sử dụng API · phần 2 nhánh và ngoại lệ | FR-02-046; US-02-046; EP-02-G; API-02-058; EVT-02-09 | TK-BE-02-046 | M | 15 |
| TK-BE-02-047 | PD2 | FR-02-047 Duyệt hoặc từ chối đăng ký sử dụng | FR-02-047; US-02-047; EP-02-G; API-02-044, API-02-098, API-02-045, API-02-046; EVT-02-10, EVT-02-11 | TK-SEC-02-001, TK-DB-02-008 | L | 15 |
| TK-BE-02-048 | PD2 | FR-02-048 Cấp phạm vi truy cập theo đăng ký đã duyệt | FR-02-048; US-02-048; EP-02-G; API-02-067, API-02-068; EVT-02-10 | TK-DB-02-011, TK-DB-02-012, TK-BE-02-047, TK-BE-02-046 | L | 16 |
| TK-BE-02-049 | PD2 | FR-02-049 Xem đăng ký theo API | FR-02-049; US-02-049; EP-02-G; API-02-059, API-02-060 | TK-SEC-02-001, TK-DB-02-007 | M | 14 |
| TK-BE-02-050 | PD2 | FR-02-050 Xem đăng ký theo HTTT | FR-02-050; US-02-050; EP-02-G; API-02-059, API-02-060 | TK-SEC-02-001, TK-DB-02-007 | M | 14 |
| TK-BE-02-051 | PD2 | FR-02-051 Tạm ngừng, tiếp tục, thu hồi, hủy đăng ký | FR-02-051; US-02-051; EP-02-G; API-02-061, API-02-062, API-02-063, API-02-064; EVT-02-11 | TK-SEC-02-001, TK-DB-02-007, TK-DB-02-012 | L | 14 |
| TK-BE-02-052 | PD4 | FR-02-052 Gia hạn và rà soát định kỳ đăng ký | FR-02-052; US-02-052; EP-02-G; API-02-065, API-02-066; EVT-02-11 | TK-SEC-02-001, TK-DB-02-007, TK-DB-02-013 | L | 14 |
| TK-BE-02-053 | PD2 | FR-02-053 Đồng bộ danh mục lên Nền tảng quốc gia qua PH-14 | FR-02-053; US-02-053; EP-02-H; API-02-069, API-02-071, API-02-095; EVT-02-14 | TK-SEC-02-001, TK-DB-02-010 | L | 12 |
| TK-BE-02-054 | PD2 | FR-02-054 Theo dõi trạng thái đồng bộ, thử lại, cảnh báo quá hạn | FR-02-054; US-02-054; EP-02-H; API-02-070, API-02-071, API-02-072; EVT-02-14 | TK-SEC-02-001, TK-DB-02-010, TK-DB-02-013 | L | 12 |
| TK-BE-02-055 | PD2 | FR-02-055 Khai báo cam kết chất lượng dịch vụ (SLA) | FR-02-055; US-02-055; EP-02-I; API-02-073, API-02-074; EVT-02-02, EVT-02-12 | TK-SEC-02-001, TK-DB-02-009 | L | 12 |
| TK-BE-02-056 | PD2 | FR-02-056 Đối chiếu SLA thực tế, báo cáo tuân thủ | FR-02-056; US-02-056; EP-02-I; API-02-074, API-02-075, API-02-097; EVT-02-13 | TK-SEC-02-001, TK-DB-02-007, TK-DB-02-009, TK-DB-02-013 | L | 14 |
| TK-BE-02-057 | PD2 | FR-02-057 Thông báo thay đổi cho bên khai thác | FR-02-057; US-02-057; EP-02-I; API-02-076, API-02-077; EVT-02-12 | TK-DB-02-012, TK-BE-02-031, TK-BE-02-036, TK-BE-02-037, TK-BE-02-038, TK-BE-02-039, TK-BE-02-041, TK-BE-02-055 | L | 17 |
| TK-BE-02-058 | PD4 | FR-02-058 Thống kê sử dụng dịch vụ | FR-02-058; US-02-058; EP-02-I; API-02-078, API-02-079 | TK-SEC-02-001, TK-DB-02-010 | M | 12 |
| TK-BE-02-059 | PD2 | FR-02-059 Cung cấp giao diện nội bộ cho PH-03, PH-04, PH-15 | FR-02-059; US-02-059; EP-02-J; API-02-007, API-02-080, API-02-081, API-02-082 | TK-SEC-02-001, TK-DB-02-010 | M | 12 |
| TK-BE-02-060 | PD4 | FR-02-060 Đối soát cấu hình công bố với gateway | FR-02-060; US-02-060; EP-02-J; API-02-083, API-02-084, API-02-095; EVT-02-15 | TK-SEC-02-001, TK-DB-02-011, TK-DB-02-013 | L | 12 |
| TK-BE-02-061 | PD2 | FR-02-061 Di trú API, gói, đăng ký từ APIM cũ · phần 1 luồng chính | FR-02-061; US-02-061; EP-02-J; API-02-085, API-02-086, API-02-087; EVT-02-01 | TK-SEC-02-001, TK-DB-02-012, TK-DB-02-013 | L | 11 |
| TK-BE-02-061-2 | PD2 | FR-02-061 Di trú API, gói, đăng ký từ APIM cũ · phần 2 nhánh và ngoại lệ | FR-02-061; US-02-061; EP-02-J; API-02-085, API-02-086, API-02-087; EVT-02-01 | TK-BE-02-061 | M | 12 |
| TK-BE-02-062 | PD2 | FR-02-062 Cấu hình tham số của phân hệ | FR-02-062; US-02-062; EP-02-J; API-02-088, API-02-089 | TK-SEC-02-001, TK-DB-02-001 | M | 10 |

: Task lane BE của PH-02

### 3.5. Giao diện màn hình (FE)

Lane FE có 18 task ở PD2; cổng kiểm chính CI-4, CI-6, CI-9. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-FE-02-00 | PD2 | Khung tính năng PH-02 trên dh-console | D03-06-PH02 (danh sách màn); D03-06-00 §2.3 | TK-SPEC-02-002, TK-FE-00-001, TK-FE-00-002, TK-FE-00-003, TK-FE-00-004, TK-FE-00-005, TK-FE-00-011, TK-FE-00-020, TK-FE-00-021, TK-FE-00-022, TK-FE-00-023, TK-FE-00-024, TK-FE-00-030, TK-FE-00-031, TK-FE-00-032, TK-FE-00-033, TK-FE-00-034, TK-FE-00-040, TK-FE-00-043, TK-FE-00-050, TK-FE-00-051, TK-FE-00-052, TK-FE-00-053, TK-FE-00-054, TK-FE-00-060, TK-FE-00-061, TK-FE-00-062, TK-FE-00-070, TK-FE-00-071, TK-FE-00-072, TK-FE-00-080, TK-FE-00-081, TK-FE-00-082, TK-FE-00-090 | S | 18 |
| TK-FE-02-01 | PD2 | UI-02-01 Danh mục API | UI-02-01; FR-02-001, FR-02-003, FR-02-004, FR-02-007, FR-02-009, FR-02-025, FR-02-056 | TK-FE-02-00, TK-SPEC-02-005, TK-DS-00-360, TK-DS-00-227 | S | 19 |
| TK-FE-02-02 | PD2 | UI-02-02 Chi tiết API | UI-02-02; FR-02-002, FR-02-005, FR-02-006, FR-02-007, FR-02-012, FR-02-013, FR-02-014, FR-02-022, FR-02-023, FR-02-024… | TK-FE-02-00, TK-SPEC-02-005, TK-DS-00-369 | S | 19 |
| TK-FE-02-03 | PD2 | UI-02-03 Đăng ký API từ OpenAPI (siêu chi tiết) | UI-02-03; FR-02-007, FR-02-010, FR-02-011, FR-02-014, FR-02-015, FR-02-019, FR-02-020, FR-02-022, FR-02-024, FR-02-027… | TK-FE-02-00, TK-SPEC-02-005, TK-DS-00-407, TK-DS-00-203, TK-DS-00-227, TK-DS-00-375 | S | 19 |
| TK-FE-02-04 | PD2 | UI-02-04 Kết quả kiểm tra đặc tả | UI-02-04; FR-02-016, FR-02-017, FR-02-018, FR-02-019, FR-02-020 | TK-FE-02-00, TK-SPEC-02-005 | S | 19 |
| TK-FE-02-05 | PD2 | UI-02-05 So sánh phiên bản và tác động | UI-02-05; FR-02-043, FR-02-044 | TK-FE-02-00, TK-SPEC-02-005, TK-DS-00-368 | S | 19 |
| TK-FE-02-06 | PD2 | UI-02-06 Danh sách gói sử dụng | UI-02-06; FR-02-027, FR-02-030, FR-02-031, FR-02-032, FR-02-033 | TK-FE-02-00, TK-SPEC-02-005 | S | 19 |
| TK-FE-02-07 | PD2 | UI-02-07 Tạo, sửa gói sử dụng | UI-02-07; FR-02-027, FR-02-028, FR-02-029 | TK-FE-02-00, TK-SPEC-02-005 | S | 19 |
| TK-FE-02-08 | PD2 | UI-02-08 Danh sách đăng ký sử dụng | UI-02-08; FR-02-048, FR-02-050, FR-02-051, FR-02-052 | TK-FE-02-00, TK-SPEC-02-005 | S | 19 |
| TK-FE-02-09 | PD2 | UI-02-09 Gửi đăng ký sử dụng | UI-02-09; FR-02-046 | TK-FE-02-00, TK-SPEC-02-005, TK-DS-00-239 | S | 19 |
| TK-FE-02-10 | PD2 | UI-02-10 Duyệt công bố, gói, đăng ký | UI-02-10; FR-02-020, FR-02-030, FR-02-031, FR-02-035, FR-02-036, FR-02-038, FR-02-039, FR-02-041, FR-02-044, FR-02-047 | TK-FE-02-00, TK-SPEC-02-005, TK-DS-00-372, TK-DS-00-368 | S | 19 |
| TK-FE-02-11 | PD2 | UI-02-11 Tuân thủ SLA và thống kê | UI-02-11; FR-02-055, FR-02-056, FR-02-058 | TK-FE-02-00, TK-SPEC-02-005, TK-DS-00-406 | S | 19 |
| TK-FE-02-12 | PD2 | UI-02-12 Đồng bộ danh mục quốc gia | UI-02-12; FR-02-053, FR-02-054 | TK-FE-02-00, TK-SPEC-02-005 | S | 19 |
| TK-FE-02-13 | PD2 | UI-02-13 Lộ trình ngừng dùng và thông báo | UI-02-13; FR-02-038, FR-02-039, FR-02-044, FR-02-057 | TK-FE-02-00, TK-SPEC-02-005 | S | 19 |
| TK-FE-02-14 | PD2 | UI-02-14 Phân loại và thẻ | UI-02-14; FR-02-007, FR-02-008 | TK-FE-02-00, TK-SPEC-02-005, TK-DS-00-408 | S | 19 |
| TK-FE-02-15 | PD2 | UI-02-15 Bộ luật kiểm tra quy ước | UI-02-15; FR-02-021 | TK-FE-02-00, TK-SPEC-02-005, TK-DS-00-221 | S | 19 |
| TK-FE-02-16 | PD2 | UI-02-16 Nhập từ APIM cũ | UI-02-16; FR-02-061 | TK-FE-02-00, TK-SPEC-02-005, TK-DS-00-359, TK-DS-00-363 | S | 19 |
| TK-FE-02-17 | PD2 | UI-02-17 Cài đặt phân hệ và đối soát | UI-02-17; FR-02-060, FR-02-062 | TK-FE-02-00, TK-SPEC-02-005 | S | 19 |

: Task lane FE của PH-02

### 3.6. Tích hợp giữa phân hệ và hệ ngoài (INT)

Lane INT có 2 task ở PD2, PD4; cổng kiểm chính CI-3, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-INT-02-001 | PD2 | Tích hợp PH-02 với PH-04: FR-02-013, FR-02-026 | FR-02-013; FR-02-026; tham chiếu EVT-04-02, EVT-04-04, EVT-04-07, FR-04-003, FR-04-052 | TK-BE-02-013, TK-BE-04-004, TK-BE-04-042, TK-BE-04-052, TK-BE-02-026, TK-BE-04-003 | M | 16 |
| TK-INT-02-002 | PD4 | Tích hợp PH-02 với PH-10: FR-02-009 | FR-02-009; tham chiếu EVT-10-01, EVT-10-03, EVT-10-04 | TK-BE-02-009, TK-BE-10-014, TK-BE-10-009 | M | 14 |

: Task lane INT của PH-02

### 3.7. Kiểm thử và đánh giá (QA)

Lane QA có 35 task ở PD2, PD4; cổng kiểm chính CI-9, RG-2, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-QA-02-01 | PD2 | TS-02-01 Tra cứu danh mục, chi tiết, tìm kiếm, mẫu gọi và tải đặc tả | TS-02-01; TC-02-001…086; FR-02-001, FR-02-002, FR-02-003, FR-02-005, FR-02-006; UI-02-01, UI-02-02 | TK-QA-00-101, TK-QA-00-102, TK-BE-02-001, TK-BE-02-002, TK-BE-02-003, TK-BE-02-005, TK-BE-02-006, TK-FE-02-01, TK-FE-02-02 | M | 20 |
| TK-QA-02-02 | PD2 | TS-02-02 Danh mục cho máy, mức hiển thị và cách ly tenant khi đọc · phần PD2 | TS-02-02; TC-02-006…088; FR-02-001, FR-02-004, FR-02-013; UI-02-01 | TK-QA-00-101, TK-QA-00-102, TK-BE-02-001, TK-BE-02-004, TK-BE-02-013, TK-FE-02-01 | M | 20 |
| TK-QA-02-02-2 | PD4 | TS-02-02 Danh mục cho máy, mức hiển thị và cách ly tenant khi đọc · phần PD4 | TS-02-02; TC-02-006…088; FR-02-009; UI-02-01 | TK-BE-02-009, TK-QA-02-02 | M | 21 |
| TK-QA-02-03 | PD2 | TS-02-03 Phân loại, gắn thẻ và bộ phân loại | TS-02-03; TC-02-009…090; FR-02-007, FR-02-008; UI-02-02, UI-02-14 | TK-QA-00-101, TK-QA-00-102, TK-BE-02-007, TK-BE-02-008, TK-FE-02-02, TK-FE-02-14 | M | 20 |
| TK-QA-02-04 | PD2 | TS-02-04 Đăng ký API bằng trình hướng dẫn và nạp đặc tả | TS-02-04; TC-02-012…162; FR-02-010, FR-02-011, FR-02-014, FR-02-015, FR-02-024; UI-02-03 | TK-QA-00-101, TK-QA-00-102, TK-BE-02-010-2, TK-BE-02-011, TK-BE-02-014, TK-BE-02-015, TK-BE-02-024, TK-FE-02-03 | M | 20 |
| TK-QA-02-05 | PD2 | TS-02-05 Kiểm tra đặc tả hai lớp | TS-02-05; TC-02-017…095; FR-02-003, FR-02-016, FR-02-017, FR-02-019, FR-02-021; UI-02-03, UI-02-04, UI-02-15 | TK-QA-00-101, TK-QA-00-102, TK-BE-02-003, TK-BE-02-017, TK-BE-02-019, TK-BE-02-021, TK-FE-02-03, TK-FE-02-04, TK-FE-02-15 | M | 20 |
| TK-QA-02-06 | PD2 | TS-02-06 Bí mật, dữ liệu cá nhân thật và API trùng chức năng | TS-02-06; TC-02-021…097; FR-02-007, FR-02-010, FR-02-012, FR-02-018, FR-02-020; UI-02-03, UI-02-04, UI-02-10, UI-02-14 | TK-QA-00-101, TK-QA-00-102, TK-BE-02-007, TK-BE-02-010-2, TK-BE-02-012, TK-BE-02-018, TK-BE-02-020, TK-FE-02-03, TK-FE-02-04, TK-FE-02-10, TK-FE-02-14 | M | 20 |
| TK-QA-02-07 | PD2 | TS-02-07 Đồng bộ lại đặc tả, tự đăng ký từ luồng, khung route | TS-02-07; TC-02-025…163; FR-02-012, FR-02-013, FR-02-014, FR-02-026; UI-02-02 | TK-QA-00-101, TK-QA-00-102, TK-BE-02-012, TK-BE-02-013, TK-BE-02-014, TK-BE-02-026, TK-FE-02-02 | M | 20 |
| TK-QA-02-08 | PD2 | TS-02-08 Backend, cân bằng tải và sức khỏe | TS-02-08; TC-02-028…102; FR-02-011, FR-02-022, FR-02-023, FR-02-025; UI-02-02 | TK-QA-00-101, TK-QA-00-102, TK-BE-02-011, TK-BE-02-023, TK-BE-02-025, TK-FE-02-02 | M | 20 |
| TK-QA-02-09 | PD2 | TS-02-09 Gói sử dụng: thông tin, kiểu xác thực, hạn mức | TS-02-09; TC-02-032…106; FR-02-027, FR-02-028, FR-02-029; UI-02-06, UI-02-07 | TK-QA-00-101, TK-QA-00-102, TK-BE-02-027, TK-BE-02-028, TK-BE-02-029, TK-FE-02-06, TK-FE-02-07 | M | 20 |
| TK-QA-02-10 | PD2 | TS-02-10 Vòng đời gói: công bố, ngừng khuyến nghị, đóng, sao chép | TS-02-10; TC-02-035…166; FR-02-027, FR-02-030, FR-02-031, FR-02-032, FR-02-033, FR-02-035; UI-02-06, UI-02-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-02-027, TK-BE-02-031, TK-BE-02-032, TK-BE-02-033, TK-FE-02-06, TK-FE-02-10 | M | 20 |
| TK-QA-02-11 | PD2 | TS-02-11 Gửi duyệt, duyệt bốn mắt và công bố API | TS-02-11; TC-02-038…167; FR-02-014, FR-02-015, FR-02-022, FR-02-027, FR-02-028, FR-02-029, FR-02-034, FR-02-035…; UI-02-02, UI-02-04, UI-02-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-02-014, TK-BE-02-015, TK-BE-02-022, TK-BE-02-027, TK-BE-02-028, TK-BE-02-029, TK-BE-02-034-2, TK-BE-02-036, TK-BE-02-047, TK-BE-02-059, TK-FE-02-02, TK-FE-02-04, TK-FE-02-10 | M | 20 |
| TK-QA-02-12 | PD2 | TS-02-12 Tạm ngừng khẩn và tiếp tục | TS-02-12; TC-02-042…165; FR-02-023, FR-02-036, FR-02-037; UI-02-02 | TK-QA-00-101, TK-QA-00-102, TK-BE-02-023, TK-BE-02-036, TK-BE-02-037, TK-FE-02-02 | M | 20 |
| TK-QA-02-13 | PD2 | TS-02-13 Phiên bản mới, so sánh và tác động | TS-02-13; TC-02-044…117; FR-02-004, FR-02-036, FR-02-042, FR-02-043, FR-02-044; UI-02-02, UI-02-05 | TK-QA-00-101, TK-QA-00-102, TK-BE-02-004, TK-BE-02-036, TK-BE-02-042, TK-BE-02-043, TK-BE-02-044, TK-FE-02-02, TK-FE-02-05 | M | 20 |
| TK-QA-02-14 | PD2 | TS-02-14 Ngừng khuyến nghị, ngừng hẳn, xóa API | TS-02-14; TC-02-047…120; FR-02-015, FR-02-038, FR-02-039, FR-02-040, FR-02-044; UI-02-02, UI-02-13 | TK-QA-00-101, TK-QA-00-102, TK-BE-02-015, TK-BE-02-038, TK-BE-02-039, TK-BE-02-040, TK-BE-02-044, TK-FE-02-02, TK-FE-02-13 | M | 20 |
| TK-QA-02-15 | PD2 | TS-02-15 Mức hiển thị và chuyển chủ quản | TS-02-15; TC-02-051…121; FR-02-041, FR-02-045, FR-02-054; UI-02-02, UI-02-12 | TK-QA-00-101, TK-QA-00-102, TK-BE-02-041, TK-BE-02-045, TK-BE-02-054, TK-FE-02-02, TK-FE-02-12 | M | 20 |
| TK-QA-02-16 | PD2 | TS-02-16 Đăng ký sử dụng: gửi và duyệt | TS-02-16; TC-02-053…126; FR-02-046, FR-02-047, FR-02-051; UI-02-08, UI-02-09, UI-02-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-02-046-2, TK-BE-02-047, TK-BE-02-051, TK-FE-02-08, TK-FE-02-09, TK-FE-02-10 | M | 20 |
| TK-QA-02-17 | PD2 | TS-02-17 Cấp phạm vi truy cập và xem đăng ký | TS-02-17; TC-02-056…128; FR-02-013, FR-02-048, FR-02-049, FR-02-050; UI-02-02, UI-02-08 | TK-QA-00-101, TK-QA-00-102, TK-BE-02-013, TK-BE-02-048, TK-BE-02-049, TK-BE-02-050, TK-FE-02-02, TK-FE-02-08 | M | 20 |
| TK-QA-02-18 | PD2 | TS-02-18 Tạm ngừng, tiếp tục, thu hồi, hủy, gia hạn đăng ký · phần PD2 | TS-02-18; TC-02-058…130; FR-02-051; UI-02-08 | TK-QA-00-101, TK-QA-00-102, TK-BE-02-051, TK-FE-02-08 | M | 20 |
| TK-QA-02-18-2 | PD4 | TS-02-18 Tạm ngừng, tiếp tục, thu hồi, hủy, gia hạn đăng ký · phần PD4 | TS-02-18; TC-02-058…130; FR-02-052; UI-02-08 | TK-BE-02-052, TK-QA-02-18 | M | 21 |
| TK-QA-02-19 | PD2 | TS-02-19 Đồng bộ danh mục lên Nền tảng quốc gia | TS-02-19; TC-02-060…132; FR-02-014, FR-02-019, FR-02-053, FR-02-054; UI-02-12 | TK-QA-00-101, TK-QA-00-102, TK-BE-02-014, TK-BE-02-019, TK-BE-02-053, TK-BE-02-054, TK-FE-02-12 | M | 20 |
| TK-QA-02-20 | PD2 | TS-02-20 Cam kết chất lượng (SLA) và tuân thủ | TS-02-20; TC-02-062…168; FR-02-015, FR-02-055, FR-02-056; UI-02-11 | TK-QA-00-101, TK-QA-00-102, TK-BE-02-015, TK-BE-02-055, TK-BE-02-056, TK-FE-02-11 | M | 20 |
| TK-QA-02-21 | PD2 | TS-02-21 Thông báo thay đổi và thống kê · phần PD2 | TS-02-21; TC-02-064…136; FR-02-015, FR-02-057; UI-02-11, UI-02-13 | TK-QA-00-101, TK-QA-00-102, TK-BE-02-015, TK-BE-02-057, TK-FE-02-11, TK-FE-02-13 | M | 20 |
| TK-QA-02-21-2 | PD4 | TS-02-21 Thông báo thay đổi và thống kê · phần PD4 | TS-02-21; TC-02-064…136; FR-02-058; UI-02-11, UI-02-13 | TK-BE-02-058, TK-QA-02-21 | M | 21 |
| TK-QA-02-22 | PD2 | TS-02-22 Giao diện nội bộ và đối soát gateway · phần PD2 | TS-02-22; TC-02-066…138; FR-02-018, FR-02-020, FR-02-059; UI-02-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-02-018, TK-BE-02-020, TK-BE-02-059, TK-FE-02-17 | M | 20 |
| TK-QA-02-22-2 | PD4 | TS-02-22 Giao diện nội bộ và đối soát gateway · phần PD4 | TS-02-22; TC-02-066…138; FR-02-060; UI-02-17 | TK-BE-02-060, TK-QA-02-22 | M | 21 |
| TK-QA-02-23 | PD2 | TS-02-23 Di trú từ APIM cũ và tham số phân hệ | TS-02-23; TC-02-068…141; FR-02-061, FR-02-062; UI-02-16, UI-02-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-02-061-2, TK-BE-02-062, TK-FE-02-16, TK-FE-02-17 | M | 20 |
| TK-QA-02-24 | PD2 | TS-02-24 Hiệu năng và quy mô | TS-02-24; TC-02-070…143; FR-02-001, FR-02-002, FR-02-003, FR-02-004, FR-02-005, FR-02-006, FR-02-007, FR-02-010…; UI-02-12 | TK-QA-00-101, TK-QA-00-102, TK-BE-02-001, TK-BE-02-002, TK-BE-02-003, TK-BE-02-004, TK-BE-02-005, TK-BE-02-006, TK-BE-02-007, TK-BE-02-010-2, TK-BE-02-014, TK-BE-02-016, TK-BE-02-053, TK-FE-02-12 | M | 20 |
| TK-QA-02-25 | PD2 | TS-02-25 Cách ly tenant và không lộ bí mật xuyên suốt | TS-02-25; TC-02-077…148; FR-02-002, FR-02-006, FR-02-011, FR-02-012, FR-02-013, FR-02-014, FR-02-018, FR-02-022…; UI-02-02, UI-02-06, UI-02-08 | TK-QA-00-101, TK-QA-00-102, TK-BE-02-002, TK-BE-02-006, TK-BE-02-012, TK-BE-02-013, TK-BE-02-014, TK-BE-02-018, TK-BE-02-022, TK-BE-02-030, TK-BE-02-034-2, TK-BE-02-036, TK-BE-02-037, TK-BE-02-038, TK-BE-02-039, TK-BE-02-040, TK-BE-02-044, TK-BE-02-046-2, TK-BE-02-049, TK-BE-02-051, TK-BE-02-053, TK-BE-02-061-2, TK-FE-02-02, TK-FE-02-06, TK-FE-02-08 | M | 20 |
| TK-QA-02-26 | PD2 | TS-02-26 Sẵn sàng, cách ly sự cố và phục hồi · phần PD2 | TS-02-26; TC-02-080…150; FR-02-007, FR-02-008, FR-02-010, FR-02-011, FR-02-018, FR-02-020, FR-02-034, FR-02-036… | TK-QA-00-101, TK-QA-00-102, TK-BE-02-007, TK-BE-02-008, TK-BE-02-010-2, TK-BE-02-018, TK-BE-02-020, TK-BE-02-034-2, TK-BE-02-036, TK-BE-02-048, TK-BE-02-053, TK-BE-02-059 | M | 19 |
| TK-QA-02-26-2 | PD4 | TS-02-26 Sẵn sàng, cách ly sự cố và phục hồi · phần PD4 | TS-02-26; TC-02-080…150; FR-02-009, FR-02-060 | TK-BE-02-009, TK-BE-02-060, TK-QA-02-26 | M | 20 |
| TK-QA-02-27 | PD2 | TS-02-27 Truy cập, quan sát, thông báo và lưu giữ | TS-02-27; TC-02-082…152; FR-02-015, FR-02-016, FR-02-017, FR-02-018, FR-02-019, FR-02-036, FR-02-040, FR-02-056…; UI-02-01, UI-02-02, UI-02-03, UI-02-04, UI-02-05, UI-02-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-02-015, TK-BE-02-018, TK-BE-02-019, TK-BE-02-040, TK-BE-02-056, TK-BE-02-057, TK-FE-02-01, TK-FE-02-02, TK-FE-02-03, TK-FE-02-04, TK-FE-02-05, TK-FE-02-06, TK-FE-02-07, TK-FE-02-08, TK-FE-02-09, TK-FE-02-10, TK-FE-02-11, TK-FE-02-12, TK-FE-02-13, TK-FE-02-14, TK-FE-02-15, TK-FE-02-16, TK-FE-02-17 | M | 20 |
| TK-QA-02-28 | PD2 | TS-02-28 Giao diện: nhập liệu, trạng thái, nút theo quyền và ngôn ngữ | TS-02-28; TC-02-153…161; FR-02-001, FR-02-003, FR-02-010, FR-02-011, FR-02-016, FR-02-019, FR-02-021, FR-02-034…; UI-02-01, UI-02-02, UI-02-03, UI-02-04, UI-02-05, UI-02-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-02-001, TK-BE-02-003, TK-BE-02-010-2, TK-BE-02-016, TK-BE-02-019, TK-BE-02-021, TK-BE-02-034-2, TK-BE-02-035, TK-BE-02-037, TK-BE-02-043, TK-BE-02-044, TK-BE-02-046-2, TK-BE-02-047, TK-BE-02-051, TK-BE-02-054, TK-BE-02-056, TK-BE-02-061-2, TK-BE-02-062, TK-FE-02-01, TK-FE-02-02, TK-FE-02-03, TK-FE-02-04, TK-FE-02-05, TK-FE-02-06, TK-FE-02-07, TK-FE-02-08, TK-FE-02-09, TK-FE-02-10, TK-FE-02-11, TK-FE-02-12, TK-FE-02-13, TK-FE-02-14, TK-FE-02-15, TK-FE-02-16, TK-FE-02-17 | M | 20 |
| TK-QA-02-99 | PD2 | Chuẩn bị UAT và hồi quy PH-02 | D05-02-PH02 (UAT); D05-01 RG-2 | TK-QA-02-01, TK-QA-02-02, TK-QA-02-03, TK-QA-02-04, TK-QA-02-05, TK-QA-02-06, TK-QA-02-07, TK-QA-02-08, TK-QA-02-09, TK-QA-02-10, TK-QA-02-11, TK-QA-02-12, TK-QA-02-13, TK-QA-02-14, TK-QA-02-15, TK-QA-02-16, TK-QA-02-17, TK-QA-02-18, TK-QA-02-19, TK-QA-02-20, TK-QA-02-21, TK-QA-02-22, TK-QA-02-23, TK-QA-02-24, TK-QA-02-25, TK-QA-02-26, TK-QA-02-27, TK-QA-02-28, TK-SEC-02-002 | S | 21 |
| TK-QA-02-98 | PD4 | Chuẩn bị UAT và hồi quy PH-02 (phần PD4) | D05-02-PH02 (UAT); D05-01 RG-2 | TK-QA-02-02-2, TK-QA-02-18-2, TK-QA-02-21-2, TK-QA-02-22-2, TK-QA-02-26-2, TK-SEC-02-003 | S | 22 |

: Task lane QA của PH-02

### 3.8. Vận hành, quan sát, tài liệu vận hành (OPS)

Lane OPS có 3 task ở PD2, PD4; cổng kiểm chính RG-4. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-OPS-02-001 | PD2 | Quan sát PH-02: metric, dashboard, cảnh báo | NFR-02; D03-09 | TK-BE-02-000, TK-OPS-00-101 | S | 9 |
| TK-OPS-02-002 | PD2 | Runbook và tham số vận hành PH-02 | D02-03-PH02 mục 8.2; D03-09 | TK-BE-02-001, TK-BE-02-002, TK-BE-02-003, TK-BE-02-004, TK-BE-02-005, TK-BE-02-006, TK-BE-02-007, TK-BE-02-008, TK-BE-02-010-2, TK-BE-02-012, TK-BE-02-013, TK-BE-02-014, TK-BE-02-015, TK-BE-02-018, TK-BE-02-019, TK-BE-02-020, TK-BE-02-021, TK-BE-02-023, TK-BE-02-025, TK-BE-02-026, TK-BE-02-027, TK-BE-02-028, TK-BE-02-029, TK-BE-02-032, TK-BE-02-033, TK-BE-02-034-2, TK-BE-02-040, TK-BE-02-043, TK-BE-02-044, TK-BE-02-045, TK-BE-02-046-2, TK-BE-02-048, TK-BE-02-049, TK-BE-02-050, TK-BE-02-051, TK-BE-02-053, TK-BE-02-054, TK-BE-02-056, TK-BE-02-057, TK-BE-02-059, TK-BE-02-061-2, TK-BE-02-062, TK-OPS-02-001 | S | 19 |
| TK-OPS-02-003 | PD4 | Runbook và tham số vận hành PH-02 (phần PD4) | D02-03-PH02 mục 8.2; D03-09 | TK-BE-02-009, TK-BE-02-052, TK-BE-02-058, TK-BE-02-060, TK-OPS-02-001 | S | 15 |

: Task lane OPS của PH-02

### 3.9. Di trú hệ cũ (MIG)

Lane MIG có 1 task ở PD3; cổng kiểm chính RG-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-MIG-02-001 | PD3 | Di trú dữ liệu hệ cũ sang PH-02: APIM (API, Plan) | D03-03-PH02 (ánh xạ hệ cũ); D00-03 (LGC) | TK-MIG-00-101, TK-DB-02-090 | M | 16 |

: Task lane MIG của PH-02

## 4. PH-03 · apisix, dh-connect

Phân hệ có 157 task, phase chính PD2; theo lane: SPEC 5, DB 11, SEC 4, BE 60, FE 19, INT 3, QA 50, OPS 4, MIG 1.

### 4.1. Đặc tả máy đọc và hợp đồng (SPEC)

Lane SPEC có 5 task ở PD0; cổng kiểm chính G1, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SPEC-03-001 | PD0 | Gói đặc tả PH-03: goi.yaml, tóm tắt, AGENTS.md phân hệ | K-GOI-DAC-TA; D02-03-PH03; D03-02-PH03 | TK-SPEC-00-101, TK-SPEC-00-104 | S | 3 |
| TK-SPEC-03-002 | PD0 | Khóa hợp đồng PH-03: OpenAPI và AsyncAPI sạch lint | D03-04-PH03; 03-thiet-ke/api/ph03/ | TK-SPEC-03-001, TK-SPEC-00-105, TK-SPEC-00-102 | M | 4 |
| TK-SPEC-03-003 | PD0 | DDL PH-03 chạy được và changelog Liquibase | D03-03-PH03; 03-thiet-ke/csdl/ph03/ | TK-SPEC-03-001, TK-SPEC-00-102 | S | 4 |
| TK-SPEC-03-004 | PD0 | features.json và Gherkin chạy được PH-03 | D02-05 backlog/gherkin/us-03.feature; D05-02-PH03 | TK-SPEC-03-002, TK-SPEC-03-003 | M | 5 |
| TK-SPEC-03-005 | PD0 | Quyết định sẵn sàng PH-03 (san-sang.md) | Câu hỏi mở các tập PH03; datahub/spec/PH07/san-sang.md (mẫu) | TK-SPEC-03-004 | S | 6 |

: Task lane SPEC của PH-03

### 4.2. Cơ sở dữ liệu và lớp truy cập dữ liệu (DB)

Lane DB có 11 task ở PD2; cổng kiểm chính CI-2, CI-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-DB-03-001 | PD2 | Khung schema PH-03: vai, schema, hàm dùng chung, RLS phiên | D03-03-PH03 chương 1, 4 | TK-BE-03-000 | S | 9 |
| TK-DB-03-002 | PD2 | Bảng state_transition, change_request | D03-03-PH03 (bảng state_transition, change_request); tệp 03-0001-functions.sql; phục vụ FR-03-006… | TK-DB-03-001 | S | 10 |
| TK-DB-03-003 | PD2 | Bảng edge_host, upstream, upstream_node, route, route_state_event | D03-03-PH03 (bảng edge_host, upstream, upstream_node…); tệp 03-0020-routing.sql; phục vụ FR-03-013… | TK-DB-03-002 | M | 11 |
| TK-DB-03-004 | PD2 | Bảng consumer, consumer_credential, idempotency_key, revoked_token, emergency_block | D03-03-PH03 (bảng consumer, consumer_credential, idempotency_key…); tệp 03-0030-consumer.sql; phục vụ FR-03-002… | TK-DB-03-003 | M | 12 |
| TK-DB-03-005 | PD2 | Bảng plan_policy, subscription_ref, rate_limit_override, policy_template_setting | D03-03-PH03 (bảng plan_policy, subscription_ref, rate_limit_override…); tệp 03-0040-policy.sql; phục vụ FR-03-015… | TK-DB-03-004 | M | 13 |
| TK-DB-03-006 | PD2 | Bảng waf_exception, waf_virtual_patch, waf_mode, ip_block, edge_certificate | D03-03-PH03 (bảng waf_exception, waf_virtual_patch, waf_mode…); tệp 03-0050-edge.sql; phục vụ FR-03-001… | TK-DB-03-003 | M | 12 |
| TK-DB-03-007 | PD2 | Bảng client_ca, tls_exception, tenant_redirect | D03-03-PH03 (bảng client_ca, tls_exception, tenant_redirect); tệp 03-0050-edge.sql; phục vụ FR-03-001… | TK-DB-03-003 | S | 12 |
| TK-DB-03-008 | PD2 | Bảng snapshot_counter, config_snapshot, snapshot_violation, tenant_hold, source_cursor | D03-03-PH03 (bảng snapshot_counter, config_snapshot, snapshot_violation…); tệp 03-0060-snapshot.sql; phục vụ FR-03-039… | TK-DB-03-001 | M | 10 |
| TK-DB-03-009 | PD2 | Bảng param_definition, tenant_param | D03-03-PH03 (bảng param_definition, tenant_param); tệp 03-0070-params.sql; phục vụ FR-03-023… | TK-DB-03-002 | S | 11 |
| TK-DB-03-010 | PD2 | Bảng synthetic_check, legacy_import_job, outbox, shedlock | D03-03-PH03 (bảng synthetic_check, legacy_import_job, outbox…); tệp 03-0080-ops.sql; phục vụ FR-03-007… | TK-DB-03-003 | M | 12 |
| TK-DB-03-090 | PD2 | Dữ liệu khởi tạo, quyền vai CSDL, kiểm cách ly toàn schema PH-03 | D03-03-PH03 chương 4, 5; 03-thiet-ke/csdl/ph03/test | TK-DB-03-005, TK-DB-03-006, TK-DB-03-007, TK-DB-03-008, TK-DB-03-009, TK-DB-03-010 | S | 14 |

: Task lane DB của PH-03

### 4.3. Bảo mật và phân quyền (SEC)

Lane SEC có 4 task ở PD2, PD4, PD5; cổng kiểm chính CI-2, CI-7, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SEC-03-001 | PD2 | Chính sách quyền PH-03: vai trò Keycloak, Rego PERM-03-* | D02-08 (PH-03); D03-07 | TK-SEC-00-105, TK-SPEC-03-002 | S | 5 |
| TK-SEC-03-002 | PD2 | Kiểm thử bảo mật PH-03 | D05-01; D05-02-PH03 (ca bảo mật); D03-07 | TK-BE-03-001, TK-BE-03-004, TK-BE-03-006, TK-BE-03-007, TK-BE-03-011, TK-BE-03-014, TK-BE-03-017, TK-BE-03-018, TK-BE-03-019, TK-BE-03-020, TK-BE-03-021, TK-BE-03-022, TK-BE-03-023, TK-BE-03-025, TK-BE-03-028, TK-BE-03-029, TK-BE-03-031, TK-BE-03-032, TK-BE-03-033, TK-BE-03-035, TK-BE-03-036, TK-BE-03-038, TK-BE-03-041, TK-BE-03-042, TK-BE-03-043, TK-BE-03-044, TK-BE-03-045, TK-BE-03-046, TK-BE-03-047, TK-BE-03-051, TK-BE-03-053, TK-BE-03-054, TK-BE-03-055, TK-BE-03-056, TK-BE-03-059, TK-FE-03-01, TK-FE-03-02, TK-FE-03-03, TK-FE-03-04, TK-FE-03-05, TK-FE-03-06, TK-FE-03-07, TK-FE-03-08, TK-FE-03-09, TK-FE-03-10, TK-FE-03-11, TK-FE-03-12, TK-FE-03-13, TK-FE-03-15, TK-FE-03-16, TK-FE-03-17, TK-FE-03-18 | M | 21 |
| TK-SEC-03-003 | PD4 | Kiểm thử bảo mật PH-03 (phần PD4) | D05-01; D05-02-PH03 (ca bảo mật); D03-07 | TK-BE-03-008, TK-BE-03-010, TK-BE-03-024, TK-BE-03-027, TK-BE-03-037, TK-BE-03-057, TK-BE-03-058, TK-FE-03-14 | M | 20 |
| TK-SEC-03-004 | PD5 | Kiểm thử bảo mật PH-03 (phần PD5) | D05-01; D05-02-PH03 (ca bảo mật); D03-07 | TK-BE-03-034 | M | 11 |

: Task lane SEC của PH-03

### 4.4. Backend và API (BE)

Lane BE có 60 task ở PD2, PD4, PD5; cổng kiểm chính CI-1…CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-BE-03-000 | PD2 | Khung mô-đun PH-03 trong apisix, dh-connect | D03-02-PH03; D04-01 §3.2 | TK-SEC-00-104, TK-BE-00-121, TK-SPEC-03-005, TK-BE-00-001, TK-BE-00-002, TK-BE-00-003, TK-BE-00-004, TK-BE-00-005, TK-BE-00-010, TK-BE-00-011, TK-BE-00-012, TK-BE-00-020, TK-BE-00-021, TK-BE-00-022, TK-BE-00-023, TK-BE-00-024, TK-BE-00-030, TK-BE-00-031, TK-BE-00-032, TK-BE-00-033, TK-BE-00-034, TK-BE-00-040, TK-BE-00-041, TK-BE-00-042, TK-BE-00-043, TK-BE-00-050, TK-BE-00-051, TK-BE-00-052, TK-BE-00-053, TK-BE-00-054, TK-BE-00-060, TK-BE-00-061, TK-BE-00-062, TK-BE-00-070, TK-BE-00-071, TK-BE-00-072, TK-BE-00-080, TK-BE-00-081, TK-BE-00-082, TK-BE-00-090, TK-BE-00-091, TK-BE-00-092, TK-BE-00-093 | S | 8 |
| TK-BE-03-001 | PD2 | FR-03-001 Kết thúc TLS tại hai cửa vào | FR-03-001; US-03-001; EP-03-A; API-03-031, API-03-032, API-03-033, API-03-034; EVT-03-01 | TK-BE-03-049, TK-INT-00-101 | L | 14 |
| TK-BE-03-002 | PD2 | FR-03-002 Xác minh chứng thư khách mTLS | FR-03-002; US-03-002; EP-03-A; API-03-016, API-03-035 | TK-SEC-03-001, TK-DB-03-004, TK-DB-03-007, TK-SPEC-14-002 | L | 13 |
| TK-BE-03-003 | PD2 | FR-03-003 Giới hạn kết nối và tốc độ theo địa chỉ nguồn | FR-03-003; US-03-003; EP-03-A; API-03-036, API-03-086, API-03-087 | TK-SEC-03-001, TK-DB-03-006, TK-INT-00-101 | L | 13 |
| TK-BE-03-004 | PD2 | FR-03-004 Chặn tạm địa chỉ nguồn vi phạm liên tục | FR-03-004; US-03-004; EP-03-A; API-03-036, API-03-037, API-03-038; EVT-03-09 | TK-BE-03-003, TK-BE-03-005 | L | 14 |
| TK-BE-03-005 | PD2 | FR-03-005 WAF Coraza với bộ luật OWASP CRS | FR-03-005; US-03-005; EP-03-A; API-03-039; EVT-03-09 | TK-DB-03-006, TK-BE-03-009 | L | 13 |
| TK-BE-03-006 | PD2 | FR-03-006 Chế độ phát hiện, chặn của WAF và tự hạ khi quá tải | FR-03-006; US-03-006; EP-03-A; API-03-040, API-03-041, API-03-071, API-03-072, API-03-073; EVT-03-01, EVT-03-09 | TK-BE-03-005 | L | 14 |
| TK-BE-03-007 | PD2 | FR-03-007 Ngoại lệ luật WAF có thời hạn | FR-03-007; US-03-007; EP-03-A; API-03-042, API-03-043, API-03-044, API-03-045, API-03-046; EVT-03-05, EVT-03-06 | TK-SEC-03-001, TK-DB-03-006, TK-DB-03-010 | L | 13 |
| TK-BE-03-008 | PD4 | FR-03-008 Luật vá ảo khẩn cấp | FR-03-008; US-03-008; EP-03-A; API-03-047, API-03-048, API-03-049, API-03-097; EVT-03-01 | TK-SEC-03-001, TK-DB-03-006 | M | 13 |
| TK-BE-03-009 | PD2 | FR-03-009 Kiểm tra lược đồ và giới hạn kích thước yêu cầu | FR-03-009; US-03-009; EP-03-A; API-03-002, API-03-009 | TK-SEC-03-001, TK-DB-03-001 | M | 10 |
| TK-BE-03-010 | PD4 | FR-03-010 Xử lý CORS | FR-03-010; US-03-010; EP-03-A; API-03-050, API-03-051 | TK-SEC-03-001, TK-DB-03-001 | S | 10 |
| TK-BE-03-011 | PD2 | FR-03-011 Tiêu đề bảo mật và che thông tin máy chủ | FR-03-011; US-03-011; EP-03-A; API-03-086, API-03-087 | TK-SEC-03-001, TK-DB-03-001 | S | 10 |
| TK-BE-03-012 | PD2 | FR-03-012 Xác minh chữ ký JWT cục bộ | FR-03-012; US-03-012; EP-03-B; API-03-052 | TK-BE-03-015 | L | 18 |
| TK-BE-03-013 | PD2 | FR-03-013 Xác định tenant của lượt gọi | FR-03-013; US-03-013; EP-03-B; EVT-03-09 | TK-BE-03-012 | M | 19 |
| TK-BE-03-014 | PD2 | FR-03-014 Ràng buộc token với chứng thư khách | FR-03-014; US-03-014; EP-03-B; API-03-012, API-03-016; EVT-03-09 | TK-BE-03-002, TK-BE-03-013 | M | 20 |
| TK-BE-03-015 | PD2 | FR-03-015 Áp phương thức bảo mật theo gói sử dụng | FR-03-015; US-03-015; EP-03-B; API-03-021, API-03-022, API-03-066 | TK-BE-03-040 | M | 17 |
| TK-BE-03-016 | PD2 | FR-03-016 Kiểm tra đăng ký sử dụng và hiệu lực gói | FR-03-016; US-03-016; EP-03-B; API-03-012, API-03-021 | TK-SEC-03-001, TK-DB-03-005 | S | 14 |
| TK-BE-03-017 | PD2 | FR-03-017 Kiểm tra phạm vi quyền thô | FR-03-017; US-03-017; EP-03-B; API-03-002, API-03-022 | TK-BE-03-012, TK-BE-03-016 | S | 19 |
| TK-BE-03-018 | PD2 | FR-03-018 Thu hồi token nhanh bằng danh sách chặn | FR-03-018; US-03-018; EP-03-B; API-03-053, API-03-054; EVT-03-09 | TK-SEC-03-001, TK-DB-03-004, TK-DB-03-010, TK-SPEC-12-002 | L | 13 |
| TK-BE-03-019 | PD2 | FR-03-019 Ủy quyền chi tiết bằng OPA tại gateway | FR-03-019; US-03-019; EP-03-B; API-03-055 | TK-SEC-03-001, TK-DB-03-001 | M | 10 |
| TK-BE-03-020 | PD2 | FR-03-020 Danh sách cho phép và chặn đường dẫn | FR-03-020; US-03-020; EP-03-B; API-03-021, API-03-022, API-03-065 | TK-BE-03-016 | S | 15 |
| TK-BE-03-021 | PD2 | FR-03-021 Giới hạn tần suất theo bên gọi | FR-03-021; US-03-021; EP-03-C; API-03-021, API-03-022, API-03-029 | TK-BE-03-016, TK-BE-03-026 | M | 15 |
| TK-BE-03-022 | PD2 | FR-03-022 Hạn ngạch theo chu kỳ và cảnh báo ngưỡng | FR-03-022; US-03-022; EP-03-C; API-03-029, API-03-030; EVT-03-07 | TK-SEC-03-001, TK-DB-03-005 | M | 14 |
| TK-BE-03-023 | PD2 | FR-03-023 Hạn mức toàn tenant | FR-03-023; US-03-023; EP-03-C; API-03-023, API-03-024, API-03-071, API-03-072, API-03-073; EVT-03-11, EVT-03-07 | TK-SEC-03-001, TK-DB-03-005, TK-DB-03-009 | L | 14 |
| TK-BE-03-024 | PD4 | FR-03-024 Hạn mức theo route và thứ tự ưu tiên chính sách | FR-03-024; US-03-024; EP-03-C; API-03-025, API-03-026, API-03-027, API-03-028; EVT-03-11 | TK-BE-03-023 | M | 15 |
| TK-BE-03-025 | PD2 | FR-03-025 Phản hồi vượt hạn mức và tiêu đề hạn mức | FR-03-025; US-03-025; EP-03-C; API-03-025 | TK-SEC-03-001, TK-DB-03-001 | S | 10 |
| TK-BE-03-026 | PD2 | FR-03-026 Suy giảm có kiểm soát khi Valkey mất | FR-03-026; US-03-026; EP-03-C; API-03-077; EVT-03-09 | TK-SEC-03-001, TK-DB-03-010 | M | 13 |
| TK-BE-03-027 | PD4 | FR-03-027 Điều tiết theo tình trạng backend | FR-03-027; US-03-027; EP-03-C; API-03-029; EVT-03-09 | TK-BE-03-030 | M | 13 |
| TK-BE-03-028 | PD2 | FR-03-028 Định tuyến theo host, đường dẫn, phương thức | FR-03-028; US-03-028; EP-03-D; API-03-001, API-03-002 | TK-SEC-03-001, TK-DB-03-003 | M | 12 |
| TK-BE-03-029 | PD2 | FR-03-029 Cân bằng tải giữa các backend | FR-03-029; US-03-029; EP-03-D; API-03-005, API-03-006 | TK-BE-03-030 | S | 13 |
| TK-BE-03-030 | PD2 | FR-03-030 Kiểm tra sức khỏe backend chủ động và thụ động | FR-03-030; US-03-030; EP-03-D; API-03-006 | TK-SEC-03-001, TK-DB-03-003 | M | 12 |
| TK-BE-03-031 | PD2 | FR-03-031 Thời hạn chờ, ngắt mạch và trả lỗi nhanh | FR-03-031; US-03-031; EP-03-D; API-03-010; EVT-03-09 | TK-SEC-03-001, TK-DB-03-003 | L | 12 |
| TK-BE-03-032 | PD2 | FR-03-032 Sinh và truyền định danh truy vết | FR-03-032; US-03-032; EP-03-D | TK-SEC-03-001, TK-DB-03-001 | M | 10 |
| TK-BE-03-033 | PD2 | FR-03-033 Chuyển tiếp WebSocket và nén nội dung | FR-03-033; US-03-033; EP-03-D; API-03-002 | TK-SEC-03-001, TK-DB-03-001 | M | 10 |
| TK-BE-03-034 | PD5 | FR-03-034 Chuyển đổi gRPC và REST | FR-03-034; US-03-034; EP-03-D; API-03-002 | TK-SEC-03-001, TK-DB-03-001 | M | 10 |
| TK-BE-03-035 | PD2 | FR-03-035 Phiên bản API song song và tiêu đề ngừng dùng | FR-03-035; US-03-035; EP-03-D; API-03-002, API-03-007; EVT-03-03 | TK-SEC-03-001, TK-DB-03-003 | M | 12 |
| TK-BE-03-036 | PD2 | FR-03-036 Dừng và mở API tức thời | FR-03-036; US-03-036; EP-03-D; API-03-003, API-03-004; EVT-03-03 | TK-SEC-03-001, TK-DB-03-003 | L | 12 |
| TK-BE-03-037 | PD4 | FR-03-037 Chuyển tiếp lượt gọi của tenant đã sáp nhập | FR-03-037; US-03-037; EP-03-D; API-03-094, API-03-095, API-03-096; EVT-03-10 | TK-SEC-03-001, TK-DB-03-007 | M | 13 |
| TK-BE-03-038 | PD2 | FR-03-038 Phân cửa vào Internet và mạng nội bộ | FR-03-038; US-03-038; EP-03-D; API-03-008, API-03-071, API-03-072, API-03-073; EVT-03-03 | TK-SEC-03-001, TK-DB-03-003, TK-SPEC-14-002, TK-INT-00-101 | L | 12 |
| TK-BE-03-039 | PD2 | FR-03-039 Tổng hợp cấu hình gateway từ danh mục | FR-03-039; US-03-039; EP-03-E; API-03-056, API-03-057, API-03-059; EVT-03-01 | TK-DB-03-008, TK-DB-03-010, TK-BE-03-048 | M | 15 |
| TK-BE-03-040 | PD2 | FR-03-040 Kiểm tra hợp lệ cấu hình trước khi phát | FR-03-040; US-03-040; EP-03-E; API-03-058, API-03-059; EVT-03-12 | TK-BE-03-039 | L | 16 |
| TK-BE-03-041 | PD2 | FR-03-041 Sinh ảnh chụp cấu hình có phiên bản và chữ ký | FR-03-041; US-03-041; EP-03-E; API-03-057, API-03-059; EVT-03-01 | TK-BE-03-040 | M | 17 |
| TK-BE-03-042 | PD2 | FR-03-042 Phát ảnh chụp tới Git và bucket | FR-03-042; US-03-042; EP-03-E; API-03-060; EVT-03-01 | TK-SEC-03-001, TK-DB-03-008, TK-DB-03-010 | L | 13 |
| TK-BE-03-043 | PD2 | FR-03-043 Nạp ảnh chụp ở nút gateway | FR-03-043; US-03-043; EP-03-E; API-03-063, API-03-064 | TK-SEC-03-001, TK-DB-03-008 | L | 11 |
| TK-BE-03-044 | PD2 | FR-03-044 Quay lui về phiên bản cấu hình trước | FR-03-044; US-03-044; EP-03-E; API-03-056, API-03-061, API-03-062, API-03-098; EVT-03-02, EVT-03-01 | TK-SEC-03-001, TK-DB-03-002, TK-DB-03-008 | L | 11 |
| TK-BE-03-045 | PD2 | FR-03-045 Theo dõi nút và trạng thái đồng bộ | FR-03-045; US-03-045; EP-03-E; API-03-063, API-03-064 | TK-SEC-03-001, TK-DB-03-008, TK-DB-03-010 | M | 13 |
| TK-BE-03-046 | PD2 | FR-03-046 Đồng bộ consumer và thông tin xác thực công khai | FR-03-046; US-03-046; EP-03-E; API-03-011, API-03-012, API-03-013, API-03-015, API-03-014; EVT-03-04 | TK-SEC-03-001, TK-DB-03-005 | L | 14 |
| TK-BE-03-047 | PD2 | FR-03-047 Tạm ngừng khẩn cấp route hoặc consumer | FR-03-047; US-03-047; EP-03-E; API-03-017, API-03-018, API-03-019, API-03-020; EVT-03-03, EVT-03-04, EVT-03-09 | TK-SEC-03-001, TK-DB-03-004 | L | 13 |
| TK-BE-03-048 | PD2 | FR-03-048 Bộ mẫu chính sách gateway được duyệt sẵn | FR-03-048; US-03-048; EP-03-E; API-03-065, API-03-066, API-03-067; EVT-03-01 | TK-SEC-03-001, TK-DB-03-005 | M | 14 |
| TK-BE-03-049 | PD2 | FR-03-049 Quản lý chứng thư biên | FR-03-049; US-03-049; EP-03-E; API-03-035, API-03-068, API-03-069, API-03-070; EVT-03-08 | TK-SEC-03-001, TK-DB-03-006, TK-DB-03-007, TK-DB-03-010 | L | 13 |
| TK-BE-03-050 | PD2 | FR-03-050 Ghi siêu dữ liệu lượt gọi có che dữ liệu | FR-03-050; US-03-050; EP-03-F; API-03-074 | TK-SEC-03-001, TK-DB-03-001, TK-SPEC-13-002 | M | 10 |
| TK-BE-03-051 | PD2 | FR-03-051 Tra cứu và xuất nhật ký lượt gọi | FR-03-051; US-03-051; EP-03-F; API-03-074, API-03-075, API-03-076 | TK-BE-03-050 | M | 11 |
| TK-BE-03-052 | PD2 | FR-03-052 Phát chỉ số và vết OpenTelemetry | FR-03-052; US-03-052; EP-03-F; API-03-077 | TK-SEC-03-001, TK-DB-03-001 | M | 10 |
| TK-BE-03-053 | PD2 | FR-03-053 Kiểm tra tổng hợp cho API quan trọng | FR-03-053; US-03-053; EP-03-F; API-03-080, API-03-081, API-03-082, API-03-083; EVT-03-09 | TK-SEC-03-001, TK-DB-03-010 | L | 13 |
| TK-BE-03-054 | PD2 | FR-03-054 Cảnh báo sự kiện an ninh tại gateway | FR-03-054; US-03-054; EP-03-F; API-03-084, API-03-085; EVT-03-09 | TK-BE-03-050, TK-BE-03-052 | M | 11 |
| TK-BE-03-055 | PD2 | FR-03-055 Bảng điều khiển lưu lượng gateway | FR-03-055; US-03-055; EP-03-F; API-03-077, API-03-078, API-03-079 | TK-SEC-03-001, TK-DB-03-001 | M | 10 |
| TK-BE-03-056 | PD2 | FR-03-056 Tham số gateway theo tenant | FR-03-056; US-03-056; EP-03-G; API-03-086, API-03-087; EVT-03-11, EVT-03-01 | TK-SEC-03-001, TK-DB-03-009 | L | 12 |
| TK-BE-03-057 | PD4 | FR-03-057 Chạy thử chính sách bằng mô phỏng | FR-03-057; US-03-057; EP-03-G; API-03-088 | TK-SEC-03-001, TK-DB-03-001 | M | 10 |
| TK-BE-03-058 | PD4 | FR-03-058 Báo cáo sử dụng API theo HTTT và gói | FR-03-058; US-03-058; EP-03-G; API-03-089, API-03-090 | TK-SEC-03-001, TK-DB-03-001 | M | 10 |
| TK-BE-03-059 | PD2 | FR-03-059 Nhập cấu hình từ gateway cũ | FR-03-059; US-03-059; EP-03-G; API-03-091, API-03-092, API-03-093 | TK-SEC-03-001, TK-DB-03-010 | M | 13 |

: Task lane BE của PH-03

### 4.5. Giao diện màn hình (FE)

Lane FE có 19 task ở PD2, PD4; cổng kiểm chính CI-4, CI-6, CI-9. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-FE-03-00 | PD2 | Khung tính năng PH-03 trên dh-console | D03-06-PH03 (danh sách màn); D03-06-00 §2.3 | TK-SPEC-03-002, TK-FE-00-001, TK-FE-00-002, TK-FE-00-003, TK-FE-00-004, TK-FE-00-005, TK-FE-00-011, TK-FE-00-020, TK-FE-00-021, TK-FE-00-022, TK-FE-00-023, TK-FE-00-024, TK-FE-00-030, TK-FE-00-031, TK-FE-00-032, TK-FE-00-033, TK-FE-00-034, TK-FE-00-040, TK-FE-00-043, TK-FE-00-050, TK-FE-00-051, TK-FE-00-052, TK-FE-00-053, TK-FE-00-054, TK-FE-00-060, TK-FE-00-061, TK-FE-00-062, TK-FE-00-070, TK-FE-00-071, TK-FE-00-072, TK-FE-00-080, TK-FE-00-081, TK-FE-00-082, TK-FE-00-090 | S | 18 |
| TK-FE-03-01 | PD2 | UI-03-01 Tổng quan lưu lượng | UI-03-01; FR-03-026, FR-03-052, FR-03-053, FR-03-054, FR-03-055, FR-03-058 | TK-FE-03-00, TK-SPEC-03-005, TK-DS-00-406, TK-DS-00-239 | S | 19 |
| TK-FE-03-02 | PD2 | UI-03-02 Danh sách route | UI-03-02; FR-03-028, FR-03-035, FR-03-036, FR-03-047 | TK-FE-03-00, TK-SPEC-03-005, TK-DS-00-243 | S | 19 |
| TK-FE-03-03 | PD2 | UI-03-03 Chi tiết route (siêu chi tiết) | UI-03-03; FR-03-009, FR-03-010, FR-03-015, FR-03-017, FR-03-019, FR-03-020, FR-03-028, FR-03-029, FR-03-030, FR-03-031… | TK-FE-03-00, TK-SPEC-03-005, TK-DS-00-364, TK-DS-00-203, TK-DS-00-360 | M | 19 |
| TK-FE-03-04 | PD2 | UI-03-04 Danh sách consumer | UI-03-04; FR-03-046, FR-03-047 | TK-FE-03-00, TK-SPEC-03-005, TK-DS-00-243 | S | 19 |
| TK-FE-03-05 | PD2 | UI-03-05 Chi tiết consumer | UI-03-05; FR-03-014, FR-03-016, FR-03-018, FR-03-022, FR-03-046, FR-03-047, FR-03-051 | TK-FE-03-00, TK-SPEC-03-005, TK-DS-00-203 | S | 19 |
| TK-FE-03-06 | PD2 | UI-03-06 Hạn mức và hạn ngạch | UI-03-06; FR-03-021, FR-03-022, FR-03-023, FR-03-024, FR-03-027 | TK-FE-03-00, TK-SPEC-03-005, TK-DS-00-239 | S | 19 |
| TK-FE-03-07 | PD2 | UI-03-07 Nhật ký WAF và sự kiện chặn | UI-03-07; FR-03-005, FR-03-006, FR-03-007, FR-03-013, FR-03-054 | TK-FE-03-00, TK-SPEC-03-005 | S | 19 |
| TK-FE-03-08 | PD2 | UI-03-08 Ngoại lệ luật WAF và luật vá ảo | UI-03-08; FR-03-007, FR-03-008 | TK-FE-03-00, TK-SPEC-03-005, TK-DS-00-372, TK-DS-00-239 | S | 19 |
| TK-FE-03-09 | PD2 | UI-03-09 Nhật ký lượt gọi | UI-03-09; FR-03-013, FR-03-032, FR-03-050, FR-03-051 | TK-FE-03-00, TK-SPEC-03-005, TK-DS-00-243, TK-DS-00-239 | S | 19 |
| TK-FE-03-10 | PD2 | UI-03-10 Ảnh chụp cấu hình và phát hành | UI-03-10; FR-03-039, FR-03-040, FR-03-041, FR-03-042, FR-03-044 | TK-FE-03-00, TK-SPEC-03-005 | S | 19 |
| TK-FE-03-11 | PD2 | UI-03-11 Nút gateway | UI-03-11; FR-03-012, FR-03-043, FR-03-045 | TK-FE-03-00, TK-SPEC-03-005 | S | 19 |
| TK-FE-03-12 | PD2 | UI-03-12 Chứng thư và TLS | UI-03-12; FR-03-001, FR-03-002, FR-03-049 | TK-FE-03-00, TK-SPEC-03-005 | S | 19 |
| TK-FE-03-13 | PD2 | UI-03-13 Mẫu chính sách | UI-03-13; FR-03-015, FR-03-020, FR-03-048 | TK-FE-03-00, TK-SPEC-03-005 | S | 19 |
| TK-FE-03-14 | PD4 | UI-03-14 Chạy thử chính sách | UI-03-14; FR-03-057 | TK-FE-03-00, TK-SPEC-03-005, TK-DS-00-239 | S | 19 |
| TK-FE-03-15 | PD2 | UI-03-15 Địa chỉ bị chặn | UI-03-15; FR-03-003, FR-03-004 | TK-FE-03-00, TK-SPEC-03-005 | S | 19 |
| TK-FE-03-16 | PD2 | UI-03-16 Tham số, chuyển tiếp tenant | UI-03-16; FR-03-003, FR-03-011, FR-03-037, FR-03-056 | TK-FE-03-00, TK-SPEC-03-005, TK-DS-00-221 | S | 19 |
| TK-FE-03-17 | PD2 | UI-03-17 Duyệt thay đổi gateway | UI-03-17; FR-03-006, FR-03-007, FR-03-023, FR-03-038 | TK-FE-03-00, TK-SPEC-03-005, TK-DS-00-372 | S | 19 |
| TK-FE-03-18 | PD2 | UI-03-18 Nhập cấu hình từ gateway cũ | UI-03-18; FR-03-059 | TK-FE-03-00, TK-SPEC-03-005, TK-DS-00-359, TK-DS-00-363, TK-DS-00-375 | S | 19 |

: Task lane FE của PH-03

### 4.6. Tích hợp giữa phân hệ và hệ ngoài (INT)

Lane INT có 3 task ở PD2, PD3; cổng kiểm chính CI-3, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-INT-03-001 | PD2 | Tích hợp PH-03 với PH-12: FR-03-018 | FR-03-018; tham chiếu API-12-079 | TK-BE-03-018, TK-BE-12-040 | M | 15 |
| TK-INT-03-002 | PD2 | Tích hợp PH-03 với PH-13: FR-03-050 | FR-03-050; tham chiếu FR-13-006 | TK-BE-03-050, TK-BE-13-006 | M | 12 |
| TK-INT-03-003 | PD3 | Tích hợp PH-03 với PH-14: FR-03-002, FR-03-038 | FR-03-002; FR-03-038; tham chiếu API-14-075, EVT-14-13 | TK-BE-03-002, TK-BE-14-039, TK-BE-03-038, TK-BE-14-017, TK-BE-14-018, TK-BE-14-019, TK-BE-14-020, TK-BE-14-021, TK-BE-14-022 | M | 17 |

: Task lane INT của PH-03

### 4.7. Kiểm thử và đánh giá (QA)

Lane QA có 50 task ở PD2, PD4, PD5; cổng kiểm chính CI-9, RG-2, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-QA-03-01 | PD2 | TS-03-01 TLS 1.3, mTLS và chứng thư biên · phần PD2 | TS-03-01; TC-03-001…010; FR-03-001, FR-03-002, FR-03-011, FR-03-014, FR-03-049; UI-03-05, UI-03-12 | TK-QA-00-101, TK-QA-00-102, TK-BE-03-001, TK-BE-03-011, TK-BE-03-014, TK-FE-03-05, TK-FE-03-12 | M | 21 |
| TK-QA-03-01-2 | PD4 | TS-03-01 TLS 1.3, mTLS và chứng thư biên · phần PD4 | TS-03-01; TC-03-001…010; FR-03-010; UI-03-05, UI-03-12 | TK-BE-03-010, TK-QA-03-01 | M | 22 |
| TK-QA-03-02 | PD2 | TS-03-02 Chống tràn theo địa chỉ nguồn và chặn tạm | TS-03-02; TC-03-011…014; FR-03-003, FR-03-004, FR-03-013; UI-03-15, UI-03-16 | TK-QA-00-101, TK-QA-00-102, TK-BE-03-004, TK-BE-03-013, TK-FE-03-15, TK-FE-03-16 | M | 20 |
| TK-QA-03-03 | PD2 | TS-03-03 WAF: chặn tấn công, chế độ phát hiện và chặn | TS-03-03; TC-03-015…019; FR-03-002, FR-03-005, FR-03-006, FR-03-012; UI-03-07, UI-03-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-03-002, TK-BE-03-006, TK-BE-03-012, TK-FE-03-07, TK-FE-03-17 | M | 20 |
| TK-QA-03-04 | PD2 | TS-03-04 Ngoại lệ luật WAF và luật vá ảo khẩn cấp · phần PD2 | TS-03-04; TC-03-020…023; FR-03-007, FR-03-012; UI-03-07, UI-03-08, UI-03-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-03-007, TK-BE-03-012, TK-FE-03-07, TK-FE-03-08, TK-FE-03-17 | M | 20 |
| TK-QA-03-04-2 | PD4 | TS-03-04 Ngoại lệ luật WAF và luật vá ảo khẩn cấp · phần PD4 | TS-03-04; TC-03-020…023; FR-03-008; UI-03-07, UI-03-08, UI-03-17 | TK-BE-03-008, TK-QA-03-04 | M | 21 |
| TK-QA-03-05 | PD2 | TS-03-05 Kiểm tra lược đồ, CORS, tiêu đề bảo mật · phần PD2 | TS-03-05; TC-03-024…026; FR-03-009, FR-03-011, FR-03-015; UI-03-03, UI-03-16 | TK-QA-00-101, TK-QA-00-102, TK-BE-03-009, TK-BE-03-011, TK-BE-03-015, TK-FE-03-03, TK-FE-03-16 | M | 20 |
| TK-QA-03-05-2 | PD4 | TS-03-05 Kiểm tra lược đồ, CORS, tiêu đề bảo mật · phần PD4 | TS-03-05; TC-03-024…026; FR-03-010; UI-03-03, UI-03-16 | TK-BE-03-010, TK-QA-03-05 | M | 21 |
| TK-QA-03-06 | PD2 | TS-03-06 Xác thực JWT, xác định tenant, phương thức bảo mật theo gói | TS-03-06; TC-03-027…031; FR-03-002, FR-03-007, FR-03-012, FR-03-013, FR-03-014, FR-03-015, FR-03-019; UI-03-03, UI-03-11, UI-03-13 | TK-QA-00-101, TK-QA-00-102, TK-BE-03-007, TK-BE-03-014, TK-BE-03-019, TK-FE-03-03, TK-FE-03-11, TK-FE-03-13 | M | 21 |
| TK-QA-03-07 | PD2 | TS-03-07 Đăng ký sử dụng, phạm vi quyền, đường dẫn và ủy quyền OPA | TS-03-07; TC-03-032…036; FR-03-002, FR-03-016, FR-03-017, FR-03-019, FR-03-020; UI-03-03, UI-03-05, UI-03-13 | TK-QA-00-101, TK-QA-00-102, TK-BE-03-002, TK-BE-03-017, TK-BE-03-019, TK-BE-03-020, TK-FE-03-03, TK-FE-03-05, TK-FE-03-13 | M | 20 |
| TK-QA-03-08 | PD2 | TS-03-08 Thu hồi token nhanh và tạm ngừng khẩn cấp | TS-03-08; TC-03-037…041; FR-03-009, FR-03-018, FR-03-047; UI-03-02, UI-03-05 | TK-QA-00-101, TK-QA-00-102, TK-BE-03-009, TK-BE-03-018, TK-BE-03-047, TK-FE-03-02, TK-FE-03-05 | M | 20 |
| TK-QA-03-09 | PD2 | TS-03-09 Hạn mức tần suất và hạn ngạch theo bên gọi · phần PD2 | TS-03-09; TC-03-042…046; FR-03-002, FR-03-021, FR-03-022, FR-03-025; UI-03-05, UI-03-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-03-002, TK-BE-03-021, TK-BE-03-022, TK-BE-03-025, TK-FE-03-05, TK-FE-03-06 | M | 20 |
| TK-QA-03-09-2 | PD4 | TS-03-09 Hạn mức tần suất và hạn ngạch theo bên gọi · phần PD4 | TS-03-09; TC-03-042…046; FR-03-027; UI-03-05, UI-03-06 | TK-BE-03-027, TK-QA-03-09 | M | 21 |
| TK-QA-03-10 | PD2 | TS-03-10 Hạn mức toàn tenant và ghi đè theo route · phần PD2 | TS-03-10; TC-03-047…049; FR-03-019, FR-03-023; UI-03-06, UI-03-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-03-019, TK-BE-03-023, TK-FE-03-06, TK-FE-03-17 | M | 20 |
| TK-QA-03-10-2 | PD4 | TS-03-10 Hạn mức toàn tenant và ghi đè theo route · phần PD4 | TS-03-10; TC-03-047…049; FR-03-024; UI-03-06, UI-03-17 | TK-BE-03-024, TK-QA-03-10 | M | 21 |
| TK-QA-03-11 | PD2 | TS-03-11 Suy giảm có kiểm soát khi Valkey mất | TS-03-11; TC-03-050…051; FR-03-007, FR-03-018, FR-03-021, FR-03-022, FR-03-026; UI-03-01 | TK-QA-00-101, TK-QA-00-102, TK-BE-03-007, TK-BE-03-018, TK-BE-03-021, TK-BE-03-022, TK-FE-03-01 | M | 20 |
| TK-QA-03-12 | PD2 | TS-03-12 Định tuyến, phiên bản API song song, dừng và mở API | TS-03-12; TC-03-052…056; FR-03-019, FR-03-023, FR-03-028, FR-03-035, FR-03-036; UI-03-02, UI-03-03 | TK-QA-00-101, TK-QA-00-102, TK-BE-03-019, TK-BE-03-023, TK-BE-03-028, TK-BE-03-035, TK-BE-03-036, TK-FE-03-02, TK-FE-03-03 | M | 20 |
| TK-QA-03-13 | PD2 | TS-03-13 Cân bằng tải, kiểm tra sức khỏe, ngắt mạch, thời hạn chờ | TS-03-13; TC-03-057…060; FR-03-001, FR-03-029, FR-03-030, FR-03-031; UI-03-03 | TK-QA-00-101, TK-QA-00-102, TK-BE-03-001, TK-BE-03-029, TK-BE-03-031, TK-FE-03-03 | M | 20 |
| TK-QA-03-14 | PD2 | TS-03-14 Truy vết, WebSocket và chuyển đổi gRPC · phần PD2 | TS-03-14; TC-03-061…063; FR-03-004, FR-03-020, FR-03-032, FR-03-033; UI-03-03, UI-03-09 | TK-QA-00-101, TK-QA-00-102, TK-BE-03-004, TK-BE-03-020, TK-BE-03-032, TK-BE-03-033, TK-FE-03-03, TK-FE-03-09 | M | 20 |
| TK-QA-03-14-2 | PD5 | TS-03-14 Truy vết, WebSocket và chuyển đổi gRPC · phần PD5 | TS-03-14; TC-03-061…063; FR-03-034; UI-03-03, UI-03-09 | TK-BE-03-034, TK-QA-03-14 | M | 21 |
| TK-QA-03-15 | PD2 | TS-03-15 Cửa vào Internet, nội bộ và chuyển tiếp tenant sáp nhập · phần PD2 | TS-03-15; TC-03-064…067; FR-03-038; UI-03-03, UI-03-16, UI-03-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-03-038, TK-FE-03-03, TK-FE-03-16, TK-FE-03-17 | M | 20 |
| TK-QA-03-15-2 | PD4 | TS-03-15 Cửa vào Internet, nội bộ và chuyển tiếp tenant sáp nhập · phần PD4 | TS-03-15; TC-03-064…067; FR-03-037; UI-03-03, UI-03-16, UI-03-17 | TK-BE-03-037, TK-QA-03-15 | M | 21 |
| TK-QA-03-16 | PD2 | TS-03-16 Tổng hợp, kiểm tra hợp lệ và ký ảnh chụp cấu hình | TS-03-16; TC-03-068…071; FR-03-039, FR-03-040, FR-03-041, FR-03-044; UI-03-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-03-041, TK-BE-03-044, TK-FE-03-10 | M | 20 |
| TK-QA-03-17 | PD2 | TS-03-17 Phát ảnh chụp, nạp nóng ở nút và quay lui · phần PD2 | TS-03-17; TC-03-072…077; FR-03-007, FR-03-042, FR-03-043, FR-03-044, FR-03-045; UI-03-10, UI-03-11 | TK-QA-00-101, TK-QA-00-102, TK-BE-03-007, TK-BE-03-042, TK-BE-03-043, TK-BE-03-044, TK-BE-03-045, TK-FE-03-10, TK-FE-03-11 | M | 20 |
| TK-QA-03-17-2 | PD4 | TS-03-17 Phát ảnh chụp, nạp nóng ở nút và quay lui · phần PD4 | TS-03-17; TC-03-072…077; FR-03-008, FR-03-024; UI-03-10, UI-03-11 | TK-BE-03-008, TK-BE-03-024, TK-QA-03-17 | M | 21 |
| TK-QA-03-18 | PD2 | TS-03-18 Nút gateway và đồng bộ consumer | TS-03-18; TC-03-078…081; FR-03-021, FR-03-045, FR-03-046; UI-03-04, UI-03-05, UI-03-11 | TK-QA-00-101, TK-QA-00-102, TK-BE-03-021, TK-BE-03-045, TK-BE-03-046, TK-FE-03-04, TK-FE-03-05, TK-FE-03-11 | M | 20 |
| TK-QA-03-19 | PD2 | TS-03-19 Mẫu chính sách được duyệt sẵn và chạy thử chính sách · phần PD2 | TS-03-19; TC-03-082…083; FR-03-048; UI-03-13, UI-03-14 | TK-QA-00-101, TK-QA-00-102, TK-BE-03-048, TK-FE-03-13 | M | 20 |
| TK-QA-03-19-2 | PD4 | TS-03-19 Mẫu chính sách được duyệt sẵn và chạy thử chính sách · phần PD4 | TS-03-19; TC-03-082…083; FR-03-057; UI-03-13, UI-03-14 | TK-BE-03-057, TK-FE-03-14, TK-QA-03-19 | M | 21 |
| TK-QA-03-20 | PD2 | TS-03-20 Nhật ký lượt gọi: ghi có che dữ liệu, tra cứu, xuất | TS-03-20; TC-03-084…087; FR-03-014, FR-03-022, FR-03-026, FR-03-050, FR-03-051; UI-03-05, UI-03-09 | TK-QA-00-101, TK-QA-00-102, TK-BE-03-014, TK-BE-03-022, TK-BE-03-026, TK-BE-03-051, TK-FE-03-05, TK-FE-03-09 | M | 21 |
| TK-QA-03-21 | PD2 | TS-03-21 Chỉ số, vết, kiểm tra tổng hợp, cảnh báo an ninh và bảng điều khiển | TS-03-21; TC-03-088…091; FR-03-020, FR-03-021, FR-03-052, FR-03-053, FR-03-054, FR-03-055; UI-03-01, UI-03-07 | TK-QA-00-101, TK-QA-00-102, TK-BE-03-020, TK-BE-03-021, TK-BE-03-053, TK-BE-03-054, TK-BE-03-055, TK-FE-03-01, TK-FE-03-07 | M | 20 |
| TK-QA-03-22 | PD2 | TS-03-22 Tham số gateway theo tenant và báo cáo sử dụng · phần PD2 | TS-03-22; TC-03-092…094; FR-03-056; UI-03-01, UI-03-16 | TK-QA-00-101, TK-QA-00-102, TK-BE-03-056, TK-FE-03-01, TK-FE-03-16 | M | 20 |
| TK-QA-03-22-2 | PD4 | TS-03-22 Tham số gateway theo tenant và báo cáo sử dụng · phần PD4 | TS-03-22; TC-03-092…094; FR-03-058; UI-03-01, UI-03-16 | TK-BE-03-058, TK-QA-03-22 | M | 21 |
| TK-QA-03-23 | PD2 | TS-03-23 Nhập cấu hình từ gateway cũ | TS-03-23; TC-03-095…096; FR-03-059; UI-03-18 | TK-QA-00-101, TK-QA-00-102, TK-BE-03-059, TK-FE-03-18 | M | 20 |
| TK-QA-03-24 | PD2 | TS-03-24 Duyệt thay đổi gateway bốn mắt (xuyên suốt) | TS-03-24; TC-03-097…098; FR-03-006, FR-03-007, FR-03-023, FR-03-038; UI-03-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-03-006, TK-BE-03-007, TK-BE-03-023, TK-BE-03-038, TK-FE-03-17 | M | 20 |
| TK-QA-03-25 | PD2 | TS-03-25 Giao diện quản trị cổng API (E2E) · phần PD2 | TS-03-25; TC-03-099…104; FR-03-003, FR-03-004, FR-03-005, FR-03-006, FR-03-007, FR-03-022, FR-03-023, FR-03-028…; UI-03-01, UI-03-02, UI-03-03, UI-03-04, UI-03-05, UI-03-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-03-004, TK-BE-03-006, TK-BE-03-007, TK-BE-03-022, TK-BE-03-023, TK-BE-03-028, TK-BE-03-036, TK-BE-03-041, TK-BE-03-042, TK-BE-03-043, TK-BE-03-044, TK-BE-03-045, TK-BE-03-046, TK-BE-03-047, TK-BE-03-049, TK-BE-03-051, TK-BE-03-055, TK-BE-03-056, TK-BE-03-059, TK-FE-03-01, TK-FE-03-02, TK-FE-03-03, TK-FE-03-04, TK-FE-03-05, TK-FE-03-06, TK-FE-03-07, TK-FE-03-08, TK-FE-03-09, TK-FE-03-10, TK-FE-03-11, TK-FE-03-12, TK-FE-03-13, TK-FE-03-15, TK-FE-03-16, TK-FE-03-17, TK-FE-03-18 | M | 20 |
| TK-QA-03-25-2 | PD4 | TS-03-25 Giao diện quản trị cổng API (E2E) · phần PD4 | TS-03-25; TC-03-099…104; FR-03-008, FR-03-024, FR-03-027, FR-03-037, FR-03-057; UI-03-01, UI-03-02, UI-03-03, UI-03-04, UI-03-05, UI-03-06 | TK-BE-03-008, TK-BE-03-024, TK-BE-03-027, TK-BE-03-037, TK-BE-03-057, TK-FE-03-14, TK-QA-03-25 | M | 21 |
| TK-QA-03-26 | PD2 | TS-03-26 Không lộ dữ liệu, thông tin máy chủ và không có đường tắt tới backend | TS-03-26; TC-03-105…107; FR-03-001, FR-03-009, FR-03-011, FR-03-012, FR-03-014, FR-03-015, FR-03-016, FR-03-019… | TK-QA-00-101, TK-QA-00-102, TK-BE-03-001, TK-BE-03-009, TK-BE-03-011, TK-BE-03-014, TK-BE-03-019, TK-BE-03-021, TK-BE-03-036, TK-BE-03-050, TK-BE-03-052 | M | 21 |
| TK-QA-03-27 | PD2 | TS-03-27 Cách ly tenant ở API, CSDL, bộ đếm và cấu hình | TS-03-27; TC-03-108…111; FR-03-013, FR-03-018, FR-03-019, FR-03-021, FR-03-028, FR-03-039, FR-03-041, FR-03-046… | TK-QA-00-101, TK-QA-00-102, TK-BE-03-013, TK-BE-03-018, TK-BE-03-019, TK-BE-03-021, TK-BE-03-028, TK-BE-03-041, TK-BE-03-046, TK-BE-03-051, TK-BE-03-056 | M | 20 |
| TK-QA-03-28 | PD2 | TS-03-28 Phân quyền, tách nhiệm và kiểm toán | TS-03-28; TC-03-112…115; FR-03-003, FR-03-006, FR-03-007, FR-03-018, FR-03-023, FR-03-026, FR-03-036, FR-03-038… | TK-QA-00-101, TK-QA-00-102, TK-BE-03-003, TK-BE-03-006, TK-BE-03-007, TK-BE-03-018, TK-BE-03-023, TK-BE-03-026, TK-BE-03-036, TK-BE-03-038, TK-BE-03-044, TK-BE-03-046, TK-BE-03-047, TK-BE-03-059 | M | 15 |
| TK-QA-03-29 | PD2 | TS-03-29 Hiệu năng, tải và quy mô · phần PD2 | TS-03-29; TC-03-116…127; FR-03-001, FR-03-002, FR-03-003, FR-03-004, FR-03-005, FR-03-012, FR-03-013, FR-03-017… | TK-QA-00-101, TK-QA-00-102, TK-BE-03-001, TK-BE-03-002, TK-BE-03-004, TK-BE-03-013, TK-BE-03-017, TK-BE-03-018, TK-BE-03-019, TK-BE-03-021, TK-BE-03-022, TK-BE-03-023, TK-BE-03-028, TK-BE-03-029, TK-BE-03-033, TK-BE-03-042, TK-BE-03-043, TK-BE-03-046, TK-BE-03-051, TK-BE-03-055 | L | 20 |
| TK-QA-03-29-2 | PD4 | TS-03-29 Hiệu năng, tải và quy mô · phần PD4 | TS-03-29; TC-03-116…127; FR-03-008 | TK-BE-03-008, TK-QA-03-29 | L | 21 |
| TK-QA-03-30 | PD2 | TS-03-30 Chịu lỗi và phục hồi · phần PD2 | TS-03-30; TC-03-128…130; FR-03-005, FR-03-006, FR-03-007, FR-03-026, FR-03-029, FR-03-043, FR-03-053; UI-03-01, UI-03-11 | TK-QA-00-101, TK-QA-00-102, TK-BE-03-006, TK-BE-03-007, TK-BE-03-026, TK-BE-03-029, TK-BE-03-043, TK-BE-03-053, TK-FE-03-01, TK-FE-03-11 | M | 20 |
| TK-QA-03-30-2 | PD4 | TS-03-30 Chịu lỗi và phục hồi · phần PD4 | TS-03-30; TC-03-128…130; FR-03-024; UI-03-01, UI-03-11 | TK-BE-03-024, TK-QA-03-30 | M | 21 |
| TK-QA-03-31 | PD2 | TS-03-31 Tăng cứng, TLS, WAF và quét bảo mật · phần PD2 | TS-03-31; TC-03-131…133; FR-03-001, FR-03-005, FR-03-011, FR-03-012, FR-03-016 | TK-QA-00-101, TK-QA-00-102, TK-BE-03-001, TK-BE-03-005, TK-BE-03-011, TK-BE-03-012, TK-BE-03-016 | M | 19 |
| TK-QA-03-31-2 | PD4 | TS-03-31 Tăng cứng, TLS, WAF và quét bảo mật · phần PD4 | TS-03-31; TC-03-131…133; FR-03-010 | TK-BE-03-010, TK-QA-03-31 | M | 20 |
| TK-QA-03-32 | PD2 | TS-03-32 Truy cập giao diện, IPv6 và lưu giữ · phần PD2 | TS-03-32; TC-03-134…136; FR-03-001, FR-03-025, FR-03-026, FR-03-028, FR-03-050, FR-03-051; UI-03-01, UI-03-02, UI-03-03, UI-03-04, UI-03-05, UI-03-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-03-001, TK-BE-03-025, TK-BE-03-026, TK-BE-03-028, TK-BE-03-051, TK-FE-03-01, TK-FE-03-02, TK-FE-03-03, TK-FE-03-04, TK-FE-03-05, TK-FE-03-06, TK-FE-03-07, TK-FE-03-08, TK-FE-03-09, TK-FE-03-10, TK-FE-03-11, TK-FE-03-12, TK-FE-03-13, TK-FE-03-15, TK-FE-03-16, TK-FE-03-17, TK-FE-03-18 | M | 20 |
| TK-QA-03-32-2 | PD4 | TS-03-32 Truy cập giao diện, IPv6 và lưu giữ · phần PD4 | TS-03-32; TC-03-134…136; FR-03-027; UI-03-01, UI-03-02, UI-03-03, UI-03-04, UI-03-05, UI-03-06 | TK-BE-03-027, TK-FE-03-14, TK-QA-03-32 | M | 21 |
| TK-QA-03-99 | PD2 | Chuẩn bị UAT và hồi quy PH-03 | D05-02-PH03 (UAT); D05-01 RG-2 | TK-QA-03-01, TK-QA-03-02, TK-QA-03-03, TK-QA-03-04, TK-QA-03-05, TK-QA-03-06, TK-QA-03-07, TK-QA-03-08, TK-QA-03-09, TK-QA-03-10, TK-QA-03-11, TK-QA-03-12, TK-QA-03-13, TK-QA-03-14, TK-QA-03-15, TK-QA-03-16, TK-QA-03-17, TK-QA-03-18, TK-QA-03-19, TK-QA-03-20, TK-QA-03-21, TK-QA-03-22, TK-QA-03-23, TK-QA-03-24, TK-QA-03-25, TK-QA-03-26, TK-QA-03-27, TK-QA-03-28, TK-QA-03-29, TK-QA-03-30, TK-QA-03-31, TK-QA-03-32, TK-SEC-03-002 | S | 22 |
| TK-QA-03-98 | PD4 | Chuẩn bị UAT và hồi quy PH-03 (phần PD4) | D05-02-PH03 (UAT); D05-01 RG-2 | TK-QA-03-01-2, TK-QA-03-04-2, TK-QA-03-05-2, TK-QA-03-09-2, TK-QA-03-10-2, TK-QA-03-15-2, TK-QA-03-17-2, TK-QA-03-19-2, TK-QA-03-22-2, TK-QA-03-25-2, TK-QA-03-29-2, TK-QA-03-30-2, TK-QA-03-31-2, TK-QA-03-32-2, TK-SEC-03-003 | S | 23 |
| TK-QA-03-97 | PD5 | Chuẩn bị UAT và hồi quy PH-03 (phần PD5) | D05-02-PH03 (UAT); D05-01 RG-2 | TK-QA-03-14-2, TK-SEC-03-004 | S | 22 |

: Task lane QA của PH-03

### 4.8. Vận hành, quan sát, tài liệu vận hành (OPS)

Lane OPS có 4 task ở PD2, PD4, PD5; cổng kiểm chính RG-4. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-OPS-03-001 | PD2 | Quan sát PH-03: metric, dashboard, cảnh báo | NFR-03; D03-09 | TK-BE-03-000, TK-OPS-00-101 | S | 9 |
| TK-OPS-03-002 | PD2 | Runbook và tham số vận hành PH-03 | D02-03-PH03 mục 8.2; D03-09 | TK-BE-03-001, TK-BE-03-004, TK-BE-03-006, TK-BE-03-007, TK-BE-03-011, TK-BE-03-014, TK-BE-03-017, TK-BE-03-018, TK-BE-03-019, TK-BE-03-020, TK-BE-03-021, TK-BE-03-022, TK-BE-03-023, TK-BE-03-025, TK-BE-03-028, TK-BE-03-029, TK-BE-03-031, TK-BE-03-032, TK-BE-03-033, TK-BE-03-035, TK-BE-03-036, TK-BE-03-038, TK-BE-03-041, TK-BE-03-042, TK-BE-03-043, TK-BE-03-044, TK-BE-03-045, TK-BE-03-046, TK-BE-03-047, TK-BE-03-051, TK-BE-03-053, TK-BE-03-054, TK-BE-03-055, TK-BE-03-056, TK-BE-03-059, TK-OPS-03-001 | S | 21 |
| TK-OPS-03-003 | PD4 | Runbook và tham số vận hành PH-03 (phần PD4) | D02-03-PH03 mục 8.2; D03-09 | TK-BE-03-008, TK-BE-03-010, TK-BE-03-024, TK-BE-03-027, TK-BE-03-037, TK-BE-03-057, TK-BE-03-058, TK-OPS-03-001 | S | 16 |
| TK-OPS-03-004 | PD5 | Runbook và tham số vận hành PH-03 (phần PD5) | D02-03-PH03 mục 8.2; D03-09 | TK-BE-03-034, TK-OPS-03-001 | S | 11 |

: Task lane OPS của PH-03

### 4.9. Di trú hệ cũ (MIG)

Lane MIG có 1 task ở PD3; cổng kiểm chính RG-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-MIG-03-001 | PD3 | Di trú dữ liệu hệ cũ sang PH-03: APIM gateway (plan, khóa, hạn mức) | D03-03-PH03 (ánh xạ hệ cũ); D00-03 (LGC) | TK-MIG-00-101, TK-DB-03-090 | M | 15 |

: Task lane MIG của PH-03

## 5. PH-04 · dh-integration, dh-runtime

Phân hệ có 167 task, phase chính PD2; theo lane: SPEC 5, DB 9, SEC 3, BE 65, FE 25, INT 5, QA 51, OPS 3, MIG 1.

### 5.1. Đặc tả máy đọc và hợp đồng (SPEC)

Lane SPEC có 5 task ở PD0; cổng kiểm chính G1, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SPEC-04-001 | PD0 | Gói đặc tả PH-04: goi.yaml, tóm tắt, AGENTS.md phân hệ | K-GOI-DAC-TA; D02-03-PH04; D03-02-PH04 | TK-SPEC-00-101, TK-SPEC-00-104 | S | 3 |
| TK-SPEC-04-002 | PD0 | Khóa hợp đồng PH-04: OpenAPI và AsyncAPI sạch lint | D03-04-PH04; 03-thiet-ke/api/ph04/ | TK-SPEC-04-001, TK-SPEC-00-105, TK-SPEC-00-102 | M | 4 |
| TK-SPEC-04-003 | PD0 | DDL PH-04 chạy được và changelog Liquibase | D03-03-PH04; 03-thiet-ke/csdl/ph04/ | TK-SPEC-04-001, TK-SPEC-00-102 | S | 4 |
| TK-SPEC-04-004 | PD0 | features.json và Gherkin chạy được PH-04 | D02-05 backlog/gherkin/us-04.feature; D05-02-PH04 | TK-SPEC-04-002, TK-SPEC-04-003 | M | 5 |
| TK-SPEC-04-005 | PD0 | Quyết định sẵn sàng PH-04 (san-sang.md) | Câu hỏi mở các tập PH04; datahub/spec/PH07/san-sang.md (mẫu) | TK-SPEC-04-004 | S | 6 |

: Task lane SPEC của PH-04

### 5.2. Cơ sở dữ liệu và lớp truy cập dữ liệu (DB)

Lane DB có 9 task ở PD2; cổng kiểm chính CI-2, CI-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-DB-04-001 | PD2 | Khung schema PH-04: vai, schema, hàm dùng chung, RLS phiên | D03-03-PH04 chương 1, 4 | TK-BE-04-000 | S | 10 |
| TK-DB-04-002 | PD2 | Bảng workspace, workspace_member | D03-03-PH04 (bảng workspace, workspace_member); tệp 04-0010-workspace.sql; phục vụ FR-04-007 | TK-DB-04-001 | S | 11 |
| TK-DB-04-003 | PD2 | Bảng flow, flow_version, flow_version_contributor, flow_mapping | D03-03-PH04 (bảng flow, flow_version, flow_version_contributor…); tệp 04-0020-flow.sql; phục vụ FR-04-001… | TK-DB-04-002 | M | 12 |
| TK-DB-04-004 | PD2 | Bảng flow_route_index, flow_endpoint_index, flow_reference, review, deployment | D03-03-PH04 (bảng flow_route_index, flow_endpoint_index, flow_reference…); tệp 04-0030-index.sql; phục vụ FR-04-001… | TK-DB-04-003 | M | 13 |
| TK-DB-04-005 | PD2 | Bảng test_case, test_run, test_run_step | D03-03-PH04 (bảng test_case, test_run, test_run_step); tệp 04-0060-test.sql; phục vụ FR-04-030… | TK-DB-04-003 | S | 13 |
| TK-DB-04-006 | PD2 | Bảng runtime_command, command_ack, heartbeat_latest | D03-03-PH04 (bảng runtime_command, command_ack, heartbeat_latest); tệp 04-0070-runtime.sql; phục vụ FR-04-050… | TK-DB-04-004 | S | 14 |
| TK-DB-04-007 | PD2 | Bảng component_policy, component_proposal, template, palette_group_rule, catalog_change | D03-03-PH04 (bảng component_policy, component_proposal, template…); tệp 04-0080-catalog.sql; phục vụ FR-04-003… | TK-DB-04-001 | M | 11 |
| TK-DB-04-008 | PD2 | Bảng external_system, legacy_import_job, outbox, shedlock | D03-03-PH04 (bảng external_system, legacy_import_job, outbox…); tệp 04-0090-misc.sql; phục vụ FR-04-003… | TK-DB-04-002 | M | 12 |
| TK-DB-04-090 | PD2 | Dữ liệu khởi tạo, quyền vai CSDL, kiểm cách ly toàn schema PH-04 | D03-03-PH04 chương 4, 5; 03-thiet-ke/csdl/ph04/test | TK-DB-04-005, TK-DB-04-006, TK-DB-04-007, TK-DB-04-008 | S | 15 |

: Task lane DB của PH-04

### 5.3. Bảo mật và phân quyền (SEC)

Lane SEC có 3 task ở PD2, PD4; cổng kiểm chính CI-2, CI-7, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SEC-04-001 | PD2 | Chính sách quyền PH-04: vai trò Keycloak, Rego PERM-04-* | D02-08 (PH-04); D03-07 | TK-SEC-00-105, TK-SPEC-04-002 | S | 5 |
| TK-SEC-04-002 | PD2 | Kiểm thử bảo mật PH-04 | D05-01; D05-02-PH04 (ca bảo mật); D03-07 | TK-BE-04-001, TK-BE-04-002, TK-BE-04-003-2, TK-BE-04-004, TK-BE-04-006, TK-BE-04-010, TK-BE-04-011, TK-BE-04-012, TK-BE-04-013, TK-BE-04-014, TK-BE-04-015, TK-BE-04-016, TK-BE-04-017, TK-BE-04-023, TK-BE-04-024, TK-BE-04-027, TK-BE-04-030-2, TK-BE-04-032, TK-BE-04-033, TK-BE-04-041-2, TK-BE-04-042-2, TK-BE-04-043, TK-BE-04-044, TK-BE-04-050, TK-BE-04-051, TK-BE-04-052, TK-BE-04-060, TK-BE-04-061, TK-BE-04-062, TK-BE-04-063, TK-BE-04-064, TK-BE-04-065, TK-BE-04-066, TK-BE-04-067, TK-BE-04-069, TK-BE-04-070, TK-BE-04-071, TK-BE-04-072, TK-BE-04-073, TK-BE-04-074, TK-BE-04-075, TK-BE-04-080, TK-BE-04-082, TK-BE-04-083, TK-FE-04-01, TK-FE-04-02, TK-FE-04-03, TK-FE-04-04-4, TK-FE-04-05, TK-FE-04-06, TK-FE-04-07, TK-FE-04-11, TK-FE-04-12, TK-FE-04-14, TK-FE-04-15, TK-FE-04-16, TK-FE-04-17, TK-FE-04-18, TK-FE-04-19 | M | 23 |
| TK-SEC-04-003 | PD4 | Kiểm thử bảo mật PH-04 (phần PD4) | D05-01; D05-02-PH04 (ca bảo mật); D03-07 | TK-BE-04-005, TK-BE-04-007, TK-BE-04-018, TK-BE-04-019, TK-BE-04-021, TK-BE-04-025, TK-BE-04-026, TK-BE-04-031, TK-BE-04-045, TK-BE-04-053, TK-BE-04-068, TK-BE-04-084, TK-FE-04-08, TK-FE-04-09, TK-FE-04-10, TK-FE-04-13, TK-FE-04-20, TK-FE-04-21 | M | 20 |

: Task lane SEC của PH-04

### 5.4. Backend và API (BE)

Lane BE có 65 task ở PD2, PD4; cổng kiểm chính CI-1…CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-BE-04-000 | PD2 | Khung mô-đun PH-04 trong dh-integration, dh-runtime | D03-02-PH04; D04-01 §3.2 | TK-BE-00-122, TK-BE-00-123, TK-SPEC-04-005, TK-BE-00-001, TK-BE-00-002, TK-BE-00-003, TK-BE-00-004, TK-BE-00-005, TK-BE-00-010, TK-BE-00-011, TK-BE-00-012, TK-BE-00-020, TK-BE-00-021, TK-BE-00-022, TK-BE-00-023, TK-BE-00-024, TK-BE-00-030, TK-BE-00-031, TK-BE-00-032, TK-BE-00-033, TK-BE-00-034, TK-BE-00-040, TK-BE-00-041, TK-BE-00-042, TK-BE-00-043, TK-BE-00-050, TK-BE-00-051, TK-BE-00-052, TK-BE-00-053, TK-BE-00-054, TK-BE-00-060, TK-BE-00-061, TK-BE-00-062, TK-BE-00-070, TK-BE-00-071, TK-BE-00-072, TK-BE-00-080, TK-BE-00-081, TK-BE-00-082, TK-BE-00-090, TK-BE-00-091, TK-BE-00-092, TK-BE-00-093 | S | 9 |
| TK-BE-04-001 | PD2 | FR-04-001 Liệt kê luồng, tìm theo tên, endpoint, hệ nguồn, môi trường, đếm theo trạng thái | FR-04-001; US-04-001; EP-04-A; API-04-010 | TK-SEC-04-001, TK-DB-04-004 | M | 14 |
| TK-BE-04-002 | PD2 | FR-04-002 Xem chi tiết luồng: thông tin, route, endpoint, thuộc tính, sơ đồ, mã nguồn, phiên bản, triển khai | FR-04-002; US-04-002; EP-04-A; API-04-012, API-04-016, API-04-024 | TK-SEC-04-001, TK-DB-04-004 | M | 14 |
| TK-BE-04-003 | PD2 | FR-04-003 Tạo luồng mới từ luồng trống, khuôn mẫu, API trong danh mục dịch vụ hoặc tệp YAML · phần 1 luồng chính | FR-04-003; US-04-003; EP-04-A; API-04-011, API-04-031, API-04-080, API-04-081; EVT-04-01 | TK-SEC-04-001, TK-DB-04-003, TK-DB-04-007, TK-DB-04-008, TK-SPEC-02-002 | L | 13 |
| TK-BE-04-003-2 | PD2 | FR-04-003 Tạo luồng mới từ luồng trống, khuôn mẫu, API trong danh mục dịch vụ hoặc tệp YAML · phần 2 nhánh và ngoại lệ | FR-04-003; US-04-003; EP-04-A; API-04-011, API-04-031, API-04-080, API-04-081; EVT-04-01 | TK-BE-04-003 | M | 14 |
| TK-BE-04-004 | PD2 | FR-04-004 Cập nhật thông tin luồng | FR-04-004; US-04-004; EP-04-A; API-04-013; EVT-04-02 | TK-SEC-04-001, TK-DB-04-003 | L | 13 |
| TK-BE-04-005 | PD4 | FR-04-005 Nhân bản luồng | FR-04-005; US-04-005; EP-04-A; API-04-014; EVT-04-01 | TK-SEC-04-001, TK-DB-04-003 | M | 13 |
| TK-BE-04-006 | PD2 | FR-04-006 Gỡ bỏ luồng có kiểm tra phụ thuộc, xóa bản nháp | FR-04-006; US-04-006; EP-04-A; API-04-015, API-04-016, API-04-023; EVT-04-09, EVT-04-06 | TK-SEC-04-001, TK-DB-04-004 | L | 14 |
| TK-BE-04-007 | PD4 | FR-04-007 Quản lý không gian làm việc và thành viên | FR-04-007; US-04-007; EP-04-A; API-04-001, API-04-002, API-04-095, API-04-003, API-04-004, API-04-096 | TK-SEC-04-001, TK-DB-04-002 | M | 12 |
| TK-BE-04-010 | PD2 | FR-04-010 Mở trình thiết kế, phiên soạn thảo và cảnh báo người khác đang sửa | FR-04-010; US-04-010; EP-04-B; API-04-020, API-04-022, API-04-024, API-04-034 | TK-SEC-04-001, TK-DB-04-003 | S | 13 |
| TK-BE-04-011 | PD2 | FR-04-011 Tạo phiên bản mới từ phiên bản đã có | FR-04-011; US-04-011; EP-04-B; API-04-024, API-04-021 | TK-SEC-04-001, TK-DB-04-003 | S | 13 |
| TK-BE-04-012 | PD2 | FR-04-012 Bảng thành phần theo danh mục được phép, tìm kiếm và lọc theo vai trò chặng | FR-04-012; US-04-012; EP-04-B; API-04-070, API-04-071, API-04-074 | TK-SEC-04-001, TK-DB-04-007 | S | 12 |
| TK-BE-04-013 | PD2 | FR-04-013 Thao tác trên sơ đồ: thêm, chèn, xóa, nối, rẽ nhánh, chọn nhiều, thu phóng, tự sắp xếp, hoàn tác | FR-04-013; US-04-013; EP-04-B; API-04-022 | TK-SEC-04-001, TK-DB-04-001 | S | 11 |
| TK-BE-04-014 | PD2 | FR-04-014 Cấu hình chặng bằng biểu mẫu sinh từ catalog, khôi phục giá trị gốc | FR-04-014; US-04-014; EP-04-B; API-04-071 | TK-SEC-04-001, TK-DB-04-001 | S | 11 |
| TK-BE-04-015 | PD2 | FR-04-015 Trình soạn biểu thức có gợi ý, kiểm tra cú pháp và xem trước trên bản tin mẫu | FR-04-015; US-04-015; EP-04-B; API-04-032 | TK-BE-04-022 | S | 12 |
| TK-BE-04-016 | PD2 | FR-04-016 Chọn kết nối PH-05 và tham chiếu bí mật thay vì nhập bí mật | FR-04-016; US-04-016; EP-04-B | TK-SEC-04-001, TK-DB-04-001, TK-SPEC-05-002, TK-INT-00-106 | M | 11 |
| TK-BE-04-017 | PD2 | FR-04-017 Đồng bộ hai chiều giữa sơ đồ, thuộc tính và YAML, không mất dữ liệu khi quay vòng | FR-04-017; US-04-017; EP-04-B; API-04-031 | TK-SEC-04-001, TK-DB-04-003 | S | 13 |
| TK-BE-04-018 | PD4 | FR-04-018 Soạn Kamelet và gửi đăng ký Kamelet tự viết | FR-04-018; US-04-018; EP-04-B; API-04-011, API-04-022 | TK-BE-04-003 | L | 14 |
| TK-BE-04-019 | PD4 | FR-04-019 Soạn Pipe | FR-04-019; US-04-019; EP-04-B; API-04-022 | TK-SEC-04-001, TK-DB-04-001, TK-INT-00-106 | S | 11 |
| TK-BE-04-020 | PD2 | FR-04-020 Trình ánh xạ dữ liệu sinh biểu thức JQ | FR-04-020; US-04-020; EP-04-B; API-04-033 | TK-SEC-04-001, TK-DB-04-003 | S | 13 |
| TK-BE-04-021 | PD4 | FR-04-021 Bean, cấu hình cấp tệp và metadata | FR-04-021; US-04-021; EP-04-B; API-04-022 | TK-SEC-04-001, TK-DB-04-001 | M | 11 |
| TK-BE-04-022 | PD2 | FR-04-022 Ghim bản tin mẫu theo chặng | FR-04-022; US-04-022; EP-04-B; API-04-022 | TK-SEC-04-001, TK-DB-04-001 | S | 11 |
| TK-BE-04-023 | PD2 | FR-04-023 Kiểm tra hợp lệ định nghĩa luồng | FR-04-023; US-04-023; EP-04-B; API-04-030, API-04-031 | TK-SEC-04-001, TK-DB-04-004, TK-DB-04-008 | L | 14 |
| TK-BE-04-024 | PD2 | FR-04-024 Lưu bản nháp tự động, phát hiện xung đột, khôi phục phiên nháp | FR-04-024; US-04-024; EP-04-B; API-04-022, API-04-034, API-04-098 | TK-SEC-04-001, TK-DB-04-003 | M | 13 |
| TK-BE-04-025 | PD4 | FR-04-025 Thư viện khuôn mẫu luồng | FR-04-025; US-04-025; EP-04-B; API-04-011, API-04-080, API-04-082, API-04-081, API-04-112 | TK-SEC-04-001, TK-DB-04-007 | S | 12 |
| TK-BE-04-026 | PD4 | FR-04-026 Ghi chú dán và luồng con dùng lại | FR-04-026; US-04-026; EP-04-B; API-04-022 | TK-SEC-04-001, TK-DB-04-001 | S | 11 |
| TK-BE-04-027 | PD2 | FR-04-027 Tải xuống, nhập YAML và xuất gói luồng | FR-04-027; US-04-027; EP-04-B; API-04-026, API-04-027 | TK-SEC-04-001, TK-DB-04-003 | S | 13 |
| TK-BE-04-030 | PD2 | FR-04-030 Chạy thử luồng trên sandbox với đích mô phỏng · phần 1 luồng chính | FR-04-030; US-04-030; EP-04-C; API-04-092, API-04-093, API-04-040, API-04-041, API-04-042, API-04-099, API-04-100, API-04-043; EVT-04-10 | TK-BE-04-040 | L | 15 |
| TK-BE-04-030-2 | PD2 | FR-04-030 Chạy thử luồng trên sandbox với đích mô phỏng · phần 2 nhánh và ngoại lệ | FR-04-030; US-04-030; EP-04-C; API-04-092, API-04-093, API-04-040, API-04-041, API-04-042, API-04-099, API-04-100, API-04-043; EVT-04-10 | TK-BE-04-030 | M | 16 |
| TK-BE-04-031 | PD4 | FR-04-031 Ca kiểm thử của luồng và bộ chạy | FR-04-031; US-04-031; EP-04-C; API-04-092, API-04-044, API-04-101, API-04-102, API-04-103 | TK-SEC-04-001, TK-DB-04-005 | M | 14 |
| TK-BE-04-032 | PD2 | FR-04-032 Nhật ký chạy thử, xem lại, so sánh hai lần chạy, dọn nhật ký | FR-04-032; US-04-032; EP-04-C; API-04-093, API-04-040, API-04-041, API-04-042 | TK-SEC-04-001, TK-DB-04-005 | S | 14 |
| TK-BE-04-033 | PD2 | FR-04-033 Phủ kết quả chạy thử và số liệu chạy thật lên sơ đồ | FR-04-033; US-04-033; EP-04-C; API-04-042, API-04-063 | TK-SEC-04-001, TK-DB-04-005 | S | 14 |
| TK-BE-04-040 | PD2 | FR-04-040 Gửi duyệt phiên bản | FR-04-040; US-04-040; EP-04-D; API-04-050, API-04-051; EVT-04-03 | TK-SEC-04-001, TK-DB-04-004, TK-DB-04-005 | L | 14 |
| TK-BE-04-041 | PD2 | FR-04-041 Duyệt bốn mắt với so sánh YAML và so sánh sơ đồ · phần 1 luồng chính | FR-04-041; US-04-041; EP-04-D; API-04-052, API-04-053, API-04-025; EVT-04-04, EVT-04-05 | TK-SEC-04-001, TK-DB-04-004 | L | 14 |
| TK-BE-04-041-2 | PD2 | FR-04-041 Duyệt bốn mắt với so sánh YAML và so sánh sơ đồ · phần 2 nhánh và ngoại lệ | FR-04-041; US-04-041; EP-04-D; API-04-052, API-04-053, API-04-025; EVT-04-04, EVT-04-05 | TK-BE-04-041 | M | 15 |
| TK-BE-04-042 | PD2 | FR-04-042 Phát hành qua GitOps và theo dõi tình trạng triển khai · phần 1 luồng chính | FR-04-042; US-04-042; EP-04-D; API-04-054, API-04-104, API-04-105, API-04-106; EVT-04-06, EVT-04-07 | TK-BE-04-041 | L | 15 |
| TK-BE-04-042-2 | PD2 | FR-04-042 Phát hành qua GitOps và theo dõi tình trạng triển khai · phần 2 nhánh và ngoại lệ | FR-04-042; US-04-042; EP-04-D; API-04-054, API-04-104, API-04-105, API-04-106; EVT-04-06, EVT-04-07 | TK-BE-04-042 | M | 16 |
| TK-BE-04-043 | PD2 | FR-04-043 So sánh hai phiên bản bất kỳ | FR-04-043; US-04-043; EP-04-D; API-04-025, API-04-052 | TK-SEC-04-001, TK-DB-04-004 | S | 14 |
| TK-BE-04-044 | PD2 | FR-04-044 Quay lui về phiên bản trước | FR-04-044; US-04-044; EP-04-D; API-04-055; EVT-04-06, EVT-04-07 | TK-BE-04-042 | M | 16 |
| TK-BE-04-045 | PD4 | FR-04-045 Thăng cấp phiên bản qua các môi trường | FR-04-045; US-04-045; EP-04-D; API-04-056; EVT-04-06, EVT-04-07 | TK-SEC-04-001, TK-DB-04-004 | M | 14 |
| TK-BE-04-050 | PD2 | FR-04-050 Kích hoạt, tạm dừng, tiếp tục luồng và từng route có lý do | FR-04-050; US-04-050; EP-04-E; API-04-061, API-04-107, API-04-108; EVT-04-11, EVT-04-08 | TK-SEC-04-001, TK-DB-04-006 | L | 15 |
| TK-BE-04-051 | PD2 | FR-04-051 Xem tình trạng runtime của luồng | FR-04-051; US-04-051; EP-04-E; API-04-060 | TK-SEC-04-001, TK-DB-04-006 | S | 15 |
| TK-BE-04-052 | PD2 | FR-04-052 Danh sách điểm kết nối của luồng và số liệu theo điểm kết nối | FR-04-052; US-04-052; EP-04-E; API-04-062 | TK-SEC-04-001, TK-DB-04-006, TK-SPEC-02-002 | S | 15 |
| TK-BE-04-053 | PD4 | FR-04-053 Giám sát theo luồng nhúng từ PH-13 | FR-04-053; US-04-053; EP-04-E; API-04-063 | TK-SEC-04-001, TK-DB-04-001 | S | 11 |
| TK-BE-04-060 | PD2 | FR-04-060 Khung chín chặng chuẩn và thư viện nền | FR-04-060; US-04-060; EP-04-F; EVT-04-14 | TK-SEC-04-001, TK-DB-04-001 | S | 11 |
| TK-BE-04-061 | PD2 | FR-04-061 Tiếp nhận đồng bộ HTTP và SOAP qua APISIX | FR-04-061; US-04-061; EP-04-F; EVT-04-14 | TK-SEC-04-001, TK-DB-04-001, TK-INT-00-106 | L | 11 |
| TK-BE-04-062 | PD2 | FR-04-062 Tiếp nhận bất đồng bộ từ Kafka | FR-04-062; US-04-062; EP-04-F; EVT-04-14 | TK-SEC-04-001, TK-DB-04-001, TK-SPEC-11-002 | M | 11 |
| TK-BE-04-063 | PD2 | FR-04-063 Kiểm tra lược đồ bản tin | FR-04-063; US-04-063; EP-04-F | TK-SEC-04-001, TK-DB-04-001 | S | 11 |
| TK-BE-04-064 | PD2 | FR-04-064 Ủy quyền qua OPA | FR-04-064; US-04-064; EP-04-F | TK-SEC-04-001, TK-DB-04-001 | S | 11 |
| TK-BE-04-065 | PD2 | FR-04-065 Chuyển đổi, chuẩn hóa về CDM và chuyển mã qua PH-07 | FR-04-065; US-04-065; EP-04-F | TK-BE-04-020 | S | 14 |
| TK-BE-04-066 | PD2 | FR-04-066 Làm giàu bản tin | FR-04-066; US-04-066; EP-04-F | TK-SEC-04-001, TK-DB-04-001 | S | 11 |
| TK-BE-04-067 | PD2 | FR-04-067 Che, giả danh dữ liệu cá nhân theo chính sách PH-09 | FR-04-067; US-04-067; EP-04-F | TK-SEC-04-001, TK-DB-04-001, TK-SPEC-09-002 | S | 11 |
| TK-BE-04-068 | PD4 | FR-04-068 Định tuyến theo nội dung, tách, gộp, gọi song song, gửi đích | FR-04-068; US-04-068; EP-04-F | TK-SEC-04-001, TK-DB-04-001 | S | 11 |
| TK-BE-04-069 | PD2 | FR-04-069 Phát sự kiện ra Kafka | FR-04-069; US-04-069; EP-04-F | TK-SEC-04-001, TK-DB-04-001 | S | 11 |
| TK-BE-04-070 | PD2 | FR-04-070 Xử lý lỗi chuẩn: phân loại, thử lại, ngắt mạch, DLQ, dự phòng | FR-04-070; US-04-070; EP-04-F; EVT-18-09 | TK-SEC-04-001, TK-DB-04-001, TK-SPEC-18-002 | L | 11 |
| TK-BE-04-071 | PD2 | FR-04-071 Chống trùng bản tin | FR-04-071; US-04-071; EP-04-F | TK-SEC-04-001, TK-DB-04-001 | S | 11 |
| TK-BE-04-072 | PD2 | FR-04-072 Truy cập CSDL trực tiếp có kiểm soát (Q359) | FR-04-072; US-04-072; EP-04-F | TK-SEC-04-001, TK-DB-04-001, TK-SPEC-05-002 | M | 11 |
| TK-BE-04-073 | PD2 | FR-04-073 Ngữ cảnh tenant trên mỗi bản tin | FR-04-073; US-04-073; EP-04-F | TK-SEC-04-001, TK-DB-04-001 | S | 11 |
| TK-BE-04-074 | PD2 | FR-04-074 Vết, chỉ số, log và nhật ký kết nối | FR-04-074; US-04-074; EP-04-F; EVT-04-14 | TK-SEC-04-001, TK-DB-04-001 | S | 11 |
| TK-BE-04-075 | PD2 | FR-04-075 Hồ sơ runtime, biên dịch native và chế độ JVM | FR-04-075; US-04-075; EP-04-F; API-04-104, API-04-073 | TK-BE-04-081, TK-BE-04-042, TK-INT-00-106 | S | 16 |
| TK-BE-04-080 | PD2 | FR-04-080 Danh mục thành phần và chính sách thành phần được phép | FR-04-080; US-04-080; EP-04-G; API-04-070, API-04-071, API-04-072, API-04-109, API-04-074, API-04-110, API-04-111 | TK-BE-04-081 | S | 13 |
| TK-BE-04-081 | PD2 | FR-04-081 Khớp phiên bản catalog với runtime | FR-04-081; US-04-081; EP-04-G; API-04-073 | TK-SEC-04-001, TK-DB-04-007 | S | 12 |
| TK-BE-04-082 | PD2 | FR-04-082 Chuyển luồng Camel XML của Bus cũ sang YAML | FR-04-082; US-04-082; EP-04-G; API-04-028, API-04-097, API-04-011; EVT-04-01 | TK-SEC-04-001, TK-DB-04-008 | M | 13 |
| TK-BE-04-083 | PD2 | FR-04-083 Lịch sử thao tác và kiểm toán của luồng | FR-04-083; US-04-083; EP-04-G; API-04-091 | TK-SEC-04-001, TK-DB-04-008 | S | 13 |
| TK-BE-04-084 | PD4 | FR-04-084 Tham số PH-04 theo tenant và đóng băng thay đổi | FR-04-084; US-04-084; EP-04-G; API-04-090, API-04-113 | TK-SEC-04-001, TK-DB-04-001 | S | 11 |

: Task lane BE của PH-04

### 5.5. Giao diện màn hình (FE)

Lane FE có 25 task ở PD2, PD4; cổng kiểm chính CI-4, CI-6, CI-9. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-FE-04-00 | PD2 | Khung tính năng PH-04 trên dh-console | D03-06-PH04 (danh sách màn); D03-06-00 §2.3 | TK-SPEC-04-002, TK-FE-00-001, TK-FE-00-002, TK-FE-00-003, TK-FE-00-004, TK-FE-00-005, TK-FE-00-011, TK-FE-00-020, TK-FE-00-021, TK-FE-00-022, TK-FE-00-023, TK-FE-00-024, TK-FE-00-030, TK-FE-00-031, TK-FE-00-032, TK-FE-00-033, TK-FE-00-034, TK-FE-00-040, TK-FE-00-043, TK-FE-00-050, TK-FE-00-051, TK-FE-00-052, TK-FE-00-053, TK-FE-00-054, TK-FE-00-060, TK-FE-00-061, TK-FE-00-062, TK-FE-00-070, TK-FE-00-071, TK-FE-00-072, TK-FE-00-080, TK-FE-00-081, TK-FE-00-082, TK-FE-00-090 | S | 18 |
| TK-FE-04-01 | PD2 | UI-04-01 Danh sách luồng | UI-04-01; FR-04-001, FR-04-003, FR-04-005, FR-04-006, FR-04-050, FR-04-082 | TK-FE-04-00, TK-SPEC-04-005 | S | 19 |
| TK-FE-04-02 | PD2 | UI-04-02 Chi tiết luồng | UI-04-02; FR-04-002, FR-04-004, FR-04-005, FR-04-006, FR-04-010, FR-04-011, FR-04-027, FR-04-031, FR-04-032, FR-04-033… | TK-FE-04-00, TK-SPEC-04-005, TK-DS-00-370, TK-DS-00-374, TK-DS-00-373 | S | 19 |
| TK-FE-04-03 | PD2 | UI-04-03 Tạo luồng | UI-04-03; FR-04-003, FR-04-005, FR-04-025 | TK-FE-04-00, TK-SPEC-04-005, TK-DS-00-364 | S | 19 |
| TK-FE-04-04 | PD2 | UI-04-04 Trình thiết kế luồng · phần 1/4: Mục đích và phạm vi; Wireframe tổng thể (màn 1440 × 900); Lưới bố cục và kích thước; ① Thanh công cụ… | UI-04-04; FR-04-001, FR-04-002, FR-04-003, FR-04-004, FR-04-005, FR-04-006, FR-04-007, FR-04-010, FR-04-011, FR-04-012…; D03-06-PH04 mục UI-04-04 | TK-FE-04-00, TK-SPEC-04-005, TK-DS-00-407, TK-DS-00-216, TK-DS-00-345, TK-DS-00-361, TK-DS-00-364, TK-DS-00-346, TK-DS-00-347, TK-DS-00-360, TK-DS-00-351, TK-DS-00-367 | M | 19 |
| TK-FE-04-04-2 | PD2 | UI-04-04 Trình thiết kế luồng · phần 2/4: ④ Canvas; Tương tác chuột trên canvas; Kéo thả; Menu ngữ cảnh | UI-04-04; FR-04-001, FR-04-002, FR-04-003, FR-04-004, FR-04-005, FR-04-006, FR-04-007, FR-04-010, FR-04-011, FR-04-012…; D03-06-PH04 mục UI-04-04 | TK-FE-04-04 | M | 20 |
| TK-FE-04-04-3 | PD2 | UI-04-04 Trình thiết kế luồng · phần 3/4: ⑤ Inspector; ⑥ Bảng dưới; Phím tắt; Chế độ YAML và Chia đôi… | UI-04-04; FR-04-001, FR-04-002, FR-04-003, FR-04-004, FR-04-005, FR-04-006, FR-04-007, FR-04-010, FR-04-011, FR-04-012…; D03-06-PH04 mục UI-04-04 | TK-FE-04-04-2 | M | 21 |
| TK-FE-04-04-4 | PD2 | UI-04-04 Trình thiết kế luồng · phần 4/4: Hoàn tác, làm lại; Gửi duyệt; Ngân sách hiệu năng; Tiêu chí nghiệm thu UI-04-04… | UI-04-04; FR-04-001, FR-04-002, FR-04-003, FR-04-004, FR-04-005, FR-04-006, FR-04-007, FR-04-010, FR-04-011, FR-04-012…; D03-06-PH04 mục UI-04-04 | TK-FE-04-04-3 | M | 22 |
| TK-FE-04-05 | PD2 | UI-04-05 Cấu hình chặng mở rộng | UI-04-05; FR-04-014, FR-04-016, FR-04-022 | TK-FE-04-00, TK-SPEC-04-005 | S | 19 |
| TK-FE-04-06 | PD2 | UI-04-06 Trình soạn biểu thức | UI-04-06; FR-04-015 | TK-FE-04-00, TK-SPEC-04-005 | S | 19 |
| TK-FE-04-07 | PD2 | UI-04-07 Trình ánh xạ dữ liệu | UI-04-07; FR-04-020, FR-04-065 | TK-FE-04-00, TK-SPEC-04-005, TK-DS-00-366 | S | 19 |
| TK-FE-04-08 | PD4 | UI-04-08 Trình soạn Kamelet | UI-04-08; FR-04-018 | TK-FE-04-00, TK-SPEC-04-005, TK-DS-00-407, TK-DS-00-363 | S | 19 |
| TK-FE-04-09 | PD4 | UI-04-09 Trình soạn Pipe | UI-04-09; FR-04-019 | TK-FE-04-00, TK-SPEC-04-005, TK-DS-00-407, TK-DS-00-350, TK-DS-00-348, TK-DS-00-347 | S | 19 |
| TK-FE-04-10 | PD4 | UI-04-10 Cấu hình cấp tệp và bean | UI-04-10; FR-04-021, FR-04-070, FR-04-084 | TK-FE-04-00, TK-SPEC-04-005, TK-DS-00-407, TK-DS-00-364 | S | 19 |
| TK-FE-04-11 | PD2 | UI-04-11 Chạy thử | UI-04-11; FR-04-022, FR-04-030, FR-04-033 | TK-FE-04-00, TK-SPEC-04-005 | S | 19 |
| TK-FE-04-12 | PD2 | UI-04-12 Nhật ký chạy thử và UI-04-13 Ca kiểm thử | UI-04-12; FR-04-031, FR-04-032 | TK-FE-04-00, TK-SPEC-04-005 | S | 19 |
| TK-FE-04-13 | PD4 | UI-04-13 Ca kiểm thử | UI-04-13; FR-04-031 | TK-FE-04-00, TK-SPEC-04-005 | S | 19 |
| TK-FE-04-14 | PD2 | UI-04-14 Hàng đợi duyệt và màn duyệt | UI-04-14; FR-04-041, FR-04-043 | TK-FE-04-00, TK-SPEC-04-005, TK-DS-00-371 | S | 19 |
| TK-FE-04-15 | PD2 | UI-04-15 Phát hành, triển khai, quay lui | UI-04-15; FR-04-042, FR-04-044, FR-04-045, FR-04-050, FR-04-051 | TK-FE-04-00, TK-SPEC-04-005 | S | 19 |
| TK-FE-04-16 | PD2 | UI-04-16 So sánh phiên bản | UI-04-16; FR-04-041, FR-04-043 | TK-FE-04-00, TK-SPEC-04-005, TK-DS-00-339 | S | 19 |
| TK-FE-04-17 | PD2 | UI-04-17 Danh mục thành phần | UI-04-17; FR-04-075, FR-04-080, FR-04-081 | TK-FE-04-00, TK-SPEC-04-005, TK-DS-00-408 | S | 19 |
| TK-FE-04-18 | PD2 | UI-04-18 Nhập luồng hệ cũ | UI-04-18; FR-04-082 | TK-FE-04-00, TK-SPEC-04-005 | S | 19 |
| TK-FE-04-19 | PD2 | UI-04-19 Thư viện khuôn mẫu | UI-04-19; FR-04-003, FR-04-025 | TK-FE-04-00, TK-SPEC-04-005 | S | 19 |
| TK-FE-04-20 | PD4 | UI-04-20 Tham số PH-04 | UI-04-20; FR-04-084 | TK-FE-04-00, TK-SPEC-04-005 | S | 19 |
| TK-FE-04-21 | PD4 | UI-04-21 Không gian làm việc | UI-04-21; FR-04-007 | TK-FE-04-00, TK-SPEC-04-005, TK-DS-00-363 | S | 19 |

: Task lane FE của PH-04

### 5.6. Tích hợp giữa phân hệ và hệ ngoài (INT)

Lane INT có 5 task ở PD2, PD3, PD4; cổng kiểm chính CI-3, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-INT-04-001 | PD2 | Tích hợp PH-04 với PH-02: FR-04-003, FR-04-052 | FR-04-003; FR-04-052; tham chiếu FR-02-022, FR-02-026 | TK-BE-04-003-2, TK-BE-02-026, TK-BE-04-052, TK-BE-02-022 | M | 16 |
| TK-INT-04-002 | PD2 | Tích hợp PH-04 với PH-05: FR-04-016, FR-04-072 | FR-04-016; FR-04-072; tham chiếu API-05-014, FR-05-023, FR-05-024 | TK-BE-04-016, TK-BE-05-007, TK-BE-04-072, TK-BE-05-024, TK-BE-05-023 | M | 14 |
| TK-INT-04-003 | PD4 | Tích hợp PH-04 với PH-09: FR-04-067 | FR-04-067; tham chiếu EVT-09-07, EVT-09-08, EVT-09-12, FR-09-027, FR-09-028 | TK-BE-04-067, TK-BE-09-028, TK-BE-09-027, TK-BE-09-017, TK-BE-09-026 | M | 14 |
| TK-INT-04-004 | PD4 | Tích hợp PH-04 với PH-11: FR-04-062 | FR-04-062; tham chiếu EVT-11-17, EVT-11-18, EVT-11-19 | TK-BE-04-062, TK-BE-11-028 | M | 14 |
| TK-INT-04-005 | PD3 | Tích hợp PH-04 với PH-18: FR-04-070 | FR-04-070; tham chiếu API-18-188, EVT-18-09 | TK-BE-04-070, TK-BE-18-027, TK-BE-18-028 | M | 14 |

: Task lane INT của PH-04

### 5.7. Kiểm thử và đánh giá (QA)

Lane QA có 51 task ở PD2, PD4; cổng kiểm chính CI-9, RG-2, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-QA-04-01 | PD2 | TS-04-01 Không gian làm việc và thành viên · phần PD2 | TS-04-01; TC-04-001…187; FR-04-010; UI-04-03, UI-04-21 | TK-QA-00-101, TK-QA-00-102, TK-BE-04-010, TK-FE-04-03 | M | 20 |
| TK-QA-04-01-2 | PD4 | TS-04-01 Không gian làm việc và thành viên · phần PD4 | TS-04-01; TC-04-001…187; FR-04-007, FR-04-084; UI-04-03, UI-04-21 | TK-BE-04-007, TK-BE-04-084, TK-FE-04-21, TK-QA-04-01 | M | 21 |
| TK-QA-04-02 | PD2 | TS-04-02 Danh sách, tìm kiếm, chi tiết luồng | TS-04-02; TC-04-007…012; FR-04-001, FR-04-002, FR-04-006; UI-04-01, UI-04-02 | TK-QA-00-101, TK-QA-00-102, TK-BE-04-001, TK-BE-04-002, TK-BE-04-006, TK-FE-04-01, TK-FE-04-02 | M | 20 |
| TK-QA-04-03 | PD2 | TS-04-03 Tạo luồng từ luồng trống, khuôn, API, YAML · phần PD2 | TS-04-03; TC-04-013…188; FR-04-003, FR-04-027; UI-04-03, UI-04-19 | TK-QA-00-101, TK-QA-00-102, TK-BE-04-003-2, TK-BE-04-027, TK-FE-04-03, TK-FE-04-19 | M | 20 |
| TK-QA-04-03-2 | PD4 | TS-04-03 Tạo luồng từ luồng trống, khuôn, API, YAML · phần PD4 | TS-04-03; TC-04-013…188; FR-04-025, FR-04-084; UI-04-03, UI-04-19 | TK-BE-04-025, TK-BE-04-084, TK-QA-04-03 | M | 21 |
| TK-QA-04-04 | PD2 | TS-04-04 Sửa thông tin, nhân bản, hủy nháp, gỡ luồng · phần PD2 | TS-04-04; TC-04-021…028; FR-04-004, FR-04-006 | TK-QA-00-101, TK-QA-00-102, TK-BE-04-004, TK-BE-04-006 | M | 15 |
| TK-QA-04-04-2 | PD4 | TS-04-04 Sửa thông tin, nhân bản, hủy nháp, gỡ luồng · phần PD4 | TS-04-04; TC-04-021…028; FR-04-005 | TK-BE-04-005, TK-QA-04-04 | M | 16 |
| TK-QA-04-05 | PD2 | TS-04-05 Phiên bản, lưu nháp, ETag, phiên soạn, gộp ba bên · phần PD2 | TS-04-05; TC-04-029…036; FR-04-010, FR-04-011, FR-04-015, FR-04-024, FR-04-040, FR-04-081; UI-04-04 | TK-QA-00-101, TK-QA-00-102, TK-BE-04-010, TK-BE-04-011, TK-BE-04-015, TK-BE-04-024, TK-BE-04-040, TK-BE-04-081, TK-FE-04-04-4 | M | 23 |
| TK-QA-04-05-2 | PD4 | TS-04-05 Phiên bản, lưu nháp, ETag, phiên soạn, gộp ba bên · phần PD4 | TS-04-05; TC-04-029…036; FR-04-084; UI-04-04 | TK-BE-04-084, TK-QA-04-05 | M | 24 |
| TK-QA-04-06 | PD2 | TS-04-06 Trình thiết kế: bảng thành phần, sơ đồ, cấu hình chặng · phần PD2 | TS-04-06; TC-04-037…042; FR-04-001, FR-04-002, FR-04-006, FR-04-012, FR-04-013, FR-04-014, FR-04-080; UI-04-04, UI-04-05, UI-04-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-04-001, TK-BE-04-002, TK-BE-04-006, TK-BE-04-012, TK-BE-04-013, TK-BE-04-014, TK-BE-04-080, TK-FE-04-04-4, TK-FE-04-05, TK-FE-04-17 | M | 23 |
| TK-QA-04-06-2 | PD4 | TS-04-06 Trình thiết kế: bảng thành phần, sơ đồ, cấu hình chặng · phần PD4 | TS-04-06; TC-04-037…042; FR-04-005; UI-04-04, UI-04-05, UI-04-17 | TK-BE-04-005, TK-QA-04-06 | M | 24 |
| TK-QA-04-07 | PD2 | TS-04-07 Quay vòng YAML, tải xuống, nhập YAML · phần PD2 | TS-04-07; TC-04-043…047; FR-04-017, FR-04-022, FR-04-027; UI-04-04 | TK-QA-00-101, TK-QA-00-102, TK-BE-04-017, TK-BE-04-022, TK-BE-04-027, TK-FE-04-04-4 | M | 23 |
| TK-QA-04-07-2 | PD4 | TS-04-07 Quay vòng YAML, tải xuống, nhập YAML · phần PD4 | TS-04-07; TC-04-043…047; FR-04-026; UI-04-04 | TK-BE-04-026, TK-QA-04-07 | M | 24 |
| TK-QA-04-08 | PD2 | TS-04-08 Biểu thức, kết nối, bí mật, bản tin mẫu | TS-04-08; TC-04-048…189; FR-04-015, FR-04-016, FR-04-022, FR-04-023; UI-04-04, UI-04-05, UI-04-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-04-015, TK-BE-04-016, TK-BE-04-023, TK-FE-04-04-4, TK-FE-04-05, TK-FE-04-06 | M | 23 |
| TK-QA-04-09 | PD2 | TS-04-09 Trình ánh xạ dữ liệu · phần PD2 | TS-04-09; TC-04-054…190; FR-04-020, FR-04-065; UI-04-07 | TK-QA-00-101, TK-QA-00-102, TK-BE-04-065, TK-FE-04-07 | M | 20 |
| TK-QA-04-09-2 | PD4 | TS-04-09 Trình ánh xạ dữ liệu · phần PD4 | TS-04-09; TC-04-054…190; FR-04-084; UI-04-07 | TK-BE-04-084, TK-QA-04-09 | M | 21 |
| TK-QA-04-10 | PD4 | TS-04-10 Kamelet, Pipe, bean, ghi chú, luồng con | TS-04-10; TC-04-057…191; FR-04-018, FR-04-019, FR-04-021, FR-04-026; UI-04-04, UI-04-08, UI-04-09, UI-04-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-04-018, TK-BE-04-019, TK-BE-04-021, TK-BE-04-026, TK-FE-04-04-4, TK-FE-04-08, TK-FE-04-09, TK-FE-04-10 | M | 23 |
| TK-QA-04-11 | PD2 | TS-04-11 Kiểm tra hợp lệ VR-01…20 · phần PD2 | TS-04-11; TC-04-062…070; FR-04-023, FR-04-060, FR-04-069, FR-04-070, FR-04-073, FR-04-075, FR-04-081 | TK-QA-00-101, TK-QA-00-102, TK-BE-04-023, TK-BE-04-060, TK-BE-04-069, TK-BE-04-070, TK-BE-04-073, TK-BE-04-075 | M | 17 |
| TK-QA-04-11-2 | PD4 | TS-04-11 Kiểm tra hợp lệ VR-01…20 · phần PD4 | TS-04-11; TC-04-062…070; FR-04-007, FR-04-068 | TK-BE-04-007, TK-BE-04-068, TK-QA-04-11 | M | 18 |
| TK-QA-04-12 | PD2 | TS-04-12 Chạy thử trên sandbox · phần PD2 | TS-04-12; TC-04-071…192; FR-04-030, FR-04-032, FR-04-033; UI-04-04, UI-04-11, UI-04-12 | TK-QA-00-101, TK-QA-00-102, TK-BE-04-030-2, TK-BE-04-032, TK-BE-04-033, TK-FE-04-04-4, TK-FE-04-11, TK-FE-04-12 | M | 23 |
| TK-QA-04-12-2 | PD4 | TS-04-12 Chạy thử trên sandbox · phần PD4 | TS-04-12; TC-04-071…192; FR-04-084; UI-04-04, UI-04-11, UI-04-12 | TK-BE-04-084, TK-QA-04-12 | M | 24 |
| TK-QA-04-13 | PD4 | TS-04-13 Ca kiểm thử của luồng | TS-04-13; TC-04-080…081; FR-04-031; UI-04-13 | TK-QA-00-101, TK-QA-00-102, TK-BE-04-031, TK-FE-04-13 | M | 20 |
| TK-QA-04-14 | PD2 | TS-04-14 Gửi duyệt, rút lại | TS-04-14; TC-04-082…087; FR-04-030, FR-04-040; UI-04-14 | TK-QA-00-101, TK-QA-00-102, TK-BE-04-030-2, TK-FE-04-14 | M | 20 |
| TK-QA-04-15 | PD2 | TS-04-15 Duyệt bốn mắt và so sánh phiên bản · phần PD2 | TS-04-15; TC-04-088…194; FR-04-040, FR-04-041, FR-04-043; UI-04-14, UI-04-16 | TK-QA-00-101, TK-QA-00-102, TK-BE-04-040, TK-BE-04-041-2, TK-BE-04-043, TK-FE-04-14, TK-FE-04-16 | M | 20 |
| TK-QA-04-15-2 | PD4 | TS-04-15 Duyệt bốn mắt và so sánh phiên bản · phần PD4 | TS-04-15; TC-04-088…194; FR-04-007, FR-04-084; UI-04-14, UI-04-16 | TK-BE-04-007, TK-BE-04-084, TK-QA-04-15 | M | 21 |
| TK-QA-04-16 | PD2 | TS-04-16 Phát hành GitOps và nâng môi trường · phần PD2 | TS-04-16; TC-04-096…196; FR-04-042, FR-04-051, FR-04-081; UI-04-15 | TK-QA-00-101, TK-QA-00-102, TK-BE-04-042-2, TK-BE-04-051, TK-BE-04-081, TK-FE-04-15 | M | 20 |
| TK-QA-04-16-2 | PD4 | TS-04-16 Phát hành GitOps và nâng môi trường · phần PD4 | TS-04-16; TC-04-096…196; FR-04-045, FR-04-084; UI-04-15 | TK-BE-04-045, TK-BE-04-084, TK-QA-04-16 | M | 21 |
| TK-QA-04-17 | PD2 | TS-04-17 Quay lui · phần PD2 | TS-04-17; TC-04-104…107; FR-04-044, FR-04-051; UI-04-02, UI-04-15 | TK-QA-00-101, TK-QA-00-102, TK-BE-04-044, TK-BE-04-051, TK-FE-04-02, TK-FE-04-15 | M | 20 |
| TK-QA-04-17-2 | PD4 | TS-04-17 Quay lui · phần PD4 | TS-04-17; TC-04-104…107; FR-04-084; UI-04-02, UI-04-15 | TK-BE-04-084, TK-QA-04-17 | M | 21 |
| TK-QA-04-18 | PD2 | TS-04-18 Lệnh runtime có ký: tạm dừng, tiếp tục, dừng khẩn, đối soát | TS-04-18; TC-04-108…197; FR-04-010, FR-04-050, FR-04-073; UI-04-02 | TK-QA-00-101, TK-QA-00-102, TK-BE-04-010, TK-BE-04-050, TK-BE-04-073, TK-FE-04-02 | L | 20 |
| TK-QA-04-19 | PD2 | TS-04-19 Tình trạng runtime, điểm kết nối, giám sát, lịch sử · phần PD2 | TS-04-19; TC-04-118…121; FR-04-051, FR-04-052, FR-04-083; UI-04-02 | TK-QA-00-101, TK-QA-00-102, TK-BE-04-051, TK-BE-04-052, TK-BE-04-083, TK-FE-04-02 | M | 20 |
| TK-QA-04-19-2 | PD4 | TS-04-19 Tình trạng runtime, điểm kết nối, giám sát, lịch sử · phần PD4 | TS-04-19; TC-04-118…121; FR-04-053; UI-04-02 | TK-BE-04-053, TK-QA-04-19 | M | 21 |
| TK-QA-04-20 | PD2 | TS-04-20 Data plane đồng bộ qua chín chặng · phần PD2 | TS-04-20; TC-04-122…198; FR-04-011, FR-04-050, FR-04-060, FR-04-061, FR-04-063, FR-04-064, FR-04-065, FR-04-066… | TK-QA-00-101, TK-QA-00-102, TK-BE-04-011, TK-BE-04-050, TK-BE-04-060, TK-BE-04-061, TK-BE-04-063, TK-BE-04-064, TK-BE-04-065, TK-BE-04-066, TK-BE-04-067, TK-BE-04-070, TK-BE-04-074, TK-BE-04-075 | M | 17 |
| TK-QA-04-20-2 | PD4 | TS-04-20 Data plane đồng bộ qua chín chặng · phần PD4 | TS-04-20; TC-04-122…198; FR-04-068 | TK-BE-04-068, TK-QA-04-20 | M | 18 |
| TK-QA-04-21 | PD2 | TS-04-21 Data plane bất đồng bộ, xử lý lỗi, chống trùng | TS-04-21; TC-04-131…199; FR-04-062, FR-04-065, FR-04-069, FR-04-070, FR-04-071 | TK-QA-00-101, TK-QA-00-102, TK-BE-04-062, TK-BE-04-065, TK-BE-04-069, TK-BE-04-070, TK-BE-04-071 | M | 15 |
| TK-QA-04-22 | PD2 | TS-04-22 Truy cập CSDL có kiểm soát (Q359) · phần PD2 | TS-04-22; TC-04-135…138; FR-04-023, FR-04-072 | TK-QA-00-101, TK-QA-00-102, TK-BE-04-023, TK-BE-04-072 | M | 15 |
| TK-QA-04-22-2 | PD4 | TS-04-22 Truy cập CSDL có kiểm soát (Q359) · phần PD4 | TS-04-22; TC-04-135…138; FR-04-084 | TK-BE-04-084, TK-QA-04-22 | M | 16 |
| TK-QA-04-23 | PD2 | TS-04-23 Ngữ cảnh tenant và rò rỉ chéo tenant | TS-04-23; TC-04-139…142; FR-04-001, FR-04-002, FR-04-042, FR-04-061, FR-04-073 | TK-QA-00-101, TK-QA-00-102, TK-BE-04-001, TK-BE-04-002, TK-BE-04-042-2, TK-BE-04-061, TK-BE-04-073 | M | 17 |
| TK-QA-04-24 | PD2 | TS-04-24 Ma trận phân quyền và phạm vi không gian làm việc · phần PD2 | TS-04-24; TC-04-143…145; FR-04-001, FR-04-002, FR-04-003, FR-04-006, FR-04-024, FR-04-040, FR-04-041, FR-04-042…; UI-04-02, UI-04-04 | TK-QA-00-101, TK-QA-00-102, TK-BE-04-001, TK-BE-04-002, TK-BE-04-003-2, TK-BE-04-006, TK-BE-04-024, TK-BE-04-040, TK-BE-04-041-2, TK-BE-04-042-2, TK-BE-04-050, TK-BE-04-080, TK-FE-04-02, TK-FE-04-04-4 | M | 23 |
| TK-QA-04-24-2 | PD4 | TS-04-24 Ma trận phân quyền và phạm vi không gian làm việc · phần PD4 | TS-04-24; TC-04-143…145; FR-04-007, FR-04-045; UI-04-02, UI-04-04 | TK-BE-04-007, TK-BE-04-045, TK-QA-04-24 | M | 24 |
| TK-QA-04-25 | PD2 | TS-04-25 Catalog, chính sách thành phần, hồ sơ runtime | TS-04-25; TC-04-146…200; FR-04-012, FR-04-013, FR-04-075, FR-04-080, FR-04-081; UI-04-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-04-012, TK-BE-04-013, TK-BE-04-075, TK-BE-04-080, TK-FE-04-17 | M | 20 |
| TK-QA-04-26 | PD2 | TS-04-26 Chuyển Camel XML của Bus cũ | TS-04-26; TC-04-151…201; FR-04-082; UI-04-18 | TK-QA-00-101, TK-QA-00-102, TK-BE-04-082, TK-FE-04-18 | M | 20 |
| TK-QA-04-27 | PD4 | TS-04-27 Tham số PH-04 và đóng băng thay đổi | TS-04-27; TC-04-153…155; FR-04-084; UI-04-15, UI-04-20 | TK-QA-00-101, TK-QA-00-102, TK-BE-04-084, TK-FE-04-15, TK-FE-04-20 | M | 20 |
| TK-QA-04-28 | PD2 | TS-04-28 Sự kiện, outbox và hợp đồng API | TS-04-28; TC-04-156…202; FR-04-011, FR-04-030, FR-04-074 | TK-QA-00-101, TK-QA-00-102, TK-BE-04-011, TK-BE-04-030-2, TK-BE-04-074 | M | 17 |
| TK-QA-04-29 | PD2 | TS-04-29 Hiệu năng · phần PD2 | TS-04-29; TC-04-159…172; FR-04-001, FR-04-002, FR-04-003, FR-04-004, FR-04-006, FR-04-010, FR-04-011, FR-04-012…; UI-04-04 | TK-QA-00-101, TK-QA-00-102, TK-BE-04-001, TK-BE-04-002, TK-BE-04-003-2, TK-BE-04-004, TK-BE-04-006, TK-BE-04-010, TK-BE-04-011, TK-BE-04-012, TK-BE-04-013, TK-BE-04-014, TK-BE-04-017, TK-BE-04-060, TK-BE-04-075, TK-FE-04-04-4 | L | 23 |
| TK-QA-04-29-2 | PD4 | TS-04-29 Hiệu năng · phần PD4 | TS-04-29; TC-04-159…172; FR-04-005, FR-04-007; UI-04-04 | TK-BE-04-005, TK-BE-04-007, TK-QA-04-29 | L | 24 |
| TK-QA-04-30 | PD2 | TS-04-30 Bảo mật (ASVS) | TS-04-30; TC-04-173…178; FR-04-001, FR-04-002, FR-04-003, FR-04-013, FR-04-014, FR-04-015, FR-04-024, FR-04-030…; UI-04-01, UI-04-02, UI-04-03, UI-04-04, UI-04-05, UI-04-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-04-001, TK-BE-04-002, TK-BE-04-003-2, TK-BE-04-013, TK-BE-04-014, TK-BE-04-015, TK-BE-04-024, TK-BE-04-030-2, TK-BE-04-042-2, TK-BE-04-050, TK-BE-04-075, TK-FE-04-01, TK-FE-04-02, TK-FE-04-03, TK-FE-04-04-4, TK-FE-04-05, TK-FE-04-06, TK-FE-04-07, TK-FE-04-11, TK-FE-04-12, TK-FE-04-14, TK-FE-04-15, TK-FE-04-16, TK-FE-04-17, TK-FE-04-18, TK-FE-04-19 | M | 23 |
| TK-QA-04-31 | PD2 | TS-04-31 Khả dụng và hỗn loạn | TS-04-31; TC-04-179…182; FR-04-014, FR-04-050, FR-04-051, FR-04-061, FR-04-062, FR-04-069, FR-04-070 | TK-QA-00-101, TK-QA-00-102, TK-BE-04-014, TK-BE-04-050, TK-BE-04-051, TK-BE-04-061, TK-BE-04-062, TK-BE-04-069, TK-BE-04-070 | M | 16 |
| TK-QA-04-32 | PD2 | TS-04-32 Truy cập, bàn phím và bề rộng màn hình | TS-04-32; TC-04-183…186; FR-04-013, FR-04-015, FR-04-016, FR-04-017; UI-04-01, UI-04-02, UI-04-03, UI-04-04, UI-04-05, UI-04-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-04-013, TK-BE-04-015, TK-BE-04-016, TK-BE-04-017, TK-FE-04-01, TK-FE-04-02, TK-FE-04-03, TK-FE-04-04-4, TK-FE-04-05, TK-FE-04-06, TK-FE-04-07, TK-FE-04-11, TK-FE-04-12, TK-FE-04-14, TK-FE-04-15, TK-FE-04-16, TK-FE-04-17, TK-FE-04-18, TK-FE-04-19 | M | 23 |
| TK-QA-04-99 | PD2 | Chuẩn bị UAT và hồi quy PH-04 | D05-02-PH04 (UAT); D05-01 RG-2 | TK-QA-04-01, TK-QA-04-02, TK-QA-04-03, TK-QA-04-04, TK-QA-04-05, TK-QA-04-06, TK-QA-04-07, TK-QA-04-08, TK-QA-04-09, TK-QA-04-11, TK-QA-04-12, TK-QA-04-14, TK-QA-04-15, TK-QA-04-16, TK-QA-04-17, TK-QA-04-18, TK-QA-04-19, TK-QA-04-20, TK-QA-04-21, TK-QA-04-22, TK-QA-04-23, TK-QA-04-24, TK-QA-04-25, TK-QA-04-26, TK-QA-04-28, TK-QA-04-29, TK-QA-04-30, TK-QA-04-31, TK-QA-04-32, TK-SEC-04-002 | S | 24 |
| TK-QA-04-98 | PD4 | Chuẩn bị UAT và hồi quy PH-04 (phần PD4) | D05-02-PH04 (UAT); D05-01 RG-2 | TK-QA-04-01-2, TK-QA-04-03-2, TK-QA-04-04-2, TK-QA-04-05-2, TK-QA-04-06-2, TK-QA-04-07-2, TK-QA-04-09-2, TK-QA-04-10, TK-QA-04-11-2, TK-QA-04-12-2, TK-QA-04-13, TK-QA-04-15-2, TK-QA-04-16-2, TK-QA-04-17-2, TK-QA-04-19-2, TK-QA-04-20-2, TK-QA-04-22-2, TK-QA-04-24-2, TK-QA-04-27, TK-QA-04-29-2, TK-SEC-04-003 | S | 25 |

: Task lane QA của PH-04

### 5.8. Vận hành, quan sát, tài liệu vận hành (OPS)

Lane OPS có 3 task ở PD2, PD4; cổng kiểm chính RG-4. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-OPS-04-001 | PD2 | Quan sát PH-04: metric, dashboard, cảnh báo | NFR-04; D03-09 | TK-BE-04-000, TK-OPS-00-101 | S | 10 |
| TK-OPS-04-002 | PD2 | Runbook và tham số vận hành PH-04 | D02-03-PH04 mục 8.2; D03-09 | TK-BE-04-001, TK-BE-04-002, TK-BE-04-003-2, TK-BE-04-004, TK-BE-04-006, TK-BE-04-010, TK-BE-04-011, TK-BE-04-012, TK-BE-04-013, TK-BE-04-014, TK-BE-04-015, TK-BE-04-016, TK-BE-04-017, TK-BE-04-023, TK-BE-04-024, TK-BE-04-027, TK-BE-04-030-2, TK-BE-04-032, TK-BE-04-033, TK-BE-04-041-2, TK-BE-04-042-2, TK-BE-04-043, TK-BE-04-044, TK-BE-04-050, TK-BE-04-051, TK-BE-04-052, TK-BE-04-060, TK-BE-04-061, TK-BE-04-062, TK-BE-04-063, TK-BE-04-064, TK-BE-04-065, TK-BE-04-066, TK-BE-04-067, TK-BE-04-069, TK-BE-04-070, TK-BE-04-071, TK-BE-04-072, TK-BE-04-073, TK-BE-04-074, TK-BE-04-075, TK-BE-04-080, TK-BE-04-082, TK-BE-04-083, TK-OPS-04-001 | S | 17 |
| TK-OPS-04-003 | PD4 | Runbook và tham số vận hành PH-04 (phần PD4) | D02-03-PH04 mục 8.2; D03-09 | TK-BE-04-005, TK-BE-04-007, TK-BE-04-018, TK-BE-04-019, TK-BE-04-021, TK-BE-04-025, TK-BE-04-026, TK-BE-04-031, TK-BE-04-045, TK-BE-04-053, TK-BE-04-068, TK-BE-04-084, TK-OPS-04-001 | S | 15 |

: Task lane OPS của PH-04

### 5.9. Di trú hệ cũ (MIG)

Lane MIG có 1 task ở PD3; cổng kiểm chính RG-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-MIG-04-001 | PD3 | Di trú dữ liệu hệ cũ sang PH-04: Bus (agent, route, endpoint) và Productivity Tooling | D03-03-PH04 (ánh xạ hệ cũ); D00-03 (LGC) | TK-MIG-00-101, TK-DB-04-090 | M | 16 |

: Task lane MIG của PH-04

## 6. PH-05 · dh-integration, dh-runtime

Phân hệ có 157 task, phase chính PD2; theo lane: SPEC 5, DB 10, SEC 3, BE 69, FE 19, INT 6, QA 41, OPS 3, MIG 1.

### 6.1. Đặc tả máy đọc và hợp đồng (SPEC)

Lane SPEC có 5 task ở PD0; cổng kiểm chính G1, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SPEC-05-001 | PD0 | Gói đặc tả PH-05: goi.yaml, tóm tắt, AGENTS.md phân hệ | K-GOI-DAC-TA; D02-03-PH05; D03-02-PH05 | TK-SPEC-00-101, TK-SPEC-00-104 | S | 3 |
| TK-SPEC-05-002 | PD0 | Khóa hợp đồng PH-05: OpenAPI và AsyncAPI sạch lint | D03-04-PH05; 03-thiet-ke/api/ph05/ | TK-SPEC-05-001, TK-SPEC-00-105, TK-SPEC-00-102 | M | 4 |
| TK-SPEC-05-003 | PD0 | DDL PH-05 chạy được và changelog Liquibase | D03-03-PH05; 03-thiet-ke/csdl/ph05/ | TK-SPEC-05-001, TK-SPEC-00-102 | S | 4 |
| TK-SPEC-05-004 | PD0 | features.json và Gherkin chạy được PH-05 | D02-05 backlog/gherkin/us-05.feature; D05-02-PH05 | TK-SPEC-05-002, TK-SPEC-05-003 | M | 5 |
| TK-SPEC-05-005 | PD0 | Quyết định sẵn sàng PH-05 (san-sang.md) | Câu hỏi mở các tập PH05; datahub/spec/PH07/san-sang.md (mẫu) | TK-SPEC-05-004 | S | 6 |

: Task lane SPEC của PH-05

### 6.2. Cơ sở dữ liệu và lớp truy cập dữ liệu (DB)

Lane DB có 10 task ở PD2; cổng kiểm chính CI-2, CI-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-DB-05-001 | PD2 | Khung schema PH-05: vai, schema, hàm dùng chung, RLS phiên | D03-03-PH05 chương 1, 4 | TK-BE-05-000 | S | 10 |
| TK-DB-05-002 | PD2 | Bảng connection_type_setting, connection, connection_environment, connection_grant, connection_test | D03-03-PH05 (bảng connection_type_setting, connection, connection_environment…); tệp 05-0010-connection.sql; phục vụ FR-05-004… | TK-DB-05-001 | M | 11 |
| TK-DB-05-003 | PD2 | Bảng secret_rotation | D03-03-PH05 (bảng secret_rotation); tệp 05-0010-connection.sql; phục vụ FR-05-012 | TK-DB-05-002 | S | 12 |
| TK-DB-05-004 | PD2 | Bảng health_sample, health_state, health_baseline | D03-03-PH05 (bảng health_sample, health_state, health_baseline); tệp 05-0020-health.sql; phục vụ FR-05-019… | TK-DB-05-001 | S | 11 |
| TK-DB-05-005 | PD2 | Bảng flow_db_account, db_access_record | D03-03-PH05 (bảng flow_db_account, db_access_record); tệp 05-0030-dbaccess.sql; phục vụ FR-05-023… | TK-DB-05-002 | S | 12 |
| TK-DB-05-006 | PD2 | Bảng adapter, adapter_version, adapter_operation, adapter_test | D03-03-PH05 (bảng adapter, adapter_version, adapter_operation…); tệp 05-0040-adapter.sql; phục vụ FR-05-029… | TK-DB-05-002 | M | 12 |
| TK-DB-05-007 | PD2 | Bảng cdc_config, cdc_schema_change | D03-03-PH05 (bảng cdc_config, cdc_schema_change); tệp 05-0050-cdc.sql; phục vụ FR-05-048… | TK-DB-05-006 | S | 13 |
| TK-DB-05-008 | PD2 | Bảng kamelet, kamelet_version | D03-03-PH05 (bảng kamelet, kamelet_version); tệp 05-0060-kamelet.sql; phục vụ FR-05-054… | TK-DB-05-001 | S | 11 |
| TK-DB-05-009 | PD2 | Bảng usage_ref, legacy_import_job, outbox, shedlock | D03-03-PH05 (bảng usage_ref, legacy_import_job, outbox…); tệp 05-0070-misc.sql; phục vụ FR-05-013… | TK-DB-05-001 | M | 11 |
| TK-DB-05-090 | PD2 | Dữ liệu khởi tạo, quyền vai CSDL, kiểm cách ly toàn schema PH-05 | D03-03-PH05 chương 4, 5; 03-thiet-ke/csdl/ph05/test | TK-DB-05-003, TK-DB-05-004, TK-DB-05-005, TK-DB-05-007, TK-DB-05-008, TK-DB-05-009 | S | 14 |

: Task lane DB của PH-05

### 6.3. Bảo mật và phân quyền (SEC)

Lane SEC có 3 task ở PD2, PD5; cổng kiểm chính CI-2, CI-7, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SEC-05-001 | PD2 | Chính sách quyền PH-05: vai trò Keycloak, Rego PERM-05-* | D02-08 (PH-05); D03-07 | TK-SEC-00-105, TK-SPEC-05-002 | S | 5 |
| TK-SEC-05-002 | PD2 | Kiểm thử bảo mật PH-05 | D05-01; D05-02-PH05 (ca bảo mật); D03-07 | TK-BE-05-001, TK-BE-05-002, TK-BE-05-003, TK-BE-05-005-2, TK-BE-05-007-2, TK-BE-05-010-2, TK-BE-05-011, TK-BE-05-012-2, TK-BE-05-013, TK-BE-05-014, TK-BE-05-015, TK-BE-05-016, TK-BE-05-017, TK-BE-05-018, TK-BE-05-019, TK-BE-05-021, TK-BE-05-022, TK-BE-05-025, TK-BE-05-026-2, TK-BE-05-027, TK-BE-05-028, TK-BE-05-029, TK-BE-05-030, TK-BE-05-031, TK-BE-05-032, TK-BE-05-034, TK-BE-05-035, TK-BE-05-036, TK-BE-05-038, TK-BE-05-041, TK-BE-05-042, TK-BE-05-043, TK-BE-05-044-2, TK-BE-05-046, TK-BE-05-047, TK-BE-05-050, TK-BE-05-052, TK-BE-05-053, TK-BE-05-054, TK-BE-05-055, TK-BE-05-056, TK-BE-05-057, TK-BE-05-058, TK-BE-05-059, TK-BE-05-061, TK-BE-05-062, TK-FE-05-01, TK-FE-05-02, TK-FE-05-03, TK-FE-05-04, TK-FE-05-05, TK-FE-05-06, TK-FE-05-07, TK-FE-05-08, TK-FE-05-09, TK-FE-05-10-2, TK-FE-05-11, TK-FE-05-12, TK-FE-05-13, TK-FE-05-14, TK-FE-05-15, TK-FE-05-16, TK-FE-05-17 | M | 21 |
| TK-SEC-05-003 | PD5 | Kiểm thử bảo mật PH-05 (phần PD5) | D05-01; D05-02-PH05 (ca bảo mật); D03-07 | TK-BE-05-037, TK-BE-05-039, TK-BE-05-045, TK-BE-05-060 | M | 15 |

: Task lane SEC của PH-05

### 6.4. Backend và API (BE)

Lane BE có 69 task ở PD2, PD5; cổng kiểm chính CI-1…CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-BE-05-000 | PD2 | Khung mô-đun PH-05 trong dh-integration, dh-runtime | D03-02-PH05; D04-01 §3.2 | TK-BE-00-122, TK-BE-00-123, TK-SPEC-05-005, TK-BE-00-001, TK-BE-00-002, TK-BE-00-003, TK-BE-00-004, TK-BE-00-005, TK-BE-00-010, TK-BE-00-011, TK-BE-00-012, TK-BE-00-020, TK-BE-00-021, TK-BE-00-022, TK-BE-00-023, TK-BE-00-024, TK-BE-00-030, TK-BE-00-031, TK-BE-00-032, TK-BE-00-033, TK-BE-00-034, TK-BE-00-040, TK-BE-00-041, TK-BE-00-042, TK-BE-00-043, TK-BE-00-050, TK-BE-00-051, TK-BE-00-052, TK-BE-00-053, TK-BE-00-054, TK-BE-00-060, TK-BE-00-061, TK-BE-00-062, TK-BE-00-070, TK-BE-00-071, TK-BE-00-072, TK-BE-00-080, TK-BE-00-081, TK-BE-00-082, TK-BE-00-090, TK-BE-00-091, TK-BE-00-092, TK-BE-00-093 | S | 9 |
| TK-BE-05-001 | PD2 | FR-05-001 Liệt kê loại kết nối và lược đồ tham số | FR-05-001; US-05-001; EP-05-A; API-05-001, API-05-002 | TK-SEC-05-001, TK-DB-05-001, TK-INT-00-106, TK-INT-00-107 | M | 11 |
| TK-BE-05-002 | PD2 | FR-05-002 Liệt kê, tìm kiếm và lọc kết nối nguồn | FR-05-002; US-05-002; EP-05-B; API-05-003 | TK-SEC-05-001, TK-DB-05-001 | M | 11 |
| TK-BE-05-003 | PD2 | FR-05-003 Xem chi tiết kết nối nguồn | FR-05-003; US-05-003; EP-05-B; API-05-005, API-05-010 | TK-SEC-05-001, TK-DB-05-001 | S | 11 |
| TK-BE-05-004 | PD2 | FR-05-004 Tạo kết nối nguồn | FR-05-004; US-05-004; EP-05-B; API-05-004; EVT-05-01 | TK-SEC-05-001, TK-DB-05-002 | L | 12 |
| TK-BE-05-005 | PD2 | FR-05-005 Khai báo giá trị và bí mật theo môi trường · phần 1 luồng chính | FR-05-005; US-05-005; EP-05-B; API-05-010, API-05-011, API-05-012; EVT-05-02 | TK-SEC-05-001, TK-DB-05-002 | L | 12 |
| TK-BE-05-005-2 | PD2 | FR-05-005 Khai báo giá trị và bí mật theo môi trường · phần 2 nhánh và ngoại lệ | FR-05-005; US-05-005; EP-05-B; API-05-010, API-05-011, API-05-012; EVT-05-02 | TK-BE-05-005 | M | 13 |
| TK-BE-05-006 | PD2 | FR-05-006 Sửa thông tin kết nối | FR-05-006; US-05-006; EP-05-B; API-05-006; EVT-05-02 | TK-SEC-05-001, TK-DB-05-002 | M | 12 |
| TK-BE-05-007 | PD2 | FR-05-007 Bật, tắt giá trị môi trường và duyệt bật PROD · phần 1 luồng chính | FR-05-007; US-05-007; EP-05-B; API-05-013, API-05-014, API-05-015, API-05-016; EVT-05-01, EVT-05-04 | TK-SEC-05-001, TK-DB-05-002 | L | 12 |
| TK-BE-05-007-2 | PD2 | FR-05-007 Bật, tắt giá trị môi trường và duyệt bật PROD · phần 2 nhánh và ngoại lệ | FR-05-007; US-05-007; EP-05-B; API-05-013, API-05-014, API-05-015, API-05-016; EVT-05-01, EVT-05-04 | TK-BE-05-007 | M | 13 |
| TK-BE-05-008 | PD2 | FR-05-008 Tạm ngừng, tiếp tục và ngừng dùng kết nối | FR-05-008; US-05-008; EP-05-B; API-05-007, API-05-008, API-05-009; EVT-05-04 | TK-SEC-05-001, TK-DB-05-001 | M | 11 |
| TK-BE-05-009 | PD2 | FR-05-009 Cấp và thu hồi quyền sử dụng kết nối | FR-05-009; US-05-009; EP-05-B; API-05-022, API-05-023, API-05-024; EVT-05-05 | TK-SEC-05-001, TK-DB-05-002, TK-SPEC-02-002, TK-SPEC-04-002 | M | 12 |
| TK-BE-05-010 | PD2 | FR-05-010 Kiểm tra kết nối không tác dụng phụ, có hướng dẫn khắc phục · phần 1 luồng chính | FR-05-010; US-05-010; EP-05-B; API-05-017, API-05-018, API-05-019 | TK-SEC-05-001, TK-DB-05-002, TK-INT-00-106 | L | 12 |
| TK-BE-05-010-2 | PD2 | FR-05-010 Kiểm tra kết nối không tác dụng phụ, có hướng dẫn khắc phục · phần 2 nhánh và ngoại lệ | FR-05-010; US-05-010; EP-05-B; API-05-017, API-05-018, API-05-019 | TK-BE-05-010 | M | 13 |
| TK-BE-05-011 | PD2 | FR-05-011 Bảo vệ bí mật: ghi một chiều, không hiển thị, không ghi log | FR-05-011; US-05-011; EP-05-B; API-05-012, API-05-004, API-05-011, API-05-017, API-05-020, API-05-027, API-05-028 | TK-SEC-05-001, TK-DB-05-001 | M | 11 |
| TK-BE-05-012 | PD2 | FR-05-012 Xoay vòng bí mật không gián đoạn · phần 1 luồng chính | FR-05-012; US-05-012; EP-05-B; API-05-020, API-05-021; EVT-05-03 | TK-SEC-05-001, TK-DB-05-003, TK-SPEC-14-002 | L | 13 |
| TK-BE-05-012-2 | PD2 | FR-05-012 Xoay vòng bí mật không gián đoạn · phần 2 nhánh và ngoại lệ | FR-05-012; US-05-012; EP-05-B; API-05-020, API-05-021; EVT-05-03 | TK-BE-05-012 | M | 14 |
| TK-BE-05-013 | PD2 | FR-05-013 Xem nơi đang dùng kết nối và bộ điều hợp | FR-05-013; US-05-013; EP-05-B; API-05-025, API-05-062 | TK-DB-05-009, TK-BE-05-006, TK-BE-05-008, TK-INT-00-107 | S | 13 |
| TK-BE-05-014 | PD2 | FR-05-014 Xác minh tham chiếu kết nối cho PH-04 | FR-05-014; US-05-014; EP-05-B; API-05-031 | TK-SEC-05-001, TK-DB-05-001, TK-SPEC-04-002 | M | 11 |
| TK-BE-05-015 | PD2 | FR-05-015 Cung cấp cấu hình kết nối không bí mật cho runtime | FR-05-015; US-05-015; EP-05-B; API-05-032 | TK-SEC-05-001, TK-DB-05-001 | S | 11 |
| TK-BE-05-016 | PD2 | FR-05-016 Xem lịch sử thay đổi | FR-05-016; US-05-016; EP-05-B; API-05-026, API-05-066 | TK-SEC-05-001, TK-DB-05-001 | S | 11 |
| TK-BE-05-017 | PD2 | FR-05-017 Xuất danh sách kết nối | FR-05-017; US-05-017; EP-05-B; API-05-027 | TK-SEC-05-001, TK-DB-05-001 | S | 11 |
| TK-BE-05-018 | PD2 | FR-05-018 Nhập ánh xạ kết nối từ hệ cũ | FR-05-018; US-05-018; EP-05-B; API-05-028, API-05-029, API-05-030 | TK-SEC-05-001, TK-DB-05-009, TK-SPEC-04-002, TK-INT-00-106 | L | 12 |
| TK-BE-05-019 | PD2 | FR-05-019 Kiểm tra sức khỏe chủ động | FR-05-019; US-05-019; EP-05-C; API-05-034, API-05-061; EVT-05-06 | TK-SEC-05-001, TK-DB-05-004 | S | 12 |
| TK-BE-05-020 | PD2 | FR-05-020 Đánh giá sức khỏe thụ động từ lưu lượng thật | FR-05-020; US-05-020; EP-05-C; API-05-034, API-05-061 | TK-SEC-05-001, TK-DB-05-004 | S | 12 |
| TK-BE-05-021 | PD2 | FR-05-021 Cảnh báo và phát sự kiện khi đổi mức sức khỏe | FR-05-021; US-05-021; EP-05-C; API-05-093; EVT-05-06 | TK-BE-05-020 | M | 13 |
| TK-BE-05-022 | PD2 | FR-05-022 Tổng quan sức khỏe | FR-05-022; US-05-022; EP-05-C; API-05-033 | TK-SEC-05-001, TK-DB-05-001, TK-INT-00-107 | S | 11 |
| TK-BE-05-023 | PD2 | FR-05-023 Khai báo kết nối CSDL cho luồng | FR-05-023; US-05-023; EP-05-D; API-05-004, API-05-005 | TK-DB-05-005, TK-BE-05-004, TK-SPEC-04-002 | L | 13 |
| TK-BE-05-024 | PD2 | FR-05-024 Cấp tài khoản CSDL chỉ đọc theo luồng | FR-05-024; US-05-024; EP-05-D; API-05-035, API-05-036; EVT-05-15 | TK-DB-05-005, TK-BE-05-009 | L | 13 |
| TK-BE-05-025 | PD2 | FR-05-025 Kiểm tra quyền thực tế của tài khoản CSDL | FR-05-025; US-05-025; EP-05-D; API-05-040; EVT-05-06 | TK-SEC-05-001, TK-DB-05-005 | M | 13 |
| TK-BE-05-026 | PD2 | FR-05-026 Đề nghị, đồng ý và duyệt mục đích ghi vào CSDL · phần 1 luồng chính | FR-05-026; US-05-026; EP-05-D; API-05-036, API-05-037, API-05-038; EVT-05-15 | TK-SEC-05-001, TK-DB-05-005 | L | 13 |
| TK-BE-05-026-2 | PD2 | FR-05-026 Đề nghị, đồng ý và duyệt mục đích ghi vào CSDL · phần 2 nhánh và ngoại lệ | FR-05-026; US-05-026; EP-05-D; API-05-036, API-05-037, API-05-038; EVT-05-15 | TK-BE-05-026 | M | 14 |
| TK-BE-05-027 | PD2 | FR-05-027 Kiểm toán truy cập CSDL của luồng | FR-05-027; US-05-027; EP-05-D; API-05-041; EVT-05-14 | TK-SEC-05-001, TK-DB-05-005 | M | 13 |
| TK-BE-05-028 | PD2 | FR-05-028 Thu hồi tài khoản CSDL | FR-05-028; US-05-028; EP-05-D; API-05-039; EVT-05-15 | TK-SEC-05-001, TK-DB-05-005 | M | 13 |
| TK-BE-05-029 | PD2 | FR-05-029 Liệt kê bộ điều hợp kèm sức khỏe | FR-05-029; US-05-029; EP-05-E; API-05-043 | TK-SEC-05-001, TK-DB-05-006, TK-INT-00-106, TK-INT-00-107 | M | 13 |
| TK-BE-05-030 | PD2 | FR-05-030 Xem chi tiết bộ điều hợp và phiên bản | FR-05-030; US-05-030; EP-05-E; API-05-045, API-05-049, API-05-047, API-05-062, API-05-066 | TK-SEC-05-001, TK-DB-05-006 | S | 13 |
| TK-BE-05-031 | PD2 | FR-05-031 Tạo và sửa bộ điều hợp | FR-05-031; US-05-031; EP-05-E; API-05-044, API-05-046 | TK-SEC-05-001, TK-DB-05-006, TK-INT-00-107 | L | 13 |
| TK-BE-05-032 | PD2 | FR-05-032 Khai báo thao tác của bộ điều hợp | FR-05-032; US-05-032; EP-05-E; API-05-050, API-05-051 | TK-SEC-05-001, TK-DB-05-006 | M | 13 |
| TK-BE-05-033 | PD2 | FR-05-033 Bộ điều hợp REST/HTTP | FR-05-033; US-05-033; EP-05-E; API-05-050, API-05-052, API-05-089 | TK-SEC-05-001, TK-DB-05-006, TK-SPEC-04-002 | L | 13 |
| TK-BE-05-034 | PD2 | FR-05-034 Bộ điều hợp SOAP | FR-05-034; US-05-034; EP-05-E; API-05-050, API-05-052; EVT-05-06 | TK-BE-05-033, TK-INT-00-106 | L | 14 |
| TK-BE-05-035 | PD2 | FR-05-035 Bộ điều hợp hàng đợi bản tin (JMS, AMQP, MQTT, Kafka ngoài) | FR-05-035; US-05-035; EP-05-E; API-05-050, API-05-052 | TK-BE-05-033 | S | 14 |
| TK-BE-05-036 | PD2 | FR-05-036 Bộ điều hợp tệp và SFTP, FTPS, thư mục chia sẻ | FR-05-036; US-05-036; EP-05-E; API-05-050, API-05-052 | TK-BE-05-033, TK-INT-00-106 | L | 14 |
| TK-BE-05-037 | PD5 | FR-05-037 Bộ điều hợp thư điện tử | FR-05-037; US-05-037; EP-05-E; API-05-050, API-05-052 | TK-BE-05-033 | L | 14 |
| TK-BE-05-038 | PD2 | FR-05-038 Bộ điều hợp CSDL theo truy vấn khai báo | FR-05-038; US-05-038; EP-05-E; API-05-050, API-05-052; EVT-05-14 | TK-DB-05-006, TK-BE-05-023, TK-BE-05-024 | L | 14 |
| TK-BE-05-039 | PD5 | FR-05-039 Bộ điều hợp LDAP | FR-05-039; US-05-039; EP-05-E; API-05-050, API-05-052 | TK-BE-05-033 | S | 14 |
| TK-BE-05-040 | PD2 | FR-05-040 Chuyển đổi định dạng về JSON chuẩn | FR-05-040; US-05-040; EP-05-E; API-05-050, API-05-054 | TK-SEC-05-001, TK-DB-05-006, TK-SPEC-04-002, TK-INT-00-106 | M | 13 |
| TK-BE-05-041 | PD2 | FR-05-041 Chuẩn hóa giá trị thiếu và giá trị đặc biệt | FR-05-041; US-05-041; EP-05-E; API-05-050, API-05-054 | TK-BE-05-040 | S | 14 |
| TK-BE-05-042 | PD2 | FR-05-042 Nhóm kết nối và giới hạn đồng thời theo HTTT | FR-05-042; US-05-042; EP-05-E; API-05-061 | TK-SEC-05-001, TK-DB-05-001 | S | 11 |
| TK-BE-05-043 | PD2 | FR-05-043 Kiểm thử bộ điều hợp | FR-05-043; US-05-043; EP-05-E; API-05-052, API-05-053 | TK-SEC-05-001, TK-DB-05-006 | M | 13 |
| TK-BE-05-044 | PD2 | FR-05-044 Gửi duyệt, duyệt phiên bản; tạm dừng, tiếp tục, ngừng dùng bộ điều hợp · phần 1 luồng chính | FR-05-044; US-05-044; EP-05-E; API-05-055, API-05-056, API-05-057, API-05-058, API-05-059, API-05-060; EVT-05-07, EVT-05-08 | TK-SEC-05-001, TK-DB-05-006 | L | 13 |
| TK-BE-05-044-2 | PD2 | FR-05-044 Gửi duyệt, duyệt phiên bản; tạm dừng, tiếp tục, ngừng dùng bộ điều hợp · phần 2 nhánh và ngoại lệ | FR-05-044; US-05-044; EP-05-E; API-05-055, API-05-056, API-05-057, API-05-058, API-05-059, API-05-060; EVT-05-07, EVT-05-08 | TK-BE-05-044 | M | 14 |
| TK-BE-05-045 | PD5 | FR-05-045 Phiên bản bộ điều hợp và chế độ so sánh | FR-05-045; US-05-045; EP-05-E; API-05-047, API-05-048, API-05-063, API-05-064 | TK-SEC-05-001, TK-DB-05-006 | M | 13 |
| TK-BE-05-046 | PD2 | FR-05-046 Sinh bộ điều hợp nháp từ OpenAPI hoặc WSDL | FR-05-046; US-05-046; EP-05-E; API-05-065 | TK-SEC-05-001, TK-DB-05-001 | M | 11 |
| TK-BE-05-047 | PD2 | FR-05-047 Đưa bộ điều hợp vào bảng thành phần của trình thiết kế | FR-05-047; US-05-047; EP-05-E; API-05-089; EVT-05-07 | TK-BE-05-044, TK-SPEC-04-002 | M | 14 |
| TK-BE-05-048 | PD2 | FR-05-048 Khai báo cấu hình CDC | FR-05-048; US-05-048; EP-05-F; API-05-068, API-05-067 | TK-SEC-05-001, TK-DB-05-007, TK-INT-00-107 | M | 14 |
| TK-BE-05-049 | PD2 | FR-05-049 Kiểm tra điều kiện CDC ở CSDL nguồn | FR-05-049; US-05-049; EP-05-F; API-05-069 | TK-BE-05-048 | S | 15 |
| TK-BE-05-050 | PD2 | FR-05-050 Chạy, tạm dừng, tiếp tục và dừng CDC | FR-05-050; US-05-050; EP-05-F; API-05-070, API-05-071, API-05-072; EVT-05-12 | TK-BE-05-049 | L | 16 |
| TK-BE-05-051 | PD2 | FR-05-051 Giám sát và xử lý thay đổi lược đồ | FR-05-051; US-05-051; EP-05-F; API-05-072, API-05-074, API-05-075; EVT-05-11, EVT-05-12 | TK-SEC-05-001, TK-DB-05-007, TK-INT-00-107 | M | 14 |
| TK-BE-05-052 | PD2 | FR-05-052 Theo dõi trạng thái CDC | FR-05-052; US-05-052; EP-05-F; API-05-067; EVT-05-06 | TK-SEC-05-001, TK-DB-05-007, TK-INT-00-107 | S | 14 |
| TK-BE-05-053 | PD2 | FR-05-053 Chụp ảnh lại dữ liệu nguồn | FR-05-053; US-05-053; EP-05-F; API-05-073; EVT-05-12 | TK-BE-05-051 | L | 15 |
| TK-BE-05-054 | PD2 | FR-05-054 Liệt kê danh mục Kamelet | FR-05-054; US-05-054; EP-05-G; API-05-076 | TK-SEC-05-001, TK-DB-05-008, TK-SPEC-04-002, TK-INT-00-106 | S | 12 |
| TK-BE-05-055 | PD2 | FR-05-055 Xem chi tiết Kamelet | FR-05-055; US-05-055; EP-05-G; API-05-077, API-05-078, API-05-087 | TK-SEC-05-001, TK-DB-05-008, TK-SPEC-04-002 | S | 12 |
| TK-BE-05-056 | PD2 | FR-05-056 Soạn, kiểm tra tĩnh và gửi đăng ký Kamelet | FR-05-056; US-05-056; EP-05-G; API-05-079, API-05-080, API-05-081, API-05-082 | TK-SEC-05-001, TK-DB-05-008, TK-SPEC-04-002 | M | 12 |
| TK-BE-05-057 | PD2 | FR-05-057 Duyệt hoặc từ chối Kamelet | FR-05-057; US-05-057; EP-05-G; API-05-083, API-05-084; EVT-05-09 | TK-SEC-05-001, TK-DB-05-008, TK-SPEC-04-002 | M | 12 |
| TK-BE-05-058 | PD2 | FR-05-058 Ngừng khuyến nghị và thu hồi Kamelet | FR-05-058; US-05-058; EP-05-G; API-05-085, API-05-086, API-05-087; EVT-05-10 | TK-SEC-05-001, TK-DB-05-008 | M | 12 |
| TK-BE-05-059 | PD2 | FR-05-059 Đồng bộ danh mục Kamelet với catalog trình thiết kế và runtime | FR-05-059; US-05-059; EP-05-G; API-05-089; EVT-05-09, EVT-05-10 | TK-SEC-05-001, TK-DB-05-008, TK-SPEC-04-002 | S | 12 |
| TK-BE-05-060 | PD5 | FR-05-060 Đề xuất Kamelet của tỉnh thành dùng chung | FR-05-060; US-05-060; EP-05-G; API-05-088; EVT-05-09 | TK-SEC-05-001, TK-DB-05-008, TK-SPEC-04-002 | S | 12 |
| TK-BE-05-061 | PD2 | FR-05-061 Tham số phân hệ theo tenant | FR-05-061; US-05-061; EP-05-H; API-05-090, API-05-091 | TK-SEC-05-001, TK-DB-05-002 | S | 12 |
| TK-BE-05-062 | PD2 | FR-05-062 Báo cáo sử dụng kết nối và bộ điều hợp | FR-05-062; US-05-062; EP-05-H; API-05-092 | TK-SEC-05-001, TK-DB-05-001 | S | 11 |

: Task lane BE của PH-05

### 6.5. Giao diện màn hình (FE)

Lane FE có 19 task ở PD2; cổng kiểm chính CI-4, CI-6, CI-9. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-FE-05-00 | PD2 | Khung tính năng PH-05 trên dh-console | D03-06-PH05 (danh sách màn); D03-06-00 §2.3 | TK-SPEC-05-002, TK-FE-00-001, TK-FE-00-002, TK-FE-00-003, TK-FE-00-004, TK-FE-00-005, TK-FE-00-011, TK-FE-00-020, TK-FE-00-021, TK-FE-00-022, TK-FE-00-023, TK-FE-00-024, TK-FE-00-030, TK-FE-00-031, TK-FE-00-032, TK-FE-00-033, TK-FE-00-034, TK-FE-00-040, TK-FE-00-043, TK-FE-00-050, TK-FE-00-051, TK-FE-00-052, TK-FE-00-053, TK-FE-00-054, TK-FE-00-060, TK-FE-00-061, TK-FE-00-062, TK-FE-00-070, TK-FE-00-071, TK-FE-00-072, TK-FE-00-080, TK-FE-00-081, TK-FE-00-082, TK-FE-00-090 | S | 18 |
| TK-FE-05-01 | PD2 | UI-05-01 Danh sách kết nối nguồn | UI-05-01; FR-05-002, FR-05-017 | TK-FE-05-00, TK-SPEC-05-005 | S | 19 |
| TK-FE-05-02 | PD2 | UI-05-02 Chi tiết kết nối nguồn | UI-05-02; FR-05-003, FR-05-005, FR-05-006, FR-05-007, FR-05-008, FR-05-009, FR-05-011, FR-05-012, FR-05-013, FR-05-016… | TK-FE-05-00, TK-SPEC-05-005, TK-DS-00-365, TK-DS-00-373 | S | 19 |
| TK-FE-05-03 | PD2 | UI-05-03 Tạo, sửa kết nối | UI-05-03; FR-05-001, FR-05-004, FR-05-005, FR-05-006, FR-05-009, FR-05-011, FR-05-023 | TK-FE-05-00, TK-SPEC-05-005, TK-DS-00-365 | S | 19 |
| TK-FE-05-04 | PD2 | UI-05-04 Kiểm tra, chẩn đoán kết nối | UI-05-04; FR-05-010, FR-05-011, FR-05-025 | TK-FE-05-00, TK-SPEC-05-005 | S | 19 |
| TK-FE-05-05 | PD2 | UI-05-05 Tài khoản CSDL cho luồng | UI-05-05; FR-05-023, FR-05-024, FR-05-025, FR-05-026, FR-05-027, FR-05-028 | TK-FE-05-00, TK-SPEC-05-005, TK-DS-00-239, TK-DS-00-227 | S | 19 |
| TK-FE-05-06 | PD2 | UI-05-06 Nhập kết nối từ hệ cũ | UI-05-06; FR-05-011, FR-05-018 | TK-FE-05-00, TK-SPEC-05-005 | S | 19 |
| TK-FE-05-07 | PD2 | UI-05-07 Tổng quan sức khỏe | UI-05-07; FR-05-019, FR-05-020, FR-05-021, FR-05-022, FR-05-052, FR-05-062 | TK-FE-05-00, TK-SPEC-05-005, TK-DS-00-406 | S | 19 |
| TK-FE-05-08 | PD2 | UI-05-08 Danh sách bộ điều hợp | UI-05-08; FR-05-029, FR-05-031 | TK-FE-05-00, TK-SPEC-05-005, TK-DS-00-239 | S | 19 |
| TK-FE-05-09 | PD2 | UI-05-09 Chi tiết bộ điều hợp | UI-05-09; FR-05-020, FR-05-030, FR-05-031, FR-05-034, FR-05-041, FR-05-042, FR-05-043, FR-05-044, FR-05-045, FR-05-047 | TK-FE-05-00, TK-SPEC-05-005, TK-DS-00-369 | S | 19 |
| TK-FE-05-10 | PD2 | UI-05-10 Trình cấu hình bộ điều hợp (siêu chi tiết) · phần 1/2: Mục đích, người dùng, bối cảnh; Lưới bố cục; Wireframe tổng thể; Vùng R1: thanh công cụ… | UI-05-10; FR-05-032, FR-05-033, FR-05-034, FR-05-035, FR-05-036, FR-05-037, FR-05-038, FR-05-039, FR-05-040, FR-05-041…; D03-06-PH05 mục UI-05-10 | TK-FE-05-00, TK-SPEC-05-005, TK-DS-00-407, TK-DS-00-365, TK-DS-00-364, TK-DS-00-366, TK-DS-00-360, TK-DS-00-351 | M | 19 |
| TK-FE-05-10-2 | PD2 | UI-05-10 Trình cấu hình bộ điều hợp (siêu chi tiết) · phần 2/2: Vùng R6: thanh trạng thái; Lưu, đồng thời, xung đột; Kiểm thử tại chỗ; Gửi duyệt… | UI-05-10; FR-05-032, FR-05-033, FR-05-034, FR-05-035, FR-05-036, FR-05-037, FR-05-038, FR-05-039, FR-05-040, FR-05-041…; D03-06-PH05 mục UI-05-10 | TK-FE-05-10 | M | 20 |
| TK-FE-05-11 | PD2 | UI-05-11 Tạo bộ điều hợp từ đặc tả | UI-05-11; FR-05-046 | TK-FE-05-00, TK-SPEC-05-005, TK-DS-00-319 | S | 19 |
| TK-FE-05-12 | PD2 | UI-05-12 Giám sát CDC | UI-05-12; FR-05-048, FR-05-049, FR-05-050, FR-05-051, FR-05-052, FR-05-053 | TK-FE-05-00, TK-SPEC-05-005, TK-DS-00-319 | S | 19 |
| TK-FE-05-13 | PD2 | UI-05-13 Thay đổi lược đồ chờ xử lý | UI-05-13; FR-05-051 | TK-FE-05-00, TK-SPEC-05-005, TK-DS-00-372, TK-DS-00-351 | S | 19 |
| TK-FE-05-14 | PD2 | UI-05-14 Danh mục Kamelet | UI-05-14; FR-05-047, FR-05-054 | TK-FE-05-00, TK-SPEC-05-005 | S | 19 |
| TK-FE-05-15 | PD2 | UI-05-15 Chi tiết Kamelet | UI-05-15; FR-05-055, FR-05-058, FR-05-060 | TK-FE-05-00, TK-SPEC-05-005, TK-DS-00-369 | S | 19 |
| TK-FE-05-16 | PD2 | UI-05-16 Soạn và gửi đăng ký Kamelet | UI-05-16; FR-05-056 | TK-FE-05-00, TK-SPEC-05-005 | S | 19 |
| TK-FE-05-17 | PD2 | UI-05-17 Duyệt yêu cầu của phân hệ | UI-05-17; FR-05-007, FR-05-026, FR-05-044, FR-05-057, FR-05-060 | TK-FE-05-00, TK-SPEC-05-005 | S | 19 |

: Task lane FE của PH-05

### 6.6. Tích hợp giữa phân hệ và hệ ngoài (INT)

Lane INT có 6 task ở PD2, PD3, PD4, PD5; cổng kiểm chính CI-3, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-INT-05-001 | PD2 | Tích hợp PH-05 với PH-02: FR-05-009 | FR-05-009; tham chiếu API-02-002 | TK-BE-05-009, TK-BE-02-002 | M | 13 |
| TK-INT-05-002 | PD2 | Tích hợp PH-05 với PH-04: FR-05-009, FR-05-014, FR-05-018, FR-05-023… | FR-05-009; FR-05-014; FR-05-018; FR-05-023; FR-05-033; FR-05-036; tham chiếu FR-04-016, FR-04-070, FR-04-071, FR-04-072, FR-04-082 | TK-BE-05-009, TK-BE-04-016, TK-BE-05-014, TK-BE-04-072, TK-BE-05-018, TK-BE-04-082, TK-BE-05-023, TK-BE-04-070, TK-BE-05-036, TK-BE-04-071 | M | 15 |
| TK-INT-05-003 | PD2 | Tích hợp PH-05 với PH-04: FR-05-040, FR-05-047, FR-05-054, FR-05-055… | FR-05-040; FR-05-047; FR-05-054; FR-05-055; FR-05-059; tham chiếu FR-04-012, FR-04-066, FR-04-081 | TK-BE-05-040, TK-BE-04-066, TK-BE-05-047, TK-BE-04-012, TK-BE-05-054, TK-BE-05-055, TK-BE-05-059, TK-BE-04-081 | M | 15 |
| TK-INT-05-004 | PD4 | Tích hợp PH-05 với PH-04: FR-05-056, FR-05-057 | FR-05-056; FR-05-057; tham chiếu FR-04-018 | TK-BE-05-056, TK-BE-04-018, TK-BE-05-057 | M | 15 |
| TK-INT-05-005 | PD5 | Tích hợp PH-05 với PH-04: FR-05-060 | FR-05-060; tham chiếu FR-04-018 | TK-BE-05-060, TK-BE-04-018 | M | 15 |
| TK-INT-05-006 | PD3 | Tích hợp PH-05 với PH-14: FR-05-012 | FR-05-012; tham chiếu FR-14-025 | TK-BE-05-012-2, TK-BE-14-025 | M | 15 |

: Task lane INT của PH-05

### 6.7. Kiểm thử và đánh giá (QA)

Lane QA có 41 task ở PD2, PD5; cổng kiểm chính CI-9, RG-2, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-QA-05-01 | PD2 | TS-05-01 Loại kết nối và khai báo kết nối | TS-05-01; TC-05-001…146; FR-05-001, FR-05-004, FR-05-005, FR-05-006, FR-05-011; UI-05-03 | TK-QA-00-101, TK-QA-00-102, TK-BE-05-001, TK-BE-05-004, TK-BE-05-005-2, TK-BE-05-006, TK-BE-05-011, TK-FE-05-03 | M | 20 |
| TK-QA-05-02 | PD2 | TS-05-02 Giá trị môi trường và bí mật | TS-05-02; TC-05-007…010; FR-05-005, FR-05-007, FR-05-011; UI-05-02, UI-05-03 | TK-QA-00-101, TK-QA-00-102, TK-BE-05-005-2, TK-BE-05-007-2, TK-BE-05-011, TK-FE-05-02, TK-FE-05-03 | M | 20 |
| TK-QA-05-03 | PD2 | TS-05-03 Kiểm tra kết nối | TS-05-03; TC-05-011…014; FR-05-004, FR-05-010; UI-05-02, UI-05-04 | TK-QA-00-101, TK-QA-00-102, TK-BE-05-004, TK-BE-05-010-2, TK-FE-05-02, TK-FE-05-04 | M | 20 |
| TK-QA-05-04 | PD2 | TS-05-04 Bật môi trường và duyệt PROD | TS-05-04; TC-05-011…019; FR-05-005, FR-05-007; UI-05-02, UI-05-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-05-005-2, TK-BE-05-007-2, TK-FE-05-02, TK-FE-05-17 | M | 20 |
| TK-QA-05-05 | PD2 | TS-05-05 Xoay vòng bí mật | TS-05-05; TC-05-020…022; FR-05-012, FR-05-033; UI-05-02 | TK-QA-00-101, TK-QA-00-102, TK-BE-05-012-2, TK-BE-05-033, TK-FE-05-02 | M | 20 |
| TK-QA-05-06 | PD2 | TS-05-06 Tạm ngừng, tiếp tục, ngừng dùng kết nối | TS-05-06; TC-05-023…026; FR-05-006, FR-05-008, FR-05-013; UI-05-02 | TK-QA-00-101, TK-QA-00-102, TK-BE-05-013, TK-FE-05-02 | M | 20 |
| TK-QA-05-07 | PD2 | TS-05-07 Danh sách, chi tiết, lịch sử, xuất | TS-05-07; TC-05-027…147; FR-05-002, FR-05-003, FR-05-016, FR-05-017, FR-05-029; UI-05-01, UI-05-02 | TK-QA-00-101, TK-QA-00-102, TK-BE-05-002, TK-BE-05-003, TK-BE-05-016, TK-BE-05-017, TK-BE-05-029, TK-FE-05-01, TK-FE-05-02 | M | 20 |
| TK-QA-05-08 | PD2 | TS-05-08 Cấp sử dụng và nơi dùng | TS-05-08; TC-05-032…034; FR-05-009, FR-05-013, FR-05-023; UI-05-02, UI-05-09 | TK-QA-00-101, TK-QA-00-102, TK-BE-05-009, TK-BE-05-013, TK-BE-05-023, TK-FE-05-02, TK-FE-05-09 | M | 20 |
| TK-QA-05-09 | PD2 | TS-05-09 Nhập kết nối từ hệ cũ | TS-05-09; TC-05-035…037; FR-05-018; UI-05-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-05-018, TK-FE-05-06 | M | 20 |
| TK-QA-05-10 | PD2 | TS-05-10 Sức khỏe kết nối và bộ điều hợp | TS-05-10; TC-05-038…148; FR-05-005, FR-05-019, FR-05-020, FR-05-021, FR-05-022; UI-05-07 | TK-QA-00-101, TK-QA-00-102, TK-BE-05-005-2, TK-BE-05-019, TK-BE-05-021, TK-BE-05-022, TK-FE-05-07 | M | 20 |
| TK-QA-05-11 | PD2 | TS-05-11 Tài khoản CSDL chỉ đọc theo luồng | TS-05-11; TC-05-042…150; FR-05-007, FR-05-023, FR-05-024, FR-05-025, FR-05-028; UI-05-03, UI-05-05 | TK-QA-00-101, TK-QA-00-102, TK-BE-05-007-2, TK-BE-05-023, TK-BE-05-024, TK-BE-05-025, TK-BE-05-028, TK-FE-05-03, TK-FE-05-05 | M | 20 |
| TK-QA-05-12 | PD2 | TS-05-12 Quyền ghi CSDL có đồng ý và duyệt | TS-05-12; TC-05-048…051; FR-05-026, FR-05-028; UI-05-05, UI-05-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-05-026-2, TK-BE-05-028, TK-FE-05-05, TK-FE-05-17 | M | 20 |
| TK-QA-05-13 | PD2 | TS-05-13 Nhật ký truy cập CSDL của luồng | TS-05-13; TC-05-052…125; FR-05-015, FR-05-027; UI-05-05 | TK-QA-00-101, TK-QA-00-102, TK-BE-05-015, TK-BE-05-027, TK-FE-05-05 | M | 20 |
| TK-QA-05-14 | PD2 | TS-05-14 Bộ điều hợp: tạo, danh sách, chi tiết | TS-05-14; TC-05-054…057; FR-05-029, FR-05-030, FR-05-031; UI-05-08, UI-05-09, UI-05-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-05-029, TK-BE-05-030, TK-BE-05-031, TK-FE-05-08, TK-FE-05-09, TK-FE-05-10-2 | M | 21 |
| TK-QA-05-15 | PD2 | TS-05-15 Thao tác REST, phân trang, giới hạn đồng thời | TS-05-15; TC-05-058…152; FR-05-015, FR-05-032, FR-05-033, FR-05-040, FR-05-042; UI-05-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-05-015, TK-BE-05-032, TK-BE-05-033, TK-BE-05-040, TK-BE-05-042, TK-FE-05-10-2 | M | 21 |
| TK-QA-05-16 | PD2 | TS-05-16 Bộ điều hợp SOAP và WSDL | TS-05-16; TC-05-054…066; FR-05-020, FR-05-034; UI-05-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-05-020, TK-BE-05-034, TK-FE-05-10-2 | M | 21 |
| TK-QA-05-17 | PD2 | TS-05-17 Hàng đợi, thư điện tử, LDAP · phần PD2 | TS-05-17; TC-05-067…070; FR-05-035 | TK-QA-00-101, TK-QA-00-102, TK-BE-05-035 | M | 15 |
| TK-QA-05-17-2 | PD5 | TS-05-17 Hàng đợi, thư điện tử, LDAP · phần PD5 | TS-05-17; TC-05-067…070; FR-05-037, FR-05-039 | TK-BE-05-037, TK-BE-05-039, TK-QA-05-17 | M | 16 |
| TK-QA-05-18 | PD2 | TS-05-18 Bộ điều hợp tệp SFTP | TS-05-18; TC-05-071…073; FR-05-008, FR-05-036, FR-05-041 | TK-QA-00-101, TK-QA-00-102, TK-BE-05-008, TK-BE-05-036, TK-BE-05-041 | M | 15 |
| TK-QA-05-19 | PD2 | TS-05-19 Bộ điều hợp CSDL theo truy vấn khai báo | TS-05-19; TC-05-074…076; FR-05-038; UI-05-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-05-038, TK-FE-05-10-2 | M | 21 |
| TK-QA-05-20 | PD2 | TS-05-20 Chuyển đổi định dạng và chuẩn hóa | TS-05-20; TC-05-077…080; FR-05-032, FR-05-040, FR-05-041; UI-05-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-05-032, TK-BE-05-041, TK-FE-05-10-2 | M | 21 |
| TK-QA-05-21 | PD2 | TS-05-21 Kiểm thử, gửi duyệt, duyệt phiên bản bộ điều hợp | TS-05-21; TC-05-081…086; FR-05-032, FR-05-043, FR-05-044, FR-05-047; UI-05-09, UI-05-10, UI-05-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-05-032, TK-BE-05-043, TK-BE-05-044-2, TK-BE-05-047, TK-FE-05-09, TK-FE-05-10-2, TK-FE-05-17 | M | 21 |
| TK-QA-05-22 | PD2 | TS-05-22 Phiên bản và so sánh trên lưu lượng thật · phần PD2 | TS-05-22; TC-05-087…089; FR-05-047; UI-05-09, UI-05-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-05-047, TK-FE-05-09, TK-FE-05-10-2 | M | 21 |
| TK-QA-05-22-2 | PD5 | TS-05-22 Phiên bản và so sánh trên lưu lượng thật · phần PD5 | TS-05-22; TC-05-087…089; FR-05-045; UI-05-09, UI-05-10 | TK-BE-05-045, TK-QA-05-22 | M | 22 |
| TK-QA-05-23 | PD2 | TS-05-23 Sinh bộ điều hợp từ OpenAPI, WSDL | TS-05-23; TC-05-090…091; FR-05-046; UI-05-10, UI-05-11 | TK-QA-00-101, TK-QA-00-102, TK-BE-05-046, TK-FE-05-10-2, TK-FE-05-11 | M | 21 |
| TK-QA-05-24 | PD2 | TS-05-24 Kamelet sinh và đồng bộ catalog | TS-05-24; TC-05-084…153; FR-05-047, FR-05-059; UI-05-14 | TK-QA-00-101, TK-QA-00-102, TK-BE-05-047, TK-BE-05-059, TK-FE-05-14 | M | 20 |
| TK-QA-05-25 | PD2 | TS-05-25 Thiết lập và chạy CDC | TS-05-25; TC-05-095…154; FR-05-009, FR-05-010, FR-05-048, FR-05-049, FR-05-050, FR-05-052; UI-05-12 | TK-QA-00-101, TK-QA-00-102, TK-BE-05-009, TK-BE-05-010-2, TK-BE-05-050, TK-BE-05-052, TK-FE-05-12 | M | 20 |
| TK-QA-05-26 | PD2 | TS-05-26 Thay đổi lược đồ và chụp ảnh lại | TS-05-26; TC-05-101…104; FR-05-050, FR-05-051, FR-05-053; UI-05-12, UI-05-13 | TK-QA-00-101, TK-QA-00-102, TK-BE-05-050, TK-BE-05-053, TK-FE-05-12, TK-FE-05-13 | M | 20 |
| TK-QA-05-27 | PD2 | TS-05-27 Kamelet của tỉnh: soạn, kiểm tra tĩnh, duyệt | TS-05-27; TC-05-105…155; FR-05-054, FR-05-055, FR-05-056, FR-05-057; UI-05-14, UI-05-15, UI-05-16, UI-05-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-05-054, TK-BE-05-055, TK-BE-05-056, TK-BE-05-057, TK-FE-05-14, TK-FE-05-15, TK-FE-05-16, TK-FE-05-17 | M | 20 |
| TK-QA-05-28 | PD2 | TS-05-28 Ngừng khuyến nghị, thu hồi, đề xuất dùng chung · phần PD2 | TS-05-28; TC-05-110…112; FR-05-057, FR-05-058; UI-05-15 | TK-QA-00-101, TK-QA-00-102, TK-BE-05-057, TK-BE-05-058, TK-FE-05-15 | M | 20 |
| TK-QA-05-28-2 | PD5 | TS-05-28 Ngừng khuyến nghị, thu hồi, đề xuất dùng chung · phần PD5 | TS-05-28; TC-05-110…112; FR-05-060; UI-05-15 | TK-BE-05-060, TK-QA-05-28 | M | 21 |
| TK-QA-05-29 | PD2 | TS-05-29 Runtime phân giải kết nối và PH-04 xác minh tham chiếu | TS-05-29; TC-05-113…116; FR-05-002, FR-05-012, FR-05-014, FR-05-015 | TK-QA-00-101, TK-QA-00-102, TK-BE-05-002, TK-BE-05-012-2, TK-BE-05-014, TK-BE-05-015 | M | 15 |
| TK-QA-05-30 | PD2 | TS-05-30 Tham số phân hệ và báo cáo sử dụng | TS-05-30; TC-05-117…119; FR-05-061, FR-05-062 | TK-QA-00-101, TK-QA-00-102, TK-BE-05-061, TK-BE-05-062 | M | 13 |
| TK-QA-05-31 | PD2 | TS-05-31 Không lộ bí mật | TS-05-31; TC-05-120…122; FR-05-005, FR-05-010, FR-05-011, FR-05-012, FR-05-018, FR-05-033, FR-05-034; UI-05-03 | TK-QA-00-101, TK-QA-00-102, TK-BE-05-005-2, TK-BE-05-010-2, TK-BE-05-011, TK-BE-05-012-2, TK-BE-05-018, TK-BE-05-034, TK-FE-05-03 | M | 20 |
| TK-QA-05-32 | PD2 | TS-05-32 Cách ly tenant và RLS | TS-05-32; TC-05-123…126; FR-05-003, FR-05-011, FR-05-015, FR-05-027, FR-05-059 | TK-QA-00-101, TK-QA-00-102, TK-BE-05-003, TK-BE-05-011, TK-BE-05-015, TK-BE-05-027, TK-BE-05-059 | M | 14 |
| TK-QA-05-33 | PD2 | TS-05-33 Phân quyền và tách nhiệm | TS-05-33; TC-05-127…129; FR-05-007, FR-05-016, FR-05-026, FR-05-044, FR-05-057, FR-05-058 | TK-QA-00-101, TK-QA-00-102, TK-BE-05-007-2, TK-BE-05-016, TK-BE-05-026-2, TK-BE-05-044-2, TK-BE-05-057, TK-BE-05-058 | M | 15 |
| TK-QA-05-34 | PD2 | TS-05-34 Hiệu năng, tải và quy mô | TS-05-34; TC-05-130…139; FR-05-001, FR-05-002, FR-05-003, FR-05-004, FR-05-005, FR-05-006, FR-05-007, FR-05-008… | TK-QA-00-101, TK-QA-00-102, TK-BE-05-001, TK-BE-05-002, TK-BE-05-003, TK-BE-05-004, TK-BE-05-005-2, TK-BE-05-007-2, TK-BE-05-009, TK-BE-05-010-2, TK-BE-05-013, TK-BE-05-015, TK-BE-05-019, TK-BE-05-028, TK-BE-05-029, TK-BE-05-034, TK-BE-05-036, TK-BE-05-050, TK-BE-05-052 | M | 17 |
| TK-QA-05-35 | PD2 | TS-05-35 Chịu lỗi và phục hồi | TS-05-35; TC-05-140…142; FR-05-004, FR-05-007, FR-05-010, FR-05-012, FR-05-015, FR-05-021, FR-05-048, FR-05-050; UI-05-12 | TK-QA-00-101, TK-QA-00-102, TK-BE-05-004, TK-BE-05-007-2, TK-BE-05-010-2, TK-BE-05-012-2, TK-BE-05-015, TK-BE-05-021, TK-BE-05-050, TK-FE-05-12 | M | 20 |
| TK-QA-05-36 | PD2 | TS-05-36 Truy cập và giao diện | TS-05-36; TC-05-143…145; FR-05-014, FR-05-032; UI-05-01, UI-05-02, UI-05-03, UI-05-04, UI-05-05, UI-05-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-05-014, TK-BE-05-032, TK-FE-05-01, TK-FE-05-02, TK-FE-05-03, TK-FE-05-04, TK-FE-05-05, TK-FE-05-06, TK-FE-05-07, TK-FE-05-08, TK-FE-05-09, TK-FE-05-10-2, TK-FE-05-11, TK-FE-05-12, TK-FE-05-13, TK-FE-05-14, TK-FE-05-15, TK-FE-05-16, TK-FE-05-17 | M | 21 |
| TK-QA-05-99 | PD2 | Chuẩn bị UAT và hồi quy PH-05 | D05-02-PH05 (UAT); D05-01 RG-2 | TK-QA-05-01, TK-QA-05-02, TK-QA-05-03, TK-QA-05-04, TK-QA-05-05, TK-QA-05-06, TK-QA-05-07, TK-QA-05-08, TK-QA-05-09, TK-QA-05-10, TK-QA-05-11, TK-QA-05-12, TK-QA-05-13, TK-QA-05-14, TK-QA-05-15, TK-QA-05-16, TK-QA-05-17, TK-QA-05-18, TK-QA-05-19, TK-QA-05-20, TK-QA-05-21, TK-QA-05-22, TK-QA-05-23, TK-QA-05-24, TK-QA-05-25, TK-QA-05-26, TK-QA-05-27, TK-QA-05-28, TK-QA-05-29, TK-QA-05-30, TK-QA-05-31, TK-QA-05-32, TK-QA-05-33, TK-QA-05-34, TK-QA-05-35, TK-QA-05-36, TK-SEC-05-002 | S | 22 |
| TK-QA-05-98 | PD5 | Chuẩn bị UAT và hồi quy PH-05 (phần PD5) | D05-02-PH05 (UAT); D05-01 RG-2 | TK-QA-05-17-2, TK-QA-05-22-2, TK-QA-05-28-2, TK-SEC-05-003 | S | 23 |

: Task lane QA của PH-05

### 6.8. Vận hành, quan sát, tài liệu vận hành (OPS)

Lane OPS có 3 task ở PD2, PD5; cổng kiểm chính RG-4. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-OPS-05-001 | PD2 | Quan sát PH-05: metric, dashboard, cảnh báo | NFR-05; D03-09 | TK-BE-05-000, TK-OPS-00-101 | S | 10 |
| TK-OPS-05-002 | PD2 | Runbook và tham số vận hành PH-05 | D02-03-PH05 mục 8.2; D03-09 | TK-BE-05-001, TK-BE-05-002, TK-BE-05-003, TK-BE-05-005-2, TK-BE-05-007-2, TK-BE-05-010-2, TK-BE-05-011, TK-BE-05-012-2, TK-BE-05-013, TK-BE-05-014, TK-BE-05-015, TK-BE-05-016, TK-BE-05-017, TK-BE-05-018, TK-BE-05-019, TK-BE-05-021, TK-BE-05-022, TK-BE-05-025, TK-BE-05-026-2, TK-BE-05-027, TK-BE-05-028, TK-BE-05-029, TK-BE-05-030, TK-BE-05-031, TK-BE-05-032, TK-BE-05-034, TK-BE-05-035, TK-BE-05-036, TK-BE-05-038, TK-BE-05-041, TK-BE-05-042, TK-BE-05-043, TK-BE-05-044-2, TK-BE-05-046, TK-BE-05-047, TK-BE-05-050, TK-BE-05-052, TK-BE-05-053, TK-BE-05-054, TK-BE-05-055, TK-BE-05-056, TK-BE-05-057, TK-BE-05-058, TK-BE-05-059, TK-BE-05-061, TK-BE-05-062, TK-OPS-05-001 | S | 17 |
| TK-OPS-05-003 | PD5 | Runbook và tham số vận hành PH-05 (phần PD5) | D02-03-PH05 mục 8.2; D03-09 | TK-BE-05-037, TK-BE-05-039, TK-BE-05-045, TK-BE-05-060, TK-OPS-05-001 | S | 15 |

: Task lane OPS của PH-05

### 6.9. Di trú hệ cũ (MIG)

Lane MIG có 1 task ở PD3; cổng kiểm chính RG-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-MIG-05-001 | PD3 | Di trú dữ liệu hệ cũ sang PH-05: Bus endpoint và kết nối | D03-03-PH05 (ánh xạ hệ cũ); D00-03 (LGC) | TK-MIG-00-101, TK-DB-05-090 | M | 15 |

: Task lane MIG của PH-05

## 7. PH-06 · dh-data

Phân hệ có 145 task, phase chính PD5; theo lane: SPEC 5, DB 13, SEC 2, BE 63, FE 19, INT 5, QA 36, OPS 2.

### 7.1. Đặc tả máy đọc và hợp đồng (SPEC)

Lane SPEC có 5 task ở PD0, PD4; cổng kiểm chính G1, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SPEC-06-001 | PD0 | Gói đặc tả PH-06: goi.yaml, tóm tắt, AGENTS.md phân hệ | K-GOI-DAC-TA; D02-03-PH06; D03-02-PH06 | TK-SPEC-00-101, TK-SPEC-00-104 | S | 3 |
| TK-SPEC-06-002 | PD0 | Khóa hợp đồng PH-06: OpenAPI và AsyncAPI sạch lint | D03-04-PH06; 03-thiet-ke/api/ph06/ | TK-SPEC-06-001, TK-SPEC-00-105, TK-SPEC-00-102 | M | 4 |
| TK-SPEC-06-003 | PD4 | DDL PH-06 chạy được và changelog Liquibase | D03-03-PH06; 03-thiet-ke/csdl/ph06/ | TK-SPEC-06-001, TK-SPEC-00-102 | S | 4 |
| TK-SPEC-06-004 | PD4 | features.json và Gherkin chạy được PH-06 | D02-05 backlog/gherkin/us-06.feature; D05-02-PH06 | TK-SPEC-06-002, TK-SPEC-06-003 | M | 5 |
| TK-SPEC-06-005 | PD4 | Quyết định sẵn sàng PH-06 (san-sang.md) | Câu hỏi mở các tập PH06; datahub/spec/PH07/san-sang.md (mẫu) | TK-SPEC-06-004 | S | 6 |

: Task lane SPEC của PH-06

### 7.2. Cơ sở dữ liệu và lớp truy cập dữ liệu (DB)

Lane DB có 13 task ở PD5; cổng kiểm chính CI-2, CI-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-DB-06-001 | PD5 | Khung schema PH-06: vai, schema, hàm dùng chung, RLS phiên | D03-03-PH06 chương 1, 4 | TK-BE-06-000 | S | 10 |
| TK-DB-06-002 | PD5 | Bảng mdm_domain, domain_model, model_attribute, identifier_rule, mdm_source | D03-03-PH06 (bảng mdm_domain, domain_model, model_attribute…); tệp 06-0010-model.sql; phục vụ FR-06-001… | TK-DB-06-001 | M | 11 |
| TK-DB-06-003 | PD5 | Bảng source_priority_proposal, source_priority | D03-03-PH06 (bảng source_priority_proposal, source_priority); tệp 06-0010-model.sql; phục vụ FR-06-009… | TK-DB-06-002 | S | 12 |
| TK-DB-06-004 | PD5 | Bảng candidate_file, source_record_head, candidate_record | D03-03-PH06 (bảng candidate_file, source_record_head, candidate_record); tệp 06-0020-ingest.sql; phục vụ FR-06-010… | TK-DB-06-002 | S | 12 |
| TK-DB-06-005 | PD5 | Bảng evaluation_report, match_rule_set, match_rule, match_job, job_schedule | D03-03-PH06 (bảng evaluation_report, match_rule_set, match_rule…); tệp 06-0030-match.sql; phục vụ FR-06-018… | TK-DB-06-002 | M | 12 |
| TK-DB-06-006 | PD5 | Bảng match_staging, match_result, label_set, label_pair, steward_item | D03-03-PH06 (bảng match_staging, match_result, label_set…); tệp 06-0030-match.sql; phục vụ FR-06-008… | TK-DB-06-005 | M | 13 |
| TK-DB-06-007 | PD5 | Bảng golden_record, golden_attribute, golden_identifier, source_xref, golden_operation | D03-03-PH06 (bảng golden_record, golden_attribute, golden_identifier…); tệp 06-0050-golden.sql; phục vụ FR-06-016… | TK-DB-06-002 | M | 12 |
| TK-DB-06-008 | PD5 | Bảng golden_history, attribute_lineage, survivorship_rule_set, survivorship_rule | D03-03-PH06 (bảng golden_history, attribute_lineage, survivorship_rule_set…); tệp 06-0050-golden.sql; phục vụ FR-06-033… | TK-DB-06-007 | M | 13 |
| TK-DB-06-009 | PD5 | Bảng update_subscription, export_request, national_sync_state, national_sync_run, national_discrepancy | D03-03-PH06 (bảng update_subscription, export_request, national_sync_state…); tệp 06-0060-serve.sql; phục vụ FR-06-049… | TK-DB-06-007 | M | 13 |
| TK-DB-06-010 | PD5 | Bảng source_correction | D03-03-PH06 (bảng source_correction); tệp 06-0060-serve.sql; phục vụ FR-06-036… | TK-DB-06-007 | S | 13 |
| TK-DB-06-011 | PD5 | Bảng subject_request, access_log, processing_log, retention_policy, tenant_setting | D03-03-PH06 (bảng subject_request, access_log, processing_log…); tệp 06-0070-ops.sql; phục vụ FR-06-015… | TK-DB-06-001 | M | 11 |
| TK-DB-06-012 | PD5 | Bảng outbox_event, inbox_event, shedlock | D03-03-PH06 (bảng outbox_event, inbox_event, shedlock); tệp 06-0080-messaging.sql; phục vụ FR-06-008… | TK-DB-06-001 | S | 11 |
| TK-DB-06-090 | PD5 | Dữ liệu khởi tạo, quyền vai CSDL, kiểm cách ly toàn schema PH-06 | D03-03-PH06 chương 4, 5; 03-thiet-ke/csdl/ph06/test | TK-DB-06-003, TK-DB-06-004, TK-DB-06-006, TK-DB-06-008, TK-DB-06-009, TK-DB-06-010, TK-DB-06-011, TK-DB-06-012 | S | 14 |

: Task lane DB của PH-06

### 7.3. Bảo mật và phân quyền (SEC)

Lane SEC có 2 task ở PD5; cổng kiểm chính CI-2, CI-7, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SEC-06-001 | PD5 | Chính sách quyền PH-06: vai trò Keycloak, Rego PERM-06-* | D02-08 (PH-06); D03-07 | TK-SEC-00-105, TK-SPEC-06-002 | S | 5 |
| TK-SEC-06-002 | PD5 | Kiểm thử bảo mật PH-06 | D05-01; D05-02-PH06 (ca bảo mật); D03-07 | TK-BE-06-001, TK-BE-06-005, TK-BE-06-007, TK-BE-06-008, TK-BE-06-010, TK-BE-06-011, TK-BE-06-012, TK-BE-06-013, TK-BE-06-015, TK-BE-06-017, TK-BE-06-018, TK-BE-06-019, TK-BE-06-023, TK-BE-06-024, TK-BE-06-025, TK-BE-06-026, TK-BE-06-027, TK-BE-06-028, TK-BE-06-030-2, TK-BE-06-032, TK-BE-06-035, TK-BE-06-041, TK-BE-06-043, TK-BE-06-045, TK-BE-06-046, TK-BE-06-048, TK-BE-06-049, TK-BE-06-050, TK-BE-06-051, TK-BE-06-052, TK-BE-06-053-2, TK-BE-06-054, TK-BE-06-055, TK-BE-06-056, TK-BE-06-057, TK-BE-06-058, TK-BE-06-059, TK-BE-06-060, TK-FE-06-01, TK-FE-06-02, TK-FE-06-03, TK-FE-06-04, TK-FE-06-05, TK-FE-06-06, TK-FE-06-07, TK-FE-06-08, TK-FE-06-09, TK-FE-06-10, TK-FE-06-11, TK-FE-06-12, TK-FE-06-13, TK-FE-06-14, TK-FE-06-15, TK-FE-06-16, TK-FE-06-17, TK-FE-06-18 | M | 20 |

: Task lane SEC của PH-06

### 7.4. Backend và API (BE)

Lane BE có 63 task ở PD5; cổng kiểm chính CI-1…CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-BE-06-000 | PD5 | Khung mô-đun PH-06 trong dh-data | D03-02-PH06; D04-01 §3.2 | TK-BE-00-124, TK-SPEC-06-005, TK-BE-00-001, TK-BE-00-002, TK-BE-00-003, TK-BE-00-004, TK-BE-00-005, TK-BE-00-010, TK-BE-00-011, TK-BE-00-012, TK-BE-00-020, TK-BE-00-021, TK-BE-00-022, TK-BE-00-023, TK-BE-00-024, TK-BE-00-030, TK-BE-00-031, TK-BE-00-032, TK-BE-00-033, TK-BE-00-034, TK-BE-00-040, TK-BE-00-041, TK-BE-00-042, TK-BE-00-043, TK-BE-00-050, TK-BE-00-051, TK-BE-00-052, TK-BE-00-053, TK-BE-00-054, TK-BE-00-060, TK-BE-00-061, TK-BE-00-062, TK-BE-00-070, TK-BE-00-071, TK-BE-00-072, TK-BE-00-080, TK-BE-00-081, TK-BE-00-082, TK-BE-00-090, TK-BE-00-091, TK-BE-00-092, TK-BE-00-093 | S | 9 |
| TK-BE-06-001 | PD5 | FR-06-001 Liệt kê và xem domain dữ liệu chủ | FR-06-001; US-06-001; EP-06-A; API-06-001, API-06-002 | TK-SEC-06-001, TK-DB-06-002 | S | 12 |
| TK-BE-06-002 | PD5 | FR-06-002 Soạn mô hình domain với thuộc tính có kiểu | FR-06-002; US-06-002; EP-06-A; API-06-003, API-06-005, API-06-006 | TK-SEC-06-001, TK-DB-06-002 | M | 12 |
| TK-BE-06-003 | PD5 | FR-06-003 Khai báo khóa định danh và quy tắc kiểm tra | FR-06-003; US-06-003; EP-06-A; API-06-006, API-06-013 | TK-SEC-06-001, TK-DB-06-002 | M | 12 |
| TK-BE-06-004 | PD5 | FR-06-004 Gán phân loại dữ liệu cho thuộc tính theo PH-09 | FR-06-004; US-06-004; EP-06-A; API-06-006 | TK-SEC-06-001, TK-DB-06-002, TK-SPEC-09-002 | M | 12 |
| TK-BE-06-005 | PD5 | FR-06-005 Quản lý phiên bản mô hình và kiểm tra tương thích | FR-06-005; US-06-005; EP-06-A; API-06-004, API-06-005, API-06-007 | TK-SEC-06-001, TK-DB-06-002 | S | 12 |
| TK-BE-06-006 | PD5 | FR-06-006 Gửi duyệt, kích hoạt, tạm ngừng và ngừng domain | FR-06-006; US-06-006; EP-06-A; API-06-008, API-06-009, API-06-010, API-06-011, API-06-097, API-06-098; EVT-06-10 | TK-BE-06-002, TK-BE-06-003, TK-BE-06-004 | L | 13 |
| TK-BE-06-007 | PD5 | FR-06-007 Nạp gói domain nền CITIZEN, ORGANIZATION, ADDRESS | FR-06-007; US-06-007; EP-06-A; API-06-012; EVT-06-10 | TK-SEC-06-001, TK-DB-06-002, TK-SPEC-07-002 | M | 12 |
| TK-BE-06-008 | PD5 | FR-06-008 Đăng ký nguồn dữ liệu chủ gắn HTTT | FR-06-008; US-06-008; EP-06-B; API-06-014, API-06-015, API-06-016, API-06-017, API-06-099, API-06-100 | TK-SEC-06-001, TK-DB-06-006, TK-DB-06-012, TK-SPEC-10-002 | M | 14 |
| TK-BE-06-009 | PD5 | FR-06-009 Khai báo mức tin cậy và thứ tự ưu tiên nguồn có phê duyệt | FR-06-009; US-06-009; EP-06-B; API-06-018, API-06-019, API-06-020, API-06-101; EVT-06-02 | TK-SEC-06-001, TK-DB-06-003, TK-INT-00-101 | L | 13 |
| TK-BE-06-010 | PD5 | FR-06-010 Nạp bản ghi ứng viên qua API | FR-06-010; US-06-010; EP-06-B; API-06-021; EVT-06-07, EVT-06-08 | TK-SEC-06-001, TK-DB-06-004, TK-SPEC-08-002 | L | 13 |
| TK-BE-06-011 | PD5 | FR-06-011 Nạp bản ghi ứng viên qua luồng PH-04 | FR-06-011; US-06-011; EP-06-B; API-06-022; EVT-06-07 | TK-SEC-06-001, TK-DB-06-004, TK-INT-00-106, TK-INT-00-107 | L | 13 |
| TK-BE-06-012 | PD5 | FR-06-012 Nạp bản ghi ứng viên qua sự kiện PH-10 | FR-06-012; US-06-012; EP-06-B; API-06-016; EVT-06-07 | TK-SEC-06-001, TK-DB-06-004, TK-DB-06-012, TK-SPEC-10-002 | M | 13 |
| TK-BE-06-013 | PD5 | FR-06-013 Nạp tệp lô có xem trước | FR-06-013; US-06-013; EP-06-B; API-06-023, API-06-024, API-06-025; EVT-06-07, EVT-06-09 | TK-SEC-06-001, TK-DB-06-004 | M | 13 |
| TK-BE-06-014 | PD5 | FR-06-014 Chuẩn hóa họ tên, ngày, số định danh | FR-06-014; US-06-014; EP-06-B; API-06-027, API-06-029 | TK-SEC-06-001, TK-DB-06-004 | M | 13 |
| TK-BE-06-015 | PD5 | FR-06-015 Chuẩn hóa địa chỉ theo ĐVHC của PH-07 | FR-06-015; US-06-015; EP-06-B; API-06-029 | TK-DB-06-011, TK-BE-06-014, TK-SPEC-07-002 | S | 14 |
| TK-BE-06-016 | PD5 | FR-06-016 Chống trùng, thứ tự phiên bản nguồn và xóa từ nguồn | FR-06-016; US-06-016; EP-06-B; API-06-021, API-06-022; EVT-06-14 | TK-SEC-06-001, TK-DB-06-004, TK-DB-06-007 | M | 13 |
| TK-BE-06-017 | PD5 | FR-06-017 Xem bản ghi ứng viên và xử lý ứng viên lỗi | FR-06-017; US-06-017; EP-06-B; API-06-026, API-06-027, API-06-028, API-06-102 | TK-SEC-06-001, TK-DB-06-004 | S | 13 |
| TK-BE-06-018 | PD5 | FR-06-018 Quản lý bộ quy tắc đối sánh có phiên bản | FR-06-018; US-06-018; EP-06-C; API-06-030, API-06-031, API-06-032, API-06-035, API-06-103, API-06-104; EVT-06-11 | TK-SEC-06-001, TK-DB-06-005 | L | 13 |
| TK-BE-06-019 | PD5 | FR-06-019 Cấu hình khóa gom nhóm và theo dõi hiệu quả | FR-06-019; US-06-019; EP-06-C; API-06-032, API-06-036 | TK-SEC-06-001, TK-DB-06-005 | S | 13 |
| TK-BE-06-020 | PD5 | FR-06-020 Đối sánh xác định theo khóa định danh | FR-06-020; US-06-020; EP-06-C; API-06-071 | TK-DB-06-006, TK-DB-06-007, TK-BE-06-047 | S | 14 |
| TK-BE-06-021 | PD5 | FR-06-021 Đối sánh xác suất trực tuyến | FR-06-021; US-06-021; EP-06-C; API-06-071 | TK-BE-06-020 | S | 15 |
| TK-BE-06-022 | PD5 | FR-06-022 Chạy job đối sánh theo lô bằng Splink | FR-06-022; US-06-022; EP-06-C; API-06-041, API-06-042, API-06-043, API-06-044, API-06-105, API-06-106; EVT-06-09, EVT-06-03 | TK-SEC-06-001, TK-DB-06-006 | L | 14 |
| TK-BE-06-023 | PD5 | FR-06-023 Cấu hình ngưỡng tự hợp nhất, xem xét, khác biệt | FR-06-023; US-06-023; EP-06-C; API-06-032 | TK-SEC-06-001, TK-DB-06-006 | S | 14 |
| TK-BE-06-024 | PD5 | FR-06-024 Chạy thử bộ quy tắc trên mẫu | FR-06-024; US-06-024; EP-06-C; API-06-033; EVT-06-09 | TK-SEC-06-001, TK-DB-06-001 | M | 11 |
| TK-BE-06-025 | PD5 | FR-06-025 Quản lý tập nhãn kiểm chứng | FR-06-025; US-06-025; EP-06-C; API-06-037, API-06-038, API-06-039, API-06-123 | TK-SEC-06-001, TK-DB-06-006 | S | 14 |
| TK-BE-06-026 | PD5 | FR-06-026 Đo precision, recall và chặn kích hoạt quy tắc kém | FR-06-026; US-06-026; EP-06-C; API-06-034, API-06-040; EVT-06-09 | TK-SEC-06-001, TK-DB-06-005 | M | 13 |
| TK-BE-06-027 | PD5 | FR-06-027 Tạo mục hàng đợi và tính mức ưu tiên | FR-06-027; US-06-027; EP-06-D; API-06-126; EVT-06-08 | TK-DB-06-006, TK-BE-06-033, TK-BE-06-016, TK-SPEC-08-002 | M | 15 |
| TK-BE-06-028 | PD5 | FR-06-028 Liệt kê, nhận việc và phân công mục hàng đợi | FR-06-028; US-06-028; EP-06-D; API-06-045, API-06-047, API-06-107, API-06-108, API-06-124 | TK-SEC-06-001, TK-DB-06-006 | S | 14 |
| TK-BE-06-029 | PD5 | FR-06-029 So sánh cạnh nhau hai bản ghi | FR-06-029; US-06-029; EP-06-D; API-06-046 | TK-SEC-06-001, TK-DB-06-006 | S | 14 |
| TK-BE-06-030 | PD5 | FR-06-030 Quyết định khớp, không khớp, hoãn · phần 1 luồng chính | FR-06-030; US-06-030; EP-06-D; API-06-048, API-06-121; EVT-06-01, EVT-06-02, EVT-06-03 | TK-BE-06-029 | L | 15 |
| TK-BE-06-030-2 | PD5 | FR-06-030 Quyết định khớp, không khớp, hoãn · phần 2 nhánh và ngoại lệ | FR-06-030; US-06-030; EP-06-D; API-06-048, API-06-121; EVT-06-01, EVT-06-02, EVT-06-03 | TK-BE-06-030 | M | 16 |
| TK-BE-06-031 | PD5 | FR-06-031 Duyệt bốn mắt hợp nhất rủi ro cao | FR-06-031; US-06-031; EP-06-D; API-06-049, API-06-061, API-06-109, API-06-112; EVT-06-03, EVT-06-04 | TK-DB-06-006, TK-BE-06-037, TK-BE-06-038, TK-BE-06-039 | M | 14 |
| TK-BE-06-032 | PD5 | FR-06-032 Theo dõi SLA, nâng ưu tiên và cảnh báo quá tải | FR-06-032; US-06-032; EP-06-D; API-06-050 | TK-SEC-06-001, TK-DB-06-006 | S | 14 |
| TK-BE-06-033 | PD5 | FR-06-033 Cấu hình quy tắc sống sót thuộc tính | FR-06-033; US-06-033; EP-06-E; API-06-051, API-06-052, API-06-053, API-06-110, API-06-111 | TK-DB-06-008, TK-BE-06-009 | L | 14 |
| TK-BE-06-034 | PD5 | FR-06-034 Tạo và cập nhật bản ghi vàng tự động | FR-06-034; US-06-034; EP-06-E; EVT-06-01, EVT-06-02 | TK-BE-06-021, TK-BE-06-022, TK-BE-06-030, TK-BE-06-031, TK-BE-06-053 | M | 16 |
| TK-BE-06-035 | PD5 | FR-06-035 Xem chi tiết bản ghi vàng | FR-06-035; US-06-035; EP-06-E; API-06-056, API-06-122 | TK-SEC-06-001, TK-DB-06-007 | S | 13 |
| TK-BE-06-036 | PD5 | FR-06-036 Sửa tay thuộc tính có lý do | FR-06-036; US-06-036; EP-06-E; API-06-057; EVT-06-02, EVT-06-15 | TK-SEC-06-001, TK-DB-06-010, TK-INT-00-101 | L | 14 |
| TK-BE-06-037 | PD5 | FR-06-037 Hợp nhất bản ghi vàng thủ công | FR-06-037; US-06-037; EP-06-E; API-06-058, API-06-061, API-06-112; EVT-06-03 | TK-SEC-06-001, TK-DB-06-007 | L | 13 |
| TK-BE-06-038 | PD5 | FR-06-038 Tách bản ghi vàng | FR-06-038; US-06-038; EP-06-E; API-06-059, API-06-061, API-06-112; EVT-06-04, EVT-06-01 | TK-SEC-06-001, TK-DB-06-007 | M | 13 |
| TK-BE-06-039 | PD5 | FR-06-039 Hoàn tác thao tác trên bản ghi vàng | FR-06-039; US-06-039; EP-06-E; API-06-060, API-06-061, API-06-112, API-06-122; EVT-06-02, EVT-06-03, EVT-06-04 | TK-SEC-06-001, TK-DB-06-007 | M | 13 |
| TK-BE-06-040 | PD5 | FR-06-040 Ngừng và khôi phục bản ghi vàng | FR-06-040; US-06-040; EP-06-E; API-06-062, API-06-113; EVT-06-05, EVT-06-06 | TK-SEC-06-001, TK-DB-06-007 | S | 13 |
| TK-BE-06-041 | PD5 | FR-06-041 Xem lịch sử phiên bản và so sánh hai phiên bản | FR-06-041; US-06-041; EP-06-E; API-06-063, API-06-064 | TK-SEC-06-001, TK-DB-06-007 | S | 13 |
| TK-BE-06-042 | PD5 | FR-06-042 Xem trước tác động và áp lại sống sót hàng loạt | FR-06-042; US-06-042; EP-06-E; API-06-054, API-06-055; EVT-06-02, EVT-06-09 | TK-BE-06-006, TK-BE-06-033 | S | 15 |
| TK-BE-06-043 | PD5 | FR-06-043 Truy xuất nguồn gốc từng thuộc tính | FR-06-043; US-06-043; EP-06-F; API-06-065 | TK-SEC-06-001, TK-DB-06-008 | S | 14 |
| TK-BE-06-044 | PD5 | FR-06-044 Xem và gỡ liên kết chéo nguồn | FR-06-044; US-06-044; EP-06-F; API-06-066, API-06-067; EVT-06-14, EVT-06-02 | TK-SEC-06-001, TK-DB-06-007 | M | 13 |
| TK-BE-06-045 | PD5 | FR-06-045 Tra ID nguồn và ID vàng | FR-06-045; US-06-045; EP-06-F; API-06-068, API-06-069 | TK-SEC-06-001, TK-DB-06-007 | S | 13 |
| TK-BE-06-046 | PD5 | FR-06-046 Tra cứu bản ghi vàng theo ID hoặc khóa định danh | FR-06-046; US-06-046; EP-06-G; API-06-056, API-06-070 | TK-SEC-06-001, TK-DB-06-007 | M | 13 |
| TK-BE-06-047 | PD5 | FR-06-047 Giải quyết bản ghi trực tuyến (resolve) | FR-06-047; US-06-047; EP-06-G; API-06-071; EVT-06-08 | TK-SEC-06-001, TK-DB-06-001 | L | 11 |
| TK-BE-06-048 | PD5 | FR-06-048 Tìm kiếm bản ghi vàng theo thuộc tính | FR-06-048; US-06-048; EP-06-G; API-06-072 | TK-SEC-06-001, TK-DB-06-001 | M | 11 |
| TK-BE-06-049 | PD5 | FR-06-049 Xuất dữ liệu chủ có kiểm soát | FR-06-049; US-06-049; EP-06-G; API-06-073, API-06-074, API-06-075, API-06-076, API-06-114 | TK-SEC-06-001, TK-DB-06-009 | M | 14 |
| TK-BE-06-050 | PD5 | FR-06-050 Phát sự kiện thay đổi bản ghi vàng | FR-06-050; US-06-050; EP-06-G; EVT-06-01, EVT-06-02, EVT-06-03, EVT-06-04, EVT-06-05, EVT-06-06, EVT-06-14 | TK-BE-06-034, TK-BE-06-036, TK-BE-06-040, TK-BE-06-042, TK-BE-06-044, TK-SPEC-10-002 | S | 17 |
| TK-BE-06-051 | PD5 | FR-06-051 Đăng ký nhận cập nhật cho HTTT | FR-06-051; US-06-051; EP-06-G; API-06-077, API-06-078, API-06-079, API-06-115, API-06-116, API-06-117 | TK-SEC-06-001, TK-DB-06-009, TK-SPEC-10-002 | S | 14 |
| TK-BE-06-052 | PD5 | FR-06-052 Che dữ liệu theo phân loại và mục đích PH-09 | FR-06-052; US-06-052; EP-06-G | TK-BE-06-004 | M | 13 |
| TK-BE-06-053 | PD5 | FR-06-053 Đồng bộ với CSDL tổng hợp quốc gia qua PH-14 · phần 1 luồng chính | FR-06-053; US-06-053; EP-06-G; API-06-022, API-06-080, API-06-081, API-06-082, API-06-118; EVT-06-02, EVT-06-12, EVT-06-13 | TK-SEC-06-001, TK-DB-06-009, TK-DB-06-012, TK-INT-00-101 | L | 14 |
| TK-BE-06-053-2 | PD5 | FR-06-053 Đồng bộ với CSDL tổng hợp quốc gia qua PH-14 · phần 2 nhánh và ngoại lệ | FR-06-053; US-06-053; EP-06-G; API-06-022, API-06-080, API-06-081, API-06-082, API-06-118; EVT-06-02, EVT-06-12, EVT-06-13 | TK-BE-06-053 | M | 15 |
| TK-BE-06-054 | PD5 | FR-06-054 Xử lý danh sách lệch đồng bộ quốc gia | FR-06-054; US-06-054; EP-06-G; API-06-082, API-06-083, API-06-084, API-06-118; EVT-06-02 | TK-SEC-06-001, TK-DB-06-009, TK-DB-06-010, TK-INT-00-101 | M | 14 |
| TK-BE-06-055 | PD5 | FR-06-055 Dashboard chỉ số dữ liệu chủ | FR-06-055; US-06-055; EP-06-H; API-06-085 | TK-SEC-06-001, TK-DB-06-001 | S | 11 |
| TK-BE-06-056 | PD5 | FR-06-056 Lịch job, chạy lại và hủy job | FR-06-056; US-06-056; EP-06-H; API-06-041, API-06-044, API-06-086, API-06-087, API-06-105, API-06-106; EVT-06-09 | TK-SEC-06-001, TK-DB-06-005 | M | 13 |
| TK-BE-06-057 | PD5 | FR-06-057 Nhật ký xử lý và nhật ký truy cập | FR-06-057; US-06-057; EP-06-H; API-06-088, API-06-089 | TK-SEC-06-001, TK-DB-06-011 | S | 12 |
| TK-BE-06-058 | PD5 | FR-06-058 Tiếp nhận và xử lý yêu cầu của chủ thể dữ liệu | FR-06-058; US-06-058; EP-06-H; API-06-090, API-06-091, API-06-092, API-06-119, API-06-120, API-06-125; EVT-06-15 | TK-SEC-06-001, TK-DB-06-010, TK-DB-06-011, TK-SPEC-09-002 | L | 14 |
| TK-BE-06-059 | PD5 | FR-06-059 Chính sách lưu giữ và dọn dữ liệu | FR-06-059; US-06-059; EP-06-H; API-06-093, API-06-094; EVT-06-09 | TK-SEC-06-001, TK-DB-06-011 | M | 12 |
| TK-BE-06-060 | PD5 | FR-06-060 Tham số phân hệ theo tenant | FR-06-060; US-06-060; EP-06-H; API-06-095, API-06-096 | TK-SEC-06-001, TK-DB-06-011 | S | 12 |

: Task lane BE của PH-06

### 7.5. Giao diện màn hình (FE)

Lane FE có 19 task ở PD5; cổng kiểm chính CI-4, CI-6, CI-9. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-FE-06-00 | PD5 | Khung tính năng PH-06 trên dh-console | D03-06-PH06 (danh sách màn); D03-06-00 §2.3 | TK-SPEC-06-002, TK-FE-00-001, TK-FE-00-002, TK-FE-00-003, TK-FE-00-004, TK-FE-00-005, TK-FE-00-011, TK-FE-00-020, TK-FE-00-021, TK-FE-00-022, TK-FE-00-023, TK-FE-00-024, TK-FE-00-030, TK-FE-00-031, TK-FE-00-032, TK-FE-00-033, TK-FE-00-034, TK-FE-00-040, TK-FE-00-043, TK-FE-00-050, TK-FE-00-051, TK-FE-00-052, TK-FE-00-053, TK-FE-00-054, TK-FE-00-060, TK-FE-00-061, TK-FE-00-062, TK-FE-00-070, TK-FE-00-071, TK-FE-00-072, TK-FE-00-080, TK-FE-00-081, TK-FE-00-082, TK-FE-00-090 | S | 18 |
| TK-FE-06-01 | PD5 | UI-06-01 Tổng quan dữ liệu chủ | UI-06-01; FR-06-019, FR-06-032, FR-06-055 | TK-FE-06-00, TK-SPEC-06-005, TK-DS-00-406 | S | 19 |
| TK-FE-06-02 | PD5 | UI-06-02 Tìm kiếm bản ghi vàng | UI-06-02; FR-06-045, FR-06-046, FR-06-048 | TK-FE-06-00, TK-SPEC-06-005, TK-DS-00-239 | S | 19 |
| TK-FE-06-03 | PD5 | UI-06-03 Chi tiết bản ghi vàng | UI-06-03; FR-06-035, FR-06-036, FR-06-039, FR-06-040, FR-06-041, FR-06-043, FR-06-044, FR-06-046 | TK-FE-06-00, TK-SPEC-06-005, TK-DS-00-369 | M | 19 |
| TK-FE-06-04 | PD5 | UI-06-04 Hàng đợi người quản lý dữ liệu | UI-06-04; FR-06-027, FR-06-028, FR-06-032 | TK-FE-06-00, TK-SPEC-06-005, TK-DS-00-360 | S | 19 |
| TK-FE-06-05 | PD5 | UI-06-05 So sánh và quyết định | UI-06-05; FR-06-029, FR-06-030, FR-06-031 | TK-FE-06-00, TK-SPEC-06-005, TK-DS-00-372, TK-DS-00-368, TK-DS-00-243, TK-DS-00-380 | M | 19 |
| TK-FE-06-06 | PD5 | UI-06-06 Hợp nhất, tách thủ công | UI-06-06; FR-06-036, FR-06-037, FR-06-038, FR-06-039 | TK-FE-06-00, TK-SPEC-06-005, TK-DS-00-375 | S | 19 |
| TK-FE-06-07 | PD5 | UI-06-07 Mô hình domain | UI-06-07; FR-06-001, FR-06-002, FR-06-003, FR-06-004, FR-06-005, FR-06-006, FR-06-007, FR-06-014, FR-06-015 | TK-FE-06-00, TK-SPEC-06-005, TK-DS-00-408, TK-DS-00-363, TK-DS-00-369 | S | 19 |
| TK-FE-06-08 | PD5 | UI-06-08 Nguồn và ưu tiên nguồn | UI-06-08; FR-06-008, FR-06-009, FR-06-012 | TK-FE-06-00, TK-SPEC-06-005, TK-DS-00-239 | S | 19 |
| TK-FE-06-09 | PD5 | UI-06-09 Quy tắc đối sánh | UI-06-09; FR-06-018, FR-06-019, FR-06-023, FR-06-024, FR-06-026 | TK-FE-06-00, TK-SPEC-06-005, TK-DS-00-363, TK-DS-00-240 | S | 19 |
| TK-FE-06-10 | PD5 | UI-06-10 Quy tắc sống sót | UI-06-10; FR-06-033, FR-06-042 | TK-FE-06-00, TK-SPEC-06-005, TK-DS-00-363 | S | 19 |
| TK-FE-06-11 | PD5 | UI-06-11 Ứng viên và nạp tệp | UI-06-11; FR-06-013, FR-06-014, FR-06-015, FR-06-017 | TK-FE-06-00, TK-SPEC-06-005 | S | 19 |
| TK-FE-06-12 | PD5 | UI-06-12 Job và lịch | UI-06-12; FR-06-022, FR-06-056, FR-06-059 | TK-FE-06-00, TK-SPEC-06-005 | S | 19 |
| TK-FE-06-13 | PD5 | UI-06-13 Độ chính xác và tập nhãn | UI-06-13; FR-06-025, FR-06-026 | TK-FE-06-00, TK-SPEC-06-005, TK-DS-00-406, TK-DS-00-372 | S | 19 |
| TK-FE-06-14 | PD5 | UI-06-14 Đồng bộ quốc gia | UI-06-14; FR-06-053, FR-06-054 | TK-FE-06-00, TK-SPEC-06-005 | S | 19 |
| TK-FE-06-15 | PD5 | UI-06-15 Xuất và đăng ký nhận cập nhật | UI-06-15; FR-06-049, FR-06-051 | TK-FE-06-00, TK-SPEC-06-005 | S | 19 |
| TK-FE-06-16 | PD5 | UI-06-16 Yêu cầu của chủ thể dữ liệu | UI-06-16; FR-06-058 | TK-FE-06-00, TK-SPEC-06-005 | S | 19 |
| TK-FE-06-17 | PD5 | UI-06-17 Cài đặt và lưu giữ | UI-06-17; FR-06-059, FR-06-060 | TK-FE-06-00, TK-SPEC-06-005, TK-DS-00-364 | S | 19 |
| TK-FE-06-18 | PD5 | UI-06-18 Nhật ký | UI-06-18; FR-06-057 | TK-FE-06-00, TK-SPEC-06-005 | S | 19 |

: Task lane FE của PH-06

### 7.6. Tích hợp giữa phân hệ và hệ ngoài (INT)

Lane INT có 5 task ở PD5, PD8; cổng kiểm chính CI-3, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-INT-06-001 | PD5 | Tích hợp PH-06 với PH-07: FR-06-007, FR-06-015 | FR-06-007; FR-06-015; tham chiếu FR-07-026, FR-07-042, FR-07-046, FR-07-049 | TK-BE-06-007, TK-BE-07-049, TK-BE-06-015, TK-BE-07-042, TK-BE-07-046, TK-BE-07-026 | M | 15 |
| TK-INT-06-002 | PD5 | Tích hợp PH-06 với PH-08: FR-06-010, FR-06-027 | FR-06-010; FR-06-027; tham chiếu API-08-068, FR-08-046 | TK-BE-06-010, TK-BE-08-032, TK-BE-08-033, TK-BE-08-035, TK-BE-06-027, TK-BE-08-046 | M | 16 |
| TK-INT-06-003 | PD5 | Tích hợp PH-06 với PH-09: FR-06-004, FR-06-052, FR-06-058 | FR-06-004; FR-06-052; FR-06-058; tham chiếu FR-09-004, FR-09-027, FR-09-028, FR-09-045, FR-09-051 | TK-BE-09-004, TK-BE-06-052, TK-BE-09-028, TK-BE-09-027, TK-BE-06-058, TK-BE-09-051, TK-BE-09-045 | M | 15 |
| TK-INT-06-004 | PD5 | Tích hợp PH-06 với PH-10: FR-06-008, FR-06-012, FR-06-050 | FR-06-008; FR-06-012; FR-06-050; tham chiếu FR-10-035, FR-10-045, FR-10-049, FR-10-067 | TK-BE-06-008, TK-BE-10-035, TK-BE-06-012, TK-BE-10-045, TK-BE-10-049, TK-BE-06-050, TK-BE-10-067 | M | 18 |
| TK-INT-06-005 | PD8 | Tích hợp PH-06 với PH-10: FR-06-051 | FR-06-051; tham chiếu FR-10-035, FR-10-048 | TK-BE-06-051, TK-BE-10-035, TK-BE-10-048 | M | 15 |

: Task lane INT của PH-06

### 7.7. Kiểm thử và đánh giá (QA)

Lane QA có 36 task ở PD5; cổng kiểm chính CI-9, RG-2, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-QA-06-01 | PD5 | TS-06-01 Gói domain nền và xem domain | TS-06-01; TC-06-001…003; FR-06-001, FR-06-007; UI-06-07 | TK-QA-00-101, TK-QA-00-102, TK-BE-06-001, TK-BE-06-007, TK-FE-06-07 | M | 20 |
| TK-QA-06-02 | PD5 | TS-06-02 Soạn mô hình domain, khóa định danh và phân loại | TS-06-02; TC-06-004…011; FR-06-002, FR-06-003, FR-06-004, FR-06-005, FR-06-006, FR-06-010; UI-06-07 | TK-QA-00-101, TK-QA-00-102, TK-BE-06-005, TK-BE-06-006, TK-BE-06-010, TK-FE-06-07 | M | 20 |
| TK-QA-06-03 | PD5 | TS-06-03 Gửi duyệt, kích hoạt, tạm ngừng và ngừng domain | TS-06-03; TC-06-012…014; FR-06-006; UI-06-07 | TK-QA-00-101, TK-QA-00-102, TK-BE-06-006, TK-FE-06-07 | M | 20 |
| TK-QA-06-04 | PD5 | TS-06-04 Nguồn và ưu tiên nguồn | TS-06-04; TC-06-015…019; FR-06-008, FR-06-009; UI-06-08 | TK-QA-00-101, TK-QA-00-102, TK-BE-06-008, TK-BE-06-009, TK-FE-06-08 | M | 20 |
| TK-QA-06-05 | PD5 | TS-06-05 Nạp ứng viên qua API, luồng PH-04 và sự kiện PH-10 | TS-06-05; TC-06-020…024; FR-06-004, FR-06-010, FR-06-011, FR-06-012, FR-06-016 | TK-QA-00-101, TK-QA-00-102, TK-BE-06-004, TK-BE-06-010, TK-BE-06-011, TK-BE-06-012, TK-BE-06-016 | M | 14 |
| TK-QA-06-06 | PD5 | TS-06-06 Nạp tệp lô có xem trước | TS-06-06; TC-06-025…026; FR-06-013; UI-06-11 | TK-QA-00-101, TK-QA-00-102, TK-BE-06-013, TK-FE-06-11 | M | 20 |
| TK-QA-06-07 | PD5 | TS-06-07 Chuẩn hóa ứng viên và xử lý ứng viên lỗi | TS-06-07; TC-06-027…032; FR-06-014, FR-06-015, FR-06-016, FR-06-017; UI-06-11 | TK-QA-00-101, TK-QA-00-102, TK-BE-06-015, TK-BE-06-016, TK-BE-06-017, TK-FE-06-11 | M | 20 |
| TK-QA-06-08 | PD5 | TS-06-08 Bộ quy tắc đối sánh, khóa gom nhóm và ngưỡng | TS-06-08; TC-06-033…036; FR-06-006, FR-06-018, FR-06-019, FR-06-023; UI-06-09 | TK-QA-00-101, TK-QA-00-102, TK-BE-06-006, TK-BE-06-018, TK-BE-06-019, TK-BE-06-023, TK-FE-06-09 | M | 20 |
| TK-QA-06-09 | PD5 | TS-06-09 Tập nhãn, chạy thử, đánh giá và kích hoạt bộ quy tắc | TS-06-09; TC-06-037…153; FR-06-008, FR-06-009, FR-06-024, FR-06-025, FR-06-026; UI-06-09, UI-06-13 | TK-QA-00-101, TK-QA-00-102, TK-BE-06-008, TK-BE-06-009, TK-BE-06-024, TK-BE-06-025, TK-BE-06-026, TK-FE-06-09, TK-FE-06-13 | M | 20 |
| TK-QA-06-10 | PD5 | TS-06-10 Đối sánh tự động và tạo, cập nhật bản ghi vàng | TS-06-10; TC-06-041…050; FR-06-003, FR-06-010, FR-06-020, FR-06-021, FR-06-034, FR-06-043; UI-06-05 | TK-QA-00-101, TK-QA-00-102, TK-BE-06-003, TK-BE-06-010, TK-BE-06-034, TK-BE-06-043, TK-FE-06-05 | M | 20 |
| TK-QA-06-11 | PD5 | TS-06-11 Job đối sánh theo lô bằng Splink | TS-06-11; TC-06-051…056; FR-06-022, FR-06-056; UI-06-12 | TK-QA-00-101, TK-QA-00-102, TK-BE-06-022, TK-BE-06-056, TK-FE-06-12 | M | 20 |
| TK-QA-06-12 | PD5 | TS-06-12 Hàng đợi người quản lý dữ liệu | TS-06-12; TC-06-057…156; FR-06-019, FR-06-027, FR-06-028, FR-06-030, FR-06-032, FR-06-039; UI-06-01, UI-06-04, UI-06-05 | TK-QA-00-101, TK-QA-00-102, TK-BE-06-019, TK-BE-06-027, TK-BE-06-028, TK-BE-06-030-2, TK-BE-06-032, TK-BE-06-039, TK-FE-06-01, TK-FE-06-04, TK-FE-06-05 | M | 20 |
| TK-QA-06-13 | PD5 | TS-06-13 So sánh cạnh nhau và quyết định | TS-06-13; TC-06-061…064; FR-06-029, FR-06-030; UI-06-05 | TK-QA-00-101, TK-QA-00-102, TK-BE-06-030-2, TK-FE-06-05 | M | 20 |
| TK-QA-06-14 | PD5 | TS-06-14 Duyệt bốn mắt hợp nhất rủi ro cao | TS-06-14; TC-06-065…067; FR-06-027, FR-06-031; UI-06-05 | TK-QA-00-101, TK-QA-00-102, TK-BE-06-027, TK-BE-06-031, TK-FE-06-05 | M | 20 |
| TK-QA-06-15 | PD5 | TS-06-15 Quy tắc sống sót, xem trước tác động và áp lại | TS-06-15; TC-06-068…071; FR-06-033, FR-06-034, FR-06-042; UI-06-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-06-034, TK-BE-06-042, TK-FE-06-10 | M | 20 |
| TK-QA-06-16 | PD5 | TS-06-16 Chi tiết bản ghi vàng, lịch sử và nguồn gốc | TS-06-16; TC-06-072…157; FR-06-035, FR-06-039, FR-06-041, FR-06-043; UI-06-03 | TK-QA-00-101, TK-QA-00-102, TK-BE-06-035, TK-BE-06-039, TK-BE-06-041, TK-BE-06-043, TK-FE-06-03 | M | 20 |
| TK-QA-06-17 | PD5 | TS-06-17 Sửa tay, ngừng và khôi phục bản ghi vàng | TS-06-17; TC-06-076…079; FR-06-036, FR-06-040; UI-06-03 | TK-QA-00-101, TK-QA-00-102, TK-BE-06-036, TK-BE-06-040, TK-FE-06-03 | M | 20 |
| TK-QA-06-18 | PD5 | TS-06-18 Hợp nhất bản ghi vàng thủ công | TS-06-18; TC-06-080…082; FR-06-021, FR-06-022, FR-06-030, FR-06-031, FR-06-037; UI-06-02, UI-06-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-06-021, TK-BE-06-022, TK-BE-06-030-2, TK-BE-06-031, TK-FE-06-02, TK-FE-06-06 | M | 20 |
| TK-QA-06-19 | PD5 | TS-06-19 Tách bản ghi vàng và gỡ liên kết chéo nguồn | TS-06-19; TC-06-083…085; FR-06-038, FR-06-044; UI-06-03, UI-06-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-06-038, TK-BE-06-044, TK-FE-06-03, TK-FE-06-06 | M | 20 |
| TK-QA-06-20 | PD5 | TS-06-20 Hoàn tác thao tác trên bản ghi vàng | TS-06-20; TC-06-086…088; FR-06-039; UI-06-03, UI-06-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-06-039, TK-FE-06-03, TK-FE-06-06 | M | 20 |
| TK-QA-06-21 | PD5 | TS-06-21 Tra cứu, tra ID nguồn và tìm kiếm có che dữ liệu | TS-06-21; TC-06-089…095; FR-06-001, FR-06-015, FR-06-045, FR-06-046, FR-06-048, FR-06-052; UI-06-02, UI-06-03 | TK-QA-00-101, TK-QA-00-102, TK-BE-06-001, TK-BE-06-015, TK-BE-06-045, TK-BE-06-046, TK-BE-06-048, TK-BE-06-052, TK-FE-06-02, TK-FE-06-03 | M | 20 |
| TK-QA-06-22 | PD5 | TS-06-22 Giải quyết bản ghi trực tuyến (resolve) | TS-06-22; TC-06-096…099; FR-06-002, FR-06-020, FR-06-021, FR-06-047 | TK-QA-00-101, TK-QA-00-102, TK-BE-06-002, TK-BE-06-021 | M | 16 |
| TK-QA-06-23 | PD5 | TS-06-23 Xuất dữ liệu chủ có kiểm soát | TS-06-23; TC-06-100…102; FR-06-049; UI-06-15 | TK-QA-00-101, TK-QA-00-102, TK-BE-06-049, TK-FE-06-15 | M | 20 |
| TK-QA-06-24 | PD5 | TS-06-24 Phát sự kiện thay đổi và đăng ký nhận cập nhật | TS-06-24; TC-06-103…105; FR-06-014, FR-06-016, FR-06-050, FR-06-051; UI-06-15, UI-06-18 | TK-QA-00-101, TK-QA-00-102, TK-BE-06-014, TK-BE-06-016, TK-BE-06-050, TK-BE-06-051, TK-FE-06-15, TK-FE-06-18 | M | 20 |
| TK-QA-06-25 | PD5 | TS-06-25 Đồng bộ CSDL tổng hợp quốc gia và xử lý lệch | TS-06-25; TC-06-106…111; FR-06-020, FR-06-053, FR-06-054; UI-06-14 | TK-QA-00-101, TK-QA-00-102, TK-BE-06-020, TK-BE-06-053-2, TK-BE-06-054, TK-FE-06-14 | M | 20 |
| TK-QA-06-26 | PD5 | TS-06-26 Vận hành: dashboard, lịch job và nhật ký | TS-06-26; TC-06-112…114; FR-06-018, FR-06-055, FR-06-056, FR-06-057; UI-06-01, UI-06-12, UI-06-18 | TK-QA-00-101, TK-QA-00-102, TK-BE-06-018, TK-BE-06-055, TK-BE-06-056, TK-BE-06-057, TK-FE-06-01, TK-FE-06-12, TK-FE-06-18 | M | 20 |
| TK-QA-06-27 | PD5 | TS-06-27 Yêu cầu của chủ thể dữ liệu | TS-06-27; TC-06-115…158; FR-06-058; UI-06-16 | TK-QA-00-101, TK-QA-00-102, TK-BE-06-058, TK-FE-06-16 | M | 20 |
| TK-QA-06-28 | PD5 | TS-06-28 Chính sách lưu giữ và tham số theo tenant | TS-06-28; TC-06-119…120; FR-06-059, FR-06-060; UI-06-12, UI-06-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-06-059, TK-BE-06-060, TK-FE-06-12, TK-FE-06-17 | M | 20 |
| TK-QA-06-29 | PD5 | TS-06-29 Cô lập tenant: API, RLS, Kafka, kho tệp | TS-06-29; TC-06-121…125; FR-06-001, FR-06-002, FR-06-003, FR-06-004, FR-06-005, FR-06-006, FR-06-007, FR-06-008… | TK-QA-00-101, TK-QA-00-102, TK-BE-06-001, TK-BE-06-005, TK-BE-06-007, TK-BE-06-008, TK-BE-06-010, TK-BE-06-011, TK-BE-06-012, TK-BE-06-013, TK-BE-06-015, TK-BE-06-017, TK-BE-06-018, TK-BE-06-019, TK-BE-06-023, TK-BE-06-024, TK-BE-06-025, TK-BE-06-026, TK-BE-06-027, TK-BE-06-028, TK-BE-06-030-2, TK-BE-06-032, TK-BE-06-035, TK-BE-06-041, TK-BE-06-043, TK-BE-06-045, TK-BE-06-046, TK-BE-06-048, TK-BE-06-049, TK-BE-06-050, TK-BE-06-051, TK-BE-06-052, TK-BE-06-053-2, TK-BE-06-054, TK-BE-06-055, TK-BE-06-056, TK-BE-06-057, TK-BE-06-058, TK-BE-06-059, TK-BE-06-060 | M | 18 |
| TK-QA-06-30 | PD5 | TS-06-30 Phân quyền theo ma trận PERM-06 và bốn mắt | TS-06-30; TC-06-126…128; FR-06-001, FR-06-002, FR-06-003, FR-06-004, FR-06-005, FR-06-006, FR-06-007, FR-06-008… | TK-QA-00-101, TK-QA-00-102, TK-BE-06-001, TK-BE-06-005, TK-BE-06-007, TK-BE-06-008, TK-BE-06-010, TK-BE-06-011, TK-BE-06-012, TK-BE-06-013, TK-BE-06-015, TK-BE-06-017, TK-BE-06-018, TK-BE-06-019, TK-BE-06-023, TK-BE-06-024, TK-BE-06-025, TK-BE-06-026, TK-BE-06-027, TK-BE-06-028, TK-BE-06-030-2, TK-BE-06-032, TK-BE-06-035, TK-BE-06-041, TK-BE-06-043, TK-BE-06-045, TK-BE-06-046, TK-BE-06-048, TK-BE-06-049, TK-BE-06-050, TK-BE-06-051, TK-BE-06-052, TK-BE-06-053-2, TK-BE-06-054, TK-BE-06-055, TK-BE-06-056, TK-BE-06-057, TK-BE-06-058, TK-BE-06-059, TK-BE-06-060 | M | 18 |
| TK-QA-06-31 | PD5 | TS-06-31 Kiểm toán, mã hóa số định danh và an toàn dữ liệu | TS-06-31; TC-06-129…133; FR-06-002, FR-06-003, FR-06-004, FR-06-006, FR-06-015, FR-06-016, FR-06-030, FR-06-034… | TK-QA-00-101, TK-QA-00-102, TK-BE-06-006, TK-BE-06-015, TK-BE-06-016, TK-BE-06-030-2, TK-BE-06-034, TK-BE-06-036, TK-BE-06-048, TK-BE-06-049, TK-BE-06-052, TK-BE-06-053-2, TK-BE-06-056, TK-BE-06-057 | M | 17 |
| TK-QA-06-32 | PD5 | TS-06-32 Hiệu năng, tải và quy mô | TS-06-32; TC-06-134…139; FR-06-001, FR-06-002, FR-06-003, FR-06-004, FR-06-005, FR-06-013, FR-06-014, FR-06-020… | TK-QA-00-101, TK-QA-00-102, TK-BE-06-001, TK-BE-06-005, TK-BE-06-013, TK-BE-06-014, TK-BE-06-050, TK-BE-06-053-2 | M | 18 |
| TK-QA-06-33 | PD5 | TS-06-33 Độ chính xác đối sánh | TS-06-33; TC-06-140…144; FR-06-006, FR-06-007, FR-06-008, FR-06-009, FR-06-010, FR-06-019, FR-06-020, FR-06-021… | TK-QA-00-101, TK-QA-00-102, TK-BE-06-006, TK-BE-06-007, TK-BE-06-008, TK-BE-06-010, TK-BE-06-019, TK-BE-06-021, TK-BE-06-022, TK-BE-06-026, TK-BE-06-027 | M | 16 |
| TK-QA-06-34 | PD5 | TS-06-34 Chịu lỗi, khôi phục và quan sát | TS-06-34; TC-06-145…148; FR-06-011, FR-06-012, FR-06-014, FR-06-015, FR-06-018, FR-06-019, FR-06-021, FR-06-047…; UI-06-01 | TK-QA-00-101, TK-QA-00-102, TK-BE-06-011, TK-BE-06-012, TK-BE-06-015, TK-BE-06-018, TK-BE-06-019, TK-BE-06-021, TK-BE-06-055, TK-FE-06-01 | M | 20 |
| TK-QA-06-35 | PD5 | TS-06-35 Truy cập và giao diện | TS-06-35; TC-06-149…151; FR-06-017, FR-06-028, FR-06-029, FR-06-030, FR-06-037, FR-06-052; UI-06-01, UI-06-02, UI-06-03, UI-06-04, UI-06-05, UI-06-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-06-017, TK-BE-06-028, TK-BE-06-030-2, TK-BE-06-037, TK-BE-06-052, TK-FE-06-01, TK-FE-06-02, TK-FE-06-03, TK-FE-06-04, TK-FE-06-05, TK-FE-06-06, TK-FE-06-07, TK-FE-06-08, TK-FE-06-09, TK-FE-06-10, TK-FE-06-11, TK-FE-06-12, TK-FE-06-13, TK-FE-06-14, TK-FE-06-15, TK-FE-06-16, TK-FE-06-17, TK-FE-06-18 | M | 20 |
| TK-QA-06-99 | PD5 | Chuẩn bị UAT và hồi quy PH-06 | D05-02-PH06 (UAT); D05-01 RG-2 | TK-QA-06-01, TK-QA-06-02, TK-QA-06-03, TK-QA-06-04, TK-QA-06-05, TK-QA-06-06, TK-QA-06-07, TK-QA-06-08, TK-QA-06-09, TK-QA-06-10, TK-QA-06-11, TK-QA-06-12, TK-QA-06-13, TK-QA-06-14, TK-QA-06-15, TK-QA-06-16, TK-QA-06-17, TK-QA-06-18, TK-QA-06-19, TK-QA-06-20, TK-QA-06-21, TK-QA-06-22, TK-QA-06-23, TK-QA-06-24, TK-QA-06-25, TK-QA-06-26, TK-QA-06-27, TK-QA-06-28, TK-QA-06-29, TK-QA-06-30, TK-QA-06-31, TK-QA-06-32, TK-QA-06-33, TK-QA-06-34, TK-QA-06-35, TK-SEC-06-002 | S | 21 |

: Task lane QA của PH-06

### 7.8. Vận hành, quan sát, tài liệu vận hành (OPS)

Lane OPS có 2 task ở PD5; cổng kiểm chính RG-4. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-OPS-06-001 | PD5 | Quan sát PH-06: metric, dashboard, cảnh báo | NFR-06; D03-09 | TK-BE-06-000, TK-OPS-00-101 | S | 10 |
| TK-OPS-06-002 | PD5 | Runbook và tham số vận hành PH-06 | D02-03-PH06 mục 8.2; D03-09 | TK-BE-06-001, TK-BE-06-005, TK-BE-06-007, TK-BE-06-008, TK-BE-06-010, TK-BE-06-011, TK-BE-06-012, TK-BE-06-013, TK-BE-06-015, TK-BE-06-017, TK-BE-06-018, TK-BE-06-019, TK-BE-06-023, TK-BE-06-024, TK-BE-06-025, TK-BE-06-026, TK-BE-06-027, TK-BE-06-028, TK-BE-06-030-2, TK-BE-06-032, TK-BE-06-035, TK-BE-06-041, TK-BE-06-043, TK-BE-06-045, TK-BE-06-046, TK-BE-06-048, TK-BE-06-049, TK-BE-06-050, TK-BE-06-051, TK-BE-06-052, TK-BE-06-053-2, TK-BE-06-054, TK-BE-06-055, TK-BE-06-056, TK-BE-06-057, TK-BE-06-058, TK-BE-06-059, TK-BE-06-060, TK-OPS-06-001 | S | 18 |

: Task lane OPS của PH-06

## 8. PH-07 · dh-data

Phân hệ có 140 task, phase chính PD3; theo lane: SPEC 5, DB 8, SEC 3, BE 67, FE 15, QA 38, OPS 3, MIG 1.

### 8.1. Đặc tả máy đọc và hợp đồng (SPEC)

Lane SPEC có 5 task ở PD0, PD2; cổng kiểm chính G1, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SPEC-07-001 | PD0 | Gói đặc tả PH-07: goi.yaml, tóm tắt, AGENTS.md phân hệ | K-GOI-DAC-TA; D02-03-PH07; D03-02-PH07 | TK-SPEC-00-101, TK-SPEC-00-104 | S | 3 |
| TK-SPEC-07-002 | PD0 | Khóa hợp đồng PH-07: OpenAPI và AsyncAPI sạch lint | D03-04-PH07; 03-thiet-ke/api/ph07/ | TK-SPEC-07-001, TK-SPEC-00-105, TK-SPEC-00-102 | M | 4 |
| TK-SPEC-07-003 | PD2 | DDL PH-07 chạy được và changelog Liquibase | D03-03-PH07; 03-thiet-ke/csdl/ph07/ | TK-SPEC-07-001, TK-SPEC-00-102 | S | 4 |
| TK-SPEC-07-004 | PD2 | features.json và Gherkin chạy được PH-07 | D02-05 backlog/gherkin/us-07.feature; D05-02-PH07 | TK-SPEC-07-002, TK-SPEC-07-003 | M | 5 |
| TK-SPEC-07-005 | PD2 | Quyết định sẵn sàng PH-07 (san-sang.md) | Câu hỏi mở các tập PH07; datahub/spec/PH07/san-sang.md (mẫu) | TK-SPEC-07-004 | S | 6 |

: Task lane SPEC của PH-07

### 8.2. Cơ sở dữ liệu và lớp truy cập dữ liệu (DB)

Lane DB có 8 task ở PD3; cổng kiểm chính CI-2, CI-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-DB-07-001 | PD3 | Khung schema PH-07: vai, schema, hàm dùng chung, RLS phiên | D03-03-PH07 chương 1, 4 | TK-BE-07-000 | S | 10 |
| TK-DB-07-002 | PD3 | Bảng catalog_group, catalog, catalog_version, attribute_def, catalog_item | D03-03-PH07 (bảng catalog_group, catalog, catalog_version…); tệp 07-0010-catalog-group.sql; phục vụ FR-07-001… | TK-DB-07-001 | M | 11 |
| TK-DB-07-003 | PD3 | Bảng item_succession, version_review, file_object, import_job | D03-03-PH07 (bảng item_succession, version_review, file_object…); tệp 07-0060-item-succession.sql; phục vụ FR-07-015… | TK-DB-07-002 | M | 12 |
| TK-DB-07-004 | PD3 | Bảng import_row, import_row_default | D03-03-PH07 (bảng import_row, import_row_default); tệp 07-0100-import-row.sql; phục vụ FR-07-021… | TK-DB-07-003 | S | 13 |
| TK-DB-07-005 | PD3 | Bảng sync_source, sync_run, sync_change | D03-03-PH07 (bảng sync_source, sync_run, sync_change); tệp 07-0110-sync.sql; phục vụ FR-07-035… | TK-DB-07-002 | S | 12 |
| TK-DB-07-006 | PD3 | Bảng code_system, code_mapping, catalog_access_grant | D03-03-PH07 (bảng code_system, code_mapping, catalog_access_grant); tệp 07-0130-mapping.sql; phục vụ FR-07-040… | TK-DB-07-002 | S | 12 |
| TK-DB-07-007 | PD3 | Bảng idempotency_key, shedlock, outbox, admin_unit | D03-03-PH07 (bảng idempotency_key, shedlock, outbox…); tệp 07-0160-idempotency.sql; phục vụ FR-07-016… | TK-DB-07-001 | M | 11 |
| TK-DB-07-090 | PD3 | Dữ liệu khởi tạo, quyền vai CSDL, kiểm cách ly toàn schema PH-07 | D03-03-PH07 chương 4, 5; 03-thiet-ke/csdl/ph07/test | TK-DB-07-004, TK-DB-07-005, TK-DB-07-006, TK-DB-07-007 | S | 14 |

: Task lane DB của PH-07

### 8.3. Bảo mật và phân quyền (SEC)

Lane SEC có 3 task ở PD3, PD4; cổng kiểm chính CI-2, CI-7, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SEC-07-001 | PD3 | Chính sách quyền PH-07: vai trò Keycloak, Rego PERM-07-* | D02-08 (PH-07); D03-07 | TK-SEC-00-105, TK-SPEC-07-002 | S | 5 |
| TK-SEC-07-002 | PD3 | Kiểm thử bảo mật PH-07 | D05-01; D05-02-PH07 (ca bảo mật); D03-07 | TK-BE-07-001, TK-BE-07-002, TK-BE-07-003-2, TK-BE-07-004, TK-BE-07-005-2, TK-BE-07-006, TK-BE-07-007, TK-BE-07-008, TK-BE-07-009-2, TK-BE-07-012-2, TK-BE-07-013, TK-BE-07-014, TK-BE-07-015-2, TK-BE-07-016-2, TK-BE-07-017, TK-BE-07-018, TK-BE-07-019, TK-BE-07-020, TK-BE-07-021-2, TK-BE-07-022, TK-BE-07-023, TK-BE-07-024, TK-BE-07-025, TK-BE-07-027, TK-BE-07-028, TK-BE-07-029, TK-BE-07-032, TK-BE-07-033, TK-BE-07-034, TK-BE-07-035, TK-BE-07-036-2, TK-BE-07-037-2, TK-BE-07-038, TK-BE-07-039, TK-BE-07-040, TK-BE-07-041-2, TK-BE-07-042, TK-BE-07-044, TK-BE-07-045, TK-BE-07-046, TK-BE-07-047, TK-BE-07-048-2, TK-BE-07-049-2, TK-BE-07-050, TK-BE-07-051-2, TK-BE-07-052, TK-FE-07-01, TK-FE-07-02, TK-FE-07-03, TK-FE-07-04, TK-FE-07-05-2, TK-FE-07-06, TK-FE-07-07, TK-FE-07-08, TK-FE-07-09, TK-FE-07-10, TK-FE-07-11, TK-FE-07-12 | M | 21 |
| TK-SEC-07-003 | PD4 | Kiểm thử bảo mật PH-07 (phần PD4) | D05-01; D05-02-PH07 (ca bảo mật); D03-07 | TK-BE-07-010, TK-BE-07-030, TK-BE-07-043, TK-BE-07-053, TK-FE-07-13 | M | 20 |

: Task lane SEC của PH-07

### 8.4. Backend và API (BE)

Lane BE có 67 task ở PD3, PD4; cổng kiểm chính CI-1…CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-BE-07-000 | PD3 | Khung mô-đun PH-07 trong dh-data | D03-02-PH07; D04-01 §3.2 | TK-BE-00-124, TK-SPEC-07-005, TK-BE-00-001, TK-BE-00-002, TK-BE-00-003, TK-BE-00-004, TK-BE-00-005, TK-BE-00-010, TK-BE-00-011, TK-BE-00-012, TK-BE-00-020, TK-BE-00-021, TK-BE-00-022, TK-BE-00-023, TK-BE-00-024, TK-BE-00-030, TK-BE-00-031, TK-BE-00-032, TK-BE-00-033, TK-BE-00-034, TK-BE-00-040, TK-BE-00-041, TK-BE-00-042, TK-BE-00-043, TK-BE-00-050, TK-BE-00-051, TK-BE-00-052, TK-BE-00-053, TK-BE-00-054, TK-BE-00-060, TK-BE-00-061, TK-BE-00-062, TK-BE-00-070, TK-BE-00-071, TK-BE-00-072, TK-BE-00-080, TK-BE-00-081, TK-BE-00-082, TK-BE-00-090, TK-BE-00-091, TK-BE-00-092, TK-BE-00-093 | S | 9 |
| TK-BE-07-001 | PD3 | FR-07-001 Liệt kê danh mục, đếm số lượng, lọc theo nhóm, nguồn, trạng thái, phân loại | FR-07-001; US-07-001; EP-07-A; API-07-001 | TK-SEC-07-001, TK-DB-07-002 | M | 12 |
| TK-BE-07-002 | PD3 | FR-07-002 Xem chi tiết danh mục: thông tin, thuộc tính, phiên bản, bản ghi | FR-07-002; US-07-002; EP-07-A; API-07-003, API-07-011, API-07-013, API-07-026 | TK-SEC-07-001, TK-DB-07-002 | M | 12 |
| TK-BE-07-003 | PD3 | FR-07-003 Tạo danh mục thủ công · phần 1 luồng chính | FR-07-003; US-07-003; EP-07-A; API-07-002; EVT-07-01 | TK-SEC-07-001, TK-DB-07-002 | L | 12 |
| TK-BE-07-003-2 | PD3 | FR-07-003 Tạo danh mục thủ công · phần 2 nhánh và ngoại lệ | FR-07-003; US-07-003; EP-07-A; API-07-002; EVT-07-01 | TK-BE-07-003 | M | 13 |
| TK-BE-07-004 | PD3 | FR-07-004 Cập nhật thông tin danh mục | FR-07-004; US-07-004; EP-07-A; API-07-004; EVT-07-02 | TK-SEC-07-001, TK-DB-07-002 | L | 12 |
| TK-BE-07-005 | PD3 | FR-07-005 Khai báo thuộc tính động có kiểu và ràng buộc · phần 1 luồng chính | FR-07-005; US-07-005; EP-07-A; API-07-002, API-07-022, API-07-023 | TK-SEC-07-001, TK-DB-07-002 | L | 12 |
| TK-BE-07-005-2 | PD3 | FR-07-005 Khai báo thuộc tính động có kiểu và ràng buộc · phần 2 nhánh và ngoại lệ | FR-07-005; US-07-005; EP-07-A; API-07-002, API-07-022, API-07-023 | TK-BE-07-005 | M | 13 |
| TK-BE-07-006 | PD3 | FR-07-006 Sửa, ẩn, xóa, sắp thứ tự thuộc tính trong bản nháp có kiểm tra tương thích | FR-07-006; US-07-006; EP-07-A; API-07-024, API-07-025 | TK-SEC-07-001, TK-DB-07-002 | L | 12 |
| TK-BE-07-007 | PD3 | FR-07-007 Cấu hình phân cấp | FR-07-007; US-07-007; EP-07-A; API-07-002 | TK-SEC-07-001, TK-DB-07-002 | M | 12 |
| TK-BE-07-008 | PD3 | FR-07-008 Thiết lập nguồn và quyền cập nhật | FR-07-008; US-07-008; EP-07-A; API-07-002, API-07-004; EVT-07-02 | TK-SEC-07-001, TK-DB-07-002 | M | 12 |
| TK-BE-07-009 | PD3 | FR-07-009 Xóa danh mục chưa phát hành; ngừng hiệu lực danh mục đã phát hành · phần 1 luồng chính | FR-07-009; US-07-009; EP-07-A; API-07-005, API-07-006; EVT-07-03 | TK-SEC-07-001, TK-DB-07-002 | L | 12 |
| TK-BE-07-009-2 | PD3 | FR-07-009 Xóa danh mục chưa phát hành; ngừng hiệu lực danh mục đã phát hành · phần 2 nhánh và ngoại lệ | FR-07-009; US-07-009; EP-07-A; API-07-005, API-07-006; EVT-07-03 | TK-BE-07-009 | M | 13 |
| TK-BE-07-010 | PD4 | FR-07-010 Quản lý nhóm danh mục | FR-07-010; US-07-010; EP-07-A; API-07-007, API-07-008, API-07-009, API-07-010 | TK-SEC-07-001, TK-DB-07-002 | S | 12 |
| TK-BE-07-011 | PD3 | FR-07-011 Tạo bản nháp phiên bản mới từ phiên bản hiện hành | FR-07-011; US-07-011; EP-07-B; API-07-012 | TK-SEC-07-001, TK-DB-07-002 | L | 12 |
| TK-BE-07-012 | PD3 | FR-07-012 Thêm, sửa, ngừng dùng bản ghi trên bản nháp · phần 1 luồng chính | FR-07-012; US-07-012; EP-07-B; API-07-027, API-07-028, API-07-030, API-07-029, API-07-077 | TK-SEC-07-001, TK-DB-07-002 | L | 12 |
| TK-BE-07-012-2 | PD3 | FR-07-012 Thêm, sửa, ngừng dùng bản ghi trên bản nháp · phần 2 nhánh và ngoại lệ | FR-07-012; US-07-012; EP-07-B; API-07-027, API-07-028, API-07-030, API-07-029, API-07-077 | TK-BE-07-012 | M | 13 |
| TK-BE-07-013 | PD3 | FR-07-013 Kiểm tra hợp lệ bản ghi theo lược đồ | FR-07-013; US-07-013; EP-07-B; API-07-016 | TK-SEC-07-001, TK-DB-07-002 | S | 12 |
| TK-BE-07-014 | PD3 | FR-07-014 So sánh khác biệt giữa hai phiên bản, phân loại phá vỡ và không phá vỡ | FR-07-014; US-07-014; EP-07-B; API-07-021 | TK-BE-07-015, TK-BE-07-016, TK-BE-07-031, TK-BE-07-036 | M | 14 |
| TK-BE-07-015 | PD3 | FR-07-015 Trình duyệt, duyệt, từ chối phiên bản · phần 1 luồng chính | FR-07-015; US-07-015; EP-07-B; API-07-017, API-07-018, API-07-019; EVT-07-04, EVT-07-06, EVT-07-05 | TK-SEC-07-001, TK-DB-07-003 | L | 13 |
| TK-BE-07-015-2 | PD3 | FR-07-015 Trình duyệt, duyệt, từ chối phiên bản · phần 2 nhánh và ngoại lệ | FR-07-015; US-07-015; EP-07-B; API-07-017, API-07-018, API-07-019; EVT-07-04, EVT-07-06, EVT-07-05 | TK-BE-07-015 | M | 14 |
| TK-BE-07-016 | PD3 | FR-07-016 Phát hành phiên bản với ngày hiệu lực và căn cứ pháp lý · phần 1 luồng chính | FR-07-016; US-07-016; EP-07-B; API-07-014, API-07-020; EVT-07-05, EVT-07-10 | TK-SEC-07-001, TK-DB-07-003, TK-DB-07-007 | L | 13 |
| TK-BE-07-016-2 | PD3 | FR-07-016 Phát hành phiên bản với ngày hiệu lực và căn cứ pháp lý · phần 2 nhánh và ngoại lệ | FR-07-016; US-07-016; EP-07-B; API-07-014, API-07-020; EVT-07-05, EVT-07-10 | TK-BE-07-016 | M | 14 |
| TK-BE-07-017 | PD3 | FR-07-017 Hủy bản nháp | FR-07-017; US-07-017; EP-07-B; API-07-015 | TK-BE-07-009, TK-BE-07-037 | S | 14 |
| TK-BE-07-018 | PD3 | FR-07-018 Hiển thị bản ghi dạng bảng và dạng cây | FR-07-018; US-07-018; EP-07-B; API-07-026 | TK-SEC-07-001, TK-DB-07-002 | S | 12 |
| TK-BE-07-019 | PD3 | FR-07-019 Ghi mã thay thế và quan hệ kế thừa cho bản ghi ngừng dùng | FR-07-019; US-07-019; EP-07-B; API-07-029; EVT-07-05 | TK-SEC-07-001, TK-DB-07-002 | S | 12 |
| TK-BE-07-020 | PD3 | FR-07-020 Tải tệp mẫu Excel/CSV sinh theo lược đồ của danh mục | FR-07-020; US-07-020; EP-07-C; API-07-032 | TK-SEC-07-001, TK-DB-07-003 | S | 13 |
| TK-BE-07-021 | PD3 | FR-07-021 Nhập bản ghi từ Excel/CSV vào bản nháp · phần 1 luồng chính | FR-07-021; US-07-021; EP-07-C; API-07-033, API-07-034, API-07-035, API-07-036, API-07-037; EVT-07-07 | TK-DB-07-004, TK-BE-07-011 | L | 14 |
| TK-BE-07-021-2 | PD3 | FR-07-021 Nhập bản ghi từ Excel/CSV vào bản nháp · phần 2 nhánh và ngoại lệ | FR-07-021; US-07-021; EP-07-C; API-07-033, API-07-034, API-07-035, API-07-036, API-07-037; EVT-07-07 | TK-BE-07-021 | M | 15 |
| TK-BE-07-022 | PD3 | FR-07-022 Tạo danh mục mới từ tệp, hỗ trợ khuôn hệ cũ Aita | FR-07-022; US-07-022; EP-07-C; API-07-033, API-07-036; EVT-07-07, EVT-07-01 | TK-DB-07-004, TK-BE-07-003 | L | 14 |
| TK-BE-07-023 | PD3 | FR-07-023 Nhập bản ghi qua API theo lô, idempotent | FR-07-023; US-07-023; EP-07-C; API-07-031 | TK-SEC-07-001, TK-DB-07-003 | L | 13 |
| TK-BE-07-024 | PD3 | FR-07-024 Xuất phiên bản ra Excel, CSV, JSON | FR-07-024; US-07-024; EP-07-C; API-07-038, API-07-039; EVT-07-08 | TK-SEC-07-001, TK-DB-07-003 | L | 13 |
| TK-BE-07-025 | PD3 | FR-07-025 Xem lịch sử tác vụ nhập xuất và tải báo cáo lỗi | FR-07-025; US-07-025; EP-07-C; API-07-035, API-07-040 | TK-SEC-07-001, TK-DB-07-003 | S | 13 |
| TK-BE-07-026 | PD3 | FR-07-026 Tra cứu một mã tại thời điểm | FR-07-026; US-07-026; EP-07-D; API-07-042 | TK-SEC-07-001, TK-DB-07-002 | L | 12 |
| TK-BE-07-027 | PD3 | FR-07-027 Tra cứu lô tối đa 500 mã | FR-07-027; US-07-027; EP-07-D; API-07-043 | TK-BE-07-026 | S | 13 |
| TK-BE-07-028 | PD3 | FR-07-028 Lấy toàn bộ bản ghi theo phiên bản | FR-07-028; US-07-028; EP-07-D; API-07-041, API-07-049 | TK-DB-07-003, TK-BE-07-026 | S | 13 |
| TK-BE-07-029 | PD3 | FR-07-029 Lấy cây hoặc nhánh con | FR-07-029; US-07-029; EP-07-D; API-07-044 | TK-SEC-07-001, TK-DB-07-002 | S | 12 |
| TK-BE-07-030 | PD4 | FR-07-030 Tìm kiếm không dấu trong danh mục | FR-07-030; US-07-030; EP-07-D; API-07-045 | TK-SEC-07-001, TK-DB-07-002 | S | 12 |
| TK-BE-07-031 | PD3 | FR-07-031 Lấy thay đổi kể từ một phiên bản (delta) | FR-07-031; US-07-031; EP-07-D; API-07-046 | TK-SEC-07-001, TK-DB-07-002 | S | 12 |
| TK-BE-07-032 | PD3 | FR-07-032 API truy vấn có cấu trúc | FR-07-032; US-07-032; EP-07-D; API-07-047 | TK-SEC-07-001, TK-DB-07-001 | L | 11 |
| TK-BE-07-033 | PD3 | FR-07-033 Liệt kê danh mục và lấy lược đồ qua API | FR-07-033; US-07-033; EP-07-D; API-07-001, API-07-048 | TK-SEC-07-001, TK-DB-07-001 | S | 11 |
| TK-BE-07-034 | PD3 | FR-07-034 Phát sự kiện thay đổi danh mục | FR-07-034; US-07-034; EP-07-D; EVT-07-01, EVT-07-02, EVT-07-03, EVT-07-04, EVT-07-05, EVT-07-06, EVT-07-07, EVT-07-08, EVT-07-09, EVT-07-10 | TK-SEC-07-001, TK-DB-07-007, TK-INT-00-107 | M | 12 |
| TK-BE-07-035 | PD3 | FR-07-035 Cấu hình nguồn đồng bộ danh mục quốc gia | FR-07-035; US-07-035; EP-07-E; API-07-055, API-07-056, API-07-057 | TK-SEC-07-001, TK-DB-07-005, TK-INT-00-101 | L | 13 |
| TK-BE-07-036 | PD3 | FR-07-036 Chạy đồng bộ theo lịch hoặc theo yêu cầu và tính khác biệt · phần 1 luồng chính | FR-07-036; US-07-036; EP-07-E; API-07-058, API-07-059, API-07-060; EVT-07-09, EVT-07-05 | TK-SEC-07-001, TK-DB-07-005, TK-DB-07-007, TK-INT-00-101 | L | 13 |
| TK-BE-07-036-2 | PD3 | FR-07-036 Chạy đồng bộ theo lịch hoặc theo yêu cầu và tính khác biệt · phần 2 nhánh và ngoại lệ | FR-07-036; US-07-036; EP-07-E; API-07-058, API-07-059, API-07-060; EVT-07-09, EVT-07-05 | TK-BE-07-036 | M | 14 |
| TK-BE-07-037 | PD3 | FR-07-037 Xác nhận hoặc từ chối thay đổi từ nguồn quốc gia · phần 1 luồng chính | FR-07-037; US-07-037; EP-07-E; API-07-060, API-07-061, API-07-062; EVT-07-09, EVT-07-05, EVT-07-04 | TK-SEC-07-001, TK-DB-07-005 | L | 13 |
| TK-BE-07-037-2 | PD3 | FR-07-037 Xác nhận hoặc từ chối thay đổi từ nguồn quốc gia · phần 2 nhánh và ngoại lệ | FR-07-037; US-07-037; EP-07-E; API-07-060, API-07-061, API-07-062; EVT-07-09, EVT-07-05, EVT-07-04 | TK-BE-07-037 | M | 14 |
| TK-BE-07-038 | PD3 | FR-07-038 Khám phá danh mục quốc gia và đăng ký đồng bộ | FR-07-038; US-07-038; EP-07-E; API-07-056, API-07-063; EVT-07-01, EVT-07-09 | TK-SEC-07-001, TK-DB-07-005, TK-INT-00-101 | L | 13 |
| TK-BE-07-039 | PD3 | FR-07-039 Đề xuất bổ sung bản ghi lên danh mục quốc gia | FR-07-039; US-07-039; EP-07-E; API-07-074 | TK-SEC-07-001, TK-DB-07-001, TK-INT-00-101 | S | 11 |
| TK-BE-07-040 | PD3 | FR-07-040 Quản lý hệ thống mã ngoài | FR-07-040; US-07-040; EP-07-F; API-07-064, API-07-065, API-07-066 | TK-SEC-07-001, TK-DB-07-006 | S | 13 |
| TK-BE-07-041 | PD3 | FR-07-041 Quản lý bảng ánh xạ mã giữa danh mục và hệ thống mã ngoài · phần 1 luồng chính | FR-07-041; US-07-041; EP-07-F; API-07-067, API-07-068, API-07-069 | TK-SEC-07-001, TK-DB-07-006 | L | 13 |
| TK-BE-07-041-2 | PD3 | FR-07-041 Quản lý bảng ánh xạ mã giữa danh mục và hệ thống mã ngoài · phần 2 nhánh và ngoại lệ | FR-07-041; US-07-041; EP-07-F; API-07-067, API-07-068, API-07-069 | TK-BE-07-041 | M | 14 |
| TK-BE-07-042 | PD3 | FR-07-042 Chuyển mã qua bảng ánh xạ | FR-07-042; US-07-042; EP-07-F; API-07-070 | TK-SEC-07-001, TK-DB-07-006 | M | 13 |
| TK-BE-07-043 | PD4 | FR-07-043 Báo cáo độ phủ ánh xạ | FR-07-043; US-07-043; EP-07-F; API-07-071 | TK-SEC-07-001, TK-DB-07-006 | S | 13 |
| TK-BE-07-044 | PD3 | FR-07-044 Quản lý danh mục ĐVHC hai cấp kèm lịch sử ba cấp | FR-07-044; US-07-044; EP-07-G; API-07-012, API-07-013, API-07-014, API-07-015, API-07-016, API-07-017, API-07-018, API-07-019…; EVT-07-05, EVT-07-10 | TK-SEC-07-001, TK-DB-07-007 | M | 12 |
| TK-BE-07-045 | PD3 | FR-07-045 Ghi nhận sự kiện sắp xếp ĐVHC | FR-07-045; US-07-045; EP-07-G; API-07-052, API-07-053, API-07-054; EVT-07-10 | TK-SEC-07-001, TK-DB-07-003, TK-DB-07-007 | M | 13 |
| TK-BE-07-046 | PD3 | FR-07-046 Chuyển đổi mã ĐVHC cũ sang mới và tra ngược | FR-07-046; US-07-046; EP-07-G; API-07-051 | TK-SEC-07-001, TK-DB-07-007 | M | 12 |
| TK-BE-07-047 | PD3 | FR-07-047 Xem dòng lịch sử của một bản ghi | FR-07-047; US-07-047; EP-07-G; API-07-050 | TK-SEC-07-001, TK-DB-07-007 | S | 12 |
| TK-BE-07-048 | PD3 | FR-07-048 Chia sẻ danh mục toàn quốc giữa các tenant và mở rộng HYBRID · phần 1 luồng chính | FR-07-048; US-07-048; EP-07-H; API-07-001, API-07-002, API-07-003, API-07-004, API-07-005, API-07-006, API-07-007, API-07-008…; EVT-07-05 | TK-SEC-07-001, TK-DB-07-002 | L | 12 |
| TK-BE-07-048-2 | PD3 | FR-07-048 Chia sẻ danh mục toàn quốc giữa các tenant và mở rộng HYBRID · phần 2 nhánh và ngoại lệ | FR-07-048; US-07-048; EP-07-H; API-07-001, API-07-002, API-07-003, API-07-004, API-07-005, API-07-006, API-07-007, API-07-008…; EVT-07-05 | TK-BE-07-048 | M | 13 |
| TK-BE-07-049 | PD3 | FR-07-049 Nạp gói danh mục nền khi khởi tạo tenant · phần 1 luồng chính | FR-07-049; US-07-049; EP-07-H; API-07-073; EVT-07-01, EVT-07-05 | TK-SEC-07-001, TK-DB-07-001 | L | 11 |
| TK-BE-07-049-2 | PD3 | FR-07-049 Nạp gói danh mục nền khi khởi tạo tenant · phần 2 nhánh và ngoại lệ | FR-07-049; US-07-049; EP-07-H; API-07-073; EVT-07-01, EVT-07-05 | TK-BE-07-049 | M | 12 |
| TK-BE-07-050 | PD3 | FR-07-050 Lịch sử thay đổi và kiểm toán | FR-07-050; US-07-050; EP-07-H; API-07-072 | TK-SEC-07-001, TK-DB-07-003 | S | 13 |
| TK-BE-07-051 | PD3 | FR-07-051 Di trú dữ liệu danh mục từ hệ cũ Aita · phần 1 luồng chính | FR-07-051; US-07-051; EP-07-H; API-07-002, API-07-033, API-07-036, API-07-020; EVT-07-01, EVT-07-04, EVT-07-05 | TK-BE-07-049 | L | 12 |
| TK-BE-07-051-2 | PD3 | FR-07-051 Di trú dữ liệu danh mục từ hệ cũ Aita · phần 2 nhánh và ngoại lệ | FR-07-051; US-07-051; EP-07-H; API-07-002, API-07-033, API-07-036, API-07-020; EVT-07-01, EVT-07-04, EVT-07-05 | TK-BE-07-051 | M | 13 |
| TK-BE-07-052 | PD3 | FR-07-052 Khai thác danh mục hạn chế và cấp quyền khai thác | FR-07-052; US-07-052; EP-07-H; API-07-075, API-07-079 | TK-SEC-07-001, TK-DB-07-006 | M | 13 |
| TK-BE-07-053 | PD4 | FR-07-053 Tham số PH-07 theo tenant | FR-07-053; US-07-053; EP-07-H | TK-SEC-07-001, TK-DB-07-001 | S | 11 |

: Task lane BE của PH-07

### 8.5. Giao diện màn hình (FE)

Lane FE có 15 task ở PD3, PD4; cổng kiểm chính CI-4, CI-6, CI-9. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-FE-07-00 | PD3 | Khung tính năng PH-07 trên dh-console | D03-06-PH07 (danh sách màn); D03-06-00 §2.3 | TK-SPEC-07-002, TK-FE-00-001, TK-FE-00-002, TK-FE-00-003, TK-FE-00-004, TK-FE-00-005, TK-FE-00-011, TK-FE-00-020, TK-FE-00-021, TK-FE-00-022, TK-FE-00-023, TK-FE-00-024, TK-FE-00-030, TK-FE-00-031, TK-FE-00-032, TK-FE-00-033, TK-FE-00-034, TK-FE-00-040, TK-FE-00-043, TK-FE-00-050, TK-FE-00-051, TK-FE-00-052, TK-FE-00-053, TK-FE-00-054, TK-FE-00-060, TK-FE-00-061, TK-FE-00-062, TK-FE-00-070, TK-FE-00-071, TK-FE-00-072, TK-FE-00-080, TK-FE-00-081, TK-FE-00-082, TK-FE-00-090 | S | 18 |
| TK-FE-07-01 | PD3 | UI-07-01 Danh sách danh mục | UI-07-01; FR-07-001, FR-07-003, FR-07-009, FR-07-010, FR-07-022, FR-07-024, FR-07-048 | TK-FE-07-00, TK-SPEC-07-005, TK-DS-00-408 | M | 19 |
| TK-FE-07-02 | PD3 | UI-07-02 Chi tiết danh mục | UI-07-02; FR-07-002, FR-07-004, FR-07-009, FR-07-011, FR-07-014, FR-07-017, FR-07-018, FR-07-019, FR-07-024, FR-07-029… | TK-FE-07-00, TK-SPEC-07-005, TK-DS-00-369 | M | 19 |
| TK-FE-07-03 | PD3 | UI-07-03 Tạo, sửa thông tin danh mục | UI-07-03; FR-07-003, FR-07-004, FR-07-005, FR-07-007, FR-07-008, FR-07-010, FR-07-048 | TK-FE-07-00, TK-SPEC-07-005 | S | 19 |
| TK-FE-07-04 | PD3 | UI-07-04 Trình sửa lược đồ thuộc tính | UI-07-04; FR-07-005, FR-07-006, FR-07-007, FR-07-014 | TK-FE-07-00, TK-SPEC-07-005, TK-DS-00-407 | S | 19 |
| TK-FE-07-05 | PD3 | UI-07-05 Trình sửa bản ghi bản nháp · phần 1/2: Thông tin chung; Bố cục; Thành phần; Hành vi lưới… | UI-07-05; FR-07-011, FR-07-012, FR-07-013, FR-07-017, FR-07-018, FR-07-019; D03-06-PH07 mục UI-07-05 | TK-FE-07-00, TK-SPEC-07-005, TK-DS-00-407, TK-DS-00-365 | M | 19 |
| TK-FE-07-05-2 | PD3 | UI-07-05 Trình sửa bản ghi bản nháp · phần 2/2: Hành động; Trạng thái màn; Thông điệp riêng; Khả năng truy cập | UI-07-05; FR-07-011, FR-07-012, FR-07-013, FR-07-017, FR-07-018, FR-07-019; D03-06-PH07 mục UI-07-05 | TK-FE-07-05 | M | 20 |
| TK-FE-07-06 | PD3 | UI-07-06 Trình hướng dẫn nhập tệp | UI-07-06; FR-07-020, FR-07-021, FR-07-022, FR-07-025, FR-07-046, FR-07-051 | TK-FE-07-00, TK-SPEC-07-005, TK-DS-00-365 | M | 19 |
| TK-FE-07-07 | PD3 | UI-07-07 So sánh phiên bản, trình duyệt, duyệt và phát hành | UI-07-07; FR-07-014, FR-07-015, FR-07-016, FR-07-017 | TK-FE-07-00, TK-SPEC-07-005, TK-DS-00-372, TK-DS-00-368 | S | 19 |
| TK-FE-07-08 | PD3 | UI-07-08 Tác vụ nhập xuất | UI-07-08; FR-07-021, FR-07-024, FR-07-025, FR-07-051 | TK-FE-07-00, TK-SPEC-07-005 | S | 19 |
| TK-FE-07-09 | PD3 | UI-07-09 Đồng bộ danh mục quốc gia | UI-07-09; FR-07-035, FR-07-036, FR-07-037, FR-07-038, FR-07-039 | TK-FE-07-00, TK-SPEC-07-005, TK-DS-00-372 | S | 19 |
| TK-FE-07-10 | PD3 | UI-07-10 Hệ thống mã ngoài, bảng ánh xạ và độ phủ | UI-07-10; FR-07-040, FR-07-041, FR-07-042, FR-07-043 | TK-FE-07-00, TK-SPEC-07-005, TK-DS-00-407, TK-DS-00-363 | S | 19 |
| TK-FE-07-11 | PD3 | UI-07-11 Đơn vị hành chính, dòng thời gian sắp xếp và chuyển mã | UI-07-11; FR-07-044, FR-07-045, FR-07-046, FR-07-047 | TK-FE-07-00, TK-SPEC-07-005, TK-DS-00-351 | S | 19 |
| TK-FE-07-12 | PD3 | UI-07-12 Trình thử API truy vấn | UI-07-12; FR-07-026, FR-07-027, FR-07-028, FR-07-029, FR-07-030, FR-07-031, FR-07-032, FR-07-033 | TK-FE-07-00, TK-SPEC-07-005, TK-DS-00-351 | S | 19 |
| TK-FE-07-13 | PD4 | UI-07-13 Tham số PH-07 của tenant | UI-07-13; FR-07-053 | TK-FE-07-00, TK-SPEC-07-005 | S | 19 |

: Task lane FE của PH-07

### 8.6. Kiểm thử và đánh giá (QA)

Lane QA có 38 task ở PD3, PD4; cổng kiểm chính CI-9, RG-2, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-QA-07-01 | PD3 | TS-07-01 Quản lý danh mục: liệt kê, xem, tạo, sửa, xóa, ngừng hiệu lực | TS-07-01; TC-07-001…018; FR-07-001, FR-07-002, FR-07-003, FR-07-004, FR-07-005, FR-07-007, FR-07-009, FR-07-011…; UI-07-01, UI-07-02, UI-07-03 | TK-QA-00-101, TK-QA-00-102, TK-BE-07-001, TK-BE-07-002, TK-BE-07-003-2, TK-BE-07-004, TK-BE-07-005-2, TK-BE-07-007, TK-BE-07-009-2, TK-BE-07-011, TK-BE-07-026, TK-FE-07-01, TK-FE-07-02, TK-FE-07-03 | L | 20 |
| TK-QA-07-02 | PD3 | TS-07-02 Nhóm danh mục · phần PD3 | TS-07-02; TC-07-019…023; FR-07-001; UI-07-01 | TK-QA-00-101, TK-QA-00-102, TK-BE-07-001, TK-FE-07-01 | M | 20 |
| TK-QA-07-02-2 | PD4 | TS-07-02 Nhóm danh mục · phần PD4 | TS-07-02; TC-07-019…023; FR-07-010; UI-07-01 | TK-BE-07-010, TK-QA-07-02 | M | 21 |
| TK-QA-07-03 | PD3 | TS-07-03 Lược đồ thuộc tính động và phân cấp | TS-07-03; TC-07-024…038; FR-07-005, FR-07-006, FR-07-007, FR-07-013, FR-07-033; UI-07-02, UI-07-03, UI-07-04 | TK-QA-00-101, TK-QA-00-102, TK-BE-07-005-2, TK-BE-07-006, TK-BE-07-007, TK-BE-07-013, TK-BE-07-033, TK-FE-07-02, TK-FE-07-03, TK-FE-07-04 | L | 20 |
| TK-QA-07-04 | PD3 | TS-07-04 Nguồn danh mục, quyền cập nhật và mở rộng HYBRID | TS-07-04; TC-07-039…046; FR-07-008, FR-07-026, FR-07-028, FR-07-048 | TK-QA-00-101, TK-QA-00-102, TK-BE-07-008, TK-BE-07-028, TK-BE-07-048-2 | M | 14 |
| TK-QA-07-05 | PD3 | TS-07-05 Bản nháp và bản ghi | TS-07-05; TC-07-047…066; FR-07-011, FR-07-012, FR-07-013, FR-07-016, FR-07-017, FR-07-018, FR-07-019; UI-07-02, UI-07-05 | TK-QA-00-101, TK-QA-00-102, TK-BE-07-011, TK-BE-07-012-2, TK-BE-07-013, TK-BE-07-016-2, TK-BE-07-017, TK-BE-07-018, TK-BE-07-019, TK-FE-07-02, TK-FE-07-05-2 | L | 21 |
| TK-QA-07-06 | PD3 | TS-07-06 So sánh phiên bản và phân loại thay đổi phá vỡ | TS-07-06; TC-07-067…071; FR-07-014; UI-07-07 | TK-QA-00-101, TK-QA-00-102, TK-BE-07-014, TK-FE-07-07 | M | 20 |
| TK-QA-07-07 | PD3 | TS-07-07 Trình duyệt, duyệt, từ chối và phát hành phiên bản · phần PD3 | TS-07-07; TC-07-064…256; FR-07-012, FR-07-015, FR-07-016, FR-07-017, FR-07-026; UI-07-07 | TK-QA-00-101, TK-QA-00-102, TK-BE-07-012-2, TK-BE-07-015-2, TK-BE-07-016-2, TK-BE-07-017, TK-BE-07-026, TK-FE-07-07 | L | 20 |
| TK-QA-07-07-2 | PD4 | TS-07-07 Trình duyệt, duyệt, từ chối và phát hành phiên bản · phần PD4 | TS-07-07; TC-07-064…256; FR-07-053; UI-07-07 | TK-BE-07-053, TK-QA-07-07 | L | 21 |
| TK-QA-07-08 | PD3 | TS-07-08 Tệp mẫu và nhập tệp theo chế độ | TS-07-08; TC-07-093…110; FR-07-013, FR-07-020, FR-07-021, FR-07-025; UI-07-06, UI-07-08 | TK-QA-00-101, TK-QA-00-102, TK-BE-07-013, TK-BE-07-020, TK-BE-07-021-2, TK-BE-07-025, TK-FE-07-06, TK-FE-07-08 | L | 20 |
| TK-QA-07-09 | PD3 | TS-07-09 Nhập tệp: định dạng, mã hóa, khuôn Aita, tạo danh mục từ tệp và tệp bất thường | TS-07-09; TC-07-095…308; FR-07-012, FR-07-013, FR-07-021, FR-07-022, FR-07-024; UI-07-02, UI-07-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-07-012-2, TK-BE-07-013, TK-BE-07-021-2, TK-BE-07-022, TK-BE-07-024, TK-FE-07-02, TK-FE-07-06 | L | 20 |
| TK-QA-07-10 | PD3 | TS-07-10 Nhập bản ghi qua API theo lô, idempotency | TS-07-10; TC-07-125…130; FR-07-023 | TK-QA-00-101, TK-QA-00-102, TK-BE-07-023 | M | 14 |
| TK-QA-07-11 | PD3 | TS-07-11 Xuất danh mục và lịch sử tác vụ | TS-07-11; TC-07-028…137; FR-07-006, FR-07-015, FR-07-024, FR-07-025, FR-07-050; UI-07-02, UI-07-08 | TK-QA-00-101, TK-QA-00-102, TK-BE-07-006, TK-BE-07-015-2, TK-BE-07-024, TK-BE-07-025, TK-BE-07-050, TK-FE-07-02, TK-FE-07-08 | M | 20 |
| TK-QA-07-12 | PD3 | TS-07-12 Tra cứu khai thác qua API · phần PD3 | TS-07-12; TC-07-138…156; FR-07-018, FR-07-019, FR-07-026, FR-07-027, FR-07-028, FR-07-029, FR-07-031, FR-07-033 | TK-QA-00-101, TK-QA-00-102, TK-BE-07-018, TK-BE-07-019, TK-BE-07-027, TK-BE-07-028, TK-BE-07-029, TK-BE-07-031, TK-BE-07-033 | L | 14 |
| TK-QA-07-12-2 | PD4 | TS-07-12 Tra cứu khai thác qua API · phần PD4 | TS-07-12; TC-07-138…156; FR-07-030 | TK-BE-07-030, TK-QA-07-12 | L | 15 |
| TK-QA-07-13 | PD3 | TS-07-13 Truy vấn có cấu trúc (DSL) | TS-07-13; TC-07-157…170; FR-07-004, FR-07-026, FR-07-032, FR-07-048, FR-07-052; UI-07-12 | TK-QA-00-101, TK-QA-00-102, TK-BE-07-004, TK-BE-07-026, TK-BE-07-032, TK-BE-07-048-2, TK-BE-07-052, TK-FE-07-12 | L | 20 |
| TK-QA-07-14 | PD3 | TS-07-14 Sự kiện và outbox | TS-07-14; TC-07-171…176; FR-07-007, FR-07-034, FR-07-045 | TK-QA-00-101, TK-QA-00-102, TK-BE-07-007, TK-BE-07-034, TK-BE-07-045 | M | 14 |
| TK-QA-07-15 | PD3 | TS-07-15 Đồng bộ danh mục quốc gia | TS-07-15; TC-07-177…190; FR-07-013, FR-07-014, FR-07-035, FR-07-036, FR-07-037, FR-07-038, FR-07-039; UI-07-09 | TK-QA-00-101, TK-QA-00-102, TK-BE-07-013, TK-BE-07-014, TK-BE-07-035, TK-BE-07-036-2, TK-BE-07-037-2, TK-BE-07-038, TK-BE-07-039, TK-FE-07-09 | L | 20 |
| TK-QA-07-16 | PD3 | TS-07-16 Hệ thống mã, ánh xạ và chuyển mã · phần PD3 | TS-07-16; TC-07-191…199; FR-07-040, FR-07-041, FR-07-042; UI-07-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-07-040, TK-BE-07-041-2, TK-BE-07-042, TK-FE-07-10 | M | 20 |
| TK-QA-07-16-2 | PD4 | TS-07-16 Hệ thống mã, ánh xạ và chuyển mã · phần PD4 | TS-07-16; TC-07-191…199; FR-07-043; UI-07-10 | TK-BE-07-043, TK-QA-07-16 | M | 21 |
| TK-QA-07-17 | PD3 | TS-07-17 ĐVHC: sắp xếp, chuyển mã, tra theo thời điểm, dòng lịch sử | TS-07-17; TC-07-200…213; FR-07-024, FR-07-026, FR-07-044, FR-07-045, FR-07-046, FR-07-047; UI-07-11 | TK-QA-00-101, TK-QA-00-102, TK-BE-07-024, TK-BE-07-026, TK-BE-07-044, TK-BE-07-045, TK-BE-07-046, TK-BE-07-047, TK-FE-07-11 | L | 20 |
| TK-QA-07-18 | PD3 | TS-07-18 Danh mục COMMON, PLATFORM và nạp gói nền | TS-07-18; TC-07-214…219; FR-07-048, FR-07-049 | TK-QA-00-101, TK-QA-00-102, TK-BE-07-048-2, TK-BE-07-049-2 | M | 14 |
| TK-QA-07-19 | PD3 | TS-07-19 Rò rỉ chéo tenant trên mọi nhóm API · phần PD3 | TS-07-19; TC-07-220…233; FR-07-002, FR-07-009, FR-07-021, FR-07-024, FR-07-026, FR-07-028, FR-07-032, FR-07-036… | TK-QA-00-101, TK-QA-00-102, TK-BE-07-002, TK-BE-07-009-2, TK-BE-07-021-2, TK-BE-07-024, TK-BE-07-028, TK-BE-07-032, TK-BE-07-036-2, TK-BE-07-040, TK-BE-07-041-2, TK-BE-07-042, TK-BE-07-050 | L | 16 |
| TK-QA-07-19-2 | PD4 | TS-07-19 Rò rỉ chéo tenant trên mọi nhóm API · phần PD4 | TS-07-19; TC-07-220…233; FR-07-030 | TK-BE-07-030, TK-QA-07-19 | L | 17 |
| TK-QA-07-20 | PD3 | TS-07-20 Ma trận phân quyền, bốn mắt, phạm vi tổ chức và scope máy · phần PD3 | TS-07-20; TC-07-187…255; FR-07-015, FR-07-016, FR-07-023, FR-07-037, FR-07-041, FR-07-050, FR-07-052; UI-07-01, UI-07-02, UI-07-07 | TK-QA-00-101, TK-QA-00-102, TK-BE-07-015-2, TK-BE-07-016-2, TK-BE-07-023, TK-BE-07-037-2, TK-BE-07-041-2, TK-BE-07-050, TK-BE-07-052, TK-FE-07-01, TK-FE-07-02, TK-FE-07-07 | L | 20 |
| TK-QA-07-20-2 | PD4 | TS-07-20 Ma trận phân quyền, bốn mắt, phạm vi tổ chức và scope máy · phần PD4 | TS-07-20; TC-07-187…255; FR-07-053; UI-07-01, UI-07-02, UI-07-07 | TK-BE-07-053, TK-QA-07-20 | L | 21 |
| TK-QA-07-21 | PD3 | TS-07-21 Kiểm toán và lịch sử | TS-07-21; TC-07-256…259; FR-07-050, FR-07-052; UI-07-02 | TK-QA-00-101, TK-QA-00-102, TK-BE-07-050, TK-BE-07-052, TK-FE-07-02 | M | 20 |
| TK-QA-07-22 | PD3 | TS-07-22 Di trú dữ liệu Aita | TS-07-22; TC-07-260…267; FR-07-022, FR-07-048, FR-07-051; UI-07-07, UI-07-08 | TK-QA-00-101, TK-QA-00-102, TK-BE-07-022, TK-BE-07-048-2, TK-BE-07-051-2, TK-FE-07-07, TK-FE-07-08 | M | 20 |
| TK-QA-07-23 | PD3 | TS-07-23 Khai thác danh mục RESTRICTED | TS-07-23; TC-07-268…271; FR-07-004, FR-07-052; UI-07-03 | TK-QA-00-101, TK-QA-00-102, TK-BE-07-004, TK-BE-07-052, TK-FE-07-03 | M | 20 |
| TK-QA-07-24 | PD4 | TS-07-24 Tham số PH-07 theo tenant | TS-07-24; TC-07-272…274; FR-07-053; UI-07-13 | TK-QA-00-101, TK-QA-00-102, TK-BE-07-053, TK-FE-07-13 | M | 20 |
| TK-QA-07-25 | PD3 | TS-07-25 Bộ đệm, ảnh chụp và chịu lỗi · phần PD3 | TS-07-25; TC-07-275…282; FR-07-001, FR-07-009, FR-07-012, FR-07-016, FR-07-021, FR-07-026, FR-07-028 | TK-QA-00-101, TK-QA-00-102, TK-BE-07-001, TK-BE-07-009-2, TK-BE-07-012-2, TK-BE-07-016-2, TK-BE-07-021-2, TK-BE-07-028 | M | 16 |
| TK-QA-07-25-2 | PD4 | TS-07-25 Bộ đệm, ảnh chụp và chịu lỗi · phần PD4 | TS-07-25; TC-07-275…282; FR-07-010 | TK-BE-07-010, TK-QA-07-25 | M | 17 |
| TK-QA-07-26 | PD3 | TS-07-26 Giao diện E2E và yêu cầu dùng chung FR-00 | TS-07-26; TC-07-283…292; FR-07-011, FR-07-012, FR-07-015, FR-07-016, FR-07-018, FR-07-021, FR-07-022; UI-07-01, UI-07-02, UI-07-03, UI-07-04, UI-07-05, UI-07-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-07-012-2, TK-BE-07-015-2, TK-BE-07-016-2, TK-BE-07-018, TK-BE-07-021-2, TK-BE-07-022, TK-FE-07-01, TK-FE-07-02, TK-FE-07-03, TK-FE-07-04, TK-FE-07-05-2, TK-FE-07-06, TK-FE-07-07, TK-FE-07-08, TK-FE-07-09, TK-FE-07-10, TK-FE-07-11, TK-FE-07-12 | M | 21 |
| TK-QA-07-27 | PD3 | TS-07-27 Hiệu năng (k6) | TS-07-27; TC-07-293…303; FR-07-001, FR-07-002, FR-07-003, FR-07-004, FR-07-005, FR-07-006, FR-07-007, FR-07-008… | TK-QA-00-101, TK-QA-00-102, TK-BE-07-001, TK-BE-07-002, TK-BE-07-003-2, TK-BE-07-004, TK-BE-07-005-2, TK-BE-07-006, TK-BE-07-007, TK-BE-07-008, TK-BE-07-012-2, TK-BE-07-016-2, TK-BE-07-021-2, TK-BE-07-024, TK-BE-07-027, TK-BE-07-028, TK-BE-07-032, TK-BE-07-042, TK-BE-07-046 | L | 16 |
| TK-QA-07-28 | PD3 | TS-07-28 Bảo mật (ASVS) | TS-07-28; TC-07-304…315; FR-07-021, FR-07-024 | TK-QA-00-101, TK-QA-00-102, TK-BE-07-021-2, TK-BE-07-024 | L | 16 |
| TK-QA-07-29 | PD3 | TS-07-29 Khả năng truy cập | TS-07-29; TC-07-316…320; UI-07-01, UI-07-02, UI-07-03, UI-07-04, UI-07-05, UI-07-06 | TK-QA-00-101, TK-QA-00-102, TK-FE-07-01, TK-FE-07-02, TK-FE-07-03, TK-FE-07-04, TK-FE-07-05-2, TK-FE-07-06, TK-FE-07-07, TK-FE-07-08, TK-FE-07-09, TK-FE-07-10, TK-FE-07-11, TK-FE-07-12 | M | 21 |
| TK-QA-07-99 | PD3 | Chuẩn bị UAT và hồi quy PH-07 | D05-02-PH07 (UAT); D05-01 RG-2 | TK-QA-07-01, TK-QA-07-02, TK-QA-07-03, TK-QA-07-04, TK-QA-07-05, TK-QA-07-06, TK-QA-07-07, TK-QA-07-08, TK-QA-07-09, TK-QA-07-10, TK-QA-07-11, TK-QA-07-12, TK-QA-07-13, TK-QA-07-14, TK-QA-07-15, TK-QA-07-16, TK-QA-07-17, TK-QA-07-18, TK-QA-07-19, TK-QA-07-20, TK-QA-07-21, TK-QA-07-22, TK-QA-07-23, TK-QA-07-25, TK-QA-07-26, TK-QA-07-27, TK-QA-07-28, TK-QA-07-29, TK-SEC-07-002 | S | 22 |
| TK-QA-07-98 | PD4 | Chuẩn bị UAT và hồi quy PH-07 (phần PD4) | D05-02-PH07 (UAT); D05-01 RG-2 | TK-QA-07-02-2, TK-QA-07-07-2, TK-QA-07-12-2, TK-QA-07-16-2, TK-QA-07-19-2, TK-QA-07-20-2, TK-QA-07-24, TK-QA-07-25-2, TK-SEC-07-003 | S | 22 |

: Task lane QA của PH-07

### 8.7. Vận hành, quan sát, tài liệu vận hành (OPS)

Lane OPS có 3 task ở PD3, PD4; cổng kiểm chính RG-4. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-OPS-07-001 | PD3 | Quan sát PH-07: metric, dashboard, cảnh báo | NFR-07; D03-09 | TK-BE-07-000, TK-OPS-00-101 | S | 10 |
| TK-OPS-07-002 | PD3 | Runbook và tham số vận hành PH-07 | D02-03-PH07 mục 8.2; D03-09 | TK-BE-07-001, TK-BE-07-002, TK-BE-07-003-2, TK-BE-07-004, TK-BE-07-005-2, TK-BE-07-006, TK-BE-07-007, TK-BE-07-008, TK-BE-07-009-2, TK-BE-07-012-2, TK-BE-07-013, TK-BE-07-014, TK-BE-07-015-2, TK-BE-07-016-2, TK-BE-07-017, TK-BE-07-018, TK-BE-07-019, TK-BE-07-020, TK-BE-07-021-2, TK-BE-07-022, TK-BE-07-023, TK-BE-07-024, TK-BE-07-025, TK-BE-07-027, TK-BE-07-028, TK-BE-07-029, TK-BE-07-032, TK-BE-07-033, TK-BE-07-034, TK-BE-07-035, TK-BE-07-036-2, TK-BE-07-037-2, TK-BE-07-038, TK-BE-07-039, TK-BE-07-040, TK-BE-07-041-2, TK-BE-07-042, TK-BE-07-044, TK-BE-07-045, TK-BE-07-046, TK-BE-07-047, TK-BE-07-048-2, TK-BE-07-049-2, TK-BE-07-050, TK-BE-07-051-2, TK-BE-07-052, TK-OPS-07-001 | S | 16 |
| TK-OPS-07-003 | PD4 | Runbook và tham số vận hành PH-07 (phần PD4) | D02-03-PH07 mục 8.2; D03-09 | TK-BE-07-010, TK-BE-07-030, TK-BE-07-043, TK-BE-07-053, TK-OPS-07-001 | S | 14 |

: Task lane OPS của PH-07

### 8.8. Di trú hệ cũ (MIG)

Lane MIG có 1 task ở PD3; cổng kiểm chính RG-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-MIG-07-001 | PD3 | Di trú dữ liệu hệ cũ sang PH-07: Danh mục dùng chung Aita | D03-03-PH07 (ánh xạ hệ cũ); D00-03 (LGC) | TK-MIG-00-101, TK-DB-07-090 | M | 15 |

: Task lane MIG của PH-07

## 9. PH-08 · dh-data

Phân hệ có 142 task, phase chính PD5; theo lane: SPEC 5, DB 11, SEC 2, BE 62, FE 21, INT 3, QA 36, OPS 2.

### 9.1. Đặc tả máy đọc và hợp đồng (SPEC)

Lane SPEC có 5 task ở PD0, PD4; cổng kiểm chính G1, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SPEC-08-001 | PD0 | Gói đặc tả PH-08: goi.yaml, tóm tắt, AGENTS.md phân hệ | K-GOI-DAC-TA; D02-03-PH08; D03-02-PH08 | TK-SPEC-00-101, TK-SPEC-00-104 | S | 3 |
| TK-SPEC-08-002 | PD0 | Khóa hợp đồng PH-08: OpenAPI và AsyncAPI sạch lint | D03-04-PH08; 03-thiet-ke/api/ph08/ | TK-SPEC-08-001, TK-SPEC-00-105, TK-SPEC-00-102 | M | 4 |
| TK-SPEC-08-003 | PD4 | DDL PH-08 chạy được và changelog Liquibase | D03-03-PH08; 03-thiet-ke/csdl/ph08/ | TK-SPEC-08-001, TK-SPEC-00-102 | S | 4 |
| TK-SPEC-08-004 | PD4 | features.json và Gherkin chạy được PH-08 | D02-05 backlog/gherkin/us-08.feature; D05-02-PH08 | TK-SPEC-08-002, TK-SPEC-08-003 | M | 5 |
| TK-SPEC-08-005 | PD4 | Quyết định sẵn sàng PH-08 (san-sang.md) | Câu hỏi mở các tập PH08; datahub/spec/PH07/san-sang.md (mẫu) | TK-SPEC-08-004 | S | 6 |

: Task lane SPEC của PH-08

### 9.2. Cơ sở dữ liệu và lớp truy cập dữ liệu (DB)

Lane DB có 11 task ở PD5; cổng kiểm chính CI-2, CI-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-DB-08-001 | PD5 | Khung schema PH-08: vai, schema, hàm dùng chung, RLS phiên | D03-03-PH08 chương 1, 4 | TK-BE-08-000 | S | 10 |
| TK-DB-08-002 | PD5 | Bảng dq_domain, dq_asset, dq_asset_field, dq_profile_run, dq_profile_column | D03-03-PH08 (bảng dq_domain, dq_asset, dq_asset_field…); tệp 08-0010-asset.sql; phục vụ FR-08-001… | TK-DB-08-001 | M | 11 |
| TK-DB-08-003 | PD5 | Bảng dq_rule_template, dq_weight_config, dq_rule_set, dq_rule_set_version, dq_rule | D03-03-PH08 (bảng dq_rule_template, dq_weight_config, dq_rule_set…); tệp 08-0020-rule.sql; phục vụ FR-08-010… | TK-DB-08-002 | M | 12 |
| TK-DB-08-004 | PD5 | Bảng dq_schedule, dq_scan_job, dq_scan_task, dq_rule_result, dq_score_snapshot | D03-03-PH08 (bảng dq_schedule, dq_scan_job, dq_scan_task…); tệp 08-0030-scan.sql; phục vụ FR-08-023… | TK-DB-08-003 | M | 13 |
| TK-DB-08-005 | PD5 | Bảng dq_score_dimension, dq_incremental_buffer, dq_score_current, dq_inline_stat | D03-03-PH08 (bảng dq_score_dimension, dq_incremental_buffer, dq_score_current…); tệp 08-0030-scan.sql; phục vụ FR-08-025… | TK-DB-08-004 | M | 14 |
| TK-DB-08-006 | PD5 | Bảng dq_finding, dq_waiver, dq_waiver_item | D03-03-PH08 (bảng dq_finding, dq_waiver, dq_waiver_item); tệp 08-0040-finding.sql; phục vụ FR-08-036… | TK-DB-08-003 | S | 13 |
| TK-DB-08-007 | PD5 | Bảng dq_issue, dq_issue_activity | D03-03-PH08 (bảng dq_issue, dq_issue_activity); tệp 08-0050-issue.sql; phục vụ FR-08-041… | TK-DB-08-004 | S | 14 |
| TK-DB-08-008 | PD5 | Bảng dq_alert_rule, dq_alert, dq_report, dq_report_subscription | D03-03-PH08 (bảng dq_alert_rule, dq_alert, dq_report…); tệp 08-0060-alert-report.sql; phục vụ FR-08-047… | TK-DB-08-002 | M | 12 |
| TK-DB-08-009 | PD5 | Bảng dq_export_request, dq_tenant_setting, dq_retention_policy, dq_retention_run, outbox_event | D03-03-PH08 (bảng dq_export_request, dq_tenant_setting, dq_retention_policy…); tệp 08-0070-ops.sql; phục vụ FR-08-039… | TK-DB-08-008 | M | 13 |
| TK-DB-08-010 | PD5 | Bảng inbox_event, shedlock | D03-03-PH08 (bảng inbox_event, shedlock); tệp 08-0070-ops.sql; phục vụ FR-08-025 | TK-DB-08-001 | S | 11 |
| TK-DB-08-090 | PD5 | Dữ liệu khởi tạo, quyền vai CSDL, kiểm cách ly toàn schema PH-08 | D03-03-PH08 chương 4, 5; 03-thiet-ke/csdl/ph08/test | TK-DB-08-005, TK-DB-08-006, TK-DB-08-007, TK-DB-08-009, TK-DB-08-010 | S | 15 |

: Task lane DB của PH-08

### 9.3. Bảo mật và phân quyền (SEC)

Lane SEC có 2 task ở PD5; cổng kiểm chính CI-2, CI-7, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SEC-08-001 | PD5 | Chính sách quyền PH-08: vai trò Keycloak, Rego PERM-08-* | D02-08 (PH-08); D03-07 | TK-SEC-00-105, TK-SPEC-08-002 | S | 5 |
| TK-SEC-08-002 | PD5 | Kiểm thử bảo mật PH-08 | D05-01; D05-02-PH08 (ca bảo mật); D03-07 | TK-BE-08-002, TK-BE-08-003, TK-BE-08-004, TK-BE-08-005, TK-BE-08-006, TK-BE-08-007, TK-BE-08-008, TK-BE-08-009, TK-BE-08-010, TK-BE-08-012, TK-BE-08-013, TK-BE-08-014, TK-BE-08-015, TK-BE-08-016, TK-BE-08-017, TK-BE-08-018, TK-BE-08-019, TK-BE-08-020, TK-BE-08-021, TK-BE-08-022, TK-BE-08-023, TK-BE-08-024, TK-BE-08-025, TK-BE-08-027, TK-BE-08-029, TK-BE-08-030, TK-BE-08-031, TK-BE-08-033, TK-BE-08-034, TK-BE-08-035, TK-BE-08-036, TK-BE-08-037, TK-BE-08-038, TK-BE-08-039, TK-BE-08-040, TK-BE-08-042, TK-BE-08-043, TK-BE-08-044, TK-BE-08-045, TK-BE-08-046, TK-BE-08-047, TK-BE-08-048, TK-BE-08-049, TK-BE-08-050, TK-BE-08-051, TK-BE-08-052, TK-BE-08-053, TK-BE-08-054, TK-BE-08-055, TK-BE-08-056, TK-BE-08-057, TK-BE-08-058, TK-BE-08-059, TK-BE-08-060, TK-BE-08-061, TK-FE-08-01, TK-FE-08-02, TK-FE-08-03, TK-FE-08-04, TK-FE-08-05, TK-FE-08-06, TK-FE-08-07, TK-FE-08-08, TK-FE-08-09, TK-FE-08-10, TK-FE-08-11, TK-FE-08-12, TK-FE-08-13, TK-FE-08-14, TK-FE-08-15, TK-FE-08-16, TK-FE-08-17, TK-FE-08-18, TK-FE-08-19, TK-FE-08-20 | M | 20 |

: Task lane SEC của PH-08

### 9.4. Backend và API (BE)

Lane BE có 62 task ở PD5; cổng kiểm chính CI-1…CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-BE-08-000 | PD5 | Khung mô-đun PH-08 trong dh-data | D03-02-PH08; D04-01 §3.2 | TK-BE-00-124, TK-SPEC-08-005, TK-BE-00-001, TK-BE-00-002, TK-BE-00-003, TK-BE-00-004, TK-BE-00-005, TK-BE-00-010, TK-BE-00-011, TK-BE-00-012, TK-BE-00-020, TK-BE-00-021, TK-BE-00-022, TK-BE-00-023, TK-BE-00-024, TK-BE-00-030, TK-BE-00-031, TK-BE-00-032, TK-BE-00-033, TK-BE-00-034, TK-BE-00-040, TK-BE-00-041, TK-BE-00-042, TK-BE-00-043, TK-BE-00-050, TK-BE-00-051, TK-BE-00-052, TK-BE-00-053, TK-BE-00-054, TK-BE-00-060, TK-BE-00-061, TK-BE-00-062, TK-BE-00-070, TK-BE-00-071, TK-BE-00-072, TK-BE-00-080, TK-BE-00-081, TK-BE-00-082, TK-BE-00-090, TK-BE-00-091, TK-BE-00-092, TK-BE-00-093 | S | 9 |
| TK-BE-08-001 | PD5 | FR-08-001 Khai báo miền chất lượng, chủ quản, cán bộ phụ trách | FR-08-001; US-08-001; EP-08-A; API-08-001, API-08-002, API-08-003, API-08-004 | TK-SEC-08-001, TK-DB-08-002 | L | 12 |
| TK-BE-08-002 | PD5 | FR-08-002 Đăng ký đối tượng đo từ domain PH-06 | FR-08-002; US-08-002; EP-08-A; API-08-006, API-08-008, API-08-009, API-08-016 | TK-BE-08-001, TK-SPEC-06-002 | M | 13 |
| TK-BE-08-003 | PD5 | FR-08-003 Đăng ký đối tượng đo từ danh mục PH-07 | FR-08-003; US-08-003; EP-08-A; API-08-006, API-08-008, API-08-009, API-08-017 | TK-SEC-08-001, TK-DB-08-002, TK-SPEC-07-002 | S | 12 |
| TK-BE-08-004 | PD5 | FR-08-004 Đăng ký đối tượng đo nguồn qua kết nối PH-05 chỉ đọc | FR-08-004; US-08-004; EP-08-A; API-08-006, API-08-008, API-08-009, API-08-018 | TK-SEC-08-001, TK-DB-08-002 | M | 12 |
| TK-BE-08-005 | PD5 | FR-08-005 Khai báo phần tử dữ liệu trọng yếu, lấy phân loại PH-09 | FR-08-005; US-08-005; EP-08-A; API-08-013, API-08-014, API-08-015 | TK-SEC-08-001, TK-DB-08-002 | M | 12 |
| TK-BE-08-006 | PD5 | FR-08-006 Liệt kê, tìm, xem đối tượng đo | FR-08-006; US-08-006; EP-08-A; API-08-005, API-08-007 | TK-SEC-08-001, TK-DB-08-002 | S | 12 |
| TK-BE-08-007 | PD5 | FR-08-007 Ngừng, khôi phục đối tượng đo | FR-08-007; US-08-007; EP-08-A; API-08-010, API-08-011, API-08-012 | TK-SEC-08-001, TK-DB-08-002 | S | 12 |
| TK-BE-08-008 | PD5 | FR-08-008 Chạy hồ sơ dữ liệu | FR-08-008; US-08-008; EP-08-B; API-08-019, API-08-020, API-08-021 | TK-SEC-08-001, TK-DB-08-002 | M | 12 |
| TK-BE-08-009 | PD5 | FR-08-009 Xem hồ sơ dữ liệu theo cột | FR-08-009; US-08-009; EP-08-B; API-08-020, API-08-021, API-08-022 | TK-BE-08-011 | S | 13 |
| TK-BE-08-010 | PD5 | FR-08-010 Gợi ý quy tắc từ hồ sơ | FR-08-010; US-08-010; EP-08-B; API-08-023, API-08-031 | TK-SEC-08-001, TK-DB-08-003 | S | 13 |
| TK-BE-08-011 | PD5 | FR-08-011 Nhận chỉ số hồ sơ từ PH-05 | FR-08-011; US-08-011; EP-08-B; API-08-024 | TK-SEC-08-001, TK-DB-08-002, TK-SPEC-05-002 | S | 12 |
| TK-BE-08-012 | PD5 | FR-08-012 Tạo bộ quy tắc phiên bản nháp | FR-08-012; US-08-012; EP-08-C; API-08-026, API-08-027, API-08-029, API-08-030 | TK-SEC-08-001, TK-DB-08-003 | S | 13 |
| TK-BE-08-013 | PD5 | FR-08-013 Định nghĩa quy tắc theo chiều và toán tử | FR-08-013; US-08-013; EP-08-C; API-08-031, API-08-032, API-08-033 | TK-SEC-08-001, TK-DB-08-003 | L | 13 |
| TK-BE-08-014 | PD5 | FR-08-014 Quy tắc biểu thức CEL và vị từ SQL có kiểm soát | FR-08-014; US-08-014; EP-08-C; API-08-031, API-08-032, API-08-034 | TK-SEC-08-001, TK-DB-08-003 | S | 13 |
| TK-BE-08-015 | PD5 | FR-08-015 Thư viện quy tắc mẫu ở COMMON | FR-08-015; US-08-015; EP-08-C; API-08-035, API-08-036 | TK-SEC-08-001, TK-DB-08-003 | S | 13 |
| TK-BE-08-016 | PD5 | FR-08-016 Chạy thử quy tắc trên mẫu | FR-08-016; US-08-016; EP-08-C; API-08-037 | TK-SEC-08-001, TK-DB-08-003 | M | 13 |
| TK-BE-08-017 | PD5 | FR-08-017 Gửi duyệt, duyệt, từ chối bộ quy tắc | FR-08-017; US-08-017; EP-08-C; API-08-038, API-08-039, API-08-040; EVT-08-01 | TK-SEC-08-001, TK-DB-08-003 | L | 13 |
| TK-BE-08-018 | PD5 | FR-08-018 Kích hoạt, thay thế, ngừng phiên bản bộ quy tắc | FR-08-018; US-08-018; EP-08-C; API-08-041, API-08-042; EVT-08-01 | TK-SEC-08-001, TK-DB-08-003 | M | 13 |
| TK-BE-08-019 | PD5 | FR-08-019 So sánh phiên bản, xem lịch sử | FR-08-019; US-08-019; EP-08-C; API-08-028, API-08-030, API-08-043 | TK-SEC-08-001, TK-DB-08-003 | S | 13 |
| TK-BE-08-020 | PD5 | FR-08-020 Sao chép, nhập, xuất bộ quy tắc YAML, JSON | FR-08-020; US-08-020; EP-08-C; API-08-044, API-08-045, API-08-046 | TK-SEC-08-001, TK-DB-08-003 | M | 13 |
| TK-BE-08-021 | PD5 | FR-08-021 Cấu hình trọng số và ngưỡng có phiên bản, có duyệt | FR-08-021; US-08-021; EP-08-C; API-08-047, API-08-048, API-08-049, API-08-050, API-08-051, API-08-052, API-08-132 | TK-SEC-08-001, TK-DB-08-003 | L | 13 |
| TK-BE-08-022 | PD5 | FR-08-022 Liệt kê, tìm quy tắc | FR-08-022; US-08-022; EP-08-C; API-08-025, API-08-053 | TK-SEC-08-001, TK-DB-08-003 | S | 13 |
| TK-BE-08-023 | PD5 | FR-08-023 Lập lịch đo | FR-08-023; US-08-023; EP-08-D; API-08-054, API-08-055, API-08-056, API-08-057, API-08-058 | TK-SEC-08-001, TK-DB-08-004 | S | 14 |
| TK-BE-08-024 | PD5 | FR-08-024 Chạy đo theo yêu cầu | FR-08-024; US-08-024; EP-08-D; API-08-059; EVT-08-02, EVT-08-03 | TK-SEC-08-001, TK-DB-08-004 | M | 14 |
| TK-BE-08-025 | PD5 | FR-08-025 Đo tăng dần theo sự kiện PH-06, PH-07 | FR-08-025; US-08-025; EP-08-D; API-08-130, API-08-131; EVT-08-06 | TK-SEC-08-001, TK-DB-08-005, TK-DB-08-010, TK-SPEC-06-002, TK-SPEC-07-002 | M | 15 |
| TK-BE-08-026 | PD5 | FR-08-026 Thực thi quy tắc theo lô | FR-08-026; US-08-026; EP-08-D; API-08-061, API-08-064, API-08-067; EVT-08-02, EVT-08-03, EVT-08-06 | TK-SEC-08-001, TK-DB-08-004, TK-SPEC-07-002 | L | 14 |
| TK-BE-08-027 | PD5 | FR-08-027 Đối chiếu danh mục PH-07 cho chiều hợp lệ | FR-08-027; US-08-027; EP-08-D; API-08-064 | TK-BE-08-026, TK-BE-08-032 | S | 16 |
| TK-BE-08-028 | PD5 | FR-08-028 Tính điểm có trọng số | FR-08-028; US-08-028; EP-08-D; API-08-065; EVT-08-05 | TK-DB-08-005, TK-BE-08-026 | M | 15 |
| TK-BE-08-029 | PD5 | FR-08-029 So kỳ trước, xu hướng | FR-08-029; US-08-029; EP-08-D; API-08-065, API-08-066; EVT-08-04 | TK-BE-08-028 | M | 16 |
| TK-BE-08-030 | PD5 | FR-08-030 Theo dõi tiến độ, hủy, chạy lại lần đo | FR-08-030; US-08-030; EP-08-D; API-08-060, API-08-061, API-08-062, API-08-063, API-08-067; EVT-08-03 | TK-SEC-08-001, TK-DB-08-004 | M | 14 |
| TK-BE-08-031 | PD5 | FR-08-031 Xử lý phụ thuộc không khả dụng | FR-08-031; US-08-031; EP-08-D; API-08-061; EVT-08-03, EVT-08-02 | TK-SEC-08-001, TK-DB-08-004 | M | 14 |
| TK-BE-08-032 | PD5 | FR-08-032 API kiểm tra trực tuyến bản ghi | FR-08-032; US-08-032; EP-08-E; API-08-068, API-08-069, API-08-071, API-08-072; EVT-08-13 | TK-SEC-08-001, TK-DB-08-005 | L | 15 |
| TK-BE-08-033 | PD5 | FR-08-033 Bước kiểm tra chất lượng trong luồng PH-04 | FR-08-033; US-08-033; EP-08-E; API-08-068; EVT-08-13 | TK-SEC-08-001, TK-DB-08-005 | M | 15 |
| TK-BE-08-034 | PD5 | FR-08-034 Thống kê kiểm tra trực tuyến | FR-08-034; US-08-034; EP-08-E; API-08-070; EVT-08-13 | TK-SEC-08-001, TK-DB-08-005 | S | 15 |
| TK-BE-08-035 | PD5 | FR-08-035 Cổng chất lượng đầu vào cho PH-06 | FR-08-035; US-08-035; EP-08-E; API-08-068, API-08-071; EVT-08-13 | TK-SEC-08-001, TK-DB-08-005, TK-SPEC-06-002 | S | 15 |
| TK-BE-08-036 | PD5 | FR-08-036 Ghi bản ghi lỗi, dấu vân tay, che giá trị | FR-08-036; US-08-036; EP-08-F; EVT-08-06 | TK-DB-08-006, TK-BE-08-026 | L | 15 |
| TK-BE-08-037 | PD5 | FR-08-037 Tra cứu, lọc bản ghi lỗi | FR-08-037; US-08-037; EP-08-F; API-08-073, API-08-078, API-08-129 | TK-SEC-08-001, TK-DB-08-006 | S | 14 |
| TK-BE-08-038 | PD5 | FR-08-038 Xem chi tiết bản ghi lỗi, nguồn gốc | FR-08-038; US-08-038; EP-08-F; API-08-074 | TK-SEC-08-001, TK-DB-08-006, TK-SPEC-06-002 | S | 14 |
| TK-BE-08-039 | PD5 | FR-08-039 Xuất bản ghi lỗi có duyệt khi có trường Nhạy cảm | FR-08-039; US-08-039; EP-08-F; API-08-075, API-08-076, API-08-077 | TK-SEC-08-001, TK-DB-08-006, TK-DB-08-009 | M | 14 |
| TK-BE-08-040 | PD5 | FR-08-040 Ngoại lệ chấp nhận có hạn, có duyệt | FR-08-040; US-08-040; EP-08-F; API-08-079, API-08-080, API-08-081, API-08-082, API-08-083; EVT-08-10 | TK-SEC-08-001, TK-DB-08-006 | L | 14 |
| TK-BE-08-041 | PD5 | FR-08-041 Mở phiếu khắc phục từ nhóm lỗi | FR-08-041; US-08-041; EP-08-G; API-08-078, API-08-084; EVT-08-07 | TK-SEC-08-001, TK-DB-08-007 | M | 15 |
| TK-BE-08-042 | PD5 | FR-08-042 Phân công cho tổ chức chủ quản, SLA | FR-08-042; US-08-042; EP-08-G; API-08-085, API-08-086, API-08-087; EVT-08-08 | TK-BE-08-041 | S | 16 |
| TK-BE-08-043 | PD5 | FR-08-043 Cập nhật tiến độ, trao đổi trên phiếu | FR-08-043; US-08-043; EP-08-G; API-08-086, API-08-088, API-08-089, API-08-097; EVT-08-08 | TK-SEC-08-001, TK-DB-08-007 | S | 15 |
| TK-BE-08-044 | PD5 | FR-08-044 Xác nhận đã sửa và đo lại kiểm chứng | FR-08-044; US-08-044; EP-08-G; API-08-090, API-08-091; EVT-08-08, EVT-08-09 | TK-SEC-08-001, TK-DB-08-007 | M | 15 |
| TK-BE-08-045 | PD5 | FR-08-045 Từ chối, chuyển, leo thang phiếu quá hạn | FR-08-045; US-08-045; EP-08-G; API-08-092, API-08-093, API-08-094, API-08-096; EVT-08-08 | TK-SEC-08-001, TK-DB-08-007 | M | 15 |
| TK-BE-08-046 | PD5 | FR-08-046 Chuyển lỗi bản ghi vàng sang hàng đợi PH-06 | FR-08-046; US-08-046; EP-08-G; API-08-095; EVT-08-08 | TK-SEC-08-001, TK-DB-08-007, TK-SPEC-06-002 | S | 15 |
| TK-BE-08-047 | PD5 | FR-08-047 Khai báo quy tắc cảnh báo | FR-08-047; US-08-047; EP-08-H; API-08-098, API-08-099, API-08-100 | TK-SEC-08-001, TK-DB-08-008 | S | 13 |
| TK-BE-08-048 | PD5 | FR-08-048 Phát cảnh báo qua kênh thông báo PH-13 | FR-08-048; US-08-048; EP-08-H; API-08-101; EVT-08-12 | TK-SEC-08-001, TK-DB-08-008 | S | 13 |
| TK-BE-08-049 | PD5 | FR-08-049 Xác nhận, tắt tiếng cảnh báo | FR-08-049; US-08-049; EP-08-H; API-08-101, API-08-102, API-08-103 | TK-SEC-08-001, TK-DB-08-008 | S | 13 |
| TK-BE-08-050 | PD5 | FR-08-050 Bảng điều khiển chất lượng tenant | FR-08-050; US-08-050; EP-08-I; API-08-104 | TK-SEC-08-001, TK-DB-08-005, TK-DB-08-007, TK-DB-08-008 | S | 15 |
| TK-BE-08-051 | PD5 | FR-08-051 Thẻ điểm theo đối tượng đo, miền, tổ chức | FR-08-051; US-08-051; EP-08-I; API-08-105, API-08-106 | TK-SEC-08-001, TK-DB-08-005 | S | 15 |
| TK-BE-08-052 | PD5 | FR-08-052 Sinh báo cáo kỳ | FR-08-052; US-08-052; EP-08-I; API-08-107, API-08-108, API-08-109, API-08-110 | TK-SEC-08-001, TK-DB-08-008 | S | 13 |
| TK-BE-08-053 | PD5 | FR-08-053 Duyệt và công bố báo cáo | FR-08-053; US-08-053; EP-08-I; API-08-111, API-08-112, API-08-113, API-08-114; EVT-08-11 | TK-SEC-08-001, TK-DB-08-008 | M | 13 |
| TK-BE-08-054 | PD5 | FR-08-054 Báo cáo chính thức hằng năm | FR-08-054; US-08-054; EP-08-I; API-08-059, API-08-107, API-08-115; EVT-08-11, EVT-08-14 | TK-SEC-08-001, TK-DB-08-008 | L | 13 |
| TK-BE-08-055 | PD5 | FR-08-055 Xuất báo cáo PDF, XLSX, ký số | FR-08-055; US-08-055; EP-08-I; API-08-116, API-08-117, API-08-118 | TK-SEC-08-001, TK-DB-08-008 | S | 13 |
| TK-BE-08-056 | PD5 | FR-08-056 Phân phối báo cáo, đăng ký nhận | FR-08-056; US-08-056; EP-08-I; API-08-119, API-08-120, API-08-121; EVT-08-11 | TK-SEC-08-001, TK-DB-08-008 | S | 13 |
| TK-BE-08-057 | PD5 | FR-08-057 Đẩy chỉ số sang PH-16, PH-13 | FR-08-057; US-08-057; EP-08-I; API-08-122; EVT-08-14 | TK-SEC-08-001, TK-DB-08-004, TK-DB-08-009 | S | 14 |
| TK-BE-08-058 | PD5 | FR-08-058 Tham số chất lượng theo tenant | FR-08-058; US-08-058; EP-08-J; API-08-123, API-08-124 | TK-SEC-08-001, TK-DB-08-009 | S | 14 |
| TK-BE-08-059 | PD5 | FR-08-059 Lưu giữ và dọn dữ liệu đo | FR-08-059; US-08-059; EP-08-J; API-08-125, API-08-126 | TK-SEC-08-001, TK-DB-08-009 | S | 14 |
| TK-BE-08-060 | PD5 | FR-08-060 Nhật ký kiểm toán PH-08 | FR-08-060; US-08-060; EP-08-J; API-08-127 | TK-SEC-08-001, TK-DB-08-007, TK-DB-08-009 | S | 15 |
| TK-BE-08-061 | PD5 | FR-08-061 So sánh liên tenant tổng hợp ẩn danh | FR-08-061; US-08-061; EP-08-J; API-08-128 | TK-SEC-08-001, TK-DB-08-004 | S | 14 |

: Task lane BE của PH-08

### 9.5. Giao diện màn hình (FE)

Lane FE có 21 task ở PD5; cổng kiểm chính CI-4, CI-6, CI-9. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-FE-08-00 | PD5 | Khung tính năng PH-08 trên dh-console | D03-06-PH08 (danh sách màn); D03-06-00 §2.3 | TK-SPEC-08-002, TK-FE-00-001, TK-FE-00-002, TK-FE-00-003, TK-FE-00-004, TK-FE-00-005, TK-FE-00-011, TK-FE-00-020, TK-FE-00-021, TK-FE-00-022, TK-FE-00-023, TK-FE-00-024, TK-FE-00-030, TK-FE-00-031, TK-FE-00-032, TK-FE-00-033, TK-FE-00-034, TK-FE-00-040, TK-FE-00-043, TK-FE-00-050, TK-FE-00-051, TK-FE-00-052, TK-FE-00-053, TK-FE-00-054, TK-FE-00-060, TK-FE-00-061, TK-FE-00-062, TK-FE-00-070, TK-FE-00-071, TK-FE-00-072, TK-FE-00-080, TK-FE-00-081, TK-FE-00-082, TK-FE-00-090 | S | 18 |
| TK-FE-08-01 | PD5 | UI-08-01 Tổng quan chất lượng dữ liệu | UI-08-01; FR-08-050, FR-08-051, FR-08-061 | TK-FE-08-00, TK-SPEC-08-005, TK-DS-00-406, TK-DS-00-360 | S | 19 |
| TK-FE-08-02 | PD5 | UI-08-02 Danh sách đối tượng đo | UI-08-02; FR-08-006 | TK-FE-08-00, TK-SPEC-08-005 | S | 19 |
| TK-FE-08-03 | PD5 | UI-08-03 Đăng ký đối tượng đo | UI-08-03; FR-08-001, FR-08-002, FR-08-003, FR-08-004, FR-08-005 | TK-FE-08-00, TK-SPEC-08-005, TK-DS-00-239, TK-DS-00-366, TK-DS-00-319, TK-DS-00-375 | S | 19 |
| TK-FE-08-04 | PD5 | UI-08-04 Chi tiết đối tượng đo, thẻ điểm | UI-08-04; FR-08-005, FR-08-006, FR-08-007, FR-08-024, FR-08-025, FR-08-028, FR-08-029, FR-08-032, FR-08-051, FR-08-060 | TK-FE-08-00, TK-SPEC-08-005 | S | 19 |
| TK-FE-08-05 | PD5 | UI-08-05 Hồ sơ dữ liệu | UI-08-05; FR-08-008, FR-08-009, FR-08-010, FR-08-011 | TK-FE-08-00, TK-SPEC-08-005 | S | 19 |
| TK-FE-08-06 | PD5 | UI-08-06 Danh sách bộ quy tắc | UI-08-06; FR-08-012, FR-08-015, FR-08-020, FR-08-022 | TK-FE-08-00, TK-SPEC-08-005 | S | 19 |
| TK-FE-08-07 | PD5 | UI-08-07 Trình soạn bộ quy tắc | UI-08-07; FR-08-010, FR-08-012, FR-08-013, FR-08-017 | TK-FE-08-00, TK-SPEC-08-005, TK-DS-00-363 | S | 19 |
| TK-FE-08-08 | PD5 | UI-08-08 Biểu mẫu quy tắc và chạy thử | UI-08-08; FR-08-013, FR-08-014, FR-08-015, FR-08-016 | TK-FE-08-00, TK-SPEC-08-005, TK-DS-00-365, TK-DS-00-366 | S | 19 |
| TK-FE-08-09 | PD5 | UI-08-09 Lịch sử, so sánh và duyệt phiên bản | UI-08-09; FR-08-017, FR-08-018, FR-08-019 | TK-FE-08-00, TK-SPEC-08-005, TK-DS-00-368, TK-DS-00-369 | S | 19 |
| TK-FE-08-10 | PD5 | UI-08-10 Trọng số và ngưỡng | UI-08-10; FR-08-021 | TK-FE-08-00, TK-SPEC-08-005 | S | 19 |
| TK-FE-08-11 | PD5 | UI-08-11 Lịch đo và danh sách lần đo | UI-08-11; FR-08-023, FR-08-024, FR-08-025, FR-08-030 | TK-FE-08-00, TK-SPEC-08-005 | S | 19 |
| TK-FE-08-12 | PD5 | UI-08-12 Chi tiết lần đo | UI-08-12; FR-08-026, FR-08-027, FR-08-028, FR-08-029, FR-08-030, FR-08-031 | TK-FE-08-00, TK-SPEC-08-005 | S | 19 |
| TK-FE-08-13 | PD5 | UI-08-13 Bản ghi lỗi | UI-08-13; FR-08-036, FR-08-037, FR-08-039, FR-08-041 | TK-FE-08-00, TK-SPEC-08-005, TK-DS-00-203 | S | 19 |
| TK-FE-08-14 | PD5 | UI-08-14 Chi tiết bản ghi lỗi, ngoại lệ | UI-08-14; FR-08-038, FR-08-040 | TK-FE-08-00, TK-SPEC-08-005 | S | 19 |
| TK-FE-08-15 | PD5 | UI-08-15 Hộp việc phiếu khắc phục | UI-08-15; FR-08-041, FR-08-042, FR-08-045 | TK-FE-08-00, TK-SPEC-08-005 | S | 19 |
| TK-FE-08-16 | PD5 | UI-08-16 Chi tiết phiếu khắc phục | UI-08-16; FR-08-042, FR-08-043, FR-08-044, FR-08-045, FR-08-046 | TK-FE-08-00, TK-SPEC-08-005, TK-DS-00-371 | S | 19 |
| TK-FE-08-17 | PD5 | UI-08-17 Cảnh báo chất lượng | UI-08-17; FR-08-047, FR-08-048, FR-08-049 | TK-FE-08-00, TK-SPEC-08-005 | S | 19 |
| TK-FE-08-18 | PD5 | UI-08-18 Báo cáo chất lượng | UI-08-18; FR-08-052, FR-08-053, FR-08-054, FR-08-055, FR-08-056 | TK-FE-08-00, TK-SPEC-08-005 | S | 19 |
| TK-FE-08-19 | PD5 | UI-08-19 Cài đặt chất lượng theo tenant | UI-08-19; FR-08-001, FR-08-057, FR-08-058, FR-08-059, FR-08-060 | TK-FE-08-00, TK-SPEC-08-005 | S | 19 |
| TK-FE-08-20 | PD5 | UI-08-20 Giám sát kiểm tra trực tuyến | UI-08-20; FR-08-032, FR-08-033, FR-08-034, FR-08-035 | TK-FE-08-00, TK-SPEC-08-005 | S | 19 |

: Task lane FE của PH-08

### 9.6. Tích hợp giữa phân hệ và hệ ngoài (INT)

Lane INT có 3 task ở PD5; cổng kiểm chính CI-3, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-INT-08-001 | PD5 | Tích hợp PH-08 với PH-05: FR-08-011 | FR-08-011; tham chiếu FR-05-041 | TK-BE-08-011, TK-BE-05-041 | M | 15 |
| TK-INT-08-002 | PD5 | Tích hợp PH-08 với PH-06: FR-08-002, FR-08-025, FR-08-035, FR-08-038… | FR-08-002; FR-08-025; FR-08-035; FR-08-038; FR-08-046; tham chiếu API-06-126, EVT-06-01, EVT-06-02, EVT-06-03, EVT-06-04, EVT-06-10, FR-06-010, FR-06-011… | TK-BE-08-002, TK-BE-06-006, TK-BE-08-025, TK-BE-06-022, TK-BE-06-031, TK-BE-06-030, TK-BE-08-035, TK-BE-06-013, TK-BE-06-010, TK-BE-06-011, TK-BE-06-012, TK-BE-08-038, TK-BE-06-043, TK-BE-08-046, TK-BE-06-027 | M | 16 |
| TK-INT-08-003 | PD5 | Tích hợp PH-08 với PH-07: FR-08-003, FR-08-025, FR-08-026, FR-08-027 | FR-08-003; FR-08-025; FR-08-026; FR-08-027; tham chiếu EVT-07-03, EVT-07-05, EVT-07-10, FR-07-026, FR-07-027, FR-07-028, FR-07-046, FR-07-048… | TK-BE-08-003, TK-BE-07-052, TK-BE-07-048, TK-BE-08-025, TK-BE-07-015, TK-BE-07-009, TK-BE-07-016, TK-BE-07-028, TK-BE-08-027, TK-BE-07-046, TK-BE-07-027 | M | 17 |

: Task lane INT của PH-08

### 9.7. Kiểm thử và đánh giá (QA)

Lane QA có 36 task ở PD5; cổng kiểm chính CI-9, RG-2, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-QA-08-01 | PD5 | TS-08-01 Miền chất lượng, chủ quản và cán bộ phụ trách | TS-08-01; TC-08-001…005; FR-08-001; UI-08-19 | TK-QA-00-101, TK-QA-00-102, TK-BE-08-001, TK-FE-08-19 | M | 20 |
| TK-QA-08-02 | PD5 | TS-08-02 Đăng ký đối tượng đo từ PH-06, PH-07, PH-05 và khai báo CDE | TS-08-02; TC-08-006…014; FR-08-002, FR-08-003, FR-08-004, FR-08-005; UI-08-03, UI-08-04 | TK-QA-00-101, TK-QA-00-102, TK-BE-08-002, TK-BE-08-003, TK-BE-08-004, TK-BE-08-005, TK-FE-08-03, TK-FE-08-04 | M | 20 |
| TK-QA-08-03 | PD5 | TS-08-03 Tìm, xem, ngừng và khôi phục đối tượng đo | TS-08-03; TC-08-015…018; FR-08-006, FR-08-007, FR-08-059; UI-08-02, UI-08-04 | TK-QA-00-101, TK-QA-00-102, TK-BE-08-006, TK-BE-08-007, TK-BE-08-059, TK-FE-08-02, TK-FE-08-04 | M | 20 |
| TK-QA-08-04 | PD5 | TS-08-04 Hồ sơ dữ liệu và gợi ý quy tắc | TS-08-04; TC-08-019…023; FR-08-008, FR-08-009, FR-08-010, FR-08-011, FR-08-013, FR-08-016; UI-08-05 | TK-QA-00-101, TK-QA-00-102, TK-BE-08-008, TK-BE-08-009, TK-BE-08-010, TK-BE-08-013, TK-BE-08-016, TK-FE-08-05 | M | 20 |
| TK-QA-08-05 | PD5 | TS-08-05 Soạn bộ quy tắc và định nghĩa quy tắc theo chiều | TS-08-05; TC-08-024…029; FR-08-012, FR-08-013, FR-08-022; UI-08-06, UI-08-07, UI-08-08 | TK-QA-00-101, TK-QA-00-102, TK-BE-08-012, TK-BE-08-013, TK-BE-08-022, TK-FE-08-06, TK-FE-08-07, TK-FE-08-08 | M | 20 |
| TK-QA-08-06 | PD5 | TS-08-06 Quy tắc nâng cao, thư viện mẫu và chạy thử | TS-08-06; TC-08-030…036; FR-08-013, FR-08-014, FR-08-015, FR-08-016; UI-08-06, UI-08-08 | TK-QA-00-101, TK-QA-00-102, TK-BE-08-013, TK-BE-08-014, TK-BE-08-015, TK-BE-08-016, TK-FE-08-06, TK-FE-08-08 | M | 20 |
| TK-QA-08-07 | PD5 | TS-08-07 Gửi duyệt, duyệt, kích hoạt và ngừng bộ quy tắc | TS-08-07; TC-08-037…041; FR-08-017, FR-08-018; UI-08-09, UI-08-19 | TK-QA-00-101, TK-QA-00-102, TK-BE-08-017, TK-BE-08-018, TK-FE-08-09, TK-FE-08-19 | M | 20 |
| TK-QA-08-08 | PD5 | TS-08-08 So sánh phiên bản, sao chép, nhập và xuất bộ quy tắc | TS-08-08; TC-08-042…044; FR-08-019, FR-08-020; UI-08-06, UI-08-09 | TK-QA-00-101, TK-QA-00-102, TK-BE-08-019, TK-BE-08-020, TK-FE-08-06, TK-FE-08-09 | M | 20 |
| TK-QA-08-09 | PD5 | TS-08-09 Cấu hình trọng số và ngưỡng có duyệt | TS-08-09; TC-08-045…153; FR-08-021, FR-08-028; UI-08-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-08-021, TK-BE-08-028, TK-FE-08-10 | M | 20 |
| TK-QA-08-10 | PD5 | TS-08-10 Lập lịch đo, đo theo yêu cầu, theo dõi và hủy | TS-08-10; TC-08-049…055; FR-08-023, FR-08-024, FR-08-030; UI-08-04, UI-08-11, UI-08-12 | TK-QA-00-101, TK-QA-00-102, TK-BE-08-023, TK-BE-08-024, TK-BE-08-030, TK-FE-08-04, TK-FE-08-11, TK-FE-08-12 | M | 20 |
| TK-QA-08-11 | PD5 | TS-08-11 Đo theo lô, đối chiếu danh mục PH-07 và ghi bản ghi lỗi | TS-08-11; TC-08-056…061; FR-08-006, FR-08-008, FR-08-026, FR-08-027, FR-08-036; UI-08-12 | TK-QA-00-101, TK-QA-00-102, TK-BE-08-006, TK-BE-08-008, TK-BE-08-027, TK-BE-08-036, TK-FE-08-12 | M | 20 |
| TK-QA-08-12 | PD5 | TS-08-12 Tính điểm có trọng số, so kỳ trước và xu hướng | TS-08-12; TC-08-062…070; FR-08-007, FR-08-028, FR-08-029, FR-08-031, FR-08-040; UI-08-04, UI-08-12 | TK-QA-00-101, TK-QA-00-102, TK-BE-08-007, TK-BE-08-029, TK-BE-08-031, TK-BE-08-040, TK-FE-08-04, TK-FE-08-12 | M | 20 |
| TK-QA-08-13 | PD5 | TS-08-13 Xử lý phụ thuộc không khả dụng khi đo | TS-08-13; TC-08-071…075; FR-08-006, FR-08-027, FR-08-031, FR-08-057; UI-08-12 | TK-QA-00-101, TK-QA-00-102, TK-BE-08-006, TK-BE-08-027, TK-BE-08-031, TK-BE-08-057, TK-FE-08-12 | M | 20 |
| TK-QA-08-14 | PD5 | TS-08-14 Đo tăng dần theo sự kiện PH-06, PH-07 | TS-08-14; TC-08-076…078; FR-08-002, FR-08-025 | TK-QA-00-101, TK-QA-00-102, TK-BE-08-002, TK-BE-08-025 | M | 16 |
| TK-QA-08-15 | PD5 | TS-08-15 Kiểm tra trực tuyến bản ghi và bước trong luồng PH-04 | TS-08-15; TC-08-079…083; FR-08-032, FR-08-033; UI-08-20 | TK-QA-00-101, TK-QA-00-102, TK-BE-08-032, TK-BE-08-033, TK-FE-08-20 | M | 20 |
| TK-QA-08-16 | PD5 | TS-08-16 Cổng chất lượng cho PH-06 và giám sát kiểm tra trực tuyến | TS-08-16; TC-08-084…086; FR-08-032, FR-08-034, FR-08-035; UI-08-20 | TK-QA-00-101, TK-QA-00-102, TK-BE-08-032, TK-BE-08-034, TK-BE-08-035, TK-FE-08-20 | M | 20 |
| TK-QA-08-17 | PD5 | TS-08-17 Tra cứu, xem chi tiết và xuất bản ghi lỗi | TS-08-17; TC-08-087…091; FR-08-037, FR-08-038, FR-08-039; UI-08-13, UI-08-14 | TK-QA-00-101, TK-QA-00-102, TK-BE-08-037, TK-BE-08-038, TK-BE-08-039, TK-FE-08-13, TK-FE-08-14 | M | 20 |
| TK-QA-08-18 | PD5 | TS-08-18 Ngoại lệ chấp nhận có hạn và có duyệt | TS-08-18; TC-08-092…094; FR-08-040; UI-08-14 | TK-QA-00-101, TK-QA-00-102, TK-BE-08-040, TK-FE-08-14 | M | 20 |
| TK-QA-08-19 | PD5 | TS-08-19 Mở phiếu khắc phục, phân công và theo dõi SLA | TS-08-19; TC-08-095…098; FR-08-041, FR-08-042; UI-08-13, UI-08-15 | TK-QA-00-101, TK-QA-00-102, TK-BE-08-042, TK-FE-08-13, TK-FE-08-15 | M | 20 |
| TK-QA-08-20 | PD5 | TS-08-20 Nhận, xử lý và cập nhật tiến độ phiếu khắc phục | TS-08-20; TC-08-099…100; FR-08-043; UI-08-15, UI-08-16 | TK-QA-00-101, TK-QA-00-102, TK-BE-08-043, TK-FE-08-15, TK-FE-08-16 | M | 20 |
| TK-QA-08-21 | PD5 | TS-08-21 Báo đã sửa, đo lại kiểm chứng và xác nhận phiếu | TS-08-21; TC-08-101…104; FR-08-014, FR-08-044; UI-08-16 | TK-QA-00-101, TK-QA-00-102, TK-BE-08-014, TK-BE-08-044, TK-FE-08-16 | M | 20 |
| TK-QA-08-22 | PD5 | TS-08-22 Từ chối, chuyển, leo thang phiếu và chuyển lỗi bản ghi vàng sang PH-06 | TS-08-22; TC-08-105…107; FR-08-045, FR-08-046; UI-08-15, UI-08-16 | TK-QA-00-101, TK-QA-00-102, TK-BE-08-045, TK-BE-08-046, TK-FE-08-15, TK-FE-08-16 | M | 20 |
| TK-QA-08-23 | PD5 | TS-08-23 Khai báo, phát và xử lý cảnh báo chất lượng | TS-08-23; TC-08-108…110; FR-08-047, FR-08-048, FR-08-049; UI-08-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-08-047, TK-BE-08-048, TK-BE-08-049, TK-FE-08-17 | M | 20 |
| TK-QA-08-24 | PD5 | TS-08-24 Bảng điều khiển, thẻ điểm và so sánh liên tenant | TS-08-24; TC-08-111…114; FR-08-010, FR-08-050, FR-08-051, FR-08-061; UI-08-01, UI-08-04 | TK-QA-00-101, TK-QA-00-102, TK-BE-08-010, TK-BE-08-050, TK-BE-08-051, TK-BE-08-061, TK-FE-08-01, TK-FE-08-04 | M | 20 |
| TK-QA-08-25 | PD5 | TS-08-25 Báo cáo kỳ, duyệt, công bố và báo cáo chính thức hằng năm | TS-08-25; TC-08-115…119; FR-08-024, FR-08-052, FR-08-053, FR-08-054; UI-08-18 | TK-QA-00-101, TK-QA-00-102, TK-BE-08-024, TK-BE-08-052, TK-BE-08-053, TK-BE-08-054, TK-FE-08-18 | M | 20 |
| TK-QA-08-26 | PD5 | TS-08-26 Xuất, ký số, phân phối báo cáo và đẩy chỉ số sang PH-16, PH-13 | TS-08-26; TC-08-120…123; FR-08-012, FR-08-055, FR-08-056, FR-08-057; UI-08-18 | TK-QA-00-101, TK-QA-00-102, TK-BE-08-012, TK-BE-08-055, TK-BE-08-056, TK-BE-08-057, TK-FE-08-18 | M | 20 |
| TK-QA-08-27 | PD5 | TS-08-27 Tham số tenant, lưu giữ dữ liệu đo và nhật ký kiểm toán | TS-08-27; TC-08-124…129; FR-08-058, FR-08-059, FR-08-060; UI-08-04, UI-08-19 | TK-QA-00-101, TK-QA-00-102, TK-BE-08-058, TK-BE-08-059, TK-BE-08-060, TK-FE-08-04, TK-FE-08-19 | M | 20 |
| TK-QA-08-28 | PD5 | TS-08-28 Cô lập tenant: API, RLS, Kafka, bộ đệm trực tuyến | TS-08-28; TC-08-130…133; FR-08-005, FR-08-006, FR-08-016, FR-08-017, FR-08-032, FR-08-037, FR-08-051, FR-08-057… | TK-QA-00-101, TK-QA-00-102, TK-BE-08-005, TK-BE-08-006, TK-BE-08-016, TK-BE-08-017, TK-BE-08-032, TK-BE-08-037, TK-BE-08-051, TK-BE-08-057, TK-BE-08-060 | M | 16 |
| TK-QA-08-29 | PD5 | TS-08-29 Phân quyền theo ma trận PERM-08, bốn mắt và tài khoản máy | TS-08-29; TC-08-134…136; FR-08-001, FR-08-011, FR-08-017, FR-08-021, FR-08-032, FR-08-039, FR-08-040, FR-08-050… | TK-QA-00-101, TK-QA-00-102, TK-BE-08-001, TK-BE-08-011, TK-BE-08-017, TK-BE-08-021, TK-BE-08-032, TK-BE-08-039, TK-BE-08-040, TK-BE-08-050, TK-BE-08-051, TK-BE-08-053, TK-BE-08-060 | M | 16 |
| TK-QA-08-30 | PD5 | TS-08-30 Bản ghi lỗi: dấu vân tay, che giá trị và không lộ dữ liệu Nhạy cảm | TS-08-30; TC-08-137…140; FR-08-005, FR-08-016, FR-08-029, FR-08-036, FR-08-038 | TK-QA-00-101, TK-QA-00-102, TK-BE-08-005, TK-BE-08-016, TK-BE-08-029, TK-BE-08-036, TK-BE-08-038 | M | 17 |
| TK-QA-08-31 | PD5 | TS-08-31 Kiểm toán và truy vết xuyên suốt | TS-08-31; TC-08-141…142; FR-08-001, FR-08-015, FR-08-018, FR-08-020, FR-08-021, FR-08-040, FR-08-044, FR-08-053…; UI-08-04 | TK-QA-00-101, TK-QA-00-102, TK-BE-08-001, TK-BE-08-015, TK-BE-08-018, TK-BE-08-020, TK-BE-08-021, TK-BE-08-040, TK-BE-08-044, TK-BE-08-053, TK-BE-08-058, TK-BE-08-060, TK-FE-08-04 | M | 20 |
| TK-QA-08-32 | PD5 | TS-08-32 Hiệu năng kiểm tra trực tuyến | TS-08-32; TC-08-143…145; FR-08-001, FR-08-002, FR-08-005, FR-08-006, FR-08-027, FR-08-032 | TK-QA-00-101, TK-QA-00-102, TK-BE-08-002, TK-BE-08-005, TK-BE-08-006, TK-BE-08-027 | M | 17 |
| TK-QA-08-33 | PD5 | TS-08-33 Hiệu năng đo lô, hồ sơ, bảng điều khiển và báo cáo | TS-08-33; TC-08-146…148; FR-08-003, FR-08-004, FR-08-008, FR-08-010, FR-08-011, FR-08-012, FR-08-013, FR-08-014… | TK-QA-00-101, TK-QA-00-102, TK-BE-08-003, TK-BE-08-004, TK-BE-08-008, TK-BE-08-010, TK-BE-08-011, TK-BE-08-012, TK-BE-08-013, TK-BE-08-014, TK-BE-08-019, TK-BE-08-026, TK-BE-08-037, TK-BE-08-044, TK-BE-08-050, TK-BE-08-052, TK-BE-08-055 | M | 16 |
| TK-QA-08-34 | PD5 | TS-08-34 Tái lập, chịu lỗi và giao sự kiện | TS-08-34; TC-08-149…150; FR-08-007, FR-08-008, FR-08-009, FR-08-015, FR-08-018, FR-08-023, FR-08-026, FR-08-028 | TK-QA-00-101, TK-QA-00-102, TK-BE-08-007, TK-BE-08-008, TK-BE-08-009, TK-BE-08-015, TK-BE-08-018, TK-BE-08-023, TK-BE-08-028 | M | 16 |
| TK-QA-08-35 | PD5 | TS-08-35 Vòng đầy đủ và truy cập giao diện | TS-08-35; TC-08-151…152; FR-08-023, FR-08-026, FR-08-028, FR-08-036, FR-08-041, FR-08-044, FR-08-050, FR-08-052…; UI-08-01, UI-08-11, UI-08-12, UI-08-13, UI-08-16, UI-08-18 | TK-QA-00-101, TK-QA-00-102, TK-BE-08-023, TK-BE-08-028, TK-BE-08-036, TK-BE-08-041, TK-BE-08-044, TK-BE-08-050, TK-BE-08-052, TK-BE-08-053, TK-FE-08-01, TK-FE-08-11, TK-FE-08-12, TK-FE-08-13, TK-FE-08-16, TK-FE-08-18 | M | 20 |
| TK-QA-08-99 | PD5 | Chuẩn bị UAT và hồi quy PH-08 | D05-02-PH08 (UAT); D05-01 RG-2 | TK-QA-08-01, TK-QA-08-02, TK-QA-08-03, TK-QA-08-04, TK-QA-08-05, TK-QA-08-06, TK-QA-08-07, TK-QA-08-08, TK-QA-08-09, TK-QA-08-10, TK-QA-08-11, TK-QA-08-12, TK-QA-08-13, TK-QA-08-14, TK-QA-08-15, TK-QA-08-16, TK-QA-08-17, TK-QA-08-18, TK-QA-08-19, TK-QA-08-20, TK-QA-08-21, TK-QA-08-22, TK-QA-08-23, TK-QA-08-24, TK-QA-08-25, TK-QA-08-26, TK-QA-08-27, TK-QA-08-28, TK-QA-08-29, TK-QA-08-30, TK-QA-08-31, TK-QA-08-32, TK-QA-08-33, TK-QA-08-34, TK-QA-08-35, TK-SEC-08-002 | S | 21 |

: Task lane QA của PH-08

### 9.8. Vận hành, quan sát, tài liệu vận hành (OPS)

Lane OPS có 2 task ở PD5; cổng kiểm chính RG-4. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-OPS-08-001 | PD5 | Quan sát PH-08: metric, dashboard, cảnh báo | NFR-08; D03-09 | TK-BE-08-000, TK-OPS-00-101 | S | 10 |
| TK-OPS-08-002 | PD5 | Runbook và tham số vận hành PH-08 | D02-03-PH08 mục 8.2; D03-09 | TK-BE-08-002, TK-BE-08-003, TK-BE-08-004, TK-BE-08-005, TK-BE-08-006, TK-BE-08-007, TK-BE-08-008, TK-BE-08-009, TK-BE-08-010, TK-BE-08-012, TK-BE-08-013, TK-BE-08-014, TK-BE-08-015, TK-BE-08-016, TK-BE-08-017, TK-BE-08-018, TK-BE-08-019, TK-BE-08-020, TK-BE-08-021, TK-BE-08-022, TK-BE-08-023, TK-BE-08-024, TK-BE-08-025, TK-BE-08-027, TK-BE-08-029, TK-BE-08-030, TK-BE-08-031, TK-BE-08-033, TK-BE-08-034, TK-BE-08-035, TK-BE-08-036, TK-BE-08-037, TK-BE-08-038, TK-BE-08-039, TK-BE-08-040, TK-BE-08-042, TK-BE-08-043, TK-BE-08-044, TK-BE-08-045, TK-BE-08-046, TK-BE-08-047, TK-BE-08-048, TK-BE-08-049, TK-BE-08-050, TK-BE-08-051, TK-BE-08-052, TK-BE-08-053, TK-BE-08-054, TK-BE-08-055, TK-BE-08-056, TK-BE-08-057, TK-BE-08-058, TK-BE-08-059, TK-BE-08-060, TK-BE-08-061, TK-OPS-08-001 | S | 17 |

: Task lane OPS của PH-08

## 10. PH-09 · dh-data

Phân hệ có 166 task, phase chính PD4; theo lane: SPEC 5, DB 15, SEC 3, BE 65, FE 23, INT 2, QA 50, OPS 3.

### 10.1. Đặc tả máy đọc và hợp đồng (SPEC)

Lane SPEC có 5 task ở PD0, PD3; cổng kiểm chính G1, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SPEC-09-001 | PD0 | Gói đặc tả PH-09: goi.yaml, tóm tắt, AGENTS.md phân hệ | K-GOI-DAC-TA; D02-03-PH09; D03-02-PH09 | TK-SPEC-00-101, TK-SPEC-00-104 | S | 3 |
| TK-SPEC-09-002 | PD0 | Khóa hợp đồng PH-09: OpenAPI và AsyncAPI sạch lint | D03-04-PH09; 03-thiet-ke/api/ph09/ | TK-SPEC-09-001, TK-SPEC-00-105, TK-SPEC-00-102 | M | 4 |
| TK-SPEC-09-003 | PD3 | DDL PH-09 chạy được và changelog Liquibase | D03-03-PH09; 03-thiet-ke/csdl/ph09/ | TK-SPEC-09-001, TK-SPEC-00-102 | S | 4 |
| TK-SPEC-09-004 | PD3 | features.json và Gherkin chạy được PH-09 | D02-05 backlog/gherkin/us-09.feature; D05-02-PH09 | TK-SPEC-09-002, TK-SPEC-09-003 | M | 5 |
| TK-SPEC-09-005 | PD3 | Quyết định sẵn sàng PH-09 (san-sang.md) | Câu hỏi mở các tập PH09; datahub/spec/PH07/san-sang.md (mẫu) | TK-SPEC-09-004 | S | 6 |

: Task lane SPEC của PH-09

### 10.2. Cơ sở dữ liệu và lớp truy cập dữ liệu (DB)

Lane DB có 15 task ở PD4; cổng kiểm chính CI-2, CI-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-DB-09-001 | PD4 | Khung schema PH-09: vai, schema, hàm dùng chung, RLS phiên | D03-03-PH09 chương 1, 4 | TK-BE-09-000 | S | 10 |
| TK-DB-09-002 | PD4 | Bảng data_class, block_label, personal_data_category, data_element, element_classification | D03-03-PH09 (bảng data_class, block_label, personal_data_category…); tệp 09-0010-classification.sql; phục vụ FR-09-001… | TK-DB-09-001 | M | 11 |
| TK-DB-09-003 | PD4 | Bảng classification_change, detector_rule, scan_run, scan_finding, contract_level | D03-03-PH09 (bảng classification_change, detector_rule, scan_run…); tệp 09-0010-classification.sql; phục vụ FR-09-004… | TK-DB-09-002 | M | 12 |
| TK-DB-09-004 | PD4 | Bảng legal_document, legal_basis, processing_activity, activity_link | D03-03-PH09 (bảng legal_document, legal_basis, processing_activity…); tệp 09-0020-ropa.sql; phục vụ FR-09-009… | TK-DB-09-001 | M | 11 |
| TK-DB-09-005 | PD4 | Bảng purpose, purpose_element, access_request, purpose_grant, grant_condition | D03-03-PH09 (bảng purpose, purpose_element, access_request…); tệp 09-0030-purpose.sql; phục vụ FR-09-014… | TK-DB-09-004, TK-DB-09-002 | M | 12 |
| TK-DB-09-006 | PD4 | Bảng policy_bundle, usage_counter, usage_anomaly | D03-03-PH09 (bảng policy_bundle, usage_counter, usage_anomaly); tệp 09-0030-purpose.sql; phục vụ FR-09-018… | TK-DB-09-005 | S | 13 |
| TK-DB-09-007 | PD4 | Bảng mask_type, mask_policy, mask_rule, mask_simulation, reveal_grant | D03-03-PH09 (bảng mask_type, mask_policy, mask_rule…); tệp 09-0040-masking.sql; phục vụ FR-09-023… | TK-DB-09-001 | M | 11 |
| TK-DB-09-008 | PD4 | Bảng log_mask_config, leak_finding | D03-03-PH09 (bảng log_mask_config, leak_finding); tệp 09-0040-masking.sql; phục vụ FR-09-014… | TK-DB-09-001 | S | 11 |
| TK-DB-09-009 | PD4 | Bảng pseudonym_domain, pseudonym_key, reidentification_request, anonymization_config, anonymization_job | D03-03-PH09 (bảng pseudonym_domain, pseudonym_key, reidentification_request…); tệp 09-0050-pseudonym.sql; phục vụ FR-09-031… | TK-DB-09-005 | M | 13 |
| TK-DB-09-010 | PD4 | Bảng risk_report, anonymized_dataset | D03-03-PH09 (bảng risk_report, anonymized_dataset); tệp 09-0050-pseudonym.sql; phục vụ FR-09-037… | TK-DB-09-009 | S | 14 |
| TK-DB-09-011 | PD4 | Bảng retention_schedule, retention_schedule_line, retention_task, legal_hold, tenant_shred_request | D03-03-PH09 (bảng retention_schedule, retention_schedule_line, retention_task…); tệp 09-0060-retention.sql; phục vụ FR-09-018… | TK-DB-09-001 | M | 11 |
| TK-DB-09-012 | PD4 | Bảng subject_request, subject_verification, subject_task, consent_template, consent_record | D03-03-PH09 (bảng subject_request, subject_verification, subject_task…); tệp 09-0070-dsr-consent.sql; phục vụ FR-09-045… | TK-DB-09-005 | M | 13 |
| TK-DB-09-013 | PD4 | Bảng dpia_record, breach_case, breach_notification, breach_action | D03-03-PH09 (bảng dpia_record, breach_case, breach_notification…); tệp 09-0080-dpia-breach.sql; phục vụ FR-09-055… | TK-DB-09-004 | M | 12 |
| TK-DB-09-014 | PD4 | Bảng privacy_audit_event, compliance_report, tenant_setting, outbox_event, inbox_event | D03-03-PH09 (bảng privacy_audit_event, compliance_report, tenant_setting…); tệp 09-0090-ops.sql; phục vụ FR-09-013… | TK-DB-09-001 | M | 11 |
| TK-DB-09-090 | PD4 | Dữ liệu khởi tạo, quyền vai CSDL, kiểm cách ly toàn schema PH-09 | D03-03-PH09 chương 4, 5; 03-thiet-ke/csdl/ph09/test | TK-DB-09-003, TK-DB-09-006, TK-DB-09-007, TK-DB-09-008, TK-DB-09-010, TK-DB-09-011, TK-DB-09-012, TK-DB-09-013, TK-DB-09-014 | S | 15 |

: Task lane DB của PH-09

### 10.3. Bảo mật và phân quyền (SEC)

Lane SEC có 3 task ở PD4, PD5; cổng kiểm chính CI-2, CI-7, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SEC-09-001 | PD4 | Chính sách quyền PH-09: vai trò Keycloak, Rego PERM-09-* | D02-08 (PH-09); D03-07 | TK-SEC-00-105, TK-SPEC-09-002 | S | 5 |
| TK-SEC-09-002 | PD4 | Kiểm thử bảo mật PH-09 | D05-01; D05-02-PH09 (ca bảo mật); D03-07 | TK-BE-09-005, TK-BE-09-007, TK-BE-09-008, TK-BE-09-009, TK-BE-09-010, TK-BE-09-013, TK-BE-09-015, TK-BE-09-016, TK-BE-09-017, TK-BE-09-018, TK-BE-09-019, TK-BE-09-020, TK-BE-09-021, TK-BE-09-022, TK-BE-09-024, TK-BE-09-025, TK-BE-09-026, TK-BE-09-027, TK-BE-09-028, TK-BE-09-029, TK-BE-09-030, TK-BE-09-031, TK-BE-09-032, TK-BE-09-033, TK-BE-09-034, TK-BE-09-035, TK-BE-09-036, TK-BE-09-037, TK-BE-09-040, TK-BE-09-041, TK-BE-09-042, TK-BE-09-043, TK-BE-09-044, TK-BE-09-045, TK-BE-09-046, TK-BE-09-047, TK-BE-09-048, TK-BE-09-049, TK-BE-09-050, TK-BE-09-051, TK-BE-09-052, TK-BE-09-053, TK-BE-09-055, TK-BE-09-056, TK-BE-09-058, TK-BE-09-059, TK-BE-09-060, TK-BE-09-061, TK-BE-09-062, TK-BE-09-064, TK-FE-09-01, TK-FE-09-02, TK-FE-09-03, TK-FE-09-04, TK-FE-09-05, TK-FE-09-06, TK-FE-09-07, TK-FE-09-08, TK-FE-09-09, TK-FE-09-10, TK-FE-09-11, TK-FE-09-12, TK-FE-09-13, TK-FE-09-14, TK-FE-09-15, TK-FE-09-16, TK-FE-09-17, TK-FE-09-18, TK-FE-09-19, TK-FE-09-20, TK-FE-09-21, TK-FE-09-22 | M | 20 |
| TK-SEC-09-003 | PD5 | Kiểm thử bảo mật PH-09 (phần PD5) | D05-01; D05-02-PH09 (ca bảo mật); D03-07 | TK-BE-09-039, TK-BE-09-054, TK-BE-09-057, TK-BE-09-063 | M | 16 |

: Task lane SEC của PH-09

### 10.4. Backend và API (BE)

Lane BE có 65 task ở PD4, PD5; cổng kiểm chính CI-1…CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-BE-09-000 | PD4 | Khung mô-đun PH-09 trong dh-data | D03-02-PH09; D04-01 §3.2 | TK-BE-00-124, TK-SPEC-09-005, TK-BE-00-001, TK-BE-00-002, TK-BE-00-003, TK-BE-00-004, TK-BE-00-005, TK-BE-00-010, TK-BE-00-011, TK-BE-00-012, TK-BE-00-020, TK-BE-00-021, TK-BE-00-022, TK-BE-00-023, TK-BE-00-024, TK-BE-00-030, TK-BE-00-031, TK-BE-00-032, TK-BE-00-033, TK-BE-00-034, TK-BE-00-040, TK-BE-00-041, TK-BE-00-042, TK-BE-00-043, TK-BE-00-050, TK-BE-00-051, TK-BE-00-052, TK-BE-00-053, TK-BE-00-054, TK-BE-00-060, TK-BE-00-061, TK-BE-00-062, TK-BE-00-070, TK-BE-00-071, TK-BE-00-072, TK-BE-00-080, TK-BE-00-081, TK-BE-00-082, TK-BE-00-090, TK-BE-00-091, TK-BE-00-092, TK-BE-00-093 | S | 9 |
| TK-BE-09-001 | PD4 | FR-09-001 Quản lý danh mục mức phân loại và nhãn chặn bí mật nhà nước | FR-09-001; US-09-001; EP-09-A; API-09-001, API-09-002 | TK-SEC-09-001, TK-DB-09-002 | S | 12 |
| TK-BE-09-002 | PD4 | FR-09-002 Quản lý danh mục loại dữ liệu cá nhân | FR-09-002; US-09-002; EP-09-A; API-09-007, API-09-008, API-09-009 | TK-SEC-09-001, TK-DB-09-002 | S | 12 |
| TK-BE-09-003 | PD4 | FR-09-003 Đăng ký phần tử dữ liệu từ phân hệ, lược đồ API, topic và khai báo MVP | FR-09-003; US-09-003; EP-09-A; API-09-010, API-09-011, API-09-012, API-09-013, API-09-014, API-09-243 | TK-SEC-09-001, TK-DB-09-002 | M | 12 |
| TK-BE-09-004 | PD4 | FR-09-004 Đề xuất, xác nhận phân loại trường (hạ mức cần bốn mắt) | FR-09-004; US-09-004; EP-09-A; API-09-015, API-09-016, API-09-017, API-09-018; EVT-09-01, EVT-09-03 | TK-DB-09-003, TK-BE-09-003, TK-SPEC-06-002 | L | 13 |
| TK-BE-09-005 | PD4 | FR-09-005 Quét phát hiện trường nghi dữ liệu cá nhân chưa phân loại | FR-09-005; US-09-005; EP-09-A; API-09-020, API-09-021, API-09-022, API-09-023, API-09-024, API-09-025, API-09-026; EVT-09-02 | TK-SEC-09-001, TK-DB-09-003 | M | 13 |
| TK-BE-09-006 | PD4 | FR-09-006 Tính và công bố mức phân loại của hợp đồng API, topic, luồng | FR-09-006; US-09-006; EP-09-A; API-09-027, API-09-028, API-09-029; EVT-09-03 | TK-BE-09-004 | S | 14 |
| TK-BE-09-007 | PD4 | FR-09-007 Chặn dữ liệu bí mật nhà nước đi qua Datahub | FR-09-007; US-09-007; EP-09-A; API-09-003, API-09-004, API-09-005, API-09-006, API-09-231; EVT-09-14 | TK-BE-09-001 | M | 13 |
| TK-BE-09-008 | PD4 | FR-09-008 Tra cứu, xuất danh mục phân loại và lịch sử thay đổi | FR-09-008; US-09-008; EP-09-A; API-09-010, API-09-019, API-09-030, API-09-031 | TK-SEC-09-001, TK-DB-09-001 | S | 11 |
| TK-BE-09-009 | PD4 | FR-09-009 Lập hoạt động xử lý dữ liệu cá nhân | FR-09-009; US-09-009; EP-09-B; API-09-032, API-09-033, API-09-034, API-09-035 | TK-DB-09-003, TK-BE-09-002, TK-BE-09-012 | S | 13 |
| TK-BE-09-010 | PD4 | FR-09-010 Duyệt, phiên bản hóa hoạt động xử lý | FR-09-010; US-09-010; EP-09-B; API-09-036, API-09-037, API-09-038, API-09-039, API-09-040; EVT-09-04 | TK-SEC-09-001, TK-DB-09-004 | M | 12 |
| TK-BE-09-011 | PD4 | FR-09-011 Liên kết hoạt động xử lý với trường, API, topic, luồng | FR-09-011; US-09-011; EP-09-B; API-09-041, API-09-042, API-09-043, API-09-044 | TK-SEC-09-001, TK-DB-09-004 | S | 12 |
| TK-BE-09-012 | PD4 | FR-09-012 Quản lý danh mục cơ sở pháp lý và căn cứ văn bản | FR-09-012; US-09-012; EP-09-B; API-09-045, API-09-046, API-09-047, API-09-048, API-09-049, API-09-050 | TK-SEC-09-001, TK-DB-09-004 | S | 12 |
| TK-BE-09-013 | PD4 | FR-09-013 Xuất sổ hoạt động xử lý theo mẫu | FR-09-013; US-09-013; EP-09-B; API-09-051, API-09-052, API-09-053 | TK-SEC-09-001, TK-DB-09-014 | S | 12 |
| TK-BE-09-014 | PD4 | FR-09-014 Quản lý danh mục mục đích khai thác | FR-09-014; US-09-014; EP-09-C; API-09-054, API-09-055, API-09-056, API-09-057 | TK-DB-09-005, TK-DB-09-008, TK-BE-09-012 | S | 13 |
| TK-BE-09-015 | PD4 | FR-09-015 Lập yêu cầu khai thác theo mục đích | FR-09-015; US-09-015; EP-09-C; API-09-058, API-09-059, API-09-060, API-09-061, API-09-062, API-09-063; EVT-09-05 | TK-SEC-09-001, TK-DB-09-005 | M | 13 |
| TK-BE-09-016 | PD4 | FR-09-016 Thẩm định, chấp thuận có điều kiện hoặc từ chối yêu cầu khai thác | FR-09-016; US-09-016; EP-09-C; API-09-064, API-09-065, API-09-066; EVT-09-06 | TK-SEC-09-001, TK-DB-09-005 | M | 13 |
| TK-BE-09-017 | PD4 | FR-09-017 Gia hạn, sửa, tạm dừng, thu hồi chấp thuận và tự hết hạn | FR-09-017; US-09-017; EP-09-C; API-09-067, API-09-068, API-09-069, API-09-070, API-09-071, API-09-072, API-09-073; EVT-09-06, EVT-09-07, EVT-09-08, EVT-09-09, EVT-09-10 | TK-SEC-09-001, TK-DB-09-005 | M | 13 |
| TK-BE-09-018 | PD4 | FR-09-018 Đồng bộ chấp thuận và chính sách sang bundle OPA có ký | FR-09-018; US-09-018; EP-09-C; API-09-074, API-09-075, API-09-076, API-09-077, API-09-078, API-09-233; EVT-09-11 | TK-SEC-09-001, TK-DB-09-006, TK-DB-09-011 | M | 14 |
| TK-BE-09-019 | PD4 | FR-09-019 Quyết định mục đích trực tuyến cho điểm thực thi (data plane) | FR-09-019; US-09-019; EP-09-C; API-09-227 | TK-SEC-09-001, TK-DB-09-006 | M | 14 |
| TK-BE-09-020 | PD4 | FR-09-020 Phát hiện khai thác vượt mục đích, vượt hạn ngạch | FR-09-020; US-09-020; EP-09-C; API-09-079, API-09-080, API-09-081, API-09-082, API-09-083, API-09-084, API-09-085, API-09-237; EVT-09-13 | TK-SEC-09-001, TK-DB-09-006 | M | 14 |
| TK-BE-09-021 | PD4 | FR-09-021 Báo cáo khai thác theo mục đích | FR-09-021; US-09-021; EP-09-C; API-09-086, API-09-087 | TK-SEC-09-001, TK-DB-09-001 | S | 11 |
| TK-BE-09-022 | PD4 | FR-09-022 Chặn kích hoạt hợp đồng mức Nhạy cảm khi chưa có mục đích và chấp thuận | FR-09-022; US-09-022; EP-09-C; API-09-088, API-09-089 | TK-BE-09-006 | S | 15 |
| TK-BE-09-023 | PD4 | FR-09-023 Quản lý kiểu che và mẫu che | FR-09-023; US-09-023; EP-09-D; API-09-090, API-09-091 | TK-SEC-09-001, TK-DB-09-007 | S | 12 |
| TK-BE-09-024 | PD4 | FR-09-024 Soạn chính sách che theo mức, loại dữ liệu cá nhân, vai trò, mục đích, kênh | FR-09-024; US-09-024; EP-09-D; API-09-092, API-09-093, API-09-094, API-09-095 | TK-BE-09-023 | S | 13 |
| TK-BE-09-025 | PD4 | FR-09-025 Mô phỏng chính sách che trên dữ liệu mẫu | FR-09-025; US-09-025; EP-09-D; API-09-101 | TK-SEC-09-001, TK-DB-09-007 | S | 12 |
| TK-BE-09-026 | PD4 | FR-09-026 Duyệt, phát hành, phiên bản hóa chính sách che | FR-09-026; US-09-026; EP-09-D; API-09-096, API-09-097, API-09-098, API-09-099, API-09-100; EVT-09-12 | TK-SEC-09-001, TK-DB-09-007 | M | 12 |
| TK-BE-09-027 | PD4 | FR-09-027 Trả kế hoạch che trực tuyến cho điểm thực thi, đệm và đóng an toàn | FR-09-027; US-09-027; EP-09-D; API-09-228, API-09-232 | TK-SEC-09-001, TK-DB-09-001, TK-SPEC-04-002, TK-SPEC-06-002 | S | 11 |
| TK-BE-09-028 | PD4 | FR-09-028 Áp che bản tin cho luồng PH-04 | FR-09-028; US-09-028; EP-09-D; API-09-229, API-09-231 | TK-SEC-09-001, TK-DB-09-001, TK-SPEC-04-002 | M | 11 |
| TK-BE-09-029 | PD4 | FR-09-029 Xem giá trị đầy đủ có lý do trong 60 giây | FR-09-029; US-09-029; EP-09-D; API-09-102, API-09-103, API-09-241, API-09-236; EVT-09-15 | TK-SEC-09-001, TK-DB-09-007, TK-SPEC-06-002 | M | 12 |
| TK-BE-09-030 | PD4 | FR-09-030 Cấu hình che cho log, trace và quét rò rỉ dữ liệu cá nhân trong log | FR-09-030; US-09-030; EP-09-D; API-09-104, API-09-105, API-09-106, API-09-107, API-09-108 | TK-SEC-09-001, TK-DB-09-008 | S | 12 |
| TK-BE-09-031 | PD4 | FR-09-031 Quản lý miền giả danh hóa theo tenant và mục đích | FR-09-031; US-09-031; EP-09-E; API-09-109, API-09-110, API-09-111, API-09-112, API-09-113, API-09-114; EVT-09-16 | TK-DB-09-009, TK-BE-09-014 | M | 14 |
| TK-BE-09-032 | PD4 | FR-09-032 Giả danh hóa giá trị bằng HMAC hoặc token | FR-09-032; US-09-032; EP-09-E; API-09-230 | TK-BE-09-038 | S | 16 |
| TK-BE-09-033 | PD4 | FR-09-033 Khôi phục giá trị gốc từ token (đặc quyền, hai người duyệt) | FR-09-033; US-09-033; EP-09-E; API-09-119, API-09-120, API-09-121, API-09-122, API-09-123, API-09-124; EVT-09-17 | TK-SEC-09-001, TK-DB-09-009 | M | 14 |
| TK-BE-09-034 | PD4 | FR-09-034 Quản lý vòng đời khóa giả danh hóa trên OpenBao | FR-09-034; US-09-034; EP-09-E; API-09-115, API-09-116, API-09-117, API-09-118; EVT-09-16 | TK-SEC-09-001, TK-DB-09-009 | L | 14 |
| TK-BE-09-035 | PD4 | FR-09-035 Cấu hình ẩn danh hóa | FR-09-035; US-09-035; EP-09-E; API-09-125, API-09-126, API-09-127, API-09-128, API-09-129 | TK-SEC-09-001, TK-DB-09-009 | S | 14 |
| TK-BE-09-036 | PD4 | FR-09-036 Ẩn danh hóa tập dữ liệu với k tối thiểu 10 | FR-09-036; US-09-036; EP-09-E; API-09-130, API-09-131, API-09-132, API-09-133; EVT-09-18 | TK-SEC-09-001, TK-DB-09-009 | M | 14 |
| TK-BE-09-037 | PD4 | FR-09-037 Đánh giá rủi ro tái định danh | FR-09-037; US-09-037; EP-09-E; API-09-134, API-09-135, API-09-136 | TK-SEC-09-001, TK-DB-09-010 | S | 15 |
| TK-BE-09-038 | PD4 | FR-09-038 Chuẩn bị dữ liệu cho AI và môi trường không phải PROD | FR-09-038; US-09-038; EP-09-E; API-09-137, API-09-139, API-09-138; EVT-09-18 | TK-SEC-09-001, TK-DB-09-010 | M | 15 |
| TK-BE-09-039 | PD5 | FR-09-039 Quản lý tập dữ liệu đã ẩn danh và điều kiện sử dụng | FR-09-039; US-09-039; EP-09-E; API-09-140, API-09-141, API-09-142, API-09-143, API-09-144; EVT-09-18 | TK-SEC-09-001, TK-DB-09-010 | S | 15 |
| TK-BE-09-040 | PD4 | FR-09-040 Lập lịch lưu giữ theo bảng và loại dữ liệu | FR-09-040; US-09-040; EP-09-F; API-09-145, API-09-146, API-09-147, API-09-148, API-09-149, API-09-150, API-09-151 | TK-DB-09-011, TK-BE-09-011 | S | 13 |
| TK-BE-09-041 | PD4 | FR-09-041 Tác vụ xóa hoặc giả danh hóa khi hết hạn và báo cáo | FR-09-041; US-09-041; EP-09-F; API-09-152, API-09-153, API-09-154, API-09-155; EVT-09-19 | TK-SEC-09-001, TK-DB-09-011 | S | 12 |
| TK-BE-09-042 | PD4 | FR-09-042 Giữ pháp lý (tạm hoãn xóa) | FR-09-042; US-09-042; EP-09-F; API-09-156, API-09-157, API-09-158; EVT-09-20 | TK-SEC-09-001, TK-DB-09-011 | S | 12 |
| TK-BE-09-043 | PD4 | FR-09-043 Xóa mật mã khi chấm dứt tenant | FR-09-043; US-09-043; EP-09-F; API-09-159, API-09-160, API-09-161, API-09-162; EVT-09-21 | TK-SEC-09-001, TK-DB-09-011 | M | 12 |
| TK-BE-09-044 | PD4 | FR-09-044 Báo cáo tuân thủ thời hạn lưu | FR-09-044; US-09-044; EP-09-F; API-09-163 | TK-SEC-09-001, TK-DB-09-011 | S | 12 |
| TK-BE-09-045 | PD4 | FR-09-045 Tiếp nhận yêu cầu của chủ thể dữ liệu | FR-09-045; US-09-045; EP-09-G; API-09-164, API-09-165, API-09-166, API-09-244; EVT-09-22 | TK-SEC-09-001, TK-DB-09-012 | S | 14 |
| TK-BE-09-046 | PD4 | FR-09-046 Xác minh danh tính chủ thể | FR-09-046; US-09-046; EP-09-G; API-09-167 | TK-SEC-09-001, TK-DB-09-012 | S | 14 |
| TK-BE-09-047 | PD4 | FR-09-047 Tra cứu dữ liệu về chủ thể theo băm định danh | FR-09-047; US-09-047; EP-09-G; API-09-168, API-09-169, API-09-235 | TK-SEC-09-001, TK-DB-09-012 | S | 14 |
| TK-BE-09-048 | PD4 | FR-09-048 Phân công, chuyển xử lý cho PH-06, PH-19 hoặc bên kiểm soát | FR-09-048; US-09-048; EP-09-G; API-09-170, API-09-171, API-09-172, API-09-173, API-09-178; EVT-09-26 | TK-SEC-09-001, TK-DB-09-012 | S | 14 |
| TK-BE-09-049 | PD4 | FR-09-049 Theo dõi hạn xử lý, nhắc và quá hạn | FR-09-049; US-09-049; EP-09-G; API-09-174, API-09-242; EVT-09-23, EVT-09-24 | TK-SEC-09-001, TK-DB-09-012 | S | 14 |
| TK-BE-09-050 | PD4 | FR-09-050 Trả lời chủ thể, đóng yêu cầu, lưu bằng chứng | FR-09-050; US-09-050; EP-09-G; API-09-175, API-09-176, API-09-177; EVT-09-25 | TK-SEC-09-001, TK-DB-09-012 | S | 14 |
| TK-BE-09-051 | PD4 | FR-09-051 Báo cáo ai đã truy cập dữ liệu của chủ thể | FR-09-051; US-09-051; EP-09-G; API-09-179, API-09-180, API-09-181 | TK-SEC-09-001, TK-DB-09-001 | S | 11 |
| TK-BE-09-052 | PD4 | FR-09-052 Quản lý mẫu sự đồng ý | FR-09-052; US-09-052; EP-09-H; API-09-182, API-09-183, API-09-184, API-09-185, API-09-186, API-09-187, API-09-238 | TK-SEC-09-001, TK-DB-09-012 | S | 14 |
| TK-BE-09-053 | PD4 | FR-09-053 Ghi nhận, rút sự đồng ý và lưu bằng chứng | FR-09-053; US-09-053; EP-09-H; API-09-188, API-09-190, API-09-189, API-09-191, API-09-245, API-09-235; EVT-09-27, EVT-09-28 | TK-SEC-09-001, TK-DB-09-012 | M | 14 |
| TK-BE-09-054 | PD5 | FR-09-054 Tra cứu trạng thái đồng ý cho tiện ích không bắt buộc | FR-09-054; US-09-054; EP-09-H; API-09-234 | TK-SEC-09-001, TK-DB-09-012 | S | 14 |
| TK-BE-09-055 | PD4 | FR-09-055 Lập hồ sơ đánh giá tác động xử lý dữ liệu cá nhân | FR-09-055; US-09-055; EP-09-I; API-09-192, API-09-193, API-09-194, API-09-195 | TK-SEC-09-001, TK-DB-09-013 | S | 13 |
| TK-BE-09-056 | PD4 | FR-09-056 Duyệt, phiên bản hóa, nhắc cập nhật hồ sơ đánh giá tác động | FR-09-056; US-09-056; EP-09-I; API-09-196, API-09-197, API-09-198, API-09-199; EVT-09-29 | TK-SEC-09-001, TK-DB-09-013 | M | 13 |
| TK-BE-09-057 | PD5 | FR-09-057 Xuất hồ sơ đánh giá tác động gửi Cục A05 | FR-09-057; US-09-057; EP-09-I; API-09-200, API-09-201 | TK-SEC-09-001, TK-DB-09-013 | S | 13 |
| TK-BE-09-058 | PD4 | FR-09-058 Ghi nhận vi phạm dữ liệu cá nhân và đánh giá ảnh hưởng | FR-09-058; US-09-058; EP-09-J; API-09-202, API-09-203, API-09-204, API-09-205, API-09-206; EVT-09-30 | TK-SEC-09-001, TK-DB-09-013 | S | 13 |
| TK-BE-09-059 | PD4 | FR-09-059 Đồng hồ 72 giờ, thông báo Cục A05 và chủ thể | FR-09-059; US-09-059; EP-09-J; API-09-207, API-09-208, API-09-239, API-09-209, API-09-210; EVT-09-31, EVT-09-32 | TK-SEC-09-001, TK-DB-09-013 | M | 13 |
| TK-BE-09-060 | PD4 | FR-09-060 Hồ sơ vi phạm, khắc phục và bài học | FR-09-060; US-09-060; EP-09-J; API-09-211, API-09-240, API-09-212, API-09-213, API-09-214 | TK-SEC-09-001, TK-DB-09-013 | S | 13 |
| TK-BE-09-061 | PD4 | FR-09-061 Ghi vết thao tác bảo vệ dữ liệu | FR-09-061; US-09-061; EP-09-K; API-09-215, API-09-216, API-09-217 | TK-SEC-09-001, TK-DB-09-014 | S | 12 |
| TK-BE-09-062 | PD4 | FR-09-062 Bảng điều khiển tuân thủ quyền riêng tư | FR-09-062; US-09-062; EP-09-K; API-09-218, API-09-219 | TK-SEC-09-001, TK-DB-09-014 | S | 12 |
| TK-BE-09-063 | PD5 | FR-09-063 Báo cáo tuân thủ định kỳ | FR-09-063; US-09-063; EP-09-K; API-09-220, API-09-221, API-09-222, API-09-223 | TK-SEC-09-001, TK-DB-09-014 | S | 12 |
| TK-BE-09-064 | PD4 | FR-09-064 Cấu hình tham số PH-09 của tenant | FR-09-064; US-09-064; EP-09-K; API-09-224, API-09-225, API-09-226 | TK-SEC-09-001, TK-DB-09-014 | S | 12 |

: Task lane BE của PH-09

### 10.5. Giao diện màn hình (FE)

Lane FE có 23 task ở PD4; cổng kiểm chính CI-4, CI-6, CI-9. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-FE-09-00 | PD4 | Khung tính năng PH-09 trên dh-console | D03-06-PH09 (danh sách màn); D03-06-00 §2.3 | TK-SPEC-09-002, TK-FE-00-001, TK-FE-00-002, TK-FE-00-003, TK-FE-00-004, TK-FE-00-005, TK-FE-00-011, TK-FE-00-020, TK-FE-00-021, TK-FE-00-022, TK-FE-00-023, TK-FE-00-024, TK-FE-00-030, TK-FE-00-031, TK-FE-00-032, TK-FE-00-033, TK-FE-00-034, TK-FE-00-040, TK-FE-00-043, TK-FE-00-050, TK-FE-00-051, TK-FE-00-052, TK-FE-00-053, TK-FE-00-054, TK-FE-00-060, TK-FE-00-061, TK-FE-00-062, TK-FE-00-070, TK-FE-00-071, TK-FE-00-072, TK-FE-00-080, TK-FE-00-081, TK-FE-00-082, TK-FE-00-090 | S | 18 |
| TK-FE-09-01 | PD4 | UI-09-01 Tổng quan tuân thủ | UI-09-01; FR-09-005, FR-09-020, FR-09-030, FR-09-049, FR-09-062, FR-09-063 | TK-FE-09-00, TK-SPEC-09-005, TK-DS-00-406, TK-DS-00-359 | S | 19 |
| TK-FE-09-02 | PD4 | UI-09-02 Danh mục phân loại trường | UI-09-02; FR-09-001, FR-09-002, FR-09-003, FR-09-004, FR-09-006, FR-09-008, FR-09-022 | TK-FE-09-00, TK-SPEC-09-005, TK-DS-00-408 | S | 19 |
| TK-FE-09-03 | PD4 | UI-09-03 Chi tiết phần tử dữ liệu | UI-09-03; FR-09-003, FR-09-004, FR-09-006, FR-09-007, FR-09-008 | TK-FE-09-00, TK-SPEC-09-005, TK-DS-00-369 | S | 19 |
| TK-FE-09-04 | PD4 | UI-09-04 Kết quả quét phát hiện | UI-09-04; FR-09-005 | TK-FE-09-00, TK-SPEC-09-005, TK-DS-00-227 | S | 19 |
| TK-FE-09-05 | PD4 | UI-09-05 Sổ hoạt động xử lý | UI-09-05; FR-09-009, FR-09-010, FR-09-011, FR-09-013 | TK-FE-09-00, TK-SPEC-09-005, TK-DS-00-368, TK-DS-00-369 | S | 19 |
| TK-FE-09-06 | PD4 | UI-09-06 Biểu mẫu hoạt động xử lý | UI-09-06; FR-09-009, FR-09-010, FR-09-011 | TK-FE-09-00, TK-SPEC-09-005, TK-DS-00-363, TK-DS-00-319 | S | 19 |
| TK-FE-09-07 | PD4 | UI-09-07 Danh mục mục đích và cơ sở pháp lý | UI-09-07; FR-09-012, FR-09-014 | TK-FE-09-00, TK-SPEC-09-005 | S | 19 |
| TK-FE-09-08 | PD4 | UI-09-08 Yêu cầu khai thác | UI-09-08; FR-09-015, FR-09-016, FR-09-017 | TK-FE-09-00, TK-SPEC-09-005, TK-DS-00-239, TK-DS-00-319 | S | 19 |
| TK-FE-09-09 | PD4 | UI-09-09 Hộp việc chấp thuận của chủ quản | UI-09-09; FR-09-016, FR-09-017, FR-09-018, FR-09-020, FR-09-021, FR-09-022 | TK-FE-09-00, TK-SPEC-09-005, TK-DS-00-372, TK-DS-00-319 | S | 19 |
| TK-FE-09-10 | PD4 | UI-09-10 Chính sách che | UI-09-10; FR-09-023, FR-09-024, FR-09-026, FR-09-030 | TK-FE-09-00, TK-SPEC-09-005, TK-DS-00-368, TK-DS-00-363, TK-DS-00-369 | S | 19 |
| TK-FE-09-11 | PD4 | UI-09-11 Mô phỏng che | UI-09-11; FR-09-005, FR-09-023, FR-09-025 | TK-FE-09-00, TK-SPEC-09-005 | S | 19 |
| TK-FE-09-12 | PD4 | UI-09-12 Miền giả danh và khóa | UI-09-12; FR-09-031, FR-09-034 | TK-FE-09-00, TK-SPEC-09-005, TK-DS-00-239 | S | 19 |
| TK-FE-09-13 | PD4 | UI-09-13 Khôi phục giá trị gốc | UI-09-13; FR-09-033 | TK-FE-09-00, TK-SPEC-09-005, TK-DS-00-372, TK-DS-00-239 | S | 19 |
| TK-FE-09-14 | PD4 | UI-09-14 Ẩn danh hóa và đánh giá rủi ro | UI-09-14; FR-09-035, FR-09-036, FR-09-037, FR-09-038, FR-09-039 | TK-FE-09-00, TK-SPEC-09-005 | S | 19 |
| TK-FE-09-15 | PD4 | UI-09-15 Lịch lưu giữ và tác vụ xóa | UI-09-15; FR-09-040, FR-09-041, FR-09-042, FR-09-043, FR-09-044 | TK-FE-09-00, TK-SPEC-09-005 | S | 19 |
| TK-FE-09-16 | PD4 | UI-09-16 Yêu cầu của chủ thể | UI-09-16; FR-09-016, FR-09-045, FR-09-046, FR-09-047, FR-09-048, FR-09-049, FR-09-050, FR-09-051 | TK-FE-09-00, TK-SPEC-09-005, TK-DS-00-372 | S | 19 |
| TK-FE-09-17 | PD4 | UI-09-17 Sự đồng ý | UI-09-17; FR-09-052, FR-09-053 | TK-FE-09-00, TK-SPEC-09-005 | S | 19 |
| TK-FE-09-18 | PD4 | UI-09-18 Hồ sơ đánh giá tác động | UI-09-18; FR-09-055, FR-09-056, FR-09-057 | TK-FE-09-00, TK-SPEC-09-005, TK-DS-00-359, TK-DS-00-363, TK-DS-00-319 | S | 19 |
| TK-FE-09-19 | PD4 | UI-09-19 Vi phạm dữ liệu cá nhân | UI-09-19; FR-09-058, FR-09-059, FR-09-060 | TK-FE-09-00, TK-SPEC-09-005, TK-DS-00-243 | S | 19 |
| TK-FE-09-20 | PD4 | UI-09-20 Nhật ký bảo vệ dữ liệu | UI-09-20; FR-09-029, FR-09-061 | TK-FE-09-00, TK-SPEC-09-005 | S | 19 |
| TK-FE-09-21 | PD4 | UI-09-21 Cài đặt PH-09 | UI-09-21; FR-09-063, FR-09-064 | TK-FE-09-00, TK-SPEC-09-005 | S | 19 |
| TK-FE-09-22 | PD4 | UI-09-22 Hộp thoại xem giá trị đầy đủ (dùng chung) | UI-09-22; FR-09-015, FR-09-029 | TK-FE-09-00, TK-SPEC-09-005, TK-DS-00-243 | M | 19 |

: Task lane FE của PH-09

### 10.6. Tích hợp giữa phân hệ và hệ ngoài (INT)

Lane INT có 2 task ở PD4, PD5; cổng kiểm chính CI-3, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-INT-09-001 | PD4 | Tích hợp PH-09 với PH-04: FR-09-027, FR-09-028 | FR-09-027; FR-09-028; tham chiếu FR-04-067 | TK-BE-09-027, TK-BE-04-067, TK-BE-09-028 | M | 12 |
| TK-INT-09-002 | PD5 | Tích hợp PH-09 với PH-06: FR-09-004, FR-09-027, FR-09-029 | FR-09-004; FR-09-027; FR-09-029; tham chiếu FR-06-004, FR-06-052 | TK-BE-09-004, TK-BE-09-027, TK-BE-06-052, TK-BE-09-029 | M | 14 |

: Task lane INT của PH-09

### 10.7. Kiểm thử và đánh giá (QA)

Lane QA có 50 task ở PD4, PD5; cổng kiểm chính CI-9, RG-2, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-QA-09-01 | PD4 | TS-09-01 Danh mục mức phân loại, loại dữ liệu cá nhân, tra cứu và xuất | TS-09-01; TC-09-001…003; FR-09-001, FR-09-002, FR-09-008; UI-09-02, UI-09-03 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-001, TK-BE-09-002, TK-BE-09-008, TK-FE-09-02, TK-FE-09-03 | M | 20 |
| TK-QA-09-02 | PD4 | TS-09-02 Đăng ký phần tử dữ liệu từ lược đồ và khai báo MVP | TS-09-02; TC-09-004…006; FR-09-003; UI-09-02, UI-09-03 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-003, TK-FE-09-02, TK-FE-09-03 | M | 20 |
| TK-QA-09-03 | PD4 | TS-09-03 Đề xuất, xác nhận và hạ mức phân loại trường | TS-09-03; TC-09-007…152; FR-09-004; UI-09-02, UI-09-03 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-004, TK-FE-09-02, TK-FE-09-03 | M | 20 |
| TK-QA-09-04 | PD4 | TS-09-04 Quét phát hiện trường nghi dữ liệu cá nhân | TS-09-04; TC-09-011…013; FR-09-005, FR-09-009; UI-09-04 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-005, TK-BE-09-009, TK-FE-09-04 | M | 20 |
| TK-QA-09-05 | PD4 | TS-09-05 Mức phân loại của hợp đồng | TS-09-05; TC-09-014…016; FR-09-006, FR-09-010; UI-09-02, UI-09-03 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-006, TK-BE-09-010, TK-FE-09-02, TK-FE-09-03 | M | 20 |
| TK-QA-09-06 | PD4 | TS-09-06 Nhãn bí mật nhà nước và chặn dữ liệu | TS-09-06; TC-09-017…155; FR-09-004, FR-09-007, FR-09-027; UI-09-03 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-004, TK-BE-09-007, TK-BE-09-027, TK-FE-09-03 | M | 20 |
| TK-QA-09-07 | PD4 | TS-09-07 Sổ hoạt động xử lý, liên kết và xuất sổ | TS-09-07; TC-09-021…051; FR-09-009, FR-09-010, FR-09-011, FR-09-013; UI-09-05, UI-09-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-009, TK-BE-09-010, TK-BE-09-011, TK-BE-09-013, TK-FE-09-05, TK-FE-09-06 | M | 20 |
| TK-QA-09-08 | PD4 | TS-09-08 Cơ sở pháp lý, văn bản căn cứ và mục đích khai thác | TS-09-08; TC-09-025…027; FR-09-012, FR-09-014; UI-09-07 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-014, TK-FE-09-07 | M | 20 |
| TK-QA-09-09 | PD4 | TS-09-09 Lập yêu cầu khai thác theo mục đích | TS-09-09; TC-09-028…030; FR-09-015; UI-09-08 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-015, TK-FE-09-08 | M | 20 |
| TK-QA-09-10 | PD4 | TS-09-10 Thẩm định, chấp thuận có điều kiện hoặc từ chối | TS-09-10; TC-09-031…034; FR-09-016; UI-09-09 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-016, TK-FE-09-09 | M | 20 |
| TK-QA-09-11 | PD4 | TS-09-11 Gia hạn, sửa, tạm dừng, thu hồi và tự hết hạn chấp thuận | TS-09-11; TC-09-035…135; FR-09-017, FR-09-019, FR-09-025; UI-09-08, UI-09-09 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-017, TK-BE-09-019, TK-BE-09-025, TK-FE-09-08, TK-FE-09-09 | M | 20 |
| TK-QA-09-12 | PD4 | TS-09-12 Bundle OPA ký và phát hành | TS-09-12; TC-09-039…042; FR-09-005, FR-09-007, FR-09-008, FR-09-018, FR-09-019, FR-09-020, FR-09-027; UI-09-09 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-005, TK-BE-09-007, TK-BE-09-008, TK-BE-09-018, TK-BE-09-019, TK-BE-09-020, TK-BE-09-027, TK-FE-09-09 | M | 20 |
| TK-QA-09-13 | PD4 | TS-09-13 Quyết định mục đích trực tuyến cho điểm thực thi | TS-09-13; TC-09-023…157; FR-09-001, FR-09-004, FR-09-010, FR-09-011, FR-09-019, FR-09-020, FR-09-024, FR-09-026… | TK-QA-00-101, TK-QA-00-102, TK-BE-09-001, TK-BE-09-004, TK-BE-09-010, TK-BE-09-011, TK-BE-09-019, TK-BE-09-020, TK-BE-09-024, TK-BE-09-026, TK-BE-09-027 | M | 15 |
| TK-QA-09-14 | PD4 | TS-09-14 Phát hiện khai thác bất thường và báo cáo theo mục đích | TS-09-14; TC-09-048…050; FR-09-020, FR-09-021, FR-09-026; UI-09-01, UI-09-09 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-020, TK-BE-09-021, TK-BE-09-026, TK-FE-09-01, TK-FE-09-09 | M | 20 |
| TK-QA-09-15 | PD4 | TS-09-15 Chặn kích hoạt hợp đồng mức Nhạy cảm | TS-09-15; TC-09-051…053; FR-09-022; UI-09-02, UI-09-09 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-022, TK-FE-09-02, TK-FE-09-09 | M | 20 |
| TK-QA-09-16 | PD4 | TS-09-16 Kiểu che và chính sách che | TS-09-16; TC-09-054…057; FR-09-023, FR-09-024; UI-09-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-024, TK-FE-09-10 | M | 20 |
| TK-QA-09-17 | PD4 | TS-09-17 Mô phỏng, duyệt và phát hành chính sách che | TS-09-17; TC-09-057…059; FR-09-023, FR-09-025, FR-09-026; UI-09-10, UI-09-11 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-023, TK-BE-09-025, TK-BE-09-026, TK-FE-09-10, TK-FE-09-11 | M | 20 |
| TK-QA-09-18 | PD4 | TS-09-18 Kế hoạch che trực tuyến, đệm và đóng an toàn | TS-09-18; TC-09-060…062; FR-09-002, FR-09-007, FR-09-027, FR-09-028 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-002, TK-BE-09-007, TK-BE-09-027, TK-BE-09-028 | M | 14 |
| TK-QA-09-19 | PD4 | TS-09-19 Áp che bản tin cho luồng PH-04 | TS-09-19; TC-09-063…067; FR-09-003, FR-09-007, FR-09-028 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-003, TK-BE-09-007, TK-BE-09-028 | M | 14 |
| TK-QA-09-20 | PD4 | TS-09-20 Xem giá trị đầy đủ có lý do trong 60 giây | TS-09-20; TC-09-068…071; FR-09-015, FR-09-029; UI-09-20, UI-09-22 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-015, TK-BE-09-029, TK-FE-09-20, TK-FE-09-22 | M | 20 |
| TK-QA-09-21 | PD4 | TS-09-21 Che log, trace và quét rò rỉ DLCN trong log | TS-09-21; TC-09-072…074; FR-09-014, FR-09-030; UI-09-01, UI-09-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-014, TK-BE-09-030, TK-FE-09-01, TK-FE-09-10 | M | 20 |
| TK-QA-09-22 | PD4 | TS-09-22 Miền giả danh hóa và vòng đời khóa | TS-09-22; TC-09-075…077; FR-09-031, FR-09-034; UI-09-12 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-031, TK-BE-09-034, TK-FE-09-12 | M | 20 |
| TK-QA-09-23 | PD4 | TS-09-23 Giả danh hóa giá trị bằng HMAC hoặc token | TS-09-23; TC-09-078…081; FR-09-011, FR-09-031, FR-09-032, FR-09-033 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-011, TK-BE-09-031, TK-BE-09-032, TK-BE-09-033 | M | 17 |
| TK-QA-09-24 | PD4 | TS-09-24 Khôi phục giá trị gốc từ token | TS-09-24; TC-09-082…084; FR-09-033; UI-09-12, UI-09-13 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-033, TK-FE-09-12, TK-FE-09-13 | M | 20 |
| TK-QA-09-25 | PD4 | TS-09-25 Ẩn danh hóa, k tối thiểu 10 và rủi ro tái định danh | TS-09-25; TC-09-085…089; FR-09-012, FR-09-035, FR-09-036, FR-09-037; UI-09-14 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-012, TK-BE-09-035, TK-BE-09-036, TK-BE-09-037, TK-FE-09-14 | M | 20 |
| TK-QA-09-26 | PD4 | TS-09-26 Chuẩn bị dữ liệu cho AI, môi trường không phải PROD và tập đã ẩn danh · phần PD4 | TS-09-26; TC-09-090…092; FR-09-038; UI-09-14 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-038, TK-FE-09-14 | M | 20 |
| TK-QA-09-26-2 | PD5 | TS-09-26 Chuẩn bị dữ liệu cho AI, môi trường không phải PROD và tập đã ẩn danh · phần PD5 | TS-09-26; TC-09-090…092; FR-09-039; UI-09-14 | TK-BE-09-039, TK-QA-09-26 | M | 21 |
| TK-QA-09-27 | PD4 | TS-09-27 Lịch lưu giữ, tác vụ xóa và báo cáo tuân thủ thời hạn lưu | TS-09-27; TC-09-093…095; FR-09-018, FR-09-040, FR-09-041, FR-09-044; UI-09-15 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-018, TK-BE-09-040, TK-BE-09-041, TK-BE-09-044, TK-FE-09-15 | M | 20 |
| TK-QA-09-28 | PD4 | TS-09-28 Giữ pháp lý và xóa mật mã khi chấm dứt tenant | TS-09-28; TC-09-096…098; FR-09-042, FR-09-043; UI-09-15 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-042, TK-BE-09-043, TK-FE-09-15 | M | 20 |
| TK-QA-09-29 | PD4 | TS-09-29 Tiếp nhận, xác minh, tra cứu và chuyển xử lý yêu cầu của chủ thể | TS-09-29; TC-09-099…102; FR-09-019, FR-09-045, FR-09-046, FR-09-047, FR-09-048; UI-09-16 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-019, TK-BE-09-045, TK-BE-09-046, TK-BE-09-047, TK-BE-09-048, TK-FE-09-16 | M | 20 |
| TK-QA-09-30 | PD4 | TS-09-30 Hạn xử lý, trả lời, đóng yêu cầu và báo cáo truy cập | TS-09-30; TC-09-103…105; FR-09-016, FR-09-049, FR-09-050, FR-09-051; UI-09-01, UI-09-16 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-016, TK-BE-09-049, TK-BE-09-050, TK-BE-09-051, TK-FE-09-01, TK-FE-09-16 | M | 20 |
| TK-QA-09-31 | PD4 | TS-09-31 Mẫu và bản ghi sự đồng ý · phần PD4 | TS-09-31; TC-09-106…108; FR-09-052, FR-09-053; UI-09-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-052, TK-BE-09-053, TK-FE-09-17 | M | 20 |
| TK-QA-09-31-2 | PD5 | TS-09-31 Mẫu và bản ghi sự đồng ý · phần PD5 | TS-09-31; TC-09-106…108; FR-09-054; UI-09-17 | TK-BE-09-054, TK-QA-09-31 | M | 21 |
| TK-QA-09-32 | PD4 | TS-09-32 Hồ sơ đánh giá tác động DPIA · phần PD4 | TS-09-32; TC-09-109…111; FR-09-055, FR-09-056; UI-09-18 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-055, TK-BE-09-056, TK-FE-09-18 | M | 20 |
| TK-QA-09-32-2 | PD5 | TS-09-32 Hồ sơ đánh giá tác động DPIA · phần PD5 | TS-09-32; TC-09-109…111; FR-09-057; UI-09-18 | TK-BE-09-057, TK-QA-09-32 | M | 21 |
| TK-QA-09-33 | PD4 | TS-09-33 Vi phạm dữ liệu cá nhân và đồng hồ 72 giờ | TS-09-33; TC-09-112…115; FR-09-017, FR-09-058, FR-09-059, FR-09-060; UI-09-19 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-017, TK-BE-09-058, TK-BE-09-059, TK-BE-09-060, TK-FE-09-19 | M | 20 |
| TK-QA-09-34 | PD4 | TS-09-34 Nhật ký bảo vệ dữ liệu, bảng điều khiển, báo cáo và tham số · phần PD4 | TS-09-34; TC-09-116…118; FR-09-013, FR-09-022, FR-09-023, FR-09-061, FR-09-062, FR-09-064; UI-09-01, UI-09-15, UI-09-20, UI-09-21 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-013, TK-BE-09-022, TK-BE-09-023, TK-BE-09-061, TK-BE-09-062, TK-BE-09-064, TK-FE-09-01, TK-FE-09-15, TK-FE-09-20, TK-FE-09-21 | M | 20 |
| TK-QA-09-34-2 | PD5 | TS-09-34 Nhật ký bảo vệ dữ liệu, bảng điều khiển, báo cáo và tham số · phần PD5 | TS-09-34; TC-09-116…118; FR-09-063; UI-09-01, UI-09-15, UI-09-20, UI-09-21 | TK-BE-09-063, TK-QA-09-34 | M | 21 |
| TK-QA-09-35 | PD4 | TS-09-35 Cô lập tenant: API, RLS, data plane, Kafka, khóa · phần PD4 | TS-09-35; TC-09-119…123; FR-09-001, FR-09-002, FR-09-003, FR-09-004, FR-09-005, FR-09-006, FR-09-007, FR-09-008… | TK-QA-00-101, TK-QA-00-102, TK-BE-09-005, TK-BE-09-007, TK-BE-09-008, TK-BE-09-009, TK-BE-09-010, TK-BE-09-013, TK-BE-09-015, TK-BE-09-016, TK-BE-09-017, TK-BE-09-018, TK-BE-09-019, TK-BE-09-020, TK-BE-09-021, TK-BE-09-022, TK-BE-09-024, TK-BE-09-025, TK-BE-09-026, TK-BE-09-027, TK-BE-09-028, TK-BE-09-029, TK-BE-09-030, TK-BE-09-031, TK-BE-09-032, TK-BE-09-033, TK-BE-09-034, TK-BE-09-035, TK-BE-09-036, TK-BE-09-037, TK-BE-09-040, TK-BE-09-041, TK-BE-09-042, TK-BE-09-043, TK-BE-09-044, TK-BE-09-045, TK-BE-09-046, TK-BE-09-047, TK-BE-09-048, TK-BE-09-049, TK-BE-09-050, TK-BE-09-051, TK-BE-09-052, TK-BE-09-053, TK-BE-09-055, TK-BE-09-056, TK-BE-09-058, TK-BE-09-059, TK-BE-09-060, TK-BE-09-061, TK-BE-09-062, TK-BE-09-064 | M | 17 |
| TK-QA-09-35-2 | PD5 | TS-09-35 Cô lập tenant: API, RLS, data plane, Kafka, khóa · phần PD5 | TS-09-35; TC-09-119…123; FR-09-039, FR-09-054, FR-09-057, FR-09-063 | TK-BE-09-039, TK-BE-09-054, TK-BE-09-057, TK-BE-09-063, TK-QA-09-35 | M | 18 |
| TK-QA-09-36 | PD4 | TS-09-36 Phân quyền theo ma trận PERM-09 và bốn mắt · phần PD4 | TS-09-36; TC-09-124…127; FR-09-004, FR-09-009, FR-09-010, FR-09-015, FR-09-016, FR-09-019, FR-09-026, FR-09-027… | TK-QA-00-101, TK-QA-00-102, TK-BE-09-004, TK-BE-09-009, TK-BE-09-010, TK-BE-09-015, TK-BE-09-016, TK-BE-09-019, TK-BE-09-026, TK-BE-09-027, TK-BE-09-028, TK-BE-09-029, TK-BE-09-032, TK-BE-09-033, TK-BE-09-034, TK-BE-09-035, TK-BE-09-040, TK-BE-09-043, TK-BE-09-045, TK-BE-09-052, TK-BE-09-056, TK-BE-09-058, TK-BE-09-061, TK-BE-09-064 | M | 17 |
| TK-QA-09-36-2 | PD5 | TS-09-36 Phân quyền theo ma trận PERM-09 và bốn mắt · phần PD5 | TS-09-36; TC-09-124…127; FR-09-054 | TK-BE-09-054, TK-QA-09-36 | M | 18 |
| TK-QA-09-37 | PD4 | TS-09-37 Không lộ dữ liệu cá nhân ở sự kiện, tệp xuất và bề mặt tấn công | TS-09-37; TC-09-128…130; FR-09-005, FR-09-008, FR-09-013, FR-09-014, FR-09-018, FR-09-019, FR-09-021, FR-09-027… | TK-QA-00-101, TK-QA-00-102, TK-BE-09-005, TK-BE-09-008, TK-BE-09-013, TK-BE-09-014, TK-BE-09-018, TK-BE-09-019, TK-BE-09-021, TK-BE-09-027, TK-BE-09-028, TK-BE-09-060, TK-BE-09-061 | M | 15 |
| TK-QA-09-38 | PD4 | TS-09-38 Đóng an toàn, chịu lỗi và phục hồi | TS-09-38; TC-09-131…134; FR-09-005, FR-09-006, FR-09-007, FR-09-013, FR-09-017, FR-09-018, FR-09-021, FR-09-027… | TK-QA-00-101, TK-QA-00-102, TK-BE-09-005, TK-BE-09-006, TK-BE-09-007, TK-BE-09-013, TK-BE-09-017, TK-BE-09-018, TK-BE-09-021, TK-BE-09-027, TK-BE-09-028, TK-BE-09-029, TK-BE-09-033, TK-BE-09-034, TK-BE-09-036, TK-BE-09-043, TK-BE-09-060 | M | 15 |
| TK-QA-09-39 | PD4 | TS-09-39 Hiệu lực tức thời và đồng hồ | TS-09-39; TC-09-135…150; FR-09-005, FR-09-015, FR-09-017, FR-09-018, FR-09-019, FR-09-020, FR-09-024, FR-09-025… | TK-QA-00-101, TK-QA-00-102, TK-BE-09-005, TK-BE-09-015, TK-BE-09-017, TK-BE-09-018, TK-BE-09-019, TK-BE-09-020, TK-BE-09-024, TK-BE-09-025, TK-BE-09-029, TK-BE-09-059 | M | 15 |
| TK-QA-09-40 | PD4 | TS-09-40 Hiệu năng, quy mô và quan sát | TS-09-40; TC-09-139…158; FR-09-002, FR-09-006, FR-09-012, FR-09-013, FR-09-016, FR-09-020, FR-09-022, FR-09-023…; UI-09-01, UI-09-02 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-002, TK-BE-09-012, TK-BE-09-013, TK-BE-09-016, TK-BE-09-020, TK-BE-09-022, TK-BE-09-023, TK-BE-09-027, TK-BE-09-036, TK-BE-09-049, TK-BE-09-061, TK-FE-09-01, TK-FE-09-02 | M | 20 |
| TK-QA-09-41 | PD4 | TS-09-41 Truy cập giao diện và hợp đồng API | TS-09-41; TC-09-145…146; FR-09-020, FR-09-023, FR-09-064; UI-09-01, UI-09-02, UI-09-03, UI-09-04, UI-09-05, UI-09-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-020, TK-BE-09-023, TK-BE-09-064, TK-FE-09-01, TK-FE-09-02, TK-FE-09-03, TK-FE-09-04, TK-FE-09-05, TK-FE-09-06, TK-FE-09-07, TK-FE-09-08, TK-FE-09-09, TK-FE-09-10, TK-FE-09-11, TK-FE-09-12, TK-FE-09-13, TK-FE-09-14, TK-FE-09-15, TK-FE-09-16, TK-FE-09-17, TK-FE-09-18, TK-FE-09-19, TK-FE-09-20, TK-FE-09-21, TK-FE-09-22 | M | 20 |
| TK-QA-09-42 | PD4 | TS-09-42 Tương đương hệ cũ và chức năng cũ của SRS repo | TS-09-42; TC-09-147…149; FR-09-001, FR-09-002, FR-09-003, FR-09-004, FR-09-005, FR-09-006, FR-09-007, FR-09-008…; UI-09-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-09-005, TK-BE-09-007, TK-BE-09-008, TK-BE-09-009, TK-BE-09-015, TK-BE-09-016, TK-BE-09-017, TK-BE-09-018, TK-BE-09-019, TK-BE-09-020, TK-BE-09-021, TK-BE-09-022, TK-BE-09-024, TK-BE-09-025, TK-BE-09-026, TK-BE-09-027, TK-BE-09-028, TK-BE-09-029, TK-BE-09-030, TK-BE-09-031, TK-BE-09-032, TK-BE-09-033, TK-BE-09-034, TK-BE-09-035, TK-BE-09-036, TK-BE-09-037, TK-FE-09-10 | M | 20 |
| TK-QA-09-99 | PD4 | Chuẩn bị UAT và hồi quy PH-09 | D05-02-PH09 (UAT); D05-01 RG-2 | TK-QA-09-01, TK-QA-09-02, TK-QA-09-03, TK-QA-09-04, TK-QA-09-05, TK-QA-09-06, TK-QA-09-07, TK-QA-09-08, TK-QA-09-09, TK-QA-09-10, TK-QA-09-11, TK-QA-09-12, TK-QA-09-13, TK-QA-09-14, TK-QA-09-15, TK-QA-09-16, TK-QA-09-17, TK-QA-09-18, TK-QA-09-19, TK-QA-09-20, TK-QA-09-21, TK-QA-09-22, TK-QA-09-23, TK-QA-09-24, TK-QA-09-25, TK-QA-09-26, TK-QA-09-27, TK-QA-09-28, TK-QA-09-29, TK-QA-09-30, TK-QA-09-31, TK-QA-09-32, TK-QA-09-33, TK-QA-09-34, TK-QA-09-35, TK-QA-09-36, TK-QA-09-37, TK-QA-09-38, TK-QA-09-39, TK-QA-09-40, TK-QA-09-41, TK-QA-09-42, TK-SEC-09-002 | S | 21 |
| TK-QA-09-98 | PD5 | Chuẩn bị UAT và hồi quy PH-09 (phần PD5) | D05-02-PH09 (UAT); D05-01 RG-2 | TK-QA-09-26-2, TK-QA-09-31-2, TK-QA-09-32-2, TK-QA-09-34-2, TK-QA-09-35-2, TK-QA-09-36-2, TK-SEC-09-003 | S | 22 |

: Task lane QA của PH-09

### 10.8. Vận hành, quan sát, tài liệu vận hành (OPS)

Lane OPS có 3 task ở PD4, PD5; cổng kiểm chính RG-4. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-OPS-09-001 | PD4 | Quan sát PH-09: metric, dashboard, cảnh báo | NFR-09; D03-09 | TK-BE-09-000, TK-OPS-00-101 | S | 10 |
| TK-OPS-09-002 | PD4 | Runbook và tham số vận hành PH-09 | D02-03-PH09 mục 8.2; D03-09 | TK-BE-09-005, TK-BE-09-007, TK-BE-09-008, TK-BE-09-009, TK-BE-09-010, TK-BE-09-013, TK-BE-09-015, TK-BE-09-016, TK-BE-09-017, TK-BE-09-018, TK-BE-09-019, TK-BE-09-020, TK-BE-09-021, TK-BE-09-022, TK-BE-09-024, TK-BE-09-025, TK-BE-09-026, TK-BE-09-027, TK-BE-09-028, TK-BE-09-029, TK-BE-09-030, TK-BE-09-031, TK-BE-09-032, TK-BE-09-033, TK-BE-09-034, TK-BE-09-035, TK-BE-09-036, TK-BE-09-037, TK-BE-09-040, TK-BE-09-041, TK-BE-09-042, TK-BE-09-043, TK-BE-09-044, TK-BE-09-045, TK-BE-09-046, TK-BE-09-047, TK-BE-09-048, TK-BE-09-049, TK-BE-09-050, TK-BE-09-051, TK-BE-09-052, TK-BE-09-053, TK-BE-09-055, TK-BE-09-056, TK-BE-09-058, TK-BE-09-059, TK-BE-09-060, TK-BE-09-061, TK-BE-09-062, TK-BE-09-064, TK-OPS-09-001 | S | 17 |
| TK-OPS-09-003 | PD5 | Runbook và tham số vận hành PH-09 (phần PD5) | D02-03-PH09 mục 8.2; D03-09 | TK-BE-09-039, TK-BE-09-054, TK-BE-09-057, TK-BE-09-063, TK-OPS-09-001 | S | 16 |

: Task lane OPS của PH-09

## 11. PH-10 · dh-integration, dh-runtime

Phân hệ có 175 task, phase chính PD3; theo lane: SPEC 5, DB 10, SEC 3, BE 87, FE 23, INT 5, QA 38, OPS 3, MIG 1.

### 11.1. Đặc tả máy đọc và hợp đồng (SPEC)

Lane SPEC có 5 task ở PD0, PD2; cổng kiểm chính G1, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SPEC-10-001 | PD0 | Gói đặc tả PH-10: goi.yaml, tóm tắt, AGENTS.md phân hệ | K-GOI-DAC-TA; D02-03-PH10; D03-02-PH10 | TK-SPEC-00-101, TK-SPEC-00-104 | S | 3 |
| TK-SPEC-10-002 | PD0 | Khóa hợp đồng PH-10: OpenAPI và AsyncAPI sạch lint | D03-04-PH10; 03-thiet-ke/api/ph10/ | TK-SPEC-10-001, TK-SPEC-00-105, TK-SPEC-00-102 | M | 4 |
| TK-SPEC-10-003 | PD2 | DDL PH-10 chạy được và changelog Liquibase | D03-03-PH10; 03-thiet-ke/csdl/ph10/ | TK-SPEC-10-001, TK-SPEC-00-102 | S | 4 |
| TK-SPEC-10-004 | PD2 | features.json và Gherkin chạy được PH-10 | D02-05 backlog/gherkin/us-10.feature; D05-02-PH10 | TK-SPEC-10-002, TK-SPEC-10-003 | M | 5 |
| TK-SPEC-10-005 | PD2 | Quyết định sẵn sàng PH-10 (san-sang.md) | Câu hỏi mở các tập PH10; datahub/spec/PH07/san-sang.md (mẫu) | TK-SPEC-10-004 | S | 6 |

: Task lane SPEC của PH-10

### 11.2. Cơ sở dữ liệu và lớp truy cập dữ liệu (DB)

Lane DB có 10 task ở PD3; cổng kiểm chính CI-2, CI-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-DB-10-001 | PD3 | Khung schema PH-10: vai, schema, hàm dùng chung, RLS phiên | D03-03-PH10 chương 1, 4 | TK-BE-10-000 | S | 10 |
| TK-DB-10-002 | PD3 | Bảng comm_type, comm_type_setting, routing_mode, routing_mode_setting, tenant_event_quota | D03-03-PH10 (bảng comm_type, comm_type_setting, routing_mode…); tệp 10-0010-catalog.sql; phục vụ FR-10-060… | TK-DB-10-001 | M | 11 |
| TK-DB-10-003 | PD3 | Bảng event_project, topic, event_schema, schema_version | D03-03-PH10 (bảng event_project, topic, event_schema…); tệp 10-0020-topic.sql; phục vụ FR-10-001… | TK-DB-10-002 | M | 12 |
| TK-DB-10-004 | PD3 | Bảng publisher, subscriber | D03-03-PH10 (bảng publisher, subscriber); tệp 10-0030-party.sql; phục vụ FR-10-024… | TK-DB-10-002 | S | 12 |
| TK-DB-10-005 | PD3 | Bảng publication, subscription, signing_key, approval_request | D03-03-PH10 (bảng publication, subscription, signing_key…); tệp 10-0040-relation.sql; phục vụ FR-10-030… | TK-DB-10-003, TK-DB-10-004 | M | 13 |
| TK-DB-10-006 | PD3 | Bảng delivery_stat, delivery_failure | D03-03-PH10 (bảng delivery_stat, delivery_failure); tệp 10-0050-delivery.sql; phục vụ FR-10-056 | TK-DB-10-001 | S | 11 |
| TK-DB-10-007 | PD3 | Bảng replay_request, dlq_entry, dlq_payload, lag_sample, lag_sample_5m | D03-03-PH10 (bảng replay_request, dlq_entry, dlq_payload…); tệp 10-0060-dlq.sql; phục vụ FR-10-049… | TK-DB-10-005 | M | 14 |
| TK-DB-10-008 | PD3 | Bảng manifest_import_job, legacy_mapping, migration_bridge | D03-03-PH10 (bảng manifest_import_job, legacy_mapping, migration_bridge); tệp 10-0070-migration.sql; phục vụ FR-10-071… | TK-DB-10-003 | S | 13 |
| TK-DB-10-009 | PD3 | Bảng outbox_event, inbox_event, shedlock | D03-03-PH10 (bảng outbox_event, inbox_event, shedlock); tệp 10-0080-messaging.sql; phục vụ FR-10-068 | TK-DB-10-001 | S | 11 |
| TK-DB-10-090 | PD3 | Dữ liệu khởi tạo, quyền vai CSDL, kiểm cách ly toàn schema PH-10 | D03-03-PH10 chương 4, 5; 03-thiet-ke/csdl/ph10/test | TK-DB-10-006, TK-DB-10-007, TK-DB-10-008, TK-DB-10-009 | S | 15 |

: Task lane DB của PH-10

### 11.3. Bảo mật và phân quyền (SEC)

Lane SEC có 3 task ở PD3, PD8; cổng kiểm chính CI-2, CI-7, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SEC-10-001 | PD3 | Chính sách quyền PH-10: vai trò Keycloak, Rego PERM-10-* | D02-08 (PH-10); D03-07 | TK-SEC-00-105, TK-SPEC-10-002 | S | 5 |
| TK-SEC-10-002 | PD3 | Kiểm thử bảo mật PH-10 | D05-01; D05-02-PH10 (ca bảo mật); D03-07 | TK-BE-10-001, TK-BE-10-002, TK-BE-10-008-2, TK-BE-10-009-2, TK-BE-10-031-2, TK-BE-10-033-2, TK-BE-10-035-2, TK-BE-10-037-2, TK-BE-10-038-2, TK-BE-10-043-2, TK-BE-10-055, TK-BE-10-056, TK-BE-10-057, TK-BE-10-058, TK-BE-10-059, TK-BE-10-065, TK-BE-10-066-2, TK-BE-10-073-2, TK-BE-10-076, TK-FE-10-01, TK-FE-10-02, TK-FE-10-03, TK-FE-10-04, TK-FE-10-05, TK-FE-10-06, TK-FE-10-07, TK-FE-10-08, TK-FE-10-09, TK-FE-10-10, TK-FE-10-11-2, TK-FE-10-12, TK-FE-10-13, TK-FE-10-14-2, TK-FE-10-15, TK-FE-10-16, TK-FE-10-17, TK-FE-10-18, TK-FE-10-20 | M | 21 |
| TK-SEC-10-003 | PD8 | Kiểm thử bảo mật PH-10 (phần PD8) | D05-01; D05-02-PH10 (ca bảo mật); D03-07 | TK-BE-10-048, TK-BE-10-071, TK-FE-10-19 | M | 20 |

: Task lane SEC của PH-10

### 11.4. Backend và API (BE)

Lane BE có 87 task ở PD3, PD8; cổng kiểm chính CI-1…CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-BE-10-000 | PD3 | Khung mô-đun PH-10 trong dh-integration, dh-runtime | D03-02-PH10; D04-01 §3.2 | TK-BE-00-122, TK-BE-00-123, TK-SPEC-10-005, TK-BE-00-001, TK-BE-00-002, TK-BE-00-003, TK-BE-00-004, TK-BE-00-005, TK-BE-00-010, TK-BE-00-011, TK-BE-00-012, TK-BE-00-020, TK-BE-00-021, TK-BE-00-022, TK-BE-00-023, TK-BE-00-024, TK-BE-00-030, TK-BE-00-031, TK-BE-00-032, TK-BE-00-033, TK-BE-00-034, TK-BE-00-040, TK-BE-00-041, TK-BE-00-042, TK-BE-00-043, TK-BE-00-050, TK-BE-00-051, TK-BE-00-052, TK-BE-00-053, TK-BE-00-054, TK-BE-00-060, TK-BE-00-061, TK-BE-00-062, TK-BE-00-070, TK-BE-00-071, TK-BE-00-072, TK-BE-00-080, TK-BE-00-081, TK-BE-00-082, TK-BE-00-090, TK-BE-00-091, TK-BE-00-092, TK-BE-00-093 | S | 9 |
| TK-BE-10-001 | PD3 | FR-10-001 Liệt kê, tìm kiếm và lọc dự án tích hợp | FR-10-001; US-10-001; EP-10-A; API-10-001 | TK-SEC-10-001, TK-DB-10-003 | S | 13 |
| TK-BE-10-002 | PD3 | FR-10-002 Xem chi tiết dự án | FR-10-002; US-10-002; EP-10-A; API-10-003 | TK-SEC-10-001, TK-DB-10-003 | S | 13 |
| TK-BE-10-003 | PD3 | FR-10-003 Tạo dự án tích hợp | FR-10-003; US-10-003; EP-10-A; API-10-002 | TK-SEC-10-001, TK-DB-10-003 | M | 13 |
| TK-BE-10-004 | PD3 | FR-10-004 Sửa dự án | FR-10-004; US-10-004; EP-10-A; API-10-004 | TK-SEC-10-001, TK-DB-10-003 | M | 13 |
| TK-BE-10-005 | PD3 | FR-10-005 Lưu trữ và khôi phục dự án | FR-10-005; US-10-005; EP-10-A; API-10-005, API-10-006 | TK-SEC-10-001, TK-DB-10-003 | M | 13 |
| TK-BE-10-006 | PD3 | FR-10-006 Liệt kê, tìm kiếm và lọc topic | FR-10-006; US-10-006; EP-10-B; API-10-008 | TK-SEC-10-001, TK-DB-10-003 | S | 13 |
| TK-BE-10-007 | PD3 | FR-10-007 Xem chi tiết topic | FR-10-007; US-10-007; EP-10-B; API-10-010, API-10-020 | TK-SEC-10-001, TK-DB-10-003 | S | 13 |
| TK-BE-10-008 | PD3 | FR-10-008 Tạo topic và gửi duyệt · phần 1 luồng chính | FR-10-008; US-10-008; EP-10-B; API-10-009, API-10-011, API-10-012 | TK-SEC-10-001, TK-DB-10-003 | L | 13 |
| TK-BE-10-008-2 | PD3 | FR-10-008 Tạo topic và gửi duyệt · phần 2 nhánh và ngoại lệ | FR-10-008; US-10-008; EP-10-B; API-10-009, API-10-011, API-10-012 | TK-BE-10-008 | M | 14 |
| TK-BE-10-009 | PD3 | FR-10-009 Duyệt tạo topic và cấp phát trên cụm · phần 1 luồng chính | FR-10-009; US-10-009; EP-10-B; API-10-057, API-10-058, API-10-059, API-10-101, API-10-102; EVT-10-01, EVT-10-05 | TK-SEC-10-001, TK-DB-10-003 | L | 13 |
| TK-BE-10-009-2 | PD3 | FR-10-009 Duyệt tạo topic và cấp phát trên cụm · phần 2 nhánh và ngoại lệ | FR-10-009; US-10-009; EP-10-B; API-10-057, API-10-058, API-10-059, API-10-101, API-10-102; EVT-10-01, EVT-10-05 | TK-BE-10-009 | M | 14 |
| TK-BE-10-010 | PD3 | FR-10-010 Theo dõi cấp phát và xử lý cấp phát thất bại | FR-10-010; US-10-010; EP-10-B; API-10-013, API-10-014 | TK-SEC-10-001, TK-DB-10-003 | M | 13 |
| TK-BE-10-011 | PD3 | FR-10-011 Tăng số phân vùng của topic đang hoạt động | FR-10-011; US-10-011; EP-10-B; API-10-015, API-10-057, API-10-058, API-10-059, API-10-101, API-10-102; EVT-10-02 | TK-SEC-10-001, TK-DB-10-003 | L | 13 |
| TK-BE-10-012 | PD3 | FR-10-012 Thay đổi lưu giữ và chính sách dọn (compaction) | FR-10-012; US-10-012; EP-10-B; API-10-015, API-10-057, API-10-058, API-10-059, API-10-101, API-10-102; EVT-10-02 | TK-SEC-10-001, TK-DB-10-003 | L | 13 |
| TK-BE-10-013 | PD3 | FR-10-013 Chế độ định tuyến và khóa phân vùng | FR-10-013; US-10-013; EP-10-B; API-10-015, API-10-057, API-10-058, API-10-059, API-10-101, API-10-102; EVT-10-02 | TK-DB-10-003, TK-BE-10-061 | L | 13 |
| TK-BE-10-014 | PD3 | FR-10-014 Ngừng khuyến nghị và ngừng dùng topic | FR-10-014; US-10-014; EP-10-B; API-10-011, API-10-016, API-10-017, API-10-057, API-10-058, API-10-059, API-10-101, API-10-102; EVT-10-03, EVT-10-04 | TK-SEC-10-001, TK-DB-10-003 | L | 13 |
| TK-BE-10-015 | PD3 | FR-10-015 Tạo phiên bản chính mới của topic khi thay đổi phá vỡ | FR-10-015; US-10-015; EP-10-B; API-10-018, API-10-059; EVT-10-01, EVT-10-03 | TK-BE-10-018, TK-BE-10-068 | L | 15 |
| TK-BE-10-016 | PD3 | FR-10-016 Theo dõi chuyển đổi bên nhận sang phiên bản topic mới | FR-10-016; US-10-016; EP-10-B; API-10-019 | TK-SEC-10-001, TK-DB-10-003 | S | 13 |
| TK-BE-10-017 | PD3 | FR-10-017 Soạn và kiểm tra lược đồ | FR-10-017; US-10-017; EP-10-C; API-10-023, API-10-025, API-10-026 | TK-SEC-10-001, TK-DB-10-003 | L | 13 |
| TK-BE-10-018 | PD3 | FR-10-018 Kiểm tra tương thích với các phiên bản đã có | FR-10-018; US-10-018; EP-10-C; API-10-026 | TK-SEC-10-001, TK-DB-10-003 | S | 13 |
| TK-BE-10-019 | PD3 | FR-10-019 Gửi duyệt và duyệt phiên bản lược đồ | FR-10-019; US-10-019; EP-10-C; API-10-027, API-10-057, API-10-058, API-10-059, API-10-101, API-10-102; EVT-10-05 | TK-BE-10-017, TK-BE-10-018 | L | 14 |
| TK-BE-10-020 | PD3 | FR-10-020 Xem lịch sử phiên bản, so sánh và tải lược đồ | FR-10-020; US-10-020; EP-10-C; API-10-021, API-10-022, API-10-024, API-10-030 | TK-SEC-10-001, TK-DB-10-003 | S | 13 |
| TK-BE-10-021 | PD3 | FR-10-021 Đặt mức tương thích của lược đồ | FR-10-021; US-10-021; EP-10-C; API-10-015, API-10-057, API-10-058, API-10-059, API-10-101, API-10-102; EVT-10-02 | TK-SEC-10-001, TK-DB-10-003 | L | 13 |
| TK-BE-10-022 | PD3 | FR-10-022 Ngừng khuyến nghị và vô hiệu phiên bản lược đồ | FR-10-022; US-10-022; EP-10-C; API-10-028, API-10-029, API-10-057, API-10-058, API-10-059, API-10-101, API-10-102; EVT-10-02 | TK-SEC-10-001, TK-DB-10-003 | M | 13 |
| TK-BE-10-023 | PD3 | FR-10-023 Giám sát tuân thủ lược đồ của bên phát Kafka trực tiếp | FR-10-023; US-10-023; EP-10-C; API-10-031; EVT-10-14 | TK-SEC-10-001, TK-DB-10-003 | M | 13 |
| TK-BE-10-024 | PD3 | FR-10-024 Cung cấp tra cứu lược đồ cho bên ngoài | FR-10-024; US-10-024; EP-10-C; API-10-020, API-10-084 | TK-SEC-10-001, TK-DB-10-004 | S | 13 |
| TK-BE-10-025 | PD3 | FR-10-025 Liệt kê bên phát và bên nhận | FR-10-025; US-10-025; EP-10-D; API-10-032, API-10-034, API-10-037, API-10-039 | TK-SEC-10-001, TK-DB-10-004 | S | 13 |
| TK-BE-10-026 | PD3 | FR-10-026 Đăng ký bên phát | FR-10-026; US-10-026; EP-10-D; API-10-033 | TK-DB-10-004, TK-BE-10-069 | L | 13 |
| TK-BE-10-027 | PD3 | FR-10-027 Đăng ký bên nhận | FR-10-027; US-10-027; EP-10-D; API-10-038 | TK-DB-10-004, TK-BE-10-069 | L | 13 |
| TK-BE-10-028 | PD3 | FR-10-028 Sửa, tạm ngừng, tiếp tục và ngừng dùng bên phát, bên nhận | FR-10-028; US-10-028; EP-10-D; API-10-035, API-10-036, API-10-092, API-10-093, API-10-040, API-10-041, API-10-094, API-10-095; EVT-10-07, EVT-10-09 | TK-SEC-10-001, TK-DB-10-004 | L | 13 |
| TK-BE-10-029 | PD3 | FR-10-029 Đồng bộ trạng thái với PH-01 và PH-04 | FR-10-029; US-10-029; EP-10-D; EVT-10-07, EVT-10-09 | TK-SEC-10-001, TK-DB-10-004, TK-SPEC-01-002, TK-SPEC-04-002 | M | 13 |
| TK-BE-10-030 | PD3 | FR-10-030 Đề nghị publication | FR-10-030; US-10-030; EP-10-E; API-10-042, API-10-043, API-10-044 | TK-SEC-10-001, TK-DB-10-005 | L | 14 |
| TK-BE-10-031 | PD3 | FR-10-031 Duyệt publication, cấp scope OAuth và ACL Kafka · phần 1 luồng chính | FR-10-031; US-10-031; EP-10-E; API-10-057, API-10-058, API-10-059, API-10-101, API-10-102; EVT-10-06 | TK-SEC-10-001, TK-DB-10-005 | L | 14 |
| TK-BE-10-031-2 | PD3 | FR-10-031 Duyệt publication, cấp scope OAuth và ACL Kafka · phần 2 nhánh và ngoại lệ | FR-10-031; US-10-031; EP-10-E; API-10-057, API-10-058, API-10-059, API-10-101, API-10-102; EVT-10-06 | TK-BE-10-031 | M | 15 |
| TK-BE-10-032 | PD3 | FR-10-032 Tạm ngừng, tiếp tục và thu hồi publication | FR-10-032; US-10-032; EP-10-E; API-10-045, API-10-096, API-10-097; EVT-10-07 | TK-SEC-10-001, TK-DB-10-005 | M | 14 |
| TK-BE-10-033 | PD3 | FR-10-033 Phát sự kiện qua API phát · phần 1 luồng chính | FR-10-033; US-10-033; EP-10-E; API-10-079 | TK-SEC-10-001, TK-DB-10-001 | L | 11 |
| TK-BE-10-033-2 | PD3 | FR-10-033 Phát sự kiện qua API phát · phần 2 nhánh và ngoại lệ | FR-10-033; US-10-033; EP-10-E; API-10-079 | TK-BE-10-033 | M | 12 |
| TK-BE-10-034 | PD3 | FR-10-034 Phát sự kiện trực tiếp qua Kafka | FR-10-034; US-10-034; EP-10-E; API-10-020 | TK-BE-10-031, TK-INT-00-107 | M | 15 |
| TK-BE-10-035 | PD3 | FR-10-035 Đề nghị subscription · phần 1 luồng chính | FR-10-035; US-10-035; EP-10-F; API-10-046, API-10-047, API-10-048 | TK-SEC-10-001, TK-DB-10-005 | L | 14 |
| TK-BE-10-035-2 | PD3 | FR-10-035 Đề nghị subscription · phần 2 nhánh và ngoại lệ | FR-10-035; US-10-035; EP-10-F; API-10-046, API-10-047, API-10-048 | TK-BE-10-035 | M | 15 |
| TK-BE-10-036 | PD3 | FR-10-036 Xác minh endpoint webhook | FR-10-036; US-10-036; EP-10-F; API-10-051, API-10-091 | TK-SEC-10-001, TK-DB-10-005 | S | 14 |
| TK-BE-10-037 | PD3 | FR-10-037 Duyệt subscription và cấp phát nhóm tiêu thụ · phần 1 luồng chính | FR-10-037; US-10-037; EP-10-F; API-10-120, API-10-057, API-10-058, API-10-059, API-10-101, API-10-102; EVT-10-08 | TK-SEC-10-001, TK-DB-10-005 | L | 14 |
| TK-BE-10-037-2 | PD3 | FR-10-037 Duyệt subscription và cấp phát nhóm tiêu thụ · phần 2 nhánh và ngoại lệ | FR-10-037; US-10-037; EP-10-F; API-10-120, API-10-057, API-10-058, API-10-059, API-10-101, API-10-102; EVT-10-08 | TK-BE-10-037 | M | 15 |
| TK-BE-10-038 | PD3 | FR-10-038 Giao nhận ĐẨY: webhook ký HMAC · phần 1 luồng chính | FR-10-038; US-10-038; EP-10-F; API-10-073, API-10-085; EVT-10-11 | TK-SEC-10-001, TK-DB-10-005 | L | 14 |
| TK-BE-10-038-2 | PD3 | FR-10-038 Giao nhận ĐẨY: webhook ký HMAC · phần 2 nhánh và ngoại lệ | FR-10-038; US-10-038; EP-10-F; API-10-073, API-10-085; EVT-10-11 | TK-BE-10-038 | M | 15 |
| TK-BE-10-039 | PD3 | FR-10-039 Thử lại giãn dần và chính sách khi thất bại | FR-10-039; US-10-039; EP-10-F; API-10-086, API-10-119; EVT-10-09 | TK-BE-10-038 | M | 15 |
| TK-BE-10-040 | PD3 | FR-10-040 Điểm bắt đầu và offset bắt đầu | FR-10-040; US-10-040; EP-10-F; API-10-047 | TK-BE-10-037 | S | 15 |
| TK-BE-10-041 | PD3 | FR-10-041 Tạm dừng, tiếp tục subscription | FR-10-041; US-10-041; EP-10-F; API-10-050, API-10-098; EVT-10-09 | TK-SEC-10-001, TK-DB-10-005 | M | 14 |
| TK-BE-10-042 | PD3 | FR-10-042 Xoay khóa ký webhook | FR-10-042; US-10-042; EP-10-F; API-10-054, API-10-100, API-10-120; EVT-10-13 | TK-SEC-10-001, TK-DB-10-005 | L | 14 |
| TK-BE-10-043 | PD3 | FR-10-043 Giao nhận KÉO qua API · phần 1 luồng chính | FR-10-043; US-10-043; EP-10-F; API-10-073, API-10-080, API-10-081, API-10-082; EVT-10-11 | TK-SEC-10-001, TK-DB-10-005 | L | 14 |
| TK-BE-10-043-2 | PD3 | FR-10-043 Giao nhận KÉO qua API · phần 2 nhánh và ngoại lệ | FR-10-043; US-10-043; EP-10-F; API-10-073, API-10-080, API-10-081, API-10-082; EVT-10-11 | TK-BE-10-043 | M | 15 |
| TK-BE-10-044 | PD3 | FR-10-044 Giao nhận KÉO qua Kafka listener ngoài | FR-10-044; US-10-044; EP-10-F; API-10-083, API-10-020; EVT-10-11 | TK-SEC-10-001, TK-DB-10-005 | M | 14 |
| TK-BE-10-045 | PD3 | FR-10-045 Giao nhận nội bộ cho luồng và DU | FR-10-045; US-10-045; EP-10-F | TK-SEC-10-001, TK-DB-10-005, TK-SPEC-04-002 | S | 14 |
| TK-BE-10-046 | PD3 | FR-10-046 Sửa tham số subscription | FR-10-046; US-10-046; EP-10-F; API-10-049, API-10-059; EVT-10-09 | TK-SEC-10-001, TK-DB-10-005 | M | 14 |
| TK-BE-10-047 | PD3 | FR-10-047 Thu hồi subscription | FR-10-047; US-10-047; EP-10-F; API-10-099, API-10-050; EVT-10-09 | TK-DB-10-005, TK-BE-10-014, TK-BE-10-028, TK-BE-10-029 | M | 14 |
| TK-BE-10-048 | PD8 | FR-10-048 Lọc sự kiện và gộp lô khi đẩy | FR-10-048; US-10-048; EP-10-F; API-10-049; EVT-10-09 | TK-SEC-10-001, TK-DB-10-005, TK-SPEC-06-002 | S | 14 |
| TK-BE-10-049 | PD3 | FR-10-049 Chuyển sự kiện giao thất bại vào DLQ tầng sự kiện | FR-10-049; US-10-049; EP-10-G; API-10-083; EVT-10-11 | TK-DB-10-007, TK-BE-10-039, TK-BE-10-043 | M | 16 |
| TK-BE-10-050 | PD3 | FR-10-050 Tra cứu, xem và loại bỏ mục DLQ | FR-10-050; US-10-050; EP-10-G; API-10-060, API-10-061, API-10-103, API-10-062 | TK-SEC-10-001, TK-DB-10-007 | S | 15 |
| TK-BE-10-051 | PD3 | FR-10-051 Đề nghị và duyệt phát lại theo khoảng offset hoặc thời gian | FR-10-051; US-10-051; EP-10-G; API-10-057, API-10-058, API-10-059, API-10-101, API-10-102, API-10-064 | TK-SEC-10-001, TK-DB-10-007 | L | 15 |
| TK-BE-10-052 | PD3 | FR-10-052 Thực thi, theo dõi và hủy lượt phát lại | FR-10-052; US-10-052; EP-10-G; API-10-063, API-10-104, API-10-065, API-10-087, API-10-088; EVT-10-12 | TK-SEC-10-001, TK-DB-10-007 | M | 15 |
| TK-BE-10-053 | PD3 | FR-10-053 Phát lại mục DLQ | FR-10-053; US-10-053; EP-10-G; API-10-064, API-10-088, API-10-089; EVT-10-12 | TK-SEC-10-001, TK-DB-10-007 | M | 15 |
| TK-BE-10-054 | PD3 | FR-10-054 Thu thập consumer lag | FR-10-054; US-10-054; EP-10-H; API-10-055 | TK-SEC-10-001, TK-DB-10-007 | S | 15 |
| TK-BE-10-055 | PD3 | FR-10-055 Cảnh báo lag và nhóm tiêu thụ ngừng tiến | FR-10-055; US-10-055; EP-10-H; API-10-056; EVT-10-10 | TK-BE-10-054 | S | 16 |
| TK-BE-10-056 | PD3 | FR-10-056 Thống kê giao nhận và lượt giao gần đây | FR-10-056; US-10-056; EP-10-H; API-10-048, API-10-052, API-10-053, API-10-085 | TK-SEC-10-001, TK-DB-10-006 | S | 12 |
| TK-BE-10-057 | PD3 | FR-10-057 Dashboard sự kiện | FR-10-057; US-10-057; EP-10-H; API-10-066 | TK-SEC-10-001, TK-DB-10-001 | S | 11 |
| TK-BE-10-058 | PD3 | FR-10-058 Sơ đồ kết nối tương tác | FR-10-058; US-10-058; EP-10-H; API-10-007 | TK-SEC-10-001, TK-DB-10-001 | S | 11 |
| TK-BE-10-059 | PD3 | FR-10-059 Xuất số liệu sang PH-13 | FR-10-059; US-10-059; EP-10-H | TK-SEC-10-001, TK-DB-10-001 | S | 11 |
| TK-BE-10-060 | PD3 | FR-10-060 Danh mục kiểu giao tiếp | FR-10-060; US-10-060; EP-10-I; API-10-067, API-10-105 | TK-SEC-10-001, TK-DB-10-002 | S | 12 |
| TK-BE-10-061 | PD3 | FR-10-061 Danh mục chế độ định tuyến | FR-10-061; US-10-061; EP-10-I; API-10-068, API-10-106 | TK-SEC-10-001, TK-DB-10-002 | S | 12 |
| TK-BE-10-062 | PD3 | FR-10-062 Hạn mức theo tenant và phân bổ cho bên tham gia | FR-10-062; US-10-062; EP-10-I; API-10-069, API-10-107 | TK-SEC-10-001, TK-DB-10-002 | S | 12 |
| TK-BE-10-063 | PD3 | FR-10-063 Tham số phân hệ theo tenant | FR-10-063; US-10-063; EP-10-I; API-10-070, API-10-108 | TK-SEC-10-001, TK-DB-10-001 | S | 11 |
| TK-BE-10-064 | PD3 | FR-10-064 Cách ly đa tenant trên trục sự kiện | FR-10-064; US-10-064; EP-10-I | TK-SEC-10-001, TK-DB-10-002, TK-SPEC-20-002 | S | 12 |
| TK-BE-10-065 | PD3 | FR-10-065 Kiểm toán và lịch sử thay đổi | FR-10-065; US-10-065; EP-10-I | TK-BE-10-003, TK-BE-10-004, TK-BE-10-005, TK-BE-10-006, TK-BE-10-007, TK-BE-10-008, TK-BE-10-009, TK-BE-10-010, TK-BE-10-011, TK-BE-10-012, TK-BE-10-013, TK-BE-10-015, TK-BE-10-016, TK-BE-10-019, TK-BE-10-020, TK-BE-10-021, TK-BE-10-022, TK-BE-10-023, TK-BE-10-024, TK-BE-10-025, TK-BE-10-026, TK-BE-10-027, TK-BE-10-030, TK-BE-10-032, TK-BE-10-033, TK-BE-10-034, TK-BE-10-035, TK-BE-10-036, TK-BE-10-040, TK-BE-10-041, TK-BE-10-042, TK-BE-10-044, TK-BE-10-045, TK-BE-10-046, TK-BE-10-047, TK-BE-10-049, TK-BE-10-050, TK-BE-10-051, TK-BE-10-052, TK-BE-10-053, TK-BE-10-060, TK-BE-10-062, TK-BE-10-063, TK-BE-10-067, TK-BE-10-070, TK-BE-10-072, TK-BE-10-073, TK-BE-10-074, TK-BE-10-075 | S | 17 |
| TK-BE-10-066 | PD3 | FR-10-066 Đăng ký topic hộ PH-05 cho CDC · phần 1 luồng chính | FR-10-066; US-10-066; EP-10-J; API-10-009; EVT-10-01 | TK-SEC-10-001, TK-DB-10-003, TK-SPEC-05-002, TK-INT-00-107 | L | 13 |
| TK-BE-10-066-2 | PD3 | FR-10-066 Đăng ký topic hộ PH-05 cho CDC · phần 2 nhánh và ngoại lệ | FR-10-066; US-10-066; EP-10-J; API-10-009; EVT-10-01 | TK-BE-10-066 | M | 14 |
| TK-BE-10-067 | PD3 | FR-10-067 Đăng ký topic cho DU nội bộ và topic nền tảng | FR-10-067; US-10-067; EP-10-J; API-10-009; EVT-10-01 | TK-DB-10-003, TK-BE-10-064, TK-INT-00-107 | M | 13 |
| TK-BE-10-068 | PD3 | FR-10-068 Xử lý thông báo thay đổi lược đồ CDC | FR-10-068; US-10-068; EP-10-J; API-10-018, API-10-023; EVT-10-05, EVT-10-02, EVT-10-03 | TK-DB-10-009, TK-BE-10-066 | S | 14 |
| TK-BE-10-069 | PD3 | FR-10-069 Kiểm tra quyền phát, nhận cho PH-04 và tra cứu topic cho trình thiết kế | FR-10-069; US-10-069; EP-10-J; API-10-008, API-10-071, API-10-072, API-10-109 | TK-SEC-10-001, TK-DB-10-001, TK-SPEC-04-002 | S | 11 |
| TK-BE-10-070 | PD3 | FR-10-070 Xuất khai báo | FR-10-070; US-10-070; EP-10-K; API-10-074 | TK-SEC-10-001, TK-DB-10-001 | S | 11 |
| TK-BE-10-071 | PD8 | FR-10-071 Nhập khai báo có xem trước | FR-10-071; US-10-071; EP-10-K; API-10-075, API-10-110, API-10-111, API-10-121 | TK-DB-10-008, TK-BE-10-070 | S | 14 |
| TK-BE-10-072 | PD3 | FR-10-072 Nhập kiểm kê Pulsar và lập ánh xạ | FR-10-072; US-10-072; EP-10-K; API-10-075, API-10-110, API-10-111, API-10-076, API-10-112 | TK-SEC-10-001, TK-DB-10-008 | M | 14 |
| TK-BE-10-073 | PD3 | FR-10-073 Cầu nối Pulsar sang Kafka tạm thời · phần 1 luồng chính | FR-10-073; US-10-073; EP-10-K; API-10-057, API-10-058, API-10-059, API-10-101, API-10-102, API-10-077, API-10-113, API-10-114…; EVT-10-16, EVT-10-15 | TK-SEC-10-001, TK-DB-10-004, TK-DB-10-008, TK-SPEC-04-002 | L | 14 |
| TK-BE-10-073-2 | PD3 | FR-10-073 Cầu nối Pulsar sang Kafka tạm thời · phần 2 nhánh và ngoại lệ | FR-10-073; US-10-073; EP-10-K; API-10-057, API-10-058, API-10-059, API-10-101, API-10-102, API-10-077, API-10-113, API-10-114…; EVT-10-16, EVT-10-15 | TK-BE-10-073 | M | 15 |
| TK-BE-10-074 | PD3 | FR-10-074 Cầu nối ngược Kafka sang Pulsar cho bên nhận cũ chưa chuyển | FR-10-074; US-10-074; EP-10-K; API-10-077, API-10-113, API-10-114, API-10-115, API-10-090; EVT-10-16 | TK-SEC-10-001, TK-DB-10-008 | S | 14 |
| TK-BE-10-075 | PD3 | FR-10-075 Đối chiếu, chuyển hẳn và quay lui | FR-10-075; US-10-075; EP-10-K; API-10-057, API-10-058, API-10-059, API-10-101, API-10-102, API-10-078, API-10-116, API-10-117; EVT-10-15 | TK-SEC-10-001, TK-DB-10-008 | M | 14 |
| TK-BE-10-076 | PD3 | FR-10-076 Báo cáo tiến độ di trú | FR-10-076; US-10-076; EP-10-K; API-10-118, API-10-078 | TK-SEC-10-001, TK-DB-10-008 | S | 14 |

: Task lane BE của PH-10

### 11.5. Giao diện màn hình (FE)

Lane FE có 23 task ở PD3, PD8; cổng kiểm chính CI-4, CI-6, CI-9. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-FE-10-00 | PD3 | Khung tính năng PH-10 trên dh-console | D03-06-PH10 (danh sách màn); D03-06-00 §2.3 | TK-SPEC-10-002, TK-FE-00-001, TK-FE-00-002, TK-FE-00-003, TK-FE-00-004, TK-FE-00-005, TK-FE-00-011, TK-FE-00-020, TK-FE-00-021, TK-FE-00-022, TK-FE-00-023, TK-FE-00-024, TK-FE-00-030, TK-FE-00-031, TK-FE-00-032, TK-FE-00-033, TK-FE-00-034, TK-FE-00-040, TK-FE-00-043, TK-FE-00-050, TK-FE-00-051, TK-FE-00-052, TK-FE-00-053, TK-FE-00-054, TK-FE-00-060, TK-FE-00-061, TK-FE-00-062, TK-FE-00-070, TK-FE-00-071, TK-FE-00-072, TK-FE-00-080, TK-FE-00-081, TK-FE-00-082, TK-FE-00-090 | S | 18 |
| TK-FE-10-01 | PD3 | UI-10-01 Tổng quan sự kiện | UI-10-01; FR-10-016, FR-10-057, FR-10-062 | TK-FE-10-00, TK-SPEC-10-005, TK-DS-00-406, TK-DS-00-203 | S | 19 |
| TK-FE-10-02 | PD3 | UI-10-02 Danh sách dự án | UI-10-02; FR-10-001, FR-10-003, FR-10-005, FR-10-051, FR-10-070 | TK-FE-10-00, TK-SPEC-10-005, TK-DS-00-243 | S | 19 |
| TK-FE-10-03 | PD3 | UI-10-03 Chi tiết dự án | UI-10-03; FR-10-002, FR-10-004, FR-10-005, FR-10-008, FR-10-058 | TK-FE-10-00, TK-SPEC-10-005, TK-DS-00-370 | S | 19 |
| TK-FE-10-04 | PD3 | UI-10-04 Tạo, sửa dự án | UI-10-04; FR-10-003, FR-10-004 | TK-FE-10-00, TK-SPEC-10-005, TK-DS-00-239 | S | 19 |
| TK-FE-10-05 | PD3 | UI-10-05 Danh sách topic | UI-10-05; FR-10-006, FR-10-066, FR-10-067 | TK-FE-10-00, TK-SPEC-10-005, TK-DS-00-243 | S | 19 |
| TK-FE-10-06 | PD3 | UI-10-06 Chi tiết topic | UI-10-06; FR-10-007, FR-10-010, FR-10-011, FR-10-012, FR-10-013, FR-10-014, FR-10-015, FR-10-016, FR-10-020, FR-10-023… | TK-FE-10-00, TK-SPEC-10-005, TK-DS-00-368, TK-DS-00-239 | M | 19 |
| TK-FE-10-07 | PD3 | UI-10-07 Tạo topic | UI-10-07; FR-10-008, FR-10-013, FR-10-015, FR-10-017 | TK-FE-10-00, TK-SPEC-10-005, TK-DS-00-239 | S | 19 |
| TK-FE-10-08 | PD3 | UI-10-08 Soạn và so sánh lược đồ | UI-10-08; FR-10-017, FR-10-018, FR-10-019, FR-10-020, FR-10-021, FR-10-022 | TK-FE-10-00, TK-SPEC-10-005, TK-DS-00-368, TK-DS-00-351, TK-DS-00-369 | S | 19 |
| TK-FE-10-09 | PD3 | UI-10-09 Bên phát | UI-10-09; FR-10-023, FR-10-025, FR-10-026, FR-10-028, FR-10-029, FR-10-030, FR-10-032 | TK-FE-10-00, TK-SPEC-10-005, TK-DS-00-239 | S | 19 |
| TK-FE-10-10 | PD3 | UI-10-10 Bên nhận | UI-10-10; FR-10-025, FR-10-027, FR-10-028, FR-10-029 | TK-FE-10-00, TK-SPEC-10-005 | S | 19 |
| TK-FE-10-11 | PD3 | UI-10-11 Đăng ký nhận sự kiện · phần 1/2: Các bước; Bước 1 Bên nhận; Bước 2 Chế độ giao nhận; Bước 3 khi chọn Đẩy webhook (`PUSH`)… | UI-10-11; FR-10-008, FR-10-035, FR-10-036, FR-10-038, FR-10-039, FR-10-040, FR-10-043, FR-10-044, FR-10-045, FR-10-062; D03-06-PH10 mục UI-10-11 | TK-FE-10-00, TK-SPEC-10-005, TK-DS-00-385, TK-DS-00-239, TK-DS-00-375 | M | 19 |
| TK-FE-10-11-2 | PD3 | UI-10-11 Đăng ký nhận sự kiện · phần 2/2: Trạng thái, bàn phím, truy cập, responsive; Bản hi-fi | UI-10-11; FR-10-008, FR-10-035, FR-10-036, FR-10-038, FR-10-039, FR-10-040, FR-10-043, FR-10-044, FR-10-045, FR-10-062; D03-06-PH10 mục UI-10-11 | TK-FE-10-11 | M | 20 |
| TK-FE-10-12 | PD3 | UI-10-12 Chi tiết subscription | UI-10-12; FR-10-037, FR-10-038, FR-10-039, FR-10-041, FR-10-042, FR-10-046, FR-10-047, FR-10-048, FR-10-054, FR-10-055… | TK-FE-10-00, TK-SPEC-10-005, TK-DS-00-368 | M | 19 |
| TK-FE-10-13 | PD3 | UI-10-13 Duyệt yêu cầu sự kiện | UI-10-13; FR-10-009, FR-10-011, FR-10-012, FR-10-013, FR-10-014, FR-10-015, FR-10-019, FR-10-021, FR-10-022, FR-10-031… | TK-FE-10-00, TK-SPEC-10-005, TK-DS-00-372, TK-DS-00-368 | S | 19 |
| TK-FE-10-14 | PD3 | UI-10-14 Sơ đồ kết nối (siêu chi tiết) · phần 1/2: Người dùng và bối cảnh; Lưới bố cục; Wireframe tổng thể; Vùng R1 thanh công cụ… | UI-10-14; FR-10-045, FR-10-058; D03-06-PH10 mục UI-10-14 | TK-FE-10-00, TK-SPEC-10-005, TK-DS-00-407, TK-DS-00-345, TK-DS-00-370, TK-DS-00-348, TK-DS-00-361, TK-DS-00-341, TK-DS-00-346, TK-DS-00-360 | M | 19 |
| TK-FE-10-14-2 | PD3 | UI-10-14 Sơ đồ kết nối (siêu chi tiết) · phần 2/2: Trợ năng; Hiệu năng; Bản hi-fi; Tiêu chí nghiệm thu UI-10-14 | UI-10-14; FR-10-045, FR-10-058; D03-06-PH10 mục UI-10-14 | TK-FE-10-14 | M | 20 |
| TK-FE-10-15 | PD3 | UI-10-15 DLQ tầng sự kiện | UI-10-15; FR-10-047, FR-10-049, FR-10-050, FR-10-053 | TK-FE-10-00, TK-SPEC-10-005 | S | 19 |
| TK-FE-10-16 | PD3 | UI-10-16 Phát lại sự kiện | UI-10-16; FR-10-051, FR-10-052, FR-10-053 | TK-FE-10-00, TK-SPEC-10-005, TK-DS-00-363 | S | 19 |
| TK-FE-10-17 | PD3 | UI-10-17 Theo dõi độ trễ tiêu thụ | UI-10-17; FR-10-045, FR-10-054, FR-10-055 | TK-FE-10-00, TK-SPEC-10-005 | S | 19 |
| TK-FE-10-18 | PD3 | UI-10-18 Cài đặt sự kiện | UI-10-18; FR-10-060, FR-10-061, FR-10-062, FR-10-063 | TK-FE-10-00, TK-SPEC-10-005 | S | 19 |
| TK-FE-10-19 | PD8 | UI-10-19 Nhập khai báo | UI-10-19; FR-10-071 | TK-FE-10-00, TK-SPEC-10-005 | S | 19 |
| TK-FE-10-20 | PD3 | UI-10-20 Di trú từ Pulsar | UI-10-20; FR-10-072, FR-10-073, FR-10-074, FR-10-075, FR-10-076 | TK-FE-10-00, TK-SPEC-10-005, TK-DS-00-363 | S | 19 |

: Task lane FE của PH-10

### 11.6. Tích hợp giữa phân hệ và hệ ngoài (INT)

Lane INT có 5 task ở PD3, PD8; cổng kiểm chính CI-3, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-INT-10-001 | PD3 | Tích hợp PH-10 với PH-01: FR-10-029 | FR-10-029; tham chiếu EVT-01-03 | TK-BE-10-029, TK-BE-01-003 | M | 14 |
| TK-INT-10-002 | PD3 | Tích hợp PH-10 với PH-04: FR-10-029, FR-10-045, FR-10-069, FR-10-073 | FR-10-029; FR-10-045; FR-10-069; FR-10-073; tham chiếu API-04-016, EVT-04-09, FR-04-062, FR-04-071 | TK-BE-10-029, TK-BE-04-006, TK-BE-10-045, TK-BE-04-002, TK-BE-04-062, TK-BE-10-069, TK-BE-10-073-2, TK-BE-04-071 | M | 16 |
| TK-INT-10-003 | PD3 | Tích hợp PH-10 với PH-05: FR-10-066, FR-10-068 | FR-10-066; FR-10-068; tham chiếu EVT-05-11, FR-05-048, FR-05-051 | TK-BE-10-066-2, TK-BE-05-051, TK-BE-05-048, TK-BE-10-068 | M | 15 |
| TK-INT-10-004 | PD8 | Tích hợp PH-10 với PH-06: FR-10-048 | FR-10-048; tham chiếu FR-06-051 | TK-BE-10-048, TK-BE-06-051 | M | 15 |
| TK-INT-10-005 | PD3 | Tích hợp PH-10 với PH-20: FR-10-064 | FR-10-064; tham chiếu API-20-166, EVT-20-01 | TK-BE-10-064, TK-BE-20-008, TK-BE-20-034 | M | 15 |

: Task lane INT của PH-10

### 11.7. Kiểm thử và đánh giá (QA)

Lane QA có 38 task ở PD3, PD8; cổng kiểm chính CI-9, RG-2, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-QA-10-01 | PD3 | TS-10-01 Dự án tích hợp | TS-10-01; TC-10-001…005; FR-10-001, FR-10-002, FR-10-003, FR-10-004, FR-10-005, FR-10-065; UI-10-02, UI-10-03, UI-10-04 | TK-QA-00-101, TK-QA-00-102, TK-BE-10-001, TK-BE-10-002, TK-BE-10-065, TK-FE-10-02, TK-FE-10-03, TK-FE-10-04 | M | 20 |
| TK-QA-10-02 | PD3 | TS-10-02 Tạo topic và gửi duyệt | TS-10-02; TC-10-006…011; FR-10-006, FR-10-007, FR-10-008, FR-10-013, FR-10-017; UI-10-05, UI-10-06, UI-10-07 | TK-QA-00-101, TK-QA-00-102, TK-BE-10-006, TK-BE-10-007, TK-BE-10-008-2, TK-BE-10-013, TK-BE-10-017, TK-FE-10-05, TK-FE-10-06, TK-FE-10-07 | M | 20 |
| TK-QA-10-03 | PD3 | TS-10-03 Duyệt topic và cấp phát qua GitOps | TS-10-03; TC-10-012…016; FR-10-008, FR-10-009, FR-10-010, FR-10-019; UI-10-06, UI-10-13 | TK-QA-00-101, TK-QA-00-102, TK-BE-10-008-2, TK-BE-10-009-2, TK-BE-10-010, TK-BE-10-019, TK-FE-10-06, TK-FE-10-13 | M | 20 |
| TK-QA-10-04 | PD3 | TS-10-04 Thay đổi cấu hình topic đang hoạt động | TS-10-04; TC-10-017…021; FR-10-011, FR-10-012, FR-10-013, FR-10-015, FR-10-021; UI-10-06, UI-10-13 | TK-QA-00-101, TK-QA-00-102, TK-BE-10-011, TK-BE-10-012, TK-BE-10-013, TK-BE-10-015, TK-BE-10-021, TK-FE-10-06, TK-FE-10-13 | M | 20 |
| TK-QA-10-05 | PD3 | TS-10-05 Ngừng topic và phiên bản chính mới | TS-10-05; TC-10-022…049; FR-10-014, FR-10-015, FR-10-016, FR-10-019; UI-10-01, UI-10-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-10-014, TK-BE-10-015, TK-BE-10-016, TK-BE-10-019, TK-FE-10-01, TK-FE-10-06 | M | 20 |
| TK-QA-10-06 | PD3 | TS-10-06 Lược đồ sự kiện: soạn, kiểm tra, duyệt | TS-10-06; TC-10-027…032; FR-10-017, FR-10-018, FR-10-019, FR-10-020, FR-10-022; UI-10-08, UI-10-13 | TK-QA-00-101, TK-QA-00-102, TK-BE-10-019, TK-BE-10-020, TK-BE-10-022, TK-FE-10-08, TK-FE-10-13 | M | 20 |
| TK-QA-10-07 | PD3 | TS-10-07 Tương thích lược đồ Apicurio và topic .v{n+1} | TS-10-07; TC-10-033…036; FR-10-015, FR-10-018, FR-10-019, FR-10-021, FR-10-024, FR-10-034, FR-10-038 | TK-QA-00-101, TK-QA-00-102, TK-BE-10-015, TK-BE-10-019, TK-BE-10-021, TK-BE-10-024, TK-BE-10-034, TK-BE-10-038-2 | M | 16 |
| TK-QA-10-08 | PD3 | TS-10-08 Bên phát và bên nhận | TS-10-08; TC-10-037…044; FR-10-009, FR-10-025, FR-10-026, FR-10-027, FR-10-028; UI-10-09, UI-10-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-10-009-2, TK-BE-10-025, TK-BE-10-026, TK-BE-10-027, TK-BE-10-028, TK-FE-10-09, TK-FE-10-10 | M | 20 |
| TK-QA-10-09 | PD3 | TS-10-09 Đồng bộ trạng thái với PH-01 và PH-04 | TS-10-09; TC-10-042…043; FR-10-009, FR-10-029 | TK-QA-00-101, TK-QA-00-102, TK-BE-10-009-2, TK-BE-10-029 | M | 15 |
| TK-QA-10-10 | PD3 | TS-10-10 Publication: đề nghị, duyệt, cấp scope và ACL | TS-10-10; TC-10-037…046; FR-10-008, FR-10-009, FR-10-030, FR-10-031, FR-10-032; UI-10-06, UI-10-09, UI-10-13 | TK-QA-00-101, TK-QA-00-102, TK-BE-10-008-2, TK-BE-10-009-2, TK-BE-10-030, TK-BE-10-031-2, TK-BE-10-032, TK-FE-10-06, TK-FE-10-09, TK-FE-10-13 | M | 20 |
| TK-QA-10-11 | PD3 | TS-10-11 Phát sự kiện qua API phát | TS-10-11; TC-10-023…052; FR-10-013, FR-10-024, FR-10-033, FR-10-062, FR-10-064 | TK-QA-00-101, TK-QA-00-102, TK-BE-10-013, TK-BE-10-024, TK-BE-10-033-2, TK-BE-10-062, TK-BE-10-064 | M | 14 |
| TK-QA-10-12 | PD3 | TS-10-12 Phát trực tiếp qua Kafka và giám sát tuân thủ | TS-10-12; TC-10-053…055; FR-10-023, FR-10-032, FR-10-034; UI-10-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-10-023, TK-BE-10-032, TK-BE-10-034, TK-FE-10-06 | M | 20 |
| TK-QA-10-13 | PD3 | TS-10-13 Subscription: đề nghị, xác minh endpoint, duyệt | TS-10-13; TC-10-056…060; FR-10-008, FR-10-035, FR-10-036, FR-10-037, FR-10-040; UI-10-11, UI-10-12, UI-10-13 | TK-QA-00-101, TK-QA-00-102, TK-BE-10-008-2, TK-BE-10-035-2, TK-BE-10-036, TK-BE-10-037-2, TK-BE-10-040, TK-FE-10-11-2, TK-FE-10-12, TK-FE-10-13 | M | 21 |
| TK-QA-10-14 | PD3 | TS-10-14 Giao nhận ĐẨY: webhook ký HMAC và khóa ký | TS-10-14; TC-10-061…066; FR-10-003, FR-10-007, FR-10-016, FR-10-038, FR-10-042 | TK-QA-00-101, TK-QA-00-102, TK-BE-10-003, TK-BE-10-007, TK-BE-10-016, TK-BE-10-038-2, TK-BE-10-042 | M | 16 |
| TK-QA-10-15 | PD3 | TS-10-15 Thử lại giãn dần, ngắt mạch và DLQ | TS-10-15; TC-10-067…076; FR-10-038, FR-10-039, FR-10-041, FR-10-049 | TK-QA-00-101, TK-QA-00-102, TK-BE-10-038-2, TK-BE-10-041, TK-BE-10-049 | M | 17 |
| TK-QA-10-16 | PD3 | TS-10-16 Vận hành subscription: tạm dừng, sửa, thu hồi, thống kê | TS-10-16; TC-10-068…076; FR-10-011, FR-10-041, FR-10-046, FR-10-047, FR-10-056; UI-10-12 | TK-QA-00-101, TK-QA-00-102, TK-BE-10-011, TK-BE-10-041, TK-BE-10-046, TK-BE-10-047, TK-BE-10-056, TK-FE-10-12 | M | 20 |
| TK-QA-10-17 | PD3 | TS-10-17 Giao nhận KÉO qua API: lease và cursor | TS-10-17; TC-10-077…081; FR-10-043, FR-10-049, FR-10-064 | TK-QA-00-101, TK-QA-00-102, TK-BE-10-043-2, TK-BE-10-049, TK-BE-10-064 | M | 17 |
| TK-QA-10-18 | PD3 | TS-10-18 Giao nhận KÉO qua Kafka ngoài: SASL OAUTHBEARER | TS-10-18; TC-10-082…084; FR-10-037, FR-10-044, FR-10-049, FR-10-063, FR-10-064 | TK-QA-00-101, TK-QA-00-102, TK-BE-10-037-2, TK-BE-10-044, TK-BE-10-049, TK-BE-10-063, TK-BE-10-064 | M | 17 |
| TK-QA-10-19 | PD3 | TS-10-19 Giao nhận nội bộ và hợp đồng PH-04 | TS-10-19; TC-10-085…088; FR-10-027, FR-10-045, FR-10-069; UI-10-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-10-027, TK-BE-10-045, TK-FE-10-17 | M | 20 |
| TK-QA-10-20 | PD3 | TS-10-20 DLQ tầng sự kiện: tra cứu, loại bỏ, phát lại mục DLQ | TS-10-20; TC-10-089…092; FR-10-050, FR-10-052, FR-10-053; UI-10-15 | TK-QA-00-101, TK-QA-00-102, TK-BE-10-050, TK-BE-10-052, TK-BE-10-053, TK-FE-10-15 | M | 20 |
| TK-QA-10-21 | PD3 | TS-10-21 Phát lại theo khoảng có duyệt bốn mắt | TS-10-21; TC-10-093…097; FR-10-012, FR-10-040, FR-10-051, FR-10-052; UI-10-13, UI-10-16 | TK-QA-00-101, TK-QA-00-102, TK-BE-10-012, TK-BE-10-040, TK-BE-10-051, TK-BE-10-052, TK-FE-10-13, TK-FE-10-16 | M | 20 |
| TK-QA-10-22 | PD3 | TS-10-22 Độ trễ tiêu thụ và cảnh báo | TS-10-22; TC-10-098…101; FR-10-010, FR-10-017, FR-10-054, FR-10-055, FR-10-059; UI-10-12, UI-10-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-10-010, TK-BE-10-017, TK-BE-10-055, TK-BE-10-059, TK-FE-10-12, TK-FE-10-17 | M | 20 |
| TK-QA-10-23 | PD3 | TS-10-23 Dashboard và sơ đồ kết nối | TS-10-23; TC-10-102…104; FR-10-015, FR-10-057, FR-10-058, FR-10-064; UI-10-01, UI-10-03, UI-10-09, UI-10-12, UI-10-14 | TK-QA-00-101, TK-QA-00-102, TK-BE-10-015, TK-BE-10-057, TK-BE-10-058, TK-BE-10-064, TK-FE-10-01, TK-FE-10-03, TK-FE-10-09, TK-FE-10-12, TK-FE-10-14-2 | M | 21 |
| TK-QA-10-24 | PD3 | TS-10-24 Danh mục, hạn mức và tham số | TS-10-24; TC-10-105…107; FR-10-060, FR-10-061, FR-10-062, FR-10-063; UI-10-18 | TK-QA-00-101, TK-QA-00-102, TK-BE-10-060, TK-BE-10-061, TK-BE-10-062, TK-BE-10-063, TK-FE-10-18 | M | 20 |
| TK-QA-10-25 | PD3 | TS-10-25 Hợp đồng PH-05: topic CDC tự duyệt và thay đổi lược đồ | TS-10-25; TC-10-108…111; FR-10-013, FR-10-015, FR-10-066, FR-10-068 | TK-QA-00-101, TK-QA-00-102, TK-BE-10-013, TK-BE-10-015, TK-BE-10-066-2 | M | 16 |
| TK-QA-10-26 | PD3 | TS-10-26 DU nội bộ đăng ký topic SYSTEM và topic nền tảng | TS-10-26; TC-10-112…113; FR-10-035, FR-10-067 | TK-QA-00-101, TK-QA-00-102, TK-BE-10-035-2, TK-BE-10-067 | M | 16 |
| TK-QA-10-27 | PD3 | TS-10-27 Xuất và nhập khai báo · phần PD3 | TS-10-27; TC-10-114…115; FR-10-016, FR-10-070; UI-10-02, UI-10-19 | TK-QA-00-101, TK-QA-00-102, TK-BE-10-016, TK-BE-10-070, TK-FE-10-02 | M | 20 |
| TK-QA-10-27-2 | PD8 | TS-10-27 Xuất và nhập khai báo · phần PD8 | TS-10-27; TC-10-114…115; FR-10-071; UI-10-02, UI-10-19 | TK-BE-10-071, TK-FE-10-19, TK-QA-10-27 | M | 21 |
| TK-QA-10-28 | PD3 | TS-10-28 Di trú từ Pulsar: kiểm kê và ánh xạ | TS-10-28; TC-10-116…117; FR-10-072; UI-10-20 | TK-QA-00-101, TK-QA-00-102, TK-BE-10-072, TK-FE-10-20 | M | 20 |
| TK-QA-10-29 | PD3 | TS-10-29 Cầu nối Pulsar, đối chiếu, chuyển hẳn và quay lui | TS-10-29; TC-10-118…122; FR-10-018, FR-10-073, FR-10-074, FR-10-075, FR-10-076; UI-10-13, UI-10-20 | TK-QA-00-101, TK-QA-00-102, TK-BE-10-018, TK-BE-10-073-2, TK-BE-10-074, TK-BE-10-075, TK-BE-10-076, TK-FE-10-13, TK-FE-10-20 | M | 20 |
| TK-QA-10-30 | PD3 | TS-10-30 Cô lập tenant: RLS, ACL Kafka theo tiền tố, Apicurio, OPA | TS-10-30; TC-10-123…128; FR-10-002, FR-10-006, FR-10-007, FR-10-017, FR-10-024, FR-10-025, FR-10-031, FR-10-035… | TK-QA-00-101, TK-QA-00-102, TK-BE-10-002, TK-BE-10-031-2, TK-BE-10-035-2, TK-BE-10-037-2, TK-BE-10-065 | M | 18 |
| TK-QA-10-31 | PD3 | TS-10-31 Phân quyền theo ma trận PERM-10 và bốn mắt | TS-10-31; TC-10-129…133; FR-10-009, FR-10-019, FR-10-020, FR-10-031, FR-10-037, FR-10-038, FR-10-050, FR-10-051… | TK-QA-00-101, TK-QA-00-102, TK-BE-10-009-2, TK-BE-10-031-2, TK-BE-10-037-2, TK-BE-10-038-2, TK-BE-10-065, TK-BE-10-066-2 | M | 18 |
| TK-QA-10-32 | PD3 | TS-10-32 Kiểm toán và an toàn bí mật | TS-10-32; TC-10-134…136; FR-10-003, FR-10-008, FR-10-016, FR-10-020, FR-10-035, FR-10-037, FR-10-042, FR-10-047…; UI-10-03, UI-10-06, UI-10-12 | TK-QA-00-101, TK-QA-00-102, TK-BE-10-008-2, TK-BE-10-035-2, TK-BE-10-037-2, TK-BE-10-065, TK-FE-10-03, TK-FE-10-06, TK-FE-10-12 | M | 20 |
| TK-QA-10-33 | PD3 | TS-10-33 Hiệu năng, tải và quy mô | TS-10-33; TC-10-137…149; FR-10-001, FR-10-002, FR-10-003, FR-10-004, FR-10-005, FR-10-006, FR-10-008, FR-10-009… | TK-QA-00-101, TK-QA-00-102, TK-BE-10-001, TK-BE-10-002, TK-BE-10-003, TK-BE-10-004, TK-BE-10-005, TK-BE-10-006, TK-BE-10-008-2, TK-BE-10-009-2, TK-BE-10-010, TK-BE-10-011, TK-BE-10-012, TK-BE-10-014, TK-BE-10-015, TK-BE-10-029, TK-BE-10-031-2, TK-BE-10-032, TK-BE-10-033-2, TK-BE-10-035-2, TK-BE-10-037-2, TK-BE-10-038-2, TK-BE-10-041, TK-BE-10-052, TK-BE-10-055, TK-BE-10-058, TK-BE-10-073-2, TK-BE-10-075 | L | 17 |
| TK-QA-10-34 | PD3 | TS-10-34 Chịu lỗi, hỗn loạn và phục hồi | TS-10-34; TC-10-150…154; FR-10-006, FR-10-007, FR-10-009, FR-10-013, FR-10-019, FR-10-033, FR-10-037, FR-10-038… | TK-QA-00-101, TK-QA-00-102, TK-BE-10-006, TK-BE-10-007, TK-BE-10-009-2, TK-BE-10-013, TK-BE-10-019, TK-BE-10-033-2, TK-BE-10-037-2, TK-BE-10-038-2, TK-BE-10-043-2, TK-BE-10-049 | M | 17 |
| TK-QA-10-35 | PD3 | TS-10-35 Truy cập và giao diện | TS-10-35; TC-10-155…158; FR-10-035, FR-10-037, FR-10-050, FR-10-058; UI-10-01, UI-10-02, UI-10-03, UI-10-04, UI-10-05, UI-10-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-10-035-2, TK-BE-10-037-2, TK-BE-10-050, TK-BE-10-058, TK-FE-10-01, TK-FE-10-02, TK-FE-10-03, TK-FE-10-04, TK-FE-10-05, TK-FE-10-06, TK-FE-10-07, TK-FE-10-08, TK-FE-10-09, TK-FE-10-10, TK-FE-10-11-2, TK-FE-10-12, TK-FE-10-13, TK-FE-10-14-2, TK-FE-10-15, TK-FE-10-16, TK-FE-10-17, TK-FE-10-18, TK-FE-10-20 | M | 21 |
| TK-QA-10-99 | PD3 | Chuẩn bị UAT và hồi quy PH-10 | D05-02-PH10 (UAT); D05-01 RG-2 | TK-QA-10-01, TK-QA-10-02, TK-QA-10-03, TK-QA-10-04, TK-QA-10-05, TK-QA-10-06, TK-QA-10-07, TK-QA-10-08, TK-QA-10-09, TK-QA-10-10, TK-QA-10-11, TK-QA-10-12, TK-QA-10-13, TK-QA-10-14, TK-QA-10-15, TK-QA-10-16, TK-QA-10-17, TK-QA-10-18, TK-QA-10-19, TK-QA-10-20, TK-QA-10-21, TK-QA-10-22, TK-QA-10-23, TK-QA-10-24, TK-QA-10-25, TK-QA-10-26, TK-QA-10-27, TK-QA-10-28, TK-QA-10-29, TK-QA-10-30, TK-QA-10-31, TK-QA-10-32, TK-QA-10-33, TK-QA-10-34, TK-QA-10-35, TK-SEC-10-002 | S | 22 |
| TK-QA-10-98 | PD8 | Chuẩn bị UAT và hồi quy PH-10 (phần PD8) | D05-02-PH10 (UAT); D05-01 RG-2 | TK-QA-10-27-2, TK-SEC-10-003 | S | 22 |

: Task lane QA của PH-10

### 11.8. Vận hành, quan sát, tài liệu vận hành (OPS)

Lane OPS có 3 task ở PD3, PD8; cổng kiểm chính RG-4. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-OPS-10-001 | PD3 | Quan sát PH-10: metric, dashboard, cảnh báo | NFR-10; D03-09 | TK-BE-10-000, TK-OPS-00-101 | S | 10 |
| TK-OPS-10-002 | PD3 | Runbook và tham số vận hành PH-10 | D02-03-PH10 mục 8.2; D03-09 | TK-BE-10-001, TK-BE-10-002, TK-BE-10-008-2, TK-BE-10-009-2, TK-BE-10-031-2, TK-BE-10-033-2, TK-BE-10-035-2, TK-BE-10-037-2, TK-BE-10-038-2, TK-BE-10-043-2, TK-BE-10-055, TK-BE-10-056, TK-BE-10-057, TK-BE-10-058, TK-BE-10-059, TK-BE-10-065, TK-BE-10-066-2, TK-BE-10-073-2, TK-BE-10-076, TK-OPS-10-001 | S | 18 |
| TK-OPS-10-003 | PD8 | Runbook và tham số vận hành PH-10 (phần PD8) | D02-03-PH10 mục 8.2; D03-09 | TK-BE-10-048, TK-BE-10-071, TK-OPS-10-001 | S | 15 |

: Task lane OPS của PH-10

### 11.9. Di trú hệ cũ (MIG)

Lane MIG có 1 task ở PD3; cổng kiểm chính RG-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-MIG-10-001 | PD3 | Di trú dữ liệu hệ cũ sang PH-10: Hub Pulsar (project, topic, subscription) | D03-03-PH10 (ánh xạ hệ cũ); D00-03 (LGC) | TK-MIG-00-101, TK-DB-10-090 | M | 16 |

: Task lane MIG của PH-10

## 12. PH-11 · dh-platform

Phân hệ có 150 task, phase chính PD4; theo lane: SPEC 5, DB 11, SEC 2, BE 67, FE 25, INT 2, QA 36, OPS 2.

### 12.1. Đặc tả máy đọc và hợp đồng (SPEC)

Lane SPEC có 5 task ở PD0, PD3; cổng kiểm chính G1, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SPEC-11-001 | PD0 | Gói đặc tả PH-11: goi.yaml, tóm tắt, AGENTS.md phân hệ | K-GOI-DAC-TA; D02-03-PH11; D03-02-PH11 | TK-SPEC-00-101, TK-SPEC-00-104 | S | 3 |
| TK-SPEC-11-002 | PD0 | Khóa hợp đồng PH-11: OpenAPI và AsyncAPI sạch lint | D03-04-PH11; 03-thiet-ke/api/ph11/ | TK-SPEC-11-001, TK-SPEC-00-105, TK-SPEC-00-102 | M | 4 |
| TK-SPEC-11-003 | PD3 | DDL PH-11 chạy được và changelog Liquibase | D03-03-PH11; 03-thiet-ke/csdl/ph11/ | TK-SPEC-11-001, TK-SPEC-00-102 | S | 4 |
| TK-SPEC-11-004 | PD3 | features.json và Gherkin chạy được PH-11 | D02-05 backlog/gherkin/us-11.feature; D05-02-PH11 | TK-SPEC-11-002, TK-SPEC-11-003 | M | 5 |
| TK-SPEC-11-005 | PD3 | Quyết định sẵn sàng PH-11 (san-sang.md) | Câu hỏi mở các tập PH11; datahub/spec/PH07/san-sang.md (mẫu) | TK-SPEC-11-004 | S | 6 |

: Task lane SPEC của PH-11

### 12.2. Cơ sở dữ liệu và lớp truy cập dữ liệu (DB)

Lane DB có 11 task ở PD4; cổng kiểm chính CI-2, CI-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-DB-11-001 | PD4 | Khung schema PH-11: vai, schema, hàm dùng chung, RLS phiên | D03-03-PH11 chương 1, 4 | TK-BE-11-000 | S | 10 |
| TK-DB-11-002 | PD4 | Bảng process_model, process_version, form_definition, service_intent, compensation_action | D03-03-PH11 (bảng process_model, process_version, form_definition…); tệp 11-0010-model.sql; phục vụ FR-11-001… | TK-DB-11-001 | M | 11 |
| TK-DB-11-003 | PD4 | Bảng process_template, variable_definition, decision_table, publish_request, test_run | D03-03-PH11 (bảng process_template, variable_definition, decision_table…); tệp 11-0010-model.sql; phục vụ FR-11-007… | TK-DB-11-002 | M | 12 |
| TK-DB-11-004 | PD4 | Bảng instance_index, instance_step, service_call, instance_change | D03-03-PH11 (bảng instance_index, instance_step, service_call…); tệp 11-0020-instance.sql; phục vụ FR-11-018… | TK-DB-11-002 | M | 12 |
| TK-DB-11-005 | PD4 | Bảng task_index, task_comment, task_attachment, delegation | D03-03-PH11 (bảng task_index, task_comment, task_attachment…); tệp 11-0030-task.sql; phục vụ FR-11-034… | TK-DB-11-004 | M | 13 |
| TK-DB-11-006 | PD4 | Bảng business_calendar, calendar_day, due_tracking | D03-03-PH11 (bảng business_calendar, calendar_day, due_tracking); tệp 11-0040-sla.sql; phục vụ FR-11-045… | TK-DB-11-005 | S | 14 |
| TK-DB-11-007 | PD4 | Bảng saga_log, saga_step | D03-03-PH11 (bảng saga_log, saga_step); tệp 11-0050-saga.sql; phục vụ FR-11-051… | TK-DB-11-004 | S | 13 |
| TK-DB-11-008 | PD4 | Bảng incident, migration_plan, tenant_setting | D03-03-PH11 (bảng incident, migration_plan, tenant_setting); tệp 11-0060-ops.sql; phục vụ FR-11-026… | TK-DB-11-004 | S | 13 |
| TK-DB-11-009 | PD4 | Bảng outbox_event, inbox_message, shedlock | D03-03-PH11 (bảng outbox_event, inbox_message, shedlock); tệp 11-0070-messaging.sql; phục vụ FR-11-019… | TK-DB-11-001 | S | 11 |
| TK-DB-11-010 | PD4 | Bảng saga_skip_request, legal_hold, compliance_sample_run | D03-03-PH11 (bảng saga_skip_request, legal_hold, compliance_sample_run); tệp 11-0075-compliance.sql; phục vụ FR-11-053… | TK-DB-11-007, TK-DB-11-005 | S | 14 |
| TK-DB-11-090 | PD4 | Dữ liệu khởi tạo, quyền vai CSDL, kiểm cách ly toàn schema PH-11 | D03-03-PH11 chương 4, 5; 03-thiet-ke/csdl/ph11/test | TK-DB-11-003, TK-DB-11-006, TK-DB-11-008, TK-DB-11-009, TK-DB-11-010 | S | 15 |

: Task lane DB của PH-11

### 12.3. Bảo mật và phân quyền (SEC)

Lane SEC có 2 task ở PD4; cổng kiểm chính CI-2, CI-7, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SEC-11-001 | PD4 | Chính sách quyền PH-11: vai trò Keycloak, Rego PERM-11-* | D02-08 (PH-11); D03-07 | TK-SEC-00-105, TK-SPEC-11-002 | S | 5 |
| TK-SEC-11-002 | PD4 | Kiểm thử bảo mật PH-11 | D05-01; D05-02-PH11 (ca bảo mật); D03-07 | TK-BE-11-001, TK-BE-11-002, TK-BE-11-003, TK-BE-11-004, TK-BE-11-005, TK-BE-11-006, TK-BE-11-007, TK-BE-11-008, TK-BE-11-009, TK-BE-11-010, TK-BE-11-011, TK-BE-11-012, TK-BE-11-013, TK-BE-11-014, TK-BE-11-015, TK-BE-11-016, TK-BE-11-017, TK-BE-11-018, TK-BE-11-019, TK-BE-11-020, TK-BE-11-021, TK-BE-11-022, TK-BE-11-025, TK-BE-11-026, TK-BE-11-027, TK-BE-11-028, TK-BE-11-030, TK-BE-11-031, TK-BE-11-032, TK-BE-11-033, TK-BE-11-034, TK-BE-11-035, TK-BE-11-036, TK-BE-11-037, TK-BE-11-038, TK-BE-11-039, TK-BE-11-040, TK-BE-11-041, TK-BE-11-042, TK-BE-11-043, TK-BE-11-045, TK-BE-11-046, TK-BE-11-047, TK-BE-11-048, TK-BE-11-049, TK-BE-11-050, TK-BE-11-051, TK-BE-11-052, TK-BE-11-053, TK-BE-11-054, TK-BE-11-055, TK-BE-11-056, TK-BE-11-057, TK-BE-11-058, TK-BE-11-059, TK-BE-11-060, TK-BE-11-061, TK-BE-11-062, TK-BE-11-063, TK-BE-11-064, TK-BE-11-065, TK-BE-11-066, TK-FE-11-01, TK-FE-11-02, TK-FE-11-03, TK-FE-11-04-2, TK-FE-11-05, TK-FE-11-06, TK-FE-11-07, TK-FE-11-08, TK-FE-11-09, TK-FE-11-10, TK-FE-11-11, TK-FE-11-12, TK-FE-11-13, TK-FE-11-14, TK-FE-11-15, TK-FE-11-16, TK-FE-11-17, TK-FE-11-18, TK-FE-11-19, TK-FE-11-20, TK-FE-11-21, TK-FE-11-22, TK-FE-11-23 | M | 21 |

: Task lane SEC của PH-11

### 12.4. Backend và API (BE)

Lane BE có 67 task ở PD4; cổng kiểm chính CI-1…CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-BE-11-000 | PD4 | Khung mô-đun PH-11 trong dh-platform | D03-02-PH11; D04-01 §3.2 | TK-BE-00-125, TK-SPEC-11-005, TK-BE-00-001, TK-BE-00-002, TK-BE-00-003, TK-BE-00-004, TK-BE-00-005, TK-BE-00-010, TK-BE-00-011, TK-BE-00-012, TK-BE-00-020, TK-BE-00-021, TK-BE-00-022, TK-BE-00-023, TK-BE-00-024, TK-BE-00-030, TK-BE-00-031, TK-BE-00-032, TK-BE-00-033, TK-BE-00-034, TK-BE-00-040, TK-BE-00-041, TK-BE-00-042, TK-BE-00-043, TK-BE-00-050, TK-BE-00-051, TK-BE-00-052, TK-BE-00-053, TK-BE-00-054, TK-BE-00-060, TK-BE-00-061, TK-BE-00-062, TK-BE-00-070, TK-BE-00-071, TK-BE-00-072, TK-BE-00-080, TK-BE-00-081, TK-BE-00-082, TK-BE-00-090, TK-BE-00-091, TK-BE-00-092, TK-BE-00-093 | S | 9 |
| TK-BE-11-001 | PD4 | FR-11-001 Liệt kê, tìm kiếm mô hình quy trình | FR-11-001; US-11-001; EP-11-A; API-11-001, API-11-002 | TK-SEC-11-001, TK-DB-11-002 | S | 12 |
| TK-BE-11-002 | PD4 | FR-11-002 Tạo mô hình quy trình | FR-11-002; US-11-002; EP-11-A; API-11-003, API-11-005, API-11-004 | TK-SEC-11-001, TK-DB-11-002 | M | 12 |
| TK-BE-11-003 | PD4 | FR-11-003 Thiết kế sơ đồ BPMN 2.0 trên trình thiết kế | FR-11-003; US-11-003; EP-11-A; API-11-009, API-11-010, API-11-012, API-11-013, API-11-028, API-11-136 | TK-SEC-11-001, TK-DB-11-002 | M | 12 |
| TK-BE-11-004 | PD4 | FR-11-004 Cấu hình thuộc tính bước | FR-11-004; US-11-004; EP-11-A; API-11-011, API-11-034, API-11-029 | TK-SEC-11-001, TK-DB-11-002 | M | 12 |
| TK-BE-11-005 | PD4 | FR-11-005 Kiểm tra tĩnh mô hình | FR-11-005; US-11-005; EP-11-A; API-11-014 | TK-SEC-11-001, TK-DB-11-002 | S | 12 |
| TK-BE-11-006 | PD4 | FR-11-006 Quản lý phiên bản nháp, so sánh hai phiên bản | FR-11-006; US-11-006; EP-11-A; API-11-007, API-11-008, API-11-009, API-11-015 | TK-SEC-11-001, TK-DB-11-002 | S | 12 |
| TK-BE-11-007 | PD4 | FR-11-007 Gửi duyệt phát hành mô hình | FR-11-007; US-11-007; EP-11-A; API-11-016, API-11-017; EVT-11-08 | TK-SEC-11-001, TK-DB-11-003 | M | 13 |
| TK-BE-11-008 | PD4 | FR-11-008 Duyệt hoặc từ chối phát hành, triển khai lên engine | FR-11-008; US-11-008; EP-11-A; API-11-018, API-11-019, API-11-020, API-11-021; EVT-11-01, EVT-11-10 | TK-SEC-11-001, TK-DB-11-003 | L | 13 |
| TK-BE-11-009 | PD4 | FR-11-009 Ngừng dùng, thu hồi phiên bản | FR-11-009; US-11-009; EP-11-A; API-11-006, API-11-022, API-11-023, API-11-131; EVT-11-02 | TK-SEC-11-001, TK-DB-11-002 | M | 12 |
| TK-BE-11-010 | PD4 | FR-11-010 Nhập, xuất tệp BPMN 2.0 XML và gói quy trình | FR-11-010; US-11-010; EP-11-A; API-11-004, API-11-024 | TK-SEC-11-001, TK-DB-11-002 | L | 12 |
| TK-BE-11-011 | PD4 | FR-11-011 Chạy thử mô hình với service task giả lập | FR-11-011; US-11-011; EP-11-A; API-11-025, API-11-026, API-11-027 | TK-SEC-11-001, TK-DB-11-003 | S | 13 |
| TK-BE-11-012 | PD4 | FR-11-012 Quản lý biểu mẫu việc người dùng | FR-11-012; US-11-012; EP-11-B; API-11-029, API-11-030, API-11-031, API-11-032, API-11-033 | TK-SEC-11-001, TK-DB-11-002 | S | 12 |
| TK-BE-11-013 | PD4 | FR-11-013 Đăng ký ý định nghiệp vụ và ánh xạ sang luồng PH-04 | FR-11-013; US-11-013; EP-11-B; API-11-034, API-11-035, API-11-036, API-11-037, API-11-038 | TK-SEC-11-001, TK-DB-11-002 | S | 12 |
| TK-BE-11-014 | PD4 | FR-11-014 Đăng ký hành động bù trừ theo bước | FR-11-014; US-11-014; EP-11-B; API-11-020, API-11-039, API-11-040 | TK-SEC-11-001, TK-DB-11-002 | S | 12 |
| TK-BE-11-015 | PD4 | FR-11-015 Quản lý mẫu quy trình dùng chung | FR-11-015; US-11-015; EP-11-B; API-11-041, API-11-042, API-11-043 | TK-SEC-11-001, TK-DB-11-003 | M | 13 |
| TK-BE-11-016 | PD4 | FR-11-016 Khai báo biến quy trình và phân loại dữ liệu | FR-11-016; US-11-016; EP-11-B; API-11-044, API-11-045 | TK-SEC-11-001, TK-DB-11-003 | S | 13 |
| TK-BE-11-017 | PD4 | FR-11-017 Bảng quyết định DMN đơn giản cho rẽ nhánh | FR-11-017; US-11-017; EP-11-B; API-11-046, API-11-047, API-11-048 | TK-SEC-11-001, TK-DB-11-003 | S | 13 |
| TK-BE-11-018 | PD4 | FR-11-018 Khởi tạo phiên qua API | FR-11-018; US-11-018; EP-11-C; API-11-049, API-11-052; EVT-11-03 | TK-SEC-11-001, TK-DB-11-004 | L | 13 |
| TK-BE-11-019 | PD4 | FR-11-019 Khởi tạo phiên từ sự kiện PH-10 | FR-11-019; US-11-019; EP-11-C; API-11-126; EVT-11-03 | TK-SEC-11-001, TK-DB-11-004, TK-DB-11-009 | S | 13 |
| TK-BE-11-020 | PD4 | FR-11-020 Khởi tạo phiên thủ công trên giao diện | FR-11-020; US-11-020; EP-11-C; API-11-049, API-11-127; EVT-11-03 | TK-SEC-11-001, TK-DB-11-004 | S | 13 |
| TK-BE-11-021 | PD4 | FR-11-021 Liệt kê, tìm kiếm phiên | FR-11-021; US-11-021; EP-11-C; API-11-050, API-11-128 | TK-SEC-11-001, TK-DB-11-004 | S | 13 |
| TK-BE-11-022 | PD4 | FR-11-022 Xem chi tiết phiên | FR-11-022; US-11-022; EP-11-C; API-11-051, API-11-052, API-11-053, API-11-054, API-11-055, API-11-070 | TK-SEC-11-001, TK-DB-11-004 | S | 13 |
| TK-BE-11-023 | PD4 | FR-11-023 Tạm dừng, tiếp tục phiên | FR-11-023; US-11-023; EP-11-C; API-11-056, API-11-057; EVT-11-07 | TK-SEC-11-001, TK-DB-11-004 | S | 13 |
| TK-BE-11-024 | PD4 | FR-11-024 Hủy phiên kèm bù trừ tùy chọn | FR-11-024; US-11-024; EP-11-C; API-11-058; EVT-11-06, EVT-11-13 | TK-SEC-11-001, TK-DB-11-004 | M | 13 |
| TK-BE-11-025 | PD4 | FR-11-025 Sửa biến phiên có kiểm soát | FR-11-025; US-11-025; EP-11-C; API-11-059, API-11-060, API-11-061, API-11-062 | TK-SEC-11-001, TK-DB-11-004 | S | 13 |
| TK-BE-11-026 | PD4 | FR-11-026 Di trú phiên sang phiên bản mô hình mới | FR-11-026; US-11-026; EP-11-C; API-11-063, API-11-064, API-11-065, API-11-066, API-11-067, API-11-068 | TK-SEC-11-001, TK-DB-11-008 | M | 14 |
| TK-BE-11-027 | PD4 | FR-11-027 Chuyển phiên tới bước khác | FR-11-027; US-11-027; EP-11-C; API-11-059, API-11-060, API-11-061, API-11-062; EVT-11-04 | TK-SEC-11-001, TK-DB-11-004 | S | 13 |
| TK-BE-11-028 | PD4 | FR-11-028 Gửi lệnh thực thi service task tới PH-04 | FR-11-028; US-11-028; EP-11-D; API-11-070, API-11-071; EVT-11-17 | TK-SEC-11-001, TK-DB-11-004, TK-DB-11-009 | M | 13 |
| TK-BE-11-029 | PD4 | FR-11-029 Nhận kết quả, lỗi service task và tương quan | FR-11-029; US-11-029; EP-11-D; API-11-070; EVT-11-04, EVT-11-13, EVT-11-16 | TK-SEC-11-001, TK-DB-11-004, TK-DB-11-009 | M | 13 |
| TK-BE-11-030 | PD4 | FR-11-030 Chờ thông điệp, sự kiện | FR-11-030; US-11-030; EP-11-D; API-11-069; EVT-11-04 | TK-SEC-11-001, TK-DB-11-009 | S | 12 |
| TK-BE-11-031 | PD4 | FR-11-031 Hẹn giờ khởi tạo, trung gian, biên | FR-11-031; US-11-031; EP-11-D; EVT-11-04 | TK-SEC-11-001, TK-DB-11-001 | M | 11 |
| TK-BE-11-032 | PD4 | FR-11-032 Gửi thông báo từ quy trình | FR-11-032; US-11-032; EP-11-D; EVT-11-20 | TK-SEC-11-001, TK-DB-11-009 | M | 12 |
| TK-BE-11-033 | PD4 | FR-11-033 Gọi quy trình con | FR-11-033; US-11-033; EP-11-D; EVT-11-03, EVT-11-05 | TK-SEC-11-001, TK-DB-11-001 | S | 11 |
| TK-BE-11-034 | PD4 | FR-11-034 Tạo việc và phân công | FR-11-034; US-11-034; EP-11-E; API-11-072; EVT-11-08, EVT-11-09 | TK-SEC-11-001, TK-DB-11-005 | M | 14 |
| TK-BE-11-035 | PD4 | FR-11-035 Đăng ký việc vào hộp "Việc của tôi" | FR-11-035; US-11-035; EP-11-E; API-11-072, API-11-125; EVT-11-08, EVT-11-09, EVT-11-10 | TK-SEC-11-001, TK-DB-11-005 | S | 14 |
| TK-BE-11-036 | PD4 | FR-11-036 Nhận việc, trả lại việc | FR-11-036; US-11-036; EP-11-E; API-11-074, API-11-075; EVT-11-09 | TK-SEC-11-001, TK-DB-11-005 | S | 14 |
| TK-BE-11-037 | PD4 | FR-11-037 Xem chi tiết việc và hồ sơ liên quan | FR-11-037; US-11-037; EP-11-E; API-11-073 | TK-SEC-11-001, TK-DB-11-005 | S | 14 |
| TK-BE-11-038 | PD4 | FR-11-038 Hoàn thành việc với biểu mẫu, ý kiến, quyết định | FR-11-038; US-11-038; EP-11-E; API-11-076; EVT-11-10, EVT-11-04 | TK-SEC-11-001, TK-DB-11-005 | L | 14 |
| TK-BE-11-039 | PD4 | FR-11-039 Lưu nháp kết quả việc | FR-11-039; US-11-039; EP-11-E; API-11-077 | TK-SEC-11-001, TK-DB-11-005 | S | 14 |
| TK-BE-11-040 | PD4 | FR-11-040 Chuyển việc cho người khác | FR-11-040; US-11-040; EP-11-E; API-11-078; EVT-11-09 | TK-SEC-11-001, TK-DB-11-005 | S | 14 |
| TK-BE-11-041 | PD4 | FR-11-041 Ủy quyền khi vắng mặt | FR-11-041; US-11-041; EP-11-E; API-11-079, API-11-080, API-11-081; EVT-11-09 | TK-SEC-11-001, TK-DB-11-005 | S | 14 |
| TK-BE-11-042 | PD4 | FR-11-042 Phân công lại hàng loạt | FR-11-042; US-11-042; EP-11-E; API-11-082; EVT-11-09 | TK-SEC-11-001, TK-DB-11-005 | S | 14 |
| TK-BE-11-043 | PD4 | FR-11-043 Đính kèm tệp, trao đổi ý kiến trên việc | FR-11-043; US-11-043; EP-11-E; API-11-083, API-11-084, API-11-085, API-11-086 | TK-SEC-11-001, TK-DB-11-005 | S | 14 |
| TK-BE-11-044 | PD4 | FR-11-044 Trả về bước trước, yêu cầu bổ sung hồ sơ | FR-11-044; US-11-044; EP-11-E; API-11-087, API-11-088, API-11-089; EVT-11-10, EVT-11-04 | TK-SEC-11-001, TK-DB-11-005 | M | 14 |
| TK-BE-11-045 | PD4 | FR-11-045 Quản lý lịch làm việc theo tenant | FR-11-045; US-11-045; EP-11-F; API-11-090, API-11-091, API-11-092 | TK-SEC-11-001, TK-DB-11-006 | S | 15 |
| TK-BE-11-046 | PD4 | FR-11-046 Tính hạn xử lý theo ngày làm việc cho phiên và việc | FR-11-046; US-11-046; EP-11-F; API-11-093 | TK-SEC-11-001, TK-DB-11-006 | S | 15 |
| TK-BE-11-047 | PD4 | FR-11-047 Nhắc hạn trước hạn | FR-11-047; US-11-047; EP-11-F; EVT-11-11 | TK-SEC-11-001, TK-DB-11-006 | S | 15 |
| TK-BE-11-048 | PD4 | FR-11-048 Xử lý quá hạn, leo thang | FR-11-048; US-11-048; EP-11-F; EVT-11-12 | TK-SEC-11-001, TK-DB-11-006 | S | 15 |
| TK-BE-11-049 | PD4 | FR-11-049 Tạm dừng tính hạn khi chờ bổ sung | FR-11-049; US-11-049; EP-11-F; API-11-089; EVT-11-04 | TK-DB-11-006, TK-BE-11-044, TK-BE-11-023 | S | 15 |
| TK-BE-11-050 | PD4 | FR-11-050 Báo cáo đúng hạn, trễ hạn | FR-11-050; US-11-050; EP-11-F; API-11-094, API-11-095 | TK-SEC-11-001, TK-DB-11-006 | S | 15 |
| TK-BE-11-051 | PD4 | FR-11-051 Điều phối bù trừ khi lỗi bước | FR-11-051; US-11-051; EP-11-G; API-11-098; EVT-11-13, EVT-11-14, EVT-11-15, EVT-11-17, EVT-11-04 | TK-DB-11-007, TK-BE-11-029, TK-BE-11-024 | M | 14 |
| TK-BE-11-052 | PD4 | FR-11-052 Theo dõi nhật ký Saga | FR-11-052; US-11-052; EP-11-G; API-11-096, API-11-097, API-11-129 | TK-SEC-11-001, TK-DB-11-007 | S | 14 |
| TK-BE-11-053 | PD4 | FR-11-053 Xử lý bù trừ thất bại | FR-11-053; US-11-053; EP-11-G; API-11-099, API-11-100, API-11-101, API-11-132, API-11-133; EVT-11-14 | TK-SEC-11-001, TK-DB-11-010 | M | 15 |
| TK-BE-11-054 | PD4 | FR-11-054 Đối soát bù trừ định kỳ | FR-11-054; US-11-054; EP-11-G; API-11-102, API-11-103; EVT-11-16 | TK-SEC-11-001, TK-DB-11-010 | S | 15 |
| TK-BE-11-055 | PD4 | FR-11-055 Cung cấp tiến độ hồ sơ cho kênh DVC | FR-11-055; US-11-055; EP-11-H; API-11-104 | TK-SEC-11-001, TK-DB-11-004 | S | 13 |
| TK-BE-11-056 | PD4 | FR-11-056 Phát sự kiện tiến độ | FR-11-056; US-11-056; EP-11-H; EVT-11-03, EVT-11-04, EVT-11-05, EVT-11-06, EVT-11-07 | TK-SEC-11-001, TK-DB-11-004, TK-DB-11-009, TK-SPEC-10-002 | S | 13 |
| TK-BE-11-057 | PD4 | FR-11-057 Tra lịch sử bước phục vụ kiểm toán | FR-11-057; US-11-057; EP-11-H; API-11-105, API-11-106 | TK-SEC-11-001, TK-DB-11-004 | S | 13 |
| TK-BE-11-058 | PD4 | FR-11-058 Bảng điều khiển giám sát quy trình | FR-11-058; US-11-058; EP-11-I; API-11-107 | TK-SEC-11-001, TK-DB-11-001 | S | 11 |
| TK-BE-11-059 | PD4 | FR-11-059 Phát hiện tắc nghẽn bước | FR-11-059; US-11-059; EP-11-I; API-11-108; EVT-11-16 | TK-SEC-11-001, TK-DB-11-004 | S | 13 |
| TK-BE-11-060 | PD4 | FR-11-060 Quản lý sự cố engine và thử lại | FR-11-060; US-11-060; EP-11-I; API-11-109, API-11-110, API-11-111, API-11-112, API-11-113; EVT-11-16 | TK-SEC-11-001, TK-DB-11-008 | M | 14 |
| TK-BE-11-061 | PD4 | FR-11-061 Chỉ số và cảnh báo vận hành | FR-11-061; US-11-061; EP-11-I; API-11-114, API-11-115 | TK-SEC-11-001, TK-DB-11-008 | S | 14 |
| TK-BE-11-062 | PD4 | FR-11-062 Cấu hình tham số 11.* theo tenant | FR-11-062; US-11-062; EP-11-J; API-11-116, API-11-117 | TK-SEC-11-001, TK-DB-11-008 | S | 14 |
| TK-BE-11-063 | PD4 | FR-11-063 Lưu giữ, dọn lịch sử phiên | FR-11-063; US-11-063; EP-11-J; API-11-118, API-11-119, API-11-120, API-11-134, API-11-135 | TK-SEC-11-001, TK-DB-11-008, TK-DB-11-010 | S | 15 |
| TK-BE-11-064 | PD4 | FR-11-064 Xuất bằng chứng tuân thủ BPMN 2.0 | FR-11-064; US-11-064; EP-11-J; API-11-121, API-11-137, API-11-122 | TK-SEC-11-001, TK-DB-11-010 | S | 15 |
| TK-BE-11-065 | PD4 | FR-11-065 Xem nhật ký kiểm toán phân hệ | FR-11-065; US-11-065; EP-11-J; API-11-123, API-11-130 | TK-SEC-11-001, TK-DB-11-009 | S | 12 |
| TK-BE-11-066 | PD4 | FR-11-066 Gợi ý xử lý việc bằng AI | FR-11-066; US-11-066; EP-11-J; API-11-124 | TK-SEC-11-001, TK-DB-11-001, TK-SPEC-17-002 | S | 11 |

: Task lane BE của PH-11

### 12.5. Giao diện màn hình (FE)

Lane FE có 25 task ở PD4; cổng kiểm chính CI-4, CI-6, CI-9. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-FE-11-00 | PD4 | Khung tính năng PH-11 trên dh-console | D03-06-PH11 (danh sách màn); D03-06-00 §2.3 | TK-SPEC-11-002, TK-FE-00-001, TK-FE-00-002, TK-FE-00-003, TK-FE-00-004, TK-FE-00-005, TK-FE-00-011, TK-FE-00-020, TK-FE-00-021, TK-FE-00-022, TK-FE-00-023, TK-FE-00-024, TK-FE-00-030, TK-FE-00-031, TK-FE-00-032, TK-FE-00-033, TK-FE-00-034, TK-FE-00-040, TK-FE-00-043, TK-FE-00-050, TK-FE-00-051, TK-FE-00-052, TK-FE-00-053, TK-FE-00-054, TK-FE-00-060, TK-FE-00-061, TK-FE-00-062, TK-FE-00-070, TK-FE-00-071, TK-FE-00-072, TK-FE-00-080, TK-FE-00-081, TK-FE-00-082, TK-FE-00-090 | S | 18 |
| TK-FE-11-01 | PD4 | UI-11-01 Danh sách mô hình quy trình | UI-11-01; FR-11-001 | TK-FE-11-00, TK-SPEC-11-005 | S | 19 |
| TK-FE-11-02 | PD4 | UI-11-02 Tạo mô hình | UI-11-02; FR-11-002, FR-11-010 | TK-FE-11-00, TK-SPEC-11-005 | S | 19 |
| TK-FE-11-03 | PD4 | UI-11-03 Chi tiết mô hình | UI-11-03; FR-11-006, FR-11-007, FR-11-009, FR-11-010 | TK-FE-11-00, TK-SPEC-11-005, TK-DS-00-369 | S | 19 |
| TK-FE-11-04 | PD4 | UI-11-04 Trình thiết kế BPMN · phần 1/2: Mục đích và phạm vi; Wireframe tổng thể (màn 1440 × 900); Lưới bố cục và kích thước; ① Thanh công cụ… | UI-11-04; FR-11-003, FR-11-004, FR-11-005, FR-11-007, FR-11-014, FR-11-016, FR-11-017, FR-11-019, FR-11-031, FR-11-032; D03-06-PH11 mục UI-11-04 | TK-FE-11-00, TK-SPEC-11-005, TK-DS-00-407, TK-DS-00-350, TK-DS-00-345, TK-DS-00-348, TK-DS-00-364, TK-DS-00-346, TK-DS-00-347, TK-DS-00-360, TK-DS-00-351 | M | 19 |
| TK-FE-11-04-2 | PD4 | UI-11-04 Trình thiết kế BPMN · phần 2/2: Trạng thái màn; Khả năng truy cập (WCAG 2.2 AA); Bản hi-fi | UI-11-04; FR-11-003, FR-11-004, FR-11-005, FR-11-007, FR-11-014, FR-11-016, FR-11-017, FR-11-019, FR-11-031, FR-11-032; D03-06-PH11 mục UI-11-04 | TK-FE-11-04 | M | 20 |
| TK-FE-11-05 | PD4 | UI-11-05 So sánh hai phiên bản | UI-11-05; FR-11-006 | TK-FE-11-00, TK-SPEC-11-005, TK-DS-00-368 | S | 19 |
| TK-FE-11-06 | PD4 | UI-11-06 Chạy thử mô hình | UI-11-06; FR-11-011 | TK-FE-11-00, TK-SPEC-11-005, TK-DS-00-365 | S | 19 |
| TK-FE-11-07 | PD4 | UI-11-07 Duyệt phát hành mô hình | UI-11-07; FR-11-008 | TK-FE-11-00, TK-SPEC-11-005, TK-DS-00-368 | S | 19 |
| TK-FE-11-08 | PD4 | UI-11-08 Biểu mẫu việc người dùng | UI-11-08; FR-11-012 | TK-FE-11-00, TK-SPEC-11-005, TK-DS-00-365, TK-DS-00-366 | S | 19 |
| TK-FE-11-09 | PD4 | UI-11-09 Ý định nghiệp vụ và bù trừ | UI-11-09; FR-11-013, FR-11-014 | TK-FE-11-00, TK-SPEC-11-005, TK-DS-00-363, TK-DS-00-366 | S | 19 |
| TK-FE-11-10 | PD4 | UI-11-10 Mẫu quy trình dùng chung | UI-11-10; FR-11-015 | TK-FE-11-00, TK-SPEC-11-005 | S | 19 |
| TK-FE-11-11 | PD4 | UI-11-11 Danh sách phiên quy trình | UI-11-11; FR-11-021 | TK-FE-11-00, TK-SPEC-11-005, TK-DS-00-243 | S | 19 |
| TK-FE-11-12 | PD4 | UI-11-12 Chi tiết phiên | UI-11-12; FR-11-022, FR-11-023, FR-11-024, FR-11-025, FR-11-027, FR-11-028, FR-11-029, FR-11-030, FR-11-031, FR-11-033… | TK-FE-11-00, TK-SPEC-11-005 | S | 19 |
| TK-FE-11-13 | PD4 | UI-11-13 Khởi tạo phiên thủ công | UI-11-13; FR-11-020 | TK-FE-11-00, TK-SPEC-11-005, TK-DS-00-365 | S | 19 |
| TK-FE-11-14 | PD4 | UI-11-14 Di trú phiên sang phiên bản mới | UI-11-14; FR-11-026 | TK-FE-11-00, TK-SPEC-11-005, TK-DS-00-363, TK-DS-00-375 | S | 19 |
| TK-FE-11-15 | PD4 | UI-11-15 Xử lý việc | UI-11-15; FR-11-012, FR-11-034, FR-11-036, FR-11-037, FR-11-038, FR-11-039, FR-11-040, FR-11-043, FR-11-044, FR-11-046… | TK-FE-11-00, TK-SPEC-11-005, TK-DS-00-371, TK-DS-00-372, TK-DS-00-243, TK-DS-00-365, TK-DS-00-360 | M | 19 |
| TK-FE-11-16 | PD4 | UI-11-16 Phân công lại hàng loạt | UI-11-16; FR-11-042 | TK-FE-11-00, TK-SPEC-11-005, TK-DS-00-239 | S | 19 |
| TK-FE-11-17 | PD4 | UI-11-17 Ủy quyền vắng mặt của tôi | UI-11-17; FR-11-041 | TK-FE-11-00, TK-SPEC-11-005, TK-DS-00-239 | S | 19 |
| TK-FE-11-18 | PD4 | UI-11-18 Lịch làm việc | UI-11-18; FR-11-045, FR-11-046 | TK-FE-11-00, TK-SPEC-11-005, TK-DS-00-386, TK-DS-00-363 | S | 19 |
| TK-FE-11-19 | PD4 | UI-11-19 Giám sát quy trình | UI-11-19; FR-11-048, FR-11-058, FR-11-059, FR-11-061 | TK-FE-11-00, TK-SPEC-11-005, TK-DS-00-406 | S | 19 |
| TK-FE-11-20 | PD4 | UI-11-20 Sự cố engine và việc lỗi | UI-11-20; FR-11-019, FR-11-029, FR-11-060 | TK-FE-11-00, TK-SPEC-11-005 | S | 19 |
| TK-FE-11-21 | PD4 | UI-11-21 Nhật ký Saga và đối soát bù trừ | UI-11-21; FR-11-051, FR-11-052, FR-11-053, FR-11-054 | TK-FE-11-00, TK-SPEC-11-005 | S | 19 |
| TK-FE-11-22 | PD4 | UI-11-22 Báo cáo hạn xử lý | UI-11-22; FR-11-050 | TK-FE-11-00, TK-SPEC-11-005 | S | 19 |
| TK-FE-11-23 | PD4 | UI-11-23 Cài đặt phân hệ | UI-11-23; FR-11-061, FR-11-062, FR-11-063, FR-11-064, FR-11-065 | TK-FE-11-00, TK-SPEC-11-005, TK-DS-00-363 | S | 19 |

: Task lane FE của PH-11

### 12.6. Tích hợp giữa phân hệ và hệ ngoài (INT)

Lane INT có 2 task ở PD4, PD5; cổng kiểm chính CI-3, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-INT-11-001 | PD4 | Tích hợp PH-11 với PH-10: FR-11-056 | FR-11-056; tham chiếu FR-10-067 | TK-BE-11-056, TK-BE-10-067 | M | 14 |
| TK-INT-11-002 | PD5 | Tích hợp PH-11 với PH-17: FR-11-066 | FR-11-066; tham chiếu API-17-190, API-17-191 | TK-BE-11-066, TK-BE-17-061 | M | 13 |

: Task lane INT của PH-11

### 12.7. Kiểm thử và đánh giá (QA)

Lane QA có 36 task ở PD4; cổng kiểm chính CI-9, RG-2, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-QA-11-01 | PD4 | TS-11-01 Tạo mô hình, bản nháp, so sánh, nhập, xuất và mẫu dùng chung | TS-11-01; TC-11-001…009; FR-11-001, FR-11-002, FR-11-006, FR-11-010, FR-11-015; UI-11-01, UI-11-02, UI-11-03, UI-11-05, UI-11-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-11-001, TK-BE-11-002, TK-BE-11-006, TK-BE-11-010, TK-BE-11-015, TK-FE-11-01, TK-FE-11-02, TK-FE-11-03, TK-FE-11-05, TK-FE-11-10 | M | 20 |
| TK-QA-11-02 | PD4 | TS-11-02 Thiết kế BPMN, thuộc tính bước, kiểm tra tĩnh và chạy thử | TS-11-02; TC-11-010…018; FR-11-003, FR-11-004, FR-11-005, FR-11-011, FR-11-013; UI-11-04, UI-11-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-11-003, TK-BE-11-004, TK-BE-11-005, TK-BE-11-011, TK-BE-11-013, TK-FE-11-04-2, TK-FE-11-06 | M | 21 |
| TK-QA-11-03 | PD4 | TS-11-03 Biến, biểu mẫu việc và bảng quyết định | TS-11-03; TC-11-019…023; FR-11-012, FR-11-016, FR-11-017; UI-11-04, UI-11-08 | TK-QA-00-101, TK-QA-00-102, TK-BE-11-012, TK-BE-11-016, TK-BE-11-017, TK-FE-11-04-2, TK-FE-11-08 | M | 21 |
| TK-QA-11-04 | PD4 | TS-11-04 Ý định nghiệp vụ và hành động bù trừ | TS-11-04; TC-11-024…027; FR-11-013, FR-11-014; UI-11-09 | TK-QA-00-101, TK-QA-00-102, TK-BE-11-013, TK-BE-11-014, TK-FE-11-09 | M | 20 |
| TK-QA-11-05 | PD4 | TS-11-05 Gửi duyệt, duyệt phát hành bốn mắt, ngừng dùng và thu hồi phiên bản | TS-11-05; TC-11-028…167; FR-11-007, FR-11-008, FR-11-009, FR-11-014; UI-11-03, UI-11-07 | TK-QA-00-101, TK-QA-00-102, TK-BE-11-007, TK-BE-11-008, TK-BE-11-009, TK-BE-11-014, TK-FE-11-03, TK-FE-11-07 | M | 20 |
| TK-QA-11-06 | PD4 | TS-11-06 Khởi tạo phiên liên thông từ Cổng DVC, sự kiện PH-10 hoặc thủ công | TS-11-06; TC-11-036…168; FR-11-018, FR-11-019, FR-11-020, FR-11-046, FR-11-056; UI-11-13, UI-11-20 | TK-QA-00-101, TK-QA-00-102, TK-BE-11-018, TK-BE-11-019, TK-BE-11-020, TK-BE-11-046, TK-BE-11-056, TK-FE-11-13, TK-FE-11-20 | M | 20 |
| TK-QA-11-07 | PD4 | TS-11-07 Thực thi bước tự động qua PH-04 và nhận kết quả | TS-11-07; TC-11-042…048; FR-11-016, FR-11-028, FR-11-029 | TK-QA-00-101, TK-QA-00-102, TK-BE-11-016, TK-BE-11-028, TK-BE-11-029 | M | 14 |
| TK-QA-11-08 | PD4 | TS-11-08 Chờ thông điệp, hẹn giờ, gửi thông báo và gọi quy trình con | TS-11-08; TC-11-049…054; FR-11-030, FR-11-031, FR-11-032, FR-11-033 | TK-QA-00-101, TK-QA-00-102, TK-BE-11-030, TK-BE-11-031, TK-BE-11-032, TK-BE-11-033 | M | 13 |
| TK-QA-11-09 | PD4 | TS-11-09 Tạo việc, phân công và đưa vào hộp "Việc của tôi" | TS-11-09; TC-11-055…059; FR-11-015, FR-11-034, FR-11-035, FR-11-046; UI-11-20 | TK-QA-00-101, TK-QA-00-102, TK-BE-11-015, TK-BE-11-034, TK-BE-11-035, TK-BE-11-046, TK-FE-11-20 | M | 20 |
| TK-QA-11-10 | PD4 | TS-11-10 Nhận việc, xem hồ sơ và hoàn thành việc với biểu mẫu, ý kiến, quyết định | TS-11-10; TC-11-060…067; FR-11-036, FR-11-037, FR-11-038, FR-11-039, FR-11-046, FR-11-066; UI-11-15 | TK-QA-00-101, TK-QA-00-102, TK-BE-11-036, TK-BE-11-037, TK-BE-11-038, TK-BE-11-039, TK-BE-11-046, TK-BE-11-066, TK-FE-11-15 | M | 20 |
| TK-QA-11-11 | PD4 | TS-11-11 Trả về bước trước, yêu cầu bổ sung hồ sơ và tạm dừng tính hạn | TS-11-11; TC-11-068…169; FR-11-024, FR-11-044, FR-11-046, FR-11-049, FR-11-060; UI-11-20 | TK-QA-00-101, TK-QA-00-102, TK-BE-11-024, TK-BE-11-046, TK-BE-11-049, TK-BE-11-060, TK-FE-11-20 | M | 20 |
| TK-QA-11-12 | PD4 | TS-11-12 Chuyển việc, trao đổi ý kiến và đính kèm tệp trên việc | TS-11-12; TC-11-073…076; FR-11-040, FR-11-043 | TK-QA-00-101, TK-QA-00-102, TK-BE-11-040, TK-BE-11-043 | M | 15 |
| TK-QA-11-13 | PD4 | TS-11-13 Ủy quyền khi vắng mặt và phân công lại hàng loạt | TS-11-13; TC-11-077…080; FR-11-041, FR-11-042; UI-11-16, UI-11-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-11-041, TK-BE-11-042, TK-FE-11-16, TK-FE-11-17 | M | 20 |
| TK-QA-11-14 | PD4 | TS-11-14 Quản lý lịch làm việc, tính hạn, nhắc hạn và leo thang quá hạn | TS-11-14; TC-11-081…089; FR-11-016, FR-11-045, FR-11-046, FR-11-047, FR-11-048; UI-11-18, UI-11-19, UI-11-20 | TK-QA-00-101, TK-QA-00-102, TK-BE-11-016, TK-BE-11-045, TK-BE-11-046, TK-BE-11-047, TK-BE-11-048, TK-FE-11-18, TK-FE-11-19, TK-FE-11-20 | M | 20 |
| TK-QA-11-15 | PD4 | TS-11-15 Tra cứu và xem chi tiết phiên | TS-11-15; TC-11-090…093; FR-11-021, FR-11-022; UI-11-11, UI-11-12 | TK-QA-00-101, TK-QA-00-102, TK-BE-11-021, TK-BE-11-022, TK-FE-11-11, TK-FE-11-12 | M | 20 |
| TK-QA-11-16 | PD4 | TS-11-16 Tạm dừng, tiếp tục và hủy phiên | TS-11-16; TC-11-094…170; FR-11-023, FR-11-024, FR-11-051 | TK-QA-00-101, TK-QA-00-102, TK-BE-11-023, TK-BE-11-051 | M | 15 |
| TK-QA-11-17 | PD4 | TS-11-17 Can thiệp phiên có duyệt: sửa biến, chuyển bước, di trú | TS-11-17; TC-11-099…102; FR-11-025, FR-11-026, FR-11-027; UI-11-14 | TK-QA-00-101, TK-QA-00-102, TK-BE-11-025, TK-BE-11-026, TK-BE-11-027, TK-FE-11-14 | M | 20 |
| TK-QA-11-18 | PD4 | TS-11-18 Điều phối bù trừ Saga khi lỗi bước | TS-11-18; TC-11-103…106; FR-11-051, FR-11-053 | TK-QA-00-101, TK-QA-00-102, TK-BE-11-051, TK-BE-11-053 | M | 16 |
| TK-QA-11-19 | PD4 | TS-11-19 Theo dõi nhật ký Saga, xử lý bù trừ thủ công và đối soát định kỳ | TS-11-19; TC-11-107…111; FR-11-052, FR-11-053, FR-11-054; UI-11-21 | TK-QA-00-101, TK-QA-00-102, TK-BE-11-052, TK-BE-11-053, TK-BE-11-054, TK-FE-11-21 | M | 20 |
| TK-QA-11-20 | PD4 | TS-11-20 Tra tiến độ hồ sơ cho Cổng DVC và phát sự kiện tiến độ | TS-11-20; TC-11-112…116; FR-11-006, FR-11-018, FR-11-021, FR-11-055, FR-11-056; UI-11-19 | TK-QA-00-101, TK-QA-00-102, TK-BE-11-006, TK-BE-11-018, TK-BE-11-021, TK-BE-11-055, TK-BE-11-056, TK-FE-11-19 | M | 20 |
| TK-QA-11-21 | PD4 | TS-11-21 Giám sát quy trình, phát hiện tắc nghẽn và báo cáo đúng hạn, trễ hạn | TS-11-21; TC-11-117…120; FR-11-050, FR-11-058, FR-11-059; UI-11-19, UI-11-22 | TK-QA-00-101, TK-QA-00-102, TK-BE-11-050, TK-BE-11-058, TK-BE-11-059, TK-FE-11-19, TK-FE-11-22 | M | 20 |
| TK-QA-11-22 | PD4 | TS-11-22 Xử lý sự cố engine và thử lại | TS-11-22; TC-11-121…123; FR-11-060; UI-11-20 | TK-QA-00-101, TK-QA-00-102, TK-BE-11-060, TK-FE-11-20 | M | 20 |
| TK-QA-11-23 | PD4 | TS-11-23 Cấu hình cảnh báo, tham số `11.*` và chính sách lưu giữ | TS-11-23; TC-11-124…127; FR-11-019, FR-11-024, FR-11-061, FR-11-062, FR-11-063; UI-11-23 | TK-QA-00-101, TK-QA-00-102, TK-BE-11-019, TK-BE-11-024, TK-BE-11-061, TK-BE-11-062, TK-BE-11-063, TK-FE-11-23 | M | 20 |
| TK-QA-11-24 | PD4 | TS-11-24 Kiểm toán lịch sử bước, nhật ký phân hệ và bằng chứng tuân thủ BPMN 2.0 | TS-11-24; TC-11-128…171; FR-11-021, FR-11-023, FR-11-052, FR-11-057, FR-11-064, FR-11-065 | TK-QA-00-101, TK-QA-00-102, TK-BE-11-021, TK-BE-11-023, TK-BE-11-052, TK-BE-11-057, TK-BE-11-064, TK-BE-11-065 | M | 16 |
| TK-QA-11-25 | PD4 | TS-11-25 Cô lập tenant: API, RLS, Flowable, Kafka | TS-11-25; TC-11-132…136; FR-11-008, FR-11-018, FR-11-020, FR-11-021, FR-11-030, FR-11-055 | TK-QA-00-101, TK-QA-00-102, TK-BE-11-008, TK-BE-11-018, TK-BE-11-020, TK-BE-11-021, TK-BE-11-030, TK-BE-11-055 | M | 14 |
| TK-QA-11-26 | PD4 | TS-11-26 Phân quyền theo ma trận PERM-11 và bốn mắt | TS-11-26; TC-11-137…139; FR-11-008, FR-11-009, FR-11-014, FR-11-015, FR-11-018, FR-11-020, FR-11-025, FR-11-026… | TK-QA-00-101, TK-QA-00-102, TK-BE-11-008, TK-BE-11-009, TK-BE-11-014, TK-BE-11-015, TK-BE-11-018, TK-BE-11-020, TK-BE-11-025, TK-BE-11-026, TK-BE-11-027, TK-BE-11-028, TK-BE-11-035, TK-BE-11-053, TK-BE-11-055 | M | 16 |
| TK-QA-11-27 | PD4 | TS-11-27 Che dữ liệu cá nhân trong biến, sự kiện, lệnh, nhật ký | TS-11-27; TC-11-140…142; FR-11-016, FR-11-021, FR-11-022, FR-11-028, FR-11-037, FR-11-055, FR-11-056 | TK-QA-00-101, TK-QA-00-102, TK-BE-11-016, TK-BE-11-021, TK-BE-11-022, TK-BE-11-028, TK-BE-11-037, TK-BE-11-055, TK-BE-11-056 | M | 15 |
| TK-QA-11-28 | PD4 | TS-11-28 Idempotency khởi tạo, lệnh, kết quả, thông điệp, sự kiện | TS-11-28; TC-11-143…145; FR-11-018, FR-11-019, FR-11-028, FR-11-029, FR-11-030 | TK-QA-00-101, TK-QA-00-102, TK-BE-11-018, TK-BE-11-019, TK-BE-11-028, TK-BE-11-029, TK-BE-11-030 | M | 14 |
| TK-QA-11-29 | PD4 | TS-11-29 Bền trạng thái, sống sót khởi động lại, mất một bản sao | TS-11-29; TC-11-146…149; FR-11-005, FR-11-008, FR-11-009, FR-11-010, FR-11-011, FR-11-012, FR-11-018, FR-11-028… | TK-QA-00-101, TK-QA-00-102, TK-BE-11-005, TK-BE-11-008, TK-BE-11-009, TK-BE-11-010, TK-BE-11-011, TK-BE-11-012, TK-BE-11-018, TK-BE-11-028, TK-BE-11-031, TK-BE-11-038, TK-BE-11-047 | M | 16 |
| TK-QA-11-30 | PD4 | TS-11-30 Hiệu năng, tải và quy mô | TS-11-30; TC-11-150…154; FR-11-001, FR-11-002, FR-11-003, FR-11-004, FR-11-005, FR-11-006, FR-11-007, FR-11-013…; UI-11-04 | TK-QA-00-101, TK-QA-00-102, TK-BE-11-001, TK-BE-11-002, TK-BE-11-003, TK-BE-11-004, TK-BE-11-005, TK-BE-11-006, TK-BE-11-007, TK-BE-11-013, TK-BE-11-014, TK-BE-11-015, TK-BE-11-018, TK-BE-11-023, TK-BE-11-024, TK-BE-11-029, TK-BE-11-035, TK-BE-11-038, TK-BE-11-055, TK-BE-11-056, TK-BE-11-057, TK-BE-11-063, TK-BE-11-064, TK-FE-11-04-2 | M | 21 |
| TK-QA-11-31 | PD4 | TS-11-31 Hạn theo lịch làm việc: bộ 200 ca và đầu cuối | TS-11-31; TC-11-155…156; FR-11-016, FR-11-045, FR-11-046, FR-11-047, FR-11-048, FR-11-049, FR-11-050 | TK-QA-00-101, TK-QA-00-102, TK-BE-11-016, TK-BE-11-045, TK-BE-11-046, TK-BE-11-047, TK-BE-11-048, TK-BE-11-049, TK-BE-11-050 | M | 16 |
| TK-QA-11-32 | PD4 | TS-11-32 Nhất quán giao dịch, outbox và Saga | TS-11-32; TC-11-157…158; FR-11-011, FR-11-017, FR-11-018, FR-11-038, FR-11-051, FR-11-056 | TK-QA-00-101, TK-QA-00-102, TK-BE-11-011, TK-BE-11-017, TK-BE-11-018, TK-BE-11-038, TK-BE-11-051, TK-BE-11-056 | M | 15 |
| TK-QA-11-33 | PD4 | TS-11-33 Chịu lỗi tích hợp: CSDL, PH-04, PH-12 | TS-11-33; TC-11-159…161; FR-11-007, FR-11-010, FR-11-018, FR-11-020, FR-11-028, FR-11-029, FR-11-034, FR-11-035 | TK-QA-00-101, TK-QA-00-102, TK-BE-11-007, TK-BE-11-010, TK-BE-11-018, TK-BE-11-020, TK-BE-11-028, TK-BE-11-029, TK-BE-11-034, TK-BE-11-035 | M | 15 |
| TK-QA-11-34 | PD4 | TS-11-34 Truy cập và quan sát | TS-11-34; TC-11-162…163; FR-11-003, FR-11-019, FR-11-022, FR-11-038, FR-11-061; UI-11-04, UI-11-15 | TK-QA-00-101, TK-QA-00-102, TK-BE-11-003, TK-BE-11-019, TK-BE-11-022, TK-BE-11-038, TK-BE-11-061, TK-FE-11-04-2, TK-FE-11-15 | M | 21 |
| TK-QA-11-35 | PD4 | TS-11-35 Nghiệm thu đầu cuối LT_KHAI_SINH và DUYET_KET_NAP_HTTT | TS-11-35; TC-11-164…166; FR-11-018, FR-11-028, FR-11-029, FR-11-034, FR-11-038, FR-11-046, FR-11-048, FR-11-051… | TK-QA-00-101, TK-QA-00-102, TK-BE-11-018, TK-BE-11-028, TK-BE-11-034, TK-BE-11-038, TK-BE-11-046, TK-BE-11-048, TK-BE-11-051, TK-BE-11-053, TK-BE-11-055 | M | 16 |
| TK-QA-11-99 | PD4 | Chuẩn bị UAT và hồi quy PH-11 | D05-02-PH11 (UAT); D05-01 RG-2 | TK-QA-11-01, TK-QA-11-02, TK-QA-11-03, TK-QA-11-04, TK-QA-11-05, TK-QA-11-06, TK-QA-11-07, TK-QA-11-08, TK-QA-11-09, TK-QA-11-10, TK-QA-11-11, TK-QA-11-12, TK-QA-11-13, TK-QA-11-14, TK-QA-11-15, TK-QA-11-16, TK-QA-11-17, TK-QA-11-18, TK-QA-11-19, TK-QA-11-20, TK-QA-11-21, TK-QA-11-22, TK-QA-11-23, TK-QA-11-24, TK-QA-11-25, TK-QA-11-26, TK-QA-11-27, TK-QA-11-28, TK-QA-11-29, TK-QA-11-30, TK-QA-11-31, TK-QA-11-32, TK-QA-11-33, TK-QA-11-34, TK-QA-11-35, TK-SEC-11-002 | S | 22 |

: Task lane QA của PH-11

### 12.8. Vận hành, quan sát, tài liệu vận hành (OPS)

Lane OPS có 2 task ở PD4; cổng kiểm chính RG-4. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-OPS-11-001 | PD4 | Quan sát PH-11: metric, dashboard, cảnh báo | NFR-11; D03-09 | TK-BE-11-000, TK-OPS-00-101 | S | 10 |
| TK-OPS-11-002 | PD4 | Runbook và tham số vận hành PH-11 | D02-03-PH11 mục 8.2; D03-09 | TK-BE-11-001, TK-BE-11-002, TK-BE-11-003, TK-BE-11-004, TK-BE-11-005, TK-BE-11-006, TK-BE-11-007, TK-BE-11-008, TK-BE-11-009, TK-BE-11-010, TK-BE-11-011, TK-BE-11-012, TK-BE-11-013, TK-BE-11-014, TK-BE-11-015, TK-BE-11-016, TK-BE-11-017, TK-BE-11-018, TK-BE-11-019, TK-BE-11-020, TK-BE-11-021, TK-BE-11-022, TK-BE-11-025, TK-BE-11-026, TK-BE-11-027, TK-BE-11-028, TK-BE-11-030, TK-BE-11-031, TK-BE-11-032, TK-BE-11-033, TK-BE-11-034, TK-BE-11-035, TK-BE-11-036, TK-BE-11-037, TK-BE-11-038, TK-BE-11-039, TK-BE-11-040, TK-BE-11-041, TK-BE-11-042, TK-BE-11-043, TK-BE-11-045, TK-BE-11-046, TK-BE-11-047, TK-BE-11-048, TK-BE-11-049, TK-BE-11-050, TK-BE-11-051, TK-BE-11-052, TK-BE-11-053, TK-BE-11-054, TK-BE-11-055, TK-BE-11-056, TK-BE-11-057, TK-BE-11-058, TK-BE-11-059, TK-BE-11-060, TK-BE-11-061, TK-BE-11-062, TK-BE-11-063, TK-BE-11-064, TK-BE-11-065, TK-BE-11-066, TK-OPS-11-001 | S | 16 |

: Task lane OPS của PH-11

## 13. PH-12 · keycloak, opa, dh-platform

Phân hệ có 173 task, phase chính PD1; theo lane: SPEC 5, DB 15, SEC 3, BE 78, FE 20, INT 1, QA 47, OPS 3, MIG 1.

### 13.1. Đặc tả máy đọc và hợp đồng (SPEC)

Lane SPEC có 5 task ở PD0; cổng kiểm chính G1, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SPEC-12-001 | PD0 | Gói đặc tả PH-12: goi.yaml, tóm tắt, AGENTS.md phân hệ | K-GOI-DAC-TA; D02-03-PH12; D03-02-PH12 | TK-SPEC-00-101, TK-SPEC-00-104 | S | 3 |
| TK-SPEC-12-002 | PD0 | Khóa hợp đồng PH-12: OpenAPI và AsyncAPI sạch lint | D03-04-PH12; 03-thiet-ke/api/ph12/ | TK-SPEC-12-001, TK-SPEC-00-105, TK-SPEC-00-102 | M | 4 |
| TK-SPEC-12-003 | PD0 | DDL PH-12 chạy được và changelog Liquibase | D03-03-PH12; 03-thiet-ke/csdl/ph12/ | TK-SPEC-12-001, TK-SPEC-00-102 | S | 4 |
| TK-SPEC-12-004 | PD0 | features.json và Gherkin chạy được PH-12 | D02-05 backlog/gherkin/us-12.feature; D05-02-PH12 | TK-SPEC-12-002, TK-SPEC-12-003 | M | 5 |
| TK-SPEC-12-005 | PD0 | Quyết định sẵn sàng PH-12 (san-sang.md) | Câu hỏi mở các tập PH12; datahub/spec/PH07/san-sang.md (mẫu) | TK-SPEC-12-004 | S | 6 |

: Task lane SPEC của PH-12

### 13.2. Cơ sở dữ liệu và lớp truy cập dữ liệu (DB)

Lane DB có 15 task ở PD1; cổng kiểm chính CI-2, CI-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-DB-12-001 | PD1 | Khung schema PH-12: vai, schema, hàm dùng chung, RLS phiên | D03-03-PH12 chương 1, 4 | TK-BE-12-000 | S | 10 |
| TK-DB-12-002 | PD1 | Bảng user_account, user_import, user_import_row | D03-03-PH12 (bảng user_account, user_import, user_import_row); tệp 12-0010-user.sql; phục vụ FR-12-001… | TK-DB-12-001 | S | 11 |
| TK-DB-12-003 | PD1 | Bảng sod_pair, legacy_role_map, role_assignment, sod_exception, org_group | D03-03-PH12 (bảng sod_pair, legacy_role_map, role_assignment…); tệp 12-0020-role.sql; phục vụ FR-12-004… | TK-DB-12-002 | M | 12 |
| TK-DB-12-004 | PD1 | Bảng org_group_member, custom_role, custom_role_permission | D03-03-PH12 (bảng org_group_member, custom_role, custom_role_permission); tệp 12-0020-role.sql; phục vụ FR-12-014… | TK-DB-12-003 | S | 13 |
| TK-DB-12-005 | PD1 | Bảng privileged_grant, recert_campaign, recert_item | D03-03-PH12 (bảng privileged_grant, recert_campaign, recert_item); tệp 12-0030-grant.sql; phục vụ FR-12-017… | TK-DB-12-003 | S | 13 |
| TK-DB-12-006 | PD1 | Bảng federation, saml_client, vneid_link | D03-03-PH12 (bảng federation, saml_client, vneid_link); tệp 12-0040-federation.sql; phục vụ FR-12-025… | TK-DB-12-002 | S | 12 |
| TK-DB-12-007 | PD1 | Bảng client, client_scope, client_credential, service_account | D03-03-PH12 (bảng client, client_scope, client_credential…); tệp 12-0050-client.sql; phục vụ FR-12-008… | TK-DB-12-001 | M | 11 |
| TK-DB-12-008 | PD1 | Bảng revocation_feed_version, revocation_entry, node_heartbeat | D03-03-PH12 (bảng revocation_feed_version, revocation_entry, node_heartbeat); tệp 12-0060-revocation.sql; phục vụ FR-12-005… | TK-DB-12-001 | S | 11 |
| TK-DB-12-009 | PD1 | Bảng realm_state, realm_provision_step, tenant_merge_step | D03-03-PH12 (bảng realm_state, realm_provision_step, tenant_merge_step); tệp 12-0070-realm.sql; phục vụ FR-12-019… | TK-DB-12-001 | S | 11 |
| TK-DB-12-010 | PD1 | Bảng policy, policy_version, policy_version_contributor, policy_test_case, policy_test_run | D03-03-PH12 (bảng policy, policy_version, policy_version_contributor…); tệp 12-0080-policy.sql; phục vụ FR-12-052… | TK-DB-12-001 | M | 11 |
| TK-DB-12-011 | PD1 | Bảng policy_dryrun_report | D03-03-PH12 (bảng policy_dryrun_report); tệp 12-0080-policy.sql; phục vụ FR-12-030… | TK-DB-12-010 | S | 12 |
| TK-DB-12-012 | PD1 | Bảng bundle_release, bundle_ack | D03-03-PH12 (bảng bundle_release, bundle_ack); tệp 12-0090-bundle.sql; phục vụ FR-12-051… | TK-DB-12-001 | S | 11 |
| TK-DB-12-013 | PD1 | Bảng alert, alert_ack, account_report_daily, mfa_coverage_daily | D03-03-PH12 (bảng alert, alert_ack, account_report_daily…); tệp 12-0100-alert.sql; phục vụ FR-12-022… | TK-DB-12-001 | M | 11 |
| TK-DB-12-014 | PD1 | Bảng sync_task, idempotency_key, outbox, shedlock | D03-03-PH12 (bảng sync_task, idempotency_key, outbox…); tệp 12-0110-tech.sql; phục vụ FR-12-003… | TK-DB-12-001 | M | 11 |
| TK-DB-12-090 | PD1 | Dữ liệu khởi tạo, quyền vai CSDL, kiểm cách ly toàn schema PH-12 | D03-03-PH12 chương 4, 5; 03-thiet-ke/csdl/ph12/test | TK-DB-12-004, TK-DB-12-005, TK-DB-12-006, TK-DB-12-007, TK-DB-12-008, TK-DB-12-009, TK-DB-12-011, TK-DB-12-012, TK-DB-12-013, TK-DB-12-014 | S | 14 |

: Task lane DB của PH-12

### 13.3. Bảo mật và phân quyền (SEC)

Lane SEC có 3 task ở PD1, PD4; cổng kiểm chính CI-2, CI-7, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SEC-12-001 | PD1 | Chính sách quyền PH-12: vai trò Keycloak, Rego PERM-12-* | D02-08 (PH-12); D03-07 | TK-SEC-00-105, TK-SPEC-12-002 | S | 5 |
| TK-SEC-12-002 | PD1 | Kiểm thử bảo mật PH-12 | D05-01; D05-02-PH12 (ca bảo mật); D03-07 | TK-BE-12-001, TK-BE-12-002, TK-BE-12-003-2, TK-BE-12-004, TK-BE-12-006, TK-BE-12-007, TK-BE-12-009-2, TK-BE-12-011, TK-BE-12-012-2, TK-BE-12-013-2, TK-BE-12-014, TK-BE-12-016, TK-BE-12-017, TK-BE-12-020-2, TK-BE-12-021-2, TK-BE-12-022-2, TK-BE-12-025-2, TK-BE-12-026-2, TK-BE-12-027, TK-BE-12-029, TK-BE-12-030-2, TK-BE-12-033, TK-BE-12-034, TK-BE-12-035-2, TK-BE-12-036, TK-BE-12-037-2, TK-BE-12-038, TK-BE-12-039, TK-BE-12-040-2, TK-BE-12-041-2, TK-BE-12-043, TK-BE-12-046, TK-BE-12-047, TK-BE-12-048, TK-BE-12-049, TK-BE-12-050, TK-BE-12-053, TK-BE-12-054-2, TK-BE-12-055, TK-BE-12-056, TK-BE-12-057, TK-BE-12-058, TK-BE-12-059, TK-BE-12-060, TK-BE-12-061, TK-BE-12-062, TK-FE-12-01, TK-FE-12-02, TK-FE-12-03, TK-FE-12-04, TK-FE-12-05, TK-FE-12-06, TK-FE-12-07, TK-FE-12-08, TK-FE-12-10, TK-FE-12-11, TK-FE-12-12, TK-FE-12-13, TK-FE-12-14, TK-FE-12-15, TK-FE-12-16, TK-FE-12-17, TK-FE-12-18, TK-FE-12-19 | M | 20 |
| TK-SEC-12-003 | PD4 | Kiểm thử bảo mật PH-12 (phần PD4) | D05-01; D05-02-PH12 (ca bảo mật); D03-07 | TK-BE-12-015, TK-BE-12-018, TK-BE-12-019, TK-BE-12-028, TK-BE-12-032, TK-FE-12-09 | M | 20 |

: Task lane SEC của PH-12

### 13.4. Backend và API (BE)

Lane BE có 78 task ở PD1, PD4; cổng kiểm chính CI-1…CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-BE-12-000 | PD1 | Khung mô-đun PH-12 trong keycloak, opa, dh-platform | D03-02-PH12; D04-01 §3.2 | TK-BE-00-125, TK-SPEC-12-005, TK-BE-00-001, TK-BE-00-002, TK-BE-00-003, TK-BE-00-004, TK-BE-00-005, TK-BE-00-010, TK-BE-00-011, TK-BE-00-012, TK-BE-00-020, TK-BE-00-021, TK-BE-00-022, TK-BE-00-023, TK-BE-00-024, TK-BE-00-030, TK-BE-00-031, TK-BE-00-032, TK-BE-00-033, TK-BE-00-034, TK-BE-00-040, TK-BE-00-041, TK-BE-00-042, TK-BE-00-043, TK-BE-00-050, TK-BE-00-051, TK-BE-00-052, TK-BE-00-053, TK-BE-00-054, TK-BE-00-060, TK-BE-00-061, TK-BE-00-062, TK-BE-00-070, TK-BE-00-071, TK-BE-00-072, TK-BE-00-080, TK-BE-00-081, TK-BE-00-082, TK-BE-00-090, TK-BE-00-091, TK-BE-00-092, TK-BE-00-093 | S | 9 |
| TK-BE-12-001 | PD1 | FR-12-001 Liệt kê, tìm kiếm và lọc người dùng | FR-12-001; US-12-001; EP-12-A; API-12-001 | TK-SEC-12-001, TK-DB-12-002 | M | 12 |
| TK-BE-12-002 | PD1 | FR-12-002 Xem chi tiết người dùng | FR-12-002; US-12-002; EP-12-A; API-12-002 | TK-SEC-12-001, TK-DB-12-002 | M | 12 |
| TK-BE-12-003 | PD1 | FR-12-003 Tạo tài khoản người dùng · phần 1 luồng chính | FR-12-003; US-12-003; EP-12-A; API-12-003, API-12-009; EVT-12-01, EVT-12-03 | TK-SEC-12-001, TK-DB-12-002, TK-DB-12-014 | L | 12 |
| TK-BE-12-003-2 | PD1 | FR-12-003 Tạo tài khoản người dùng · phần 2 nhánh và ngoại lệ | FR-12-003; US-12-003; EP-12-A; API-12-003, API-12-009; EVT-12-01, EVT-12-03 | TK-BE-12-003 | M | 13 |
| TK-BE-12-004 | PD1 | FR-12-004 Sửa thông tin và chuyển đơn vị của người dùng | FR-12-004; US-12-004; EP-12-A; API-12-004; EVT-12-02, EVT-12-03 | TK-SEC-12-001, TK-DB-12-003, TK-DB-12-014 | L | 13 |
| TK-BE-12-005 | PD1 | FR-12-005 Khóa, mở khóa, vô hiệu và kích hoạt lại tài khoản | FR-12-005; US-12-005; EP-12-A; API-12-005, API-12-006, API-12-007, API-12-008; EVT-12-02, EVT-12-05 | TK-SEC-12-001, TK-DB-12-002, TK-DB-12-008, TK-DB-12-014 | L | 12 |
| TK-BE-12-006 | PD1 | FR-12-006 Kích hoạt tài khoản lần đầu | FR-12-006; US-12-006; EP-12-A; API-12-009; EVT-12-02 | TK-SEC-12-001, TK-DB-12-002 | L | 12 |
| TK-BE-12-007 | PD1 | FR-12-007 Đặt lại mật khẩu khi quên | FR-12-007; US-12-007; EP-12-A; EVT-12-04, EVT-12-16 | TK-SEC-12-001, TK-DB-12-002 | L | 12 |
| TK-BE-12-008 | PD1 | FR-12-008 Tự vô hiệu tài khoản và tạm ngừng client không hoạt động | FR-12-008; US-12-008; EP-12-A; EVT-12-02, EVT-12-07, EVT-12-05 | TK-SEC-12-001, TK-DB-12-002, TK-DB-12-007, TK-DB-12-014 | L | 12 |
| TK-BE-12-009 | PD1 | FR-12-009 Nhập người dùng hàng loạt và ánh xạ vai trò hệ cũ · phần 1 luồng chính | FR-12-009; US-12-009; EP-12-A; API-12-010, API-12-011, API-12-012; EVT-12-01, EVT-12-03 | TK-SEC-12-001, TK-DB-12-003, TK-DB-12-014 | L | 13 |
| TK-BE-12-009-2 | PD1 | FR-12-009 Nhập người dùng hàng loạt và ánh xạ vai trò hệ cũ · phần 2 nhánh và ngoại lệ | FR-12-009; US-12-009; EP-12-A; API-12-010, API-12-011, API-12-012; EVT-12-01, EVT-12-03 | TK-BE-12-009 | M | 14 |
| TK-BE-12-010 | PD1 | FR-12-010 Đồng bộ thuộc tính người dùng từ danh mục đơn vị | FR-12-010; US-12-010; EP-12-A; EVT-12-02 | TK-SEC-12-001, TK-DB-12-003 | M | 13 |
| TK-BE-12-011 | PD1 | FR-12-011 Xem danh mục vai trò chuẩn và quyền | FR-12-011; US-12-011; EP-12-B; API-12-019, API-12-020, API-12-021 | TK-SEC-12-001, TK-DB-12-003 | S | 13 |
| TK-BE-12-012 | PD1 | FR-12-012 Gán và gỡ vai trò cho người dùng · phần 1 luồng chính | FR-12-012; US-12-012; EP-12-B; API-12-025, API-12-026, API-12-027; EVT-12-03 | TK-BE-12-023, TK-BE-12-003, TK-BE-12-009 | L | 14 |
| TK-BE-12-012-2 | PD1 | FR-12-012 Gán và gỡ vai trò cho người dùng · phần 2 nhánh và ngoại lệ | FR-12-012; US-12-012; EP-12-B; API-12-025, API-12-026, API-12-027; EVT-12-03 | TK-BE-12-012 | M | 15 |
| TK-BE-12-013 | PD1 | FR-12-013 Chặn cặp vai trò xung đột và duyệt ngoại lệ có thời hạn · phần 1 luồng chính | FR-12-013; US-12-013; EP-12-B; API-12-028, API-12-029, API-12-030, API-12-031; EVT-12-12, EVT-12-03 | TK-BE-12-012 | L | 15 |
| TK-BE-12-013-2 | PD1 | FR-12-013 Chặn cặp vai trò xung đột và duyệt ngoại lệ có thời hạn · phần 2 nhánh và ngoại lệ | FR-12-013; US-12-013; EP-12-B; API-12-028, API-12-029, API-12-030, API-12-031; EVT-12-12, EVT-12-03 | TK-BE-12-013 | M | 16 |
| TK-BE-12-014 | PD1 | FR-12-014 Quản lý nhóm và đơn vị tổ chức | FR-12-014; US-12-014; EP-12-B; API-12-032, API-12-033, API-12-034, API-12-035; EVT-12-03 | TK-DB-12-004, TK-BE-12-010 | L | 14 |
| TK-BE-12-015 | PD4 | FR-12-015 Tạo vai trò tùy biến của tenant | FR-12-015; US-12-015; EP-12-B; API-12-022, API-12-023, API-12-024; EVT-12-09 | TK-SEC-12-001, TK-DB-12-004 | L | 14 |
| TK-BE-12-016 | PD1 | FR-12-016 Xem quyền hiệu lực của người dùng | FR-12-016; US-12-016; EP-12-B; API-12-013, API-12-025 | TK-SEC-12-001, TK-DB-12-003 | M | 13 |
| TK-BE-12-017 | PD1 | FR-12-017 Cấp quyền có thời hạn cho vai trò đặc quyền và truy cập liên tenant | FR-12-017; US-12-017; EP-12-B; API-12-036, API-12-037, API-12-038, API-12-039, API-12-040; EVT-12-11, EVT-12-05 | TK-SEC-12-001, TK-DB-12-005, TK-DB-12-014 | L | 14 |
| TK-BE-12-018 | PD4 | FR-12-018 Rà soát quyền định kỳ | FR-12-018; US-12-018; EP-12-B; API-12-041, API-12-042, API-12-043, API-12-044; EVT-12-15, EVT-12-03 | TK-SEC-12-001, TK-DB-12-005, TK-DB-12-014 | L | 14 |
| TK-BE-12-019 | PD4 | FR-12-019 Chuyển định danh và vai trò khi sáp nhập tenant | FR-12-019; US-12-019; EP-12-B; API-12-045, API-12-046; EVT-12-01, EVT-12-03, EVT-12-06, EVT-12-13 | TK-SEC-12-001, TK-DB-12-009 | L | 12 |
| TK-BE-12-020 | PD1 | FR-12-020 Xác thực người dùng theo OIDC Authorization Code và PKCE · phần 1 luồng chính | FR-12-020; US-12-020; EP-12-C; API-12-072, API-12-073, API-12-074, API-12-076, API-12-078; EVT-12-16 | TK-SEC-12-001, TK-DB-12-007 | L | 12 |
| TK-BE-12-020-2 | PD1 | FR-12-020 Xác thực người dùng theo OIDC Authorization Code và PKCE · phần 2 nhánh và ngoại lệ | FR-12-020; US-12-020; EP-12-C; API-12-072, API-12-073, API-12-074, API-12-076, API-12-078; EVT-12-16 | TK-BE-12-020 | M | 13 |
| TK-BE-12-021 | PD1 | FR-12-021 Chống dò mật khẩu và khóa tài khoản · phần 1 luồng chính | FR-12-021; US-12-021; EP-12-C; EVT-12-02, EVT-12-16, EVT-12-14 | TK-BE-12-042 | L | 14 |
| TK-BE-12-021-2 | PD1 | FR-12-021 Chống dò mật khẩu và khóa tài khoản · phần 2 nhánh và ngoại lệ | FR-12-021; US-12-021; EP-12-C; EVT-12-02, EVT-12-16, EVT-12-14 | TK-BE-12-021 | M | 15 |
| TK-BE-12-022 | PD1 | FR-12-022 Đăng ký và dùng yếu tố thứ hai TOTP, WebAuthn · phần 1 luồng chính | FR-12-022; US-12-022; EP-12-C; API-12-002; EVT-12-04 | TK-SEC-12-001, TK-DB-12-013 | L | 12 |
| TK-BE-12-022-2 | PD1 | FR-12-022 Đăng ký và dùng yếu tố thứ hai TOTP, WebAuthn · phần 2 nhánh và ngoại lệ | FR-12-022; US-12-022; EP-12-C; API-12-002; EVT-12-04 | TK-BE-12-022 | M | 13 |
| TK-BE-12-023 | PD1 | FR-12-023 Xác thực lại bước lên cho thao tác nhạy cảm | FR-12-023; US-12-023; EP-12-C; API-12-073, API-12-074; EVT-12-16 | TK-SEC-12-001, TK-DB-12-001 | L | 11 |
| TK-BE-12-024 | PD1 | FR-12-024 Đặt lại yếu tố thứ hai khi mất thiết bị | FR-12-024; US-12-024; EP-12-C; API-12-015; EVT-12-04, EVT-12-05 | TK-SEC-12-001, TK-DB-12-008 | L | 12 |
| TK-BE-12-025 | PD1 | FR-12-025 Đăng nhập một lần bằng SAML 2 cho ứng dụng cũ · phần 1 luồng chính | FR-12-025; US-12-025; EP-12-C; API-12-051, API-12-052, API-12-053; EVT-12-16 | TK-SEC-12-001, TK-DB-12-006 | L | 13 |
| TK-BE-12-025-2 | PD1 | FR-12-025 Đăng nhập một lần bằng SAML 2 cho ứng dụng cũ · phần 2 nhánh và ngoại lệ | FR-12-025; US-12-025; EP-12-C; API-12-051, API-12-052, API-12-053; EVT-12-16 | TK-BE-12-025 | M | 14 |
| TK-BE-12-026 | PD1 | FR-12-026 Liên kết LDAP, Active Directory của tỉnh · phần 1 luồng chính | FR-12-026; US-12-026; EP-12-C; API-12-047, API-12-048, API-12-049, API-12-050; EVT-12-01, EVT-12-02 | TK-SEC-12-001, TK-DB-12-006 | L | 13 |
| TK-BE-12-026-2 | PD1 | FR-12-026 Liên kết LDAP, Active Directory của tỉnh · phần 2 nhánh và ngoại lệ | FR-12-026; US-12-026; EP-12-C; API-12-047, API-12-048, API-12-049, API-12-050; EVT-12-01, EVT-12-02 | TK-BE-12-026 | M | 14 |
| TK-BE-12-027 | PD1 | FR-12-027 Đăng nhập liên tenant cho người dùng thuộc nhiều tenant | FR-12-027; US-12-027; EP-12-C; API-12-037, API-12-073, API-12-074; EVT-12-16, EVT-12-11 | TK-SEC-12-001, TK-DB-12-005 | L | 14 |
| TK-BE-12-028 | PD4 | FR-12-028 Liên kết đăng nhập VNeID | FR-12-028; US-12-028; EP-12-C; API-12-054, API-12-055; EVT-12-04, EVT-12-16 | TK-SEC-12-001, TK-DB-12-006 | L | 13 |
| TK-BE-12-029 | PD1 | FR-12-029 Quản lý phiên: xem, buộc đăng xuất, hạn mức phiên | FR-12-029; US-12-029; EP-12-C; API-12-016, API-12-017; EVT-12-05 | TK-SEC-12-001, TK-DB-12-001 | L | 11 |
| TK-BE-12-030 | PD1 | FR-12-030 Cấp client OAuth cho HTTT thành viên · phần 1 luồng chính | FR-12-030; US-12-030; EP-12-D; API-12-056, API-12-058, API-12-057; EVT-12-06 | TK-SEC-12-001, TK-DB-12-007, TK-DB-12-011, TK-DB-12-013, TK-DB-12-014 | L | 13 |
| TK-BE-12-030-2 | PD1 | FR-12-030 Cấp client OAuth cho HTTT thành viên · phần 2 nhánh và ngoại lệ | FR-12-030; US-12-030; EP-12-D; API-12-056, API-12-058, API-12-057; EVT-12-06 | TK-BE-12-030 | M | 14 |
| TK-BE-12-031 | PD1 | FR-12-031 Quản lý vòng đời client: sửa, tạm ngừng, tiếp tục, thu hồi | FR-12-031; US-12-031; EP-12-D; API-12-059, API-12-060, API-12-061, API-12-062; EVT-12-07, EVT-12-05 | TK-DB-12-008, TK-BE-12-008 | L | 13 |
| TK-BE-12-032 | PD4 | FR-12-032 Cấp client cho ứng dụng nhà phát triển ở sandbox | FR-12-032; US-12-032; EP-12-D; API-12-063; EVT-12-06 | TK-SEC-12-001, TK-DB-12-007 | L | 12 |
| TK-BE-12-033 | PD1 | FR-12-033 Đăng ký chứng thư mTLS và khóa công khai của client | FR-12-033; US-12-033; EP-12-D; API-12-064, API-12-065; EVT-12-08 | TK-SEC-12-001, TK-DB-12-007 | L | 12 |
| TK-BE-12-034 | PD1 | FR-12-034 Xoay bí mật client | FR-12-034; US-12-034; EP-12-D; API-12-066; EVT-12-08 | TK-SEC-12-001, TK-DB-12-007 | L | 12 |
| TK-BE-12-035 | PD1 | FR-12-035 Phát token cho HTTT bằng client_credentials · phần 1 luồng chính | FR-12-035; US-12-035; EP-12-D; API-12-074; EVT-12-16 | TK-SEC-12-001, TK-DB-12-007, TK-INT-00-101 | L | 12 |
| TK-BE-12-035-2 | PD1 | FR-12-035 Phát token cho HTTT bằng client_credentials · phần 2 nhánh và ngoại lệ | FR-12-035; US-12-035; EP-12-D; API-12-074; EVT-12-16 | TK-BE-12-035 | M | 13 |
| TK-BE-12-036 | PD1 | FR-12-036 Sinh scope của client từ dữ liệu đã duyệt | FR-12-036; US-12-036; EP-12-D; API-12-067, API-12-068; EVT-12-08 | TK-SEC-12-001, TK-DB-12-007 | M | 12 |
| TK-BE-12-037 | PD1 | FR-12-037 Tài khoản dịch vụ nội bộ của đơn vị triển khai · phần 1 luồng chính | FR-12-037; US-12-037; EP-12-D; API-12-069, API-12-070, API-12-071; EVT-12-08 | TK-SEC-12-001, TK-DB-12-007 | L | 12 |
| TK-BE-12-037-2 | PD1 | FR-12-037 Tài khoản dịch vụ nội bộ của đơn vị triển khai · phần 2 nhánh và ngoại lệ | FR-12-037; US-12-037; EP-12-D; API-12-069, API-12-070, API-12-071; EVT-12-08 | TK-BE-12-037 | M | 13 |
| TK-BE-12-038 | PD1 | FR-12-038 Vòng đời token: làm mới xoay vòng, phát hiện dùng lại | FR-12-038; US-12-038; EP-12-D; API-12-074; EVT-12-16, EVT-12-14 | TK-SEC-12-001, TK-DB-12-001 | L | 11 |
| TK-BE-12-039 | PD1 | FR-12-039 Công bố JWKS và xoay khóa ký 90 ngày | FR-12-039; US-12-039; EP-12-D; API-12-075; EVT-12-13 | TK-SEC-12-001, TK-DB-12-009 | L | 12 |
| TK-BE-12-040 | PD1 | FR-12-040 Thu hồi truy cập tức thời và phân phối danh sách chặn · phần 1 luồng chính | FR-12-040; US-12-040; EP-12-D; API-12-018, API-12-062, API-12-077, API-12-079; EVT-12-05 | TK-BE-12-005, TK-BE-12-024, TK-BE-12-031, TK-SPEC-03-002 | L | 14 |
| TK-BE-12-040-2 | PD1 | FR-12-040 Thu hồi truy cập tức thời và phân phối danh sách chặn · phần 2 nhánh và ngoại lệ | FR-12-040; US-12-040; EP-12-D; API-12-018, API-12-062, API-12-077, API-12-079; EVT-12-05 | TK-BE-12-040 | M | 15 |
| TK-BE-12-041 | PD1 | FR-12-041 Khởi tạo realm của tenant từ mẫu · phần 1 luồng chính | FR-12-041; US-12-041; EP-12-E; API-12-080; EVT-12-13, EVT-12-01 | TK-SEC-12-001, TK-DB-12-009, TK-DB-12-014 | L | 12 |
| TK-BE-12-041-2 | PD1 | FR-12-041 Khởi tạo realm của tenant từ mẫu · phần 2 nhánh và ngoại lệ | FR-12-041; US-12-041; EP-12-E; API-12-080; EVT-12-13, EVT-12-01 | TK-BE-12-041 | M | 13 |
| TK-BE-12-042 | PD1 | FR-12-042 Cấu hình bảo mật realm bằng GitOps, phát hiện lệch | FR-12-042; US-12-042; EP-12-E; API-12-113, API-12-081, API-12-082, API-12-083; EVT-12-13, EVT-12-14 | TK-BE-12-041 | L | 13 |
| TK-BE-12-043 | PD1 | FR-12-043 Tạm ngừng, khôi phục, chuyển chỉ-đọc realm theo vòng đời tenant | FR-12-043; US-12-043; EP-12-E; API-12-084, API-12-085; EVT-12-13, EVT-12-05 | TK-SEC-12-001, TK-DB-12-009 | L | 12 |
| TK-BE-12-044 | PD1 | FR-12-044 Quyết định ủy quyền theo hợp đồng PEP và PDP | FR-12-044; US-12-044; EP-12-F; API-12-086 | TK-SEC-12-001, TK-DB-12-001 | L | 11 |
| TK-BE-12-045 | PD1 | FR-12-045 Quy tắc gốc: từ chối mặc định, từ chối thắng, cách ly tenant | FR-12-045; US-12-045; EP-12-F; API-12-086 | TK-BE-12-044 | S | 12 |
| TK-BE-12-046 | PD1 | FR-12-046 Phân quyền ba lớp: vai trò, phạm vi tổ chức, thuộc tính dữ liệu | FR-12-046; US-12-046; EP-12-F; API-12-013, API-12-086 | TK-BE-12-051, TK-BE-12-045 | M | 14 |
| TK-BE-12-047 | PD1 | FR-12-047 Tính mặt nạ trường và chế độ bảo vệ theo mục đích | FR-12-047; US-12-047; EP-12-F; API-12-086 | TK-BE-12-044 | M | 12 |
| TK-BE-12-048 | PD1 | FR-12-048 Bộ chuyển đổi XACML 3.0 | FR-12-048; US-12-048; EP-12-F; API-12-088 | TK-SEC-12-001, TK-DB-12-001 | M | 11 |
| TK-BE-12-049 | PD1 | FR-12-049 Quyết định theo lô | FR-12-049; US-12-049; EP-12-F; API-12-087 | TK-BE-12-044 | M | 12 |
| TK-BE-12-050 | PD1 | FR-12-050 Bộ đệm quyết định | FR-12-050; US-12-050; EP-12-F | TK-SEC-12-001, TK-DB-12-001 | S | 11 |
| TK-BE-12-051 | PD1 | FR-12-051 Sinh dữ liệu vai trò–quyền cho OPA từ ma trận D02-08 | FR-12-051; US-12-051; EP-12-F; API-12-101, API-12-102; EVT-12-09 | TK-SEC-12-001, TK-DB-12-003, TK-DB-12-007, TK-DB-12-008, TK-DB-12-012, TK-DB-12-014 | L | 13 |
| TK-BE-12-052 | PD1 | FR-12-052 Soạn và kiểm thử chính sách | FR-12-052; US-12-052; EP-12-F; API-12-089, API-12-091, API-12-090, API-12-092, API-12-093, API-12-112, API-12-094 | TK-SEC-12-001, TK-DB-12-010 | L | 12 |
| TK-BE-12-053 | PD1 | FR-12-053 Chạy khô chính sách trên lưu lượng thật | FR-12-053; US-12-053; EP-12-F; API-12-095 | TK-DB-12-011, TK-BE-12-052 | M | 13 |
| TK-BE-12-054 | PD1 | FR-12-054 Duyệt bốn mắt và phát hành gói chính sách ký · phần 1 luồng chính | FR-12-054; US-12-054; EP-12-F; API-12-096, API-12-097, API-12-098, API-12-101; EVT-12-09 | TK-SEC-12-001, TK-DB-12-008, TK-DB-12-011, TK-DB-12-012 | L | 13 |
| TK-BE-12-054-2 | PD1 | FR-12-054 Duyệt bốn mắt và phát hành gói chính sách ký · phần 2 nhánh và ngoại lệ | FR-12-054; US-12-054; EP-12-F; API-12-096, API-12-097, API-12-098, API-12-101; EVT-12-09 | TK-BE-12-054 | M | 14 |
| TK-BE-12-055 | PD1 | FR-12-055 Thu hồi và quay lui chính sách | FR-12-055; US-12-055; EP-12-F; API-12-099, API-12-100, API-12-101; EVT-12-10 | TK-SEC-12-001, TK-DB-12-010, TK-DB-12-012 | L | 12 |
| TK-BE-12-056 | PD1 | FR-12-056 Ghi vết sự kiện xác thực và quản trị định danh | FR-12-056; US-12-056; EP-12-G; API-12-105; EVT-12-16 | TK-SEC-12-001, TK-DB-12-001 | L | 11 |
| TK-BE-12-057 | PD1 | FR-12-057 Ghi vết quyết định ủy quyền | FR-12-057; US-12-057; EP-12-G; API-12-103 | TK-SEC-12-001, TK-DB-12-001 | M | 11 |
| TK-BE-12-058 | PD1 | FR-12-058 Tra cứu nhật ký quyết định | FR-12-058; US-12-058; EP-12-G; API-12-103, API-12-104 | TK-SEC-12-001, TK-DB-12-001 | M | 11 |
| TK-BE-12-059 | PD1 | FR-12-059 Phát hiện hành vi bất thường và cảnh báo | FR-12-059; US-12-059; EP-12-G; API-12-106, API-12-107; EVT-12-14 | TK-SEC-12-001, TK-DB-12-013 | M | 12 |
| TK-BE-12-060 | PD1 | FR-12-060 Báo cáo tình trạng tài khoản và xác thực hai yếu tố | FR-12-060; US-12-060; EP-12-G; API-12-108, API-12-109 | TK-SEC-12-001, TK-DB-12-013, TK-DB-12-014 | M | 12 |
| TK-BE-12-061 | PD1 | FR-12-061 Tham số phân hệ theo tenant | FR-12-061; US-12-061; EP-12-H; API-12-110, API-12-111; EVT-12-13 | TK-SEC-12-001, TK-DB-12-001 | L | 11 |
| TK-BE-12-062 | PD1 | FR-12-062 Tra cứu danh bạ người dùng cho phân hệ khác | FR-12-062; US-12-062; EP-12-H; API-12-014 | TK-SEC-12-001, TK-DB-12-002 | M | 12 |

: Task lane BE của PH-12

### 13.5. Giao diện màn hình (FE)

Lane FE có 20 task ở PD1, PD4; cổng kiểm chính CI-4, CI-6, CI-9. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-FE-12-00 | PD1 | Khung tính năng PH-12 trên dh-console | D03-06-PH12 (danh sách màn); D03-06-00 §2.3 | TK-SPEC-12-002, TK-FE-00-001, TK-FE-00-002, TK-FE-00-003, TK-FE-00-004, TK-FE-00-005, TK-FE-00-011, TK-FE-00-020, TK-FE-00-021, TK-FE-00-022, TK-FE-00-023, TK-FE-00-024, TK-FE-00-030, TK-FE-00-031, TK-FE-00-032, TK-FE-00-033, TK-FE-00-034, TK-FE-00-040, TK-FE-00-043, TK-FE-00-050, TK-FE-00-051, TK-FE-00-052, TK-FE-00-053, TK-FE-00-054, TK-FE-00-060, TK-FE-00-061, TK-FE-00-062, TK-FE-00-070, TK-FE-00-071, TK-FE-00-072, TK-FE-00-080, TK-FE-00-081, TK-FE-00-082, TK-FE-00-090 | S | 18 |
| TK-FE-12-01 | PD1 | UI-12-01 Danh sách người dùng | UI-12-01; FR-12-001 | TK-FE-12-00, TK-SPEC-12-005 | S | 19 |
| TK-FE-12-02 | PD1 | UI-12-02 Chi tiết người dùng | UI-12-02; FR-12-002, FR-12-004, FR-12-005, FR-12-012, FR-12-016, FR-12-022, FR-12-024, FR-12-029, FR-12-040 | TK-FE-12-00, TK-SPEC-12-005 | S | 19 |
| TK-FE-12-03 | PD1 | UI-12-03 Tạo, sửa người dùng | UI-12-03; FR-12-003, FR-12-004, FR-12-005 | TK-FE-12-00, TK-SPEC-12-005, TK-DS-00-239 | S | 19 |
| TK-FE-12-04 | PD1 | UI-12-04 Nhập người dùng từ tệp | UI-12-04; FR-12-009 | TK-FE-12-00, TK-SPEC-12-005, TK-DS-00-359 | S | 19 |
| TK-FE-12-05 | PD1 | UI-12-05 Danh mục vai trò và quyền | UI-12-05; FR-12-011, FR-12-015 | TK-FE-12-00, TK-SPEC-12-005, TK-DS-00-408, TK-DS-00-351, TK-DS-00-319 | S | 19 |
| TK-FE-12-06 | PD1 | UI-12-06 Gán vai trò và ngoại lệ tách nhiệm vụ | UI-12-06; FR-12-012, FR-12-013 | TK-FE-12-00, TK-SPEC-12-005, TK-DS-00-227 | S | 19 |
| TK-FE-12-07 | PD1 | UI-12-07 Nhóm và đơn vị | UI-12-07; FR-12-010, FR-12-014 | TK-FE-12-00, TK-SPEC-12-005, TK-DS-00-408, TK-DS-00-319 | S | 19 |
| TK-FE-12-08 | PD1 | UI-12-08 Quyền có thời hạn | UI-12-08; FR-12-017 | TK-FE-12-00, TK-SPEC-12-005 | S | 19 |
| TK-FE-12-09 | PD4 | UI-12-09 Rà soát quyền | UI-12-09; FR-12-018 | TK-FE-12-00, TK-SPEC-12-005 | S | 19 |
| TK-FE-12-10 | PD1 | UI-12-10 Danh tính HTTT và tài khoản dịch vụ | UI-12-10; FR-12-008, FR-12-030, FR-12-031, FR-12-032, FR-12-033, FR-12-034, FR-12-036, FR-12-037, FR-12-040 | TK-FE-12-00, TK-SPEC-12-005 | S | 19 |
| TK-FE-12-11 | PD1 | UI-12-11 Liên kết định danh | UI-12-11; FR-12-025, FR-12-026, FR-12-028 | TK-FE-12-00, TK-SPEC-12-005 | S | 19 |
| TK-FE-12-12 | PD1 | UI-12-12 Chính sách truy cập (siêu chi tiết) | UI-12-12; FR-12-051, FR-12-052, FR-12-053, FR-12-055 | TK-FE-12-00, TK-SPEC-12-005, TK-DS-00-407, TK-DS-00-216, TK-DS-00-360, TK-DS-00-362 | M | 19 |
| TK-FE-12-13 | PD1 | UI-12-13 Chạy khô và duyệt chính sách | UI-12-13; FR-12-053, FR-12-054 | TK-FE-12-00, TK-SPEC-12-005, TK-DS-00-372 | S | 19 |
| TK-FE-12-14 | PD1 | UI-12-14 Nhật ký quyết định | UI-12-14; FR-12-057, FR-12-058 | TK-FE-12-00, TK-SPEC-12-005 | S | 19 |
| TK-FE-12-15 | PD1 | UI-12-15 Cảnh báo và báo cáo tài khoản | UI-12-15; FR-12-008, FR-12-056, FR-12-059, FR-12-060 | TK-FE-12-00, TK-SPEC-12-005, TK-DS-00-406 | S | 19 |
| TK-FE-12-16 | PD1 | UI-12-16 Cài đặt Định danh | UI-12-16; FR-12-061 | TK-FE-12-00, TK-SPEC-12-005 | S | 19 |
| TK-FE-12-17 | PD1 | UI-12-17 Duyệt yêu cầu của PH-12 | UI-12-17; FR-12-013, FR-12-017, FR-12-018, FR-12-024, FR-12-054 | TK-FE-12-00, TK-SPEC-12-005 | S | 19 |
| TK-FE-12-18 | PD1 | UI-12-18 Trang xác thực của Keycloak | UI-12-18; FR-12-006, FR-12-007, FR-12-020, FR-12-021, FR-12-022, FR-12-023, FR-12-027, FR-12-028 | TK-FE-12-00, TK-SPEC-12-005 | S | 19 |
| TK-FE-12-19 | PD1 | UI-12-19 Realm của tenant | UI-12-19; FR-12-019, FR-12-039, FR-12-041, FR-12-042, FR-12-043 | TK-FE-12-00, TK-SPEC-12-005, TK-DS-00-359, TK-DS-00-368 | S | 19 |

: Task lane FE của PH-12

### 13.6. Tích hợp giữa phân hệ và hệ ngoài (INT)

Lane INT có 1 task ở PD2; cổng kiểm chính CI-3, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-INT-12-001 | PD2 | Tích hợp PH-12 với PH-03: FR-12-040 | FR-12-040; tham chiếu API-03-053 | TK-BE-12-040-2, TK-BE-03-018 | M | 16 |

: Task lane INT của PH-12

### 13.7. Kiểm thử và đánh giá (QA)

Lane QA có 47 task ở PD1, PD4; cổng kiểm chính CI-9, RG-2, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-QA-12-01 | PD1 | TS-12-01 Danh sách, chi tiết và danh bạ người dùng | TS-12-01; TC-12-001…006; FR-12-001, FR-12-002, FR-12-008, FR-12-062; UI-12-01, UI-12-02 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-001, TK-BE-12-002, TK-BE-12-008, TK-BE-12-062, TK-FE-12-01, TK-FE-12-02 | M | 20 |
| TK-QA-12-02 | PD1 | TS-12-02 Tạo tài khoản, kích hoạt lần đầu và sửa thông tin | TS-12-02; TC-12-007…013; FR-12-003, FR-12-004, FR-12-006; UI-12-02, UI-12-03, UI-12-18 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-003-2, TK-BE-12-004, TK-BE-12-006, TK-FE-12-02, TK-FE-12-03, TK-FE-12-18 | M | 20 |
| TK-QA-12-03 | PD1 | TS-12-03 Khóa, mở khóa, vô hiệu và kích hoạt lại tài khoản | TS-12-03; TC-12-014…129; FR-12-005, FR-12-012, FR-12-021, FR-12-059; UI-12-02, UI-12-03, UI-12-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-005, TK-BE-12-012-2, TK-BE-12-021-2, TK-BE-12-059, TK-FE-12-02, TK-FE-12-03, TK-FE-12-06 | M | 20 |
| TK-QA-12-04 | PD1 | TS-12-04 Đặt lại mật khẩu, tác vụ định kỳ và đồng bộ đơn vị | TS-12-04; TC-12-018…130; FR-12-007, FR-12-008, FR-12-010; UI-12-07, UI-12-15, UI-12-18 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-007, TK-BE-12-008, TK-BE-12-010, TK-FE-12-07, TK-FE-12-15, TK-FE-12-18 | M | 20 |
| TK-QA-12-05 | PD1 | TS-12-05 Nhập người dùng hàng loạt và ánh xạ vai trò hệ cũ | TS-12-05; TC-12-023…026; FR-12-009; UI-12-04 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-009-2, TK-FE-12-04 | M | 20 |
| TK-QA-12-06 | PD1 | TS-12-06 Danh mục vai trò chuẩn và quyền hiệu lực | TS-12-06; TC-12-027…029; FR-12-011, FR-12-016, FR-12-046; UI-12-02, UI-12-05 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-011, TK-BE-12-016, TK-BE-12-046, TK-FE-12-02, TK-FE-12-05 | M | 20 |
| TK-QA-12-07 | PD1 | TS-12-07 Gán và gỡ vai trò cho người dùng | TS-12-07; TC-12-030…031; FR-12-012; UI-12-02, UI-12-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-012-2, TK-FE-12-02, TK-FE-12-06 | M | 20 |
| TK-QA-12-08 | PD1 | TS-12-08 Tách nhiệm vụ và ngoại lệ có thời hạn | TS-12-08; TC-12-032…034; FR-12-013; UI-12-06, UI-12-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-013-2, TK-FE-12-06, TK-FE-12-17 | M | 20 |
| TK-QA-12-09 | PD1 | TS-12-09 Nhóm và đơn vị tổ chức | TS-12-09; TC-12-035…036; FR-12-014; UI-12-07 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-014, TK-FE-12-07 | M | 20 |
| TK-QA-12-10 | PD4 | TS-12-10 Vai trò tùy biến của tenant (Đợt 2) | TS-12-10; TC-12-037…038; FR-12-015; UI-12-05 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-015, TK-FE-12-05 | M | 20 |
| TK-QA-12-11 | PD1 | TS-12-11 Quyền có thời hạn và truy cập liên tenant | TS-12-11; TC-12-039…040; FR-12-017, FR-12-027; UI-12-08, UI-12-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-017, TK-BE-12-027, TK-FE-12-08, TK-FE-12-17 | M | 20 |
| TK-QA-12-12 | PD4 | TS-12-12 Rà soát quyền định kỳ | TS-12-12; TC-12-041…042; FR-12-018; UI-12-09, UI-12-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-018, TK-FE-12-09, TK-FE-12-17 | M | 20 |
| TK-QA-12-13 | PD4 | TS-12-13 Chuyển định danh khi sáp nhập tenant | TS-12-13; TC-12-043…044; FR-12-019; UI-12-19 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-019, TK-FE-12-19 | M | 20 |
| TK-QA-12-14 | PD1 | TS-12-14 Đăng nhập OIDC Authorization Code với PKCE | TS-12-14; TC-12-045…048; FR-12-007, FR-12-020, FR-12-029, FR-12-043; UI-12-18 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-007, TK-BE-12-020-2, TK-BE-12-029, TK-BE-12-043, TK-FE-12-18 | M | 20 |
| TK-QA-12-15 | PD1 | TS-12-15 Chống dò mật khẩu và khóa tài khoản | TS-12-15; TC-12-049…050; FR-12-021; UI-12-18 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-021-2, TK-FE-12-18 | M | 20 |
| TK-QA-12-16 | PD1 | TS-12-16 Yếu tố thứ hai và xác thực lại bước lên | TS-12-16; TC-12-051…052; FR-12-022, FR-12-023; UI-12-02, UI-12-18 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-022-2, TK-BE-12-023, TK-FE-12-02, TK-FE-12-18 | M | 20 |
| TK-QA-12-17 | PD1 | TS-12-17 Đặt lại yếu tố thứ hai khi mất thiết bị | TS-12-17; TC-12-053…054; FR-12-024; UI-12-02, UI-12-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-024, TK-FE-12-02, TK-FE-12-17 | M | 20 |
| TK-QA-12-18 | PD1 | TS-12-18 Đăng nhập một lần SAML 2 và liên kết LDAP, AD | TS-12-18; TC-12-055…058; FR-12-025, FR-12-026; UI-12-11 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-025-2, TK-BE-12-026-2, TK-FE-12-11 | M | 20 |
| TK-QA-12-19 | PD1 | TS-12-19 Đăng nhập liên tenant và liên kết VNeID · phần PD1 | TS-12-19; TC-12-059…060; FR-12-027; UI-12-11, UI-12-18 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-027, TK-FE-12-11, TK-FE-12-18 | M | 20 |
| TK-QA-12-19-2 | PD4 | TS-12-19 Đăng nhập liên tenant và liên kết VNeID · phần PD4 | TS-12-19; TC-12-059…060; FR-12-028; UI-12-11, UI-12-18 | TK-BE-12-028, TK-QA-12-19 | M | 21 |
| TK-QA-12-20 | PD1 | TS-12-20 Quản lý phiên | TS-12-20; TC-12-061; FR-12-029; UI-12-02 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-029, TK-FE-12-02 | M | 20 |
| TK-QA-12-21 | PD1 | TS-12-21 Cấp client OAuth và vòng đời client của HTTT · phần PD1 | TS-12-21; TC-12-062…065; FR-12-030, FR-12-031; UI-12-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-030-2, TK-BE-12-031, TK-FE-12-10 | M | 20 |
| TK-QA-12-21-2 | PD4 | TS-12-21 Cấp client OAuth và vòng đời client của HTTT · phần PD4 | TS-12-21; TC-12-062…065; FR-12-032; UI-12-10 | TK-BE-12-032, TK-QA-12-21 | M | 21 |
| TK-QA-12-22 | PD1 | TS-12-22 Chứng thư, khóa công khai và xoay bí mật client | TS-12-22; TC-12-066…067; FR-12-020, FR-12-033, FR-12-034; UI-12-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-020-2, TK-BE-12-033, TK-BE-12-034, TK-FE-12-10 | M | 20 |
| TK-QA-12-23 | PD1 | TS-12-23 Token máy, scope và tài khoản dịch vụ | TS-12-23; TC-12-068…071; FR-12-006, FR-12-035, FR-12-036, FR-12-037; UI-12-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-006, TK-BE-12-035-2, TK-BE-12-036, TK-BE-12-037-2, TK-FE-12-10 | M | 20 |
| TK-QA-12-24 | PD1 | TS-12-24 Vòng đời token, JWKS và thu hồi truy cập tức thời · phần PD1 | TS-12-24; TC-12-072…075; FR-12-005, FR-12-038, FR-12-039, FR-12-040; UI-12-02, UI-12-10, UI-12-19 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-038, TK-BE-12-039, TK-BE-12-040-2, TK-FE-12-02, TK-FE-12-10, TK-FE-12-19 | M | 20 |
| TK-QA-12-24-2 | PD4 | TS-12-24 Vòng đời token, JWKS và thu hồi truy cập tức thời · phần PD4 | TS-12-24; TC-12-072…075; FR-12-018; UI-12-02, UI-12-10, UI-12-19 | TK-BE-12-018, TK-QA-12-24 | M | 21 |
| TK-QA-12-25 | PD1 | TS-12-25 Realm của tenant: khởi tạo, GitOps, vòng đời | TS-12-25; TC-12-076…078; FR-12-010, FR-12-017, FR-12-041, FR-12-042, FR-12-043; UI-12-19 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-010, TK-BE-12-017, TK-BE-12-041-2, TK-BE-12-042, TK-BE-12-043, TK-FE-12-19 | M | 20 |
| TK-QA-12-26 | PD1 | TS-12-26 Quyết định ủy quyền: hợp đồng PEP–PDP và quy tắc gốc | TS-12-26; TC-12-079…085; FR-12-001, FR-12-002, FR-12-014, FR-12-044, FR-12-045, FR-12-046, FR-12-047 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-001, TK-BE-12-002, TK-BE-12-014, TK-BE-12-046, TK-BE-12-047 | M | 15 |
| TK-QA-12-27 | PD1 | TS-12-27 Chuyển đổi XACML, quyết định theo lô và bộ đệm | TS-12-27; TC-12-086…088; FR-12-009, FR-12-048, FR-12-049, FR-12-050 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-009-2, TK-BE-12-048, TK-BE-12-049, TK-BE-12-050 | M | 15 |
| TK-QA-12-28 | PD1 | TS-12-28 Dữ liệu vai trò–quyền, soạn, kiểm thử, chạy khô chính sách | TS-12-28; TC-12-089…092; FR-12-051, FR-12-052, FR-12-053; UI-12-12, UI-12-13 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-051, TK-BE-12-053, TK-FE-12-12, TK-FE-12-13 | M | 20 |
| TK-QA-12-29 | PD1 | TS-12-29 Duyệt bốn mắt, phát hành, thu hồi và quay lui chính sách | TS-12-29; TC-12-093…096; FR-12-054, FR-12-055; UI-12-12, UI-12-13, UI-12-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-054-2, TK-BE-12-055, TK-FE-12-12, TK-FE-12-13, TK-FE-12-17 | M | 20 |
| TK-QA-12-30 | PD1 | TS-12-30 Ghi vết, nhật ký quyết định, cảnh báo và báo cáo · phần PD1 | TS-12-30; TC-12-097…100; FR-12-026, FR-12-027, FR-12-029, FR-12-030, FR-12-056, FR-12-057, FR-12-058, FR-12-059…; UI-12-14, UI-12-15 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-026-2, TK-BE-12-027, TK-BE-12-029, TK-BE-12-030-2, TK-BE-12-056, TK-BE-12-057, TK-BE-12-058, TK-BE-12-059, TK-BE-12-060, TK-FE-12-14, TK-FE-12-15 | M | 20 |
| TK-QA-12-30-2 | PD4 | TS-12-30 Ghi vết, nhật ký quyết định, cảnh báo và báo cáo · phần PD4 | TS-12-30; TC-12-097…100; FR-12-028; UI-12-14, UI-12-15 | TK-BE-12-028, TK-QA-12-30 | M | 21 |
| TK-QA-12-31 | PD1 | TS-12-31 Tham số phân hệ theo tenant | TS-12-31; TC-12-101; FR-12-061; UI-12-16 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-061, TK-FE-12-16 | M | 20 |
| TK-QA-12-32 | PD1 | TS-12-32 Hành vi chung của API quản trị · phần PD1 | TS-12-32; TC-12-102…104; FR-12-001, FR-12-003, FR-12-013, FR-12-030, FR-12-034 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-001, TK-BE-12-003-2, TK-BE-12-013-2, TK-BE-12-030-2, TK-BE-12-034 | M | 17 |
| TK-QA-12-32-2 | PD4 | TS-12-32 Hành vi chung của API quản trị · phần PD4 | TS-12-32; TC-12-102…104; FR-12-032 | TK-BE-12-032, TK-QA-12-32 | M | 18 |
| TK-QA-12-33 | PD1 | TS-12-33 Không lộ bí mật · phần PD1 | TS-12-33; TC-12-105…106; FR-12-006, FR-12-020, FR-12-022, FR-12-034, FR-12-035 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-006, TK-BE-12-020-2, TK-BE-12-022-2, TK-BE-12-034, TK-BE-12-035-2 | M | 14 |
| TK-QA-12-33-2 | PD4 | TS-12-33 Không lộ bí mật · phần PD4 | TS-12-33; TC-12-105…106; FR-12-018 | TK-BE-12-018, TK-QA-12-33 | M | 15 |
| TK-QA-12-34 | PD1 | TS-12-34 Cách ly tenant và RLS | TS-12-34; TC-12-107…109; FR-12-001, FR-12-002, FR-12-023, FR-12-030, FR-12-044, FR-12-058 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-001, TK-BE-12-002, TK-BE-12-023, TK-BE-12-030-2, TK-BE-12-044, TK-BE-12-058 | M | 15 |
| TK-QA-12-35 | PD1 | TS-12-35 Chịu lỗi, độc lập control plane và phục hồi · phần PD1 | TS-12-35; TC-12-110…112; FR-12-011, FR-12-012, FR-12-013, FR-12-014, FR-12-016, FR-12-020, FR-12-044 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-011, TK-BE-12-012-2, TK-BE-12-013-2, TK-BE-12-014, TK-BE-12-016, TK-BE-12-020-2, TK-BE-12-044 | M | 17 |
| TK-QA-12-35-2 | PD4 | TS-12-35 Chịu lỗi, độc lập control plane và phục hồi · phần PD4 | TS-12-35; TC-12-110…112; FR-12-015 | TK-BE-12-015, TK-QA-12-35 | M | 18 |
| TK-QA-12-36 | PD1 | TS-12-36 Hiệu năng, tải và quy mô | TS-12-36; TC-12-113…123; FR-12-001, FR-12-002, FR-12-003, FR-12-004, FR-12-005, FR-12-006, FR-12-007, FR-12-008… | TK-QA-00-101, TK-QA-00-102, TK-BE-12-001, TK-BE-12-002, TK-BE-12-003-2, TK-BE-12-004, TK-BE-12-006, TK-BE-12-007, TK-BE-12-009-2, TK-BE-12-020-2, TK-BE-12-023, TK-BE-12-025-2, TK-BE-12-030-2, TK-BE-12-035-2, TK-BE-12-040-2, TK-BE-12-041-2, TK-BE-12-044, TK-BE-12-050, TK-BE-12-051, TK-BE-12-052, TK-BE-12-054-2 | L | 16 |
| TK-QA-12-37 | PD1 | TS-12-37 Bảo mật ứng dụng, giám sát và truy cập · phần PD1 | TS-12-37; TC-12-124…127; FR-12-017, FR-12-022, FR-12-026, FR-12-027, FR-12-031, FR-12-033, FR-12-056, FR-12-057; UI-12-01, UI-12-02, UI-12-03, UI-12-04, UI-12-05, UI-12-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-12-017, TK-BE-12-022-2, TK-BE-12-026-2, TK-BE-12-027, TK-BE-12-031, TK-BE-12-033, TK-BE-12-056, TK-BE-12-057, TK-FE-12-01, TK-FE-12-02, TK-FE-12-03, TK-FE-12-04, TK-FE-12-05, TK-FE-12-06, TK-FE-12-07, TK-FE-12-08, TK-FE-12-10, TK-FE-12-11, TK-FE-12-12, TK-FE-12-13, TK-FE-12-14, TK-FE-12-15, TK-FE-12-16, TK-FE-12-17, TK-FE-12-18, TK-FE-12-19 | M | 20 |
| TK-QA-12-37-2 | PD4 | TS-12-37 Bảo mật ứng dụng, giám sát và truy cập · phần PD4 | TS-12-37; TC-12-124…127; FR-12-019, FR-12-032; UI-12-01, UI-12-02, UI-12-03, UI-12-04, UI-12-05, UI-12-06 | TK-BE-12-019, TK-BE-12-032, TK-FE-12-09, TK-QA-12-37 | M | 21 |
| TK-QA-12-99 | PD1 | Chuẩn bị UAT và hồi quy PH-12 | D05-02-PH12 (UAT); D05-01 RG-2 | TK-QA-12-01, TK-QA-12-02, TK-QA-12-03, TK-QA-12-04, TK-QA-12-05, TK-QA-12-06, TK-QA-12-07, TK-QA-12-08, TK-QA-12-09, TK-QA-12-11, TK-QA-12-14, TK-QA-12-15, TK-QA-12-16, TK-QA-12-17, TK-QA-12-18, TK-QA-12-19, TK-QA-12-20, TK-QA-12-21, TK-QA-12-22, TK-QA-12-23, TK-QA-12-24, TK-QA-12-25, TK-QA-12-26, TK-QA-12-27, TK-QA-12-28, TK-QA-12-29, TK-QA-12-30, TK-QA-12-31, TK-QA-12-32, TK-QA-12-33, TK-QA-12-34, TK-QA-12-35, TK-QA-12-36, TK-QA-12-37, TK-SEC-12-002 | S | 21 |
| TK-QA-12-98 | PD4 | Chuẩn bị UAT và hồi quy PH-12 (phần PD4) | D05-02-PH12 (UAT); D05-01 RG-2 | TK-QA-12-10, TK-QA-12-12, TK-QA-12-13, TK-QA-12-19-2, TK-QA-12-21-2, TK-QA-12-24-2, TK-QA-12-30-2, TK-QA-12-32-2, TK-QA-12-33-2, TK-QA-12-35-2, TK-QA-12-37-2, TK-SEC-12-003 | S | 22 |

: Task lane QA của PH-12

### 13.8. Vận hành, quan sát, tài liệu vận hành (OPS)

Lane OPS có 3 task ở PD1, PD4; cổng kiểm chính RG-4. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-OPS-12-001 | PD1 | Quan sát PH-12: metric, dashboard, cảnh báo | NFR-12; D03-09 | TK-BE-12-000, TK-OPS-00-101 | S | 10 |
| TK-OPS-12-002 | PD1 | Runbook và tham số vận hành PH-12 | D02-03-PH12 mục 8.2; D03-09 | TK-BE-12-001, TK-BE-12-002, TK-BE-12-003-2, TK-BE-12-004, TK-BE-12-006, TK-BE-12-007, TK-BE-12-009-2, TK-BE-12-011, TK-BE-12-012-2, TK-BE-12-013-2, TK-BE-12-014, TK-BE-12-016, TK-BE-12-017, TK-BE-12-020-2, TK-BE-12-021-2, TK-BE-12-022-2, TK-BE-12-025-2, TK-BE-12-026-2, TK-BE-12-027, TK-BE-12-029, TK-BE-12-030-2, TK-BE-12-033, TK-BE-12-034, TK-BE-12-035-2, TK-BE-12-036, TK-BE-12-037-2, TK-BE-12-038, TK-BE-12-039, TK-BE-12-040-2, TK-BE-12-041-2, TK-BE-12-043, TK-BE-12-046, TK-BE-12-047, TK-BE-12-048, TK-BE-12-049, TK-BE-12-050, TK-BE-12-053, TK-BE-12-054-2, TK-BE-12-055, TK-BE-12-056, TK-BE-12-057, TK-BE-12-058, TK-BE-12-059, TK-BE-12-060, TK-BE-12-061, TK-BE-12-062, TK-OPS-12-001 | S | 17 |
| TK-OPS-12-003 | PD4 | Runbook và tham số vận hành PH-12 (phần PD4) | D02-03-PH12 mục 8.2; D03-09 | TK-BE-12-015, TK-BE-12-018, TK-BE-12-019, TK-BE-12-028, TK-BE-12-032, TK-OPS-12-001 | S | 15 |

: Task lane OPS của PH-12

### 13.9. Di trú hệ cũ (MIG)

Lane MIG có 1 task ở PD3; cổng kiểm chính RG-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-MIG-12-001 | PD3 | Di trú dữ liệu hệ cũ sang PH-12: Tài khoản và vai trò hệ cũ | D03-03-PH12 (ánh xạ hệ cũ); D00-03 (LGC) | TK-MIG-00-101, TK-DB-12-090 | M | 15 |

: Task lane MIG của PH-12

## 14. PH-13 · dh-platform

Phân hệ có 158 task, phase chính PD2; theo lane: SPEC 5, DB 14, SEC 3, BE 65, FE 19, INT 2, QA 47, OPS 3.

### 14.1. Đặc tả máy đọc và hợp đồng (SPEC)

Lane SPEC có 5 task ở PD0; cổng kiểm chính G1, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SPEC-13-001 | PD0 | Gói đặc tả PH-13: goi.yaml, tóm tắt, AGENTS.md phân hệ | K-GOI-DAC-TA; D02-03-PH13; D03-02-PH13 | TK-SPEC-00-101, TK-SPEC-00-104 | S | 3 |
| TK-SPEC-13-002 | PD0 | Khóa hợp đồng PH-13: OpenAPI và AsyncAPI sạch lint | D03-04-PH13; 03-thiet-ke/api/ph13/ | TK-SPEC-13-001, TK-SPEC-00-105, TK-SPEC-00-102 | M | 4 |
| TK-SPEC-13-003 | PD0 | DDL PH-13 chạy được và changelog Liquibase | D03-03-PH13; 03-thiet-ke/csdl/ph13/ | TK-SPEC-13-001, TK-SPEC-00-102 | S | 4 |
| TK-SPEC-13-004 | PD0 | features.json và Gherkin chạy được PH-13 | D02-05 backlog/gherkin/us-13.feature; D05-02-PH13 | TK-SPEC-13-002, TK-SPEC-13-003 | M | 5 |
| TK-SPEC-13-005 | PD0 | Quyết định sẵn sàng PH-13 (san-sang.md) | Câu hỏi mở các tập PH13; datahub/spec/PH07/san-sang.md (mẫu) | TK-SPEC-13-004 | S | 6 |

: Task lane SPEC của PH-13

### 14.2. Cơ sở dữ liệu và lớp truy cập dữ liệu (DB)

Lane DB có 14 task ở PD2; cổng kiểm chính CI-2, CI-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-DB-13-001 | PD2 | Khung schema PH-13: vai, schema, hàm dùng chung, RLS phiên | D03-03-PH13 chương 1, 4 | TK-BE-13-000 | S | 10 |
| TK-DB-13-002 | PD2 | Bảng audit_signing_key, audit_chain, audit_event | D03-03-PH13 (bảng audit_signing_key, audit_chain, audit_event); tệp 13-0010-chain.sql; phục vụ FR-13-010… | TK-DB-13-001 | S | 11 |
| TK-DB-13-003 | PD2 | Bảng audit_anchor, audit_anchor_publish, audit_worm_batch | D03-03-PH13 (bảng audit_anchor, audit_anchor_publish, audit_worm_batch); tệp 13-0020-anchor.sql; phục vụ FR-13-012… | TK-DB-13-002 | S | 12 |
| TK-DB-13-004 | PD2 | Bảng audit_verification, audit_export | D03-03-PH13 (bảng audit_verification, audit_export); tệp 13-0040-verify-export.sql; phục vụ FR-13-014… | TK-DB-13-002 | S | 12 |
| TK-DB-13-005 | PD2 | Bảng audit_reconciliation, audit_partition | D03-03-PH13 (bảng audit_reconciliation, audit_partition); tệp 13-0050-reconcile-partition.sql; phục vụ FR-13-017… | TK-DB-13-001 | S | 11 |
| TK-DB-13-006 | PD2 | Bảng audit_quarantine, audit_source_grant | D03-03-PH13 (bảng audit_quarantine, audit_source_grant); tệp 13-0060-ingest.sql; phục vụ FR-13-010… | TK-DB-13-001 | S | 11 |
| TK-DB-13-007 | PD2 | Bảng outbox, shedlock, tenant_obs_config | D03-03-PH13 (bảng outbox, shedlock, tenant_obs_config); tệp 13-0070-misc.sql; phục vụ FR-13-008… | TK-DB-13-001 | S | 11 |
| TK-DB-13-008 | PD2 | Bảng runbook, alert_rule | D03-03-PH13 (bảng runbook, alert_rule); tệp 13-1020-rules.sql; phục vụ FR-13-042… | TK-DB-13-001 | S | 11 |
| TK-DB-13-009 | PD2 | Bảng notification_channel, oncall_schedule | D03-03-PH13 (bảng notification_channel, oncall_schedule); tệp 13-1030-notify.sql; phục vụ FR-13-048 | TK-DB-13-001 | S | 11 |
| TK-DB-13-010 | PD2 | Bảng alert, alert_action | D03-03-PH13 (bảng alert, alert_action); tệp 13-1040-alert.sql; phục vụ FR-13-044… | TK-DB-13-008 | S | 12 |
| TK-DB-13-011 | PD2 | Bảng detection_rule, security_alert, incident_report, alert_notification | D03-03-PH13 (bảng detection_rule, security_alert, incident_report…); tệp 13-1050-security.sql; phục vụ FR-13-046… | TK-DB-13-010, TK-DB-13-009 | M | 13 |
| TK-DB-13-012 | PD2 | Bảng siem_target, dashboard_set, saved_query, probe_definition, pii_finding | D03-03-PH13 (bảng siem_target, dashboard_set, saved_query…); tệp 13-1060-misc.sql; phục vụ FR-13-005… | TK-DB-13-001 | M | 11 |
| TK-DB-13-013 | PD2 | Bảng detect_cursor, outbox, shedlock | D03-03-PH13 (bảng detect_cursor, outbox, shedlock); tệp 13-1060-misc.sql; phục vụ FR-13-008… | TK-DB-13-011 | S | 14 |
| TK-DB-13-090 | PD2 | Dữ liệu khởi tạo, quyền vai CSDL, kiểm cách ly toàn schema PH-13 | D03-03-PH13 chương 4, 5; 03-thiet-ke/csdl/ph13/test | TK-DB-13-003, TK-DB-13-004, TK-DB-13-005, TK-DB-13-006, TK-DB-13-007, TK-DB-13-012, TK-DB-13-013 | S | 15 |

: Task lane DB của PH-13

### 14.3. Bảo mật và phân quyền (SEC)

Lane SEC có 3 task ở PD2, PD8; cổng kiểm chính CI-2, CI-7, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SEC-13-001 | PD2 | Chính sách quyền PH-13: vai trò Keycloak, Rego PERM-13-* | D02-08 (PH-13); D03-07 | TK-SEC-00-105, TK-SPEC-13-002 | S | 5 |
| TK-SEC-13-002 | PD2 | Kiểm thử bảo mật PH-13 | D05-01; D05-02-PH13 (ca bảo mật); D03-07 | TK-BE-13-005, TK-BE-13-008, TK-BE-13-009, TK-BE-13-011, TK-BE-13-013, TK-BE-13-015, TK-BE-13-016, TK-BE-13-017, TK-BE-13-018, TK-BE-13-021, TK-BE-13-022, TK-BE-13-023, TK-BE-13-024-2, TK-BE-13-025, TK-BE-13-026, TK-BE-13-027, TK-BE-13-028, TK-BE-13-029, TK-BE-13-030, TK-BE-13-031, TK-BE-13-032, TK-BE-13-033, TK-BE-13-034, TK-BE-13-035, TK-BE-13-036, TK-BE-13-037, TK-BE-13-038, TK-BE-13-039, TK-BE-13-040, TK-BE-13-041, TK-BE-13-042-2, TK-BE-13-046, TK-BE-13-047, TK-BE-13-050, TK-BE-13-052, TK-BE-13-053, TK-BE-13-054, TK-BE-13-056, TK-BE-13-057, TK-BE-13-058, TK-BE-13-061, TK-FE-13-01, TK-FE-13-02, TK-FE-13-03, TK-FE-13-04, TK-FE-13-05, TK-FE-13-06, TK-FE-13-07, TK-FE-13-08, TK-FE-13-09, TK-FE-13-10, TK-FE-13-11, TK-FE-13-12, TK-FE-13-13, TK-FE-13-14, TK-FE-13-15, TK-FE-13-16, TK-FE-13-17, TK-FE-13-18 | M | 20 |
| TK-SEC-13-003 | PD8 | Kiểm thử bảo mật PH-13 (phần PD8) | D05-01; D05-02-PH13 (ca bảo mật); D03-07 | TK-BE-13-062, TK-BE-13-055, TK-BE-13-060 | M | 15 |

: Task lane SEC của PH-13

### 14.4. Backend và API (BE)

Lane BE có 65 task ở PD2, PD8; cổng kiểm chính CI-1…CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-BE-13-000 | PD2 | Khung mô-đun PH-13 trong dh-platform | D03-02-PH13; D04-01 §3.2 | TK-BE-00-125, TK-SPEC-13-005, TK-BE-00-001, TK-BE-00-002, TK-BE-00-003, TK-BE-00-004, TK-BE-00-005, TK-BE-00-010, TK-BE-00-011, TK-BE-00-012, TK-BE-00-020, TK-BE-00-021, TK-BE-00-022, TK-BE-00-023, TK-BE-00-024, TK-BE-00-030, TK-BE-00-031, TK-BE-00-032, TK-BE-00-033, TK-BE-00-034, TK-BE-00-040, TK-BE-00-041, TK-BE-00-042, TK-BE-00-043, TK-BE-00-050, TK-BE-00-051, TK-BE-00-052, TK-BE-00-053, TK-BE-00-054, TK-BE-00-060, TK-BE-00-061, TK-BE-00-062, TK-BE-00-070, TK-BE-00-071, TK-BE-00-072, TK-BE-00-080, TK-BE-00-081, TK-BE-00-082, TK-BE-00-090, TK-BE-00-091, TK-BE-00-092, TK-BE-00-093 | S | 9 |
| TK-BE-13-001 | PD2 | FR-13-001 Thu thập chỉ số từ mọi thành phần | FR-13-001; US-13-001; EP-13-A; EVT-13-14 | TK-SEC-13-001, TK-DB-13-001 | L | 11 |
| TK-BE-13-002 | PD2 | FR-13-002 Thu thập log có cấu trúc | FR-13-002; US-13-002; EP-13-A | TK-SEC-13-001, TK-DB-13-001 | M | 11 |
| TK-BE-13-003 | PD2 | FR-13-003 Thu thập vết truy nguyên | FR-13-003; US-13-003; EP-13-A | TK-SEC-13-001, TK-DB-13-001 | M | 11 |
| TK-BE-13-004 | PD2 | FR-13-004 Lấy mẫu trace theo đuôi | FR-13-004; US-13-004; EP-13-A | TK-BE-13-003 | S | 12 |
| TK-BE-13-005 | PD2 | FR-13-005 Che dữ liệu Nhạy cảm và quét phát hiện lọt | FR-13-005; US-13-005; EP-13-A | TK-SEC-13-001, TK-DB-13-012 | S | 12 |
| TK-BE-13-006 | PD2 | FR-13-006 Thu siêu dữ liệu lượt gọi API | FR-13-006; US-13-006; EP-13-A | TK-SEC-13-001, TK-DB-13-001 | S | 11 |
| TK-BE-13-007 | PD2 | FR-13-007 Thu chỉ số thành phần nền và hạ tầng | FR-13-007; US-13-007; EP-13-A | TK-SEC-13-001, TK-DB-13-001 | M | 11 |
| TK-BE-13-008 | PD2 | FR-13-008 Kiểm tra tổng hợp mỗi phút | FR-13-008; US-13-008; EP-13-A; API-13-070, API-13-071; EVT-13-13 | TK-SEC-13-001, TK-DB-13-012, TK-DB-13-013 | M | 15 |
| TK-BE-13-009 | PD2 | FR-13-009 Cách ly dữ liệu quan sát theo tenant | FR-13-009; US-13-009; EP-13-A | TK-BE-13-059 | S | 16 |
| TK-BE-13-010 | PD2 | FR-13-010 Tiếp nhận và xác thực bản ghi kiểm toán | FR-13-010; US-13-010; EP-13-B; API-13-089 | TK-BE-13-059 | L | 16 |
| TK-BE-13-011 | PD2 | FR-13-011 Ghi chỉ-thêm và nối chuỗi băm theo tenant | FR-13-011; US-13-011; EP-13-B; API-13-087 | TK-BE-13-010 | M | 17 |
| TK-BE-13-012 | PD2 | FR-13-012 Neo băm ký hằng giờ | FR-13-012; US-13-012; EP-13-B; API-13-080, API-13-081; EVT-13-06 | TK-SEC-13-001, TK-DB-13-003, TK-DB-13-013 | L | 15 |
| TK-BE-13-013 | PD2 | FR-13-013 Sao lô sang kho WORM | FR-13-013; US-13-013; EP-13-B; API-13-087; EVT-13-06 | TK-SEC-13-001, TK-DB-13-003, TK-DB-13-013 | M | 15 |
| TK-BE-13-014 | PD2 | FR-13-014 Kiểm tra toàn vẹn chuỗi | FR-13-014; US-13-014; EP-13-B; API-13-077, API-13-078, API-13-079; EVT-13-07 | TK-DB-13-004, TK-BE-13-012 | L | 16 |
| TK-BE-13-015 | PD2 | FR-13-015 Xử lý đứt chuỗi và neo không khớp | FR-13-015; US-13-015; EP-13-B; API-13-079; EVT-13-05 | TK-BE-13-014 | L | 17 |
| TK-BE-13-016 | PD2 | FR-13-016 Chịu lỗi và đệm bản ghi khi PH-13 hoặc kho ngừng | FR-13-016; US-13-016; EP-13-B; API-13-087, API-13-089 | TK-SEC-13-001, TK-DB-13-006 | M | 12 |
| TK-BE-13-017 | PD2 | FR-13-017 Đối chiếu số bản ghi với bộ đếm của DU | FR-13-017; US-13-017; EP-13-B; API-13-086; EVT-13-09 | TK-SEC-13-001, TK-DB-13-005, TK-DB-13-013 | L | 15 |
| TK-BE-13-018 | PD2 | FR-13-018 Vòng đời lưu giữ và lưu trữ phân vùng | FR-13-018; US-13-018; EP-13-B; API-13-088; EVT-13-11 | TK-SEC-13-001, TK-DB-13-003, TK-DB-13-005, TK-DB-13-013 | L | 15 |
| TK-BE-13-019 | PD2 | FR-13-019 Kiểm toán chính thao tác của PH-13 | FR-13-019; US-13-019; EP-13-B | TK-SEC-13-001, TK-DB-13-001 | S | 11 |
| TK-BE-13-062 | PD8 | FR-13-062 Khôi phục chuỗi kiểm toán sau sự cố mất dữ liệu | FR-13-062; US-13-062; EP-13-B | TK-SEC-13-001, TK-DB-13-001 | M | 11 |
| TK-BE-13-020 | PD2 | FR-13-020 Tra cứu nhật ký kiểm toán | FR-13-020; US-13-020; EP-13-C; API-13-074 | TK-SEC-13-001, TK-DB-13-002 | M | 12 |
| TK-BE-13-021 | PD2 | FR-13-021 Xem chi tiết bản ghi và xác minh băm | FR-13-021; US-13-021; EP-13-C; API-13-075, API-13-080 | TK-DB-13-012, TK-BE-13-020 | M | 13 |
| TK-BE-13-022 | PD2 | FR-13-022 Lịch sử theo đối tượng cho tab "Lịch sử" | FR-13-022; US-13-022; EP-13-C; API-13-076 | TK-SEC-13-001, TK-DB-13-002 | M | 12 |
| TK-BE-13-023 | PD2 | FR-13-023 Tra theo đối tượng bị tra cứu | FR-13-023; US-13-023; EP-13-C; API-13-074 | TK-SEC-13-001, TK-DB-13-002 | M | 12 |
| TK-BE-13-024 | PD2 | FR-13-024 Xuất bằng chứng kiểm toán ký số · phần 1 luồng chính | FR-13-024; US-13-024; EP-13-C; API-13-082, API-13-083, API-13-084; EVT-13-08 | TK-SEC-13-001, TK-DB-13-004 | L | 13 |
| TK-BE-13-024-2 | PD2 | FR-13-024 Xuất bằng chứng kiểm toán ký số · phần 2 nhánh và ngoại lệ | FR-13-024; US-13-024; EP-13-C; API-13-082, API-13-083, API-13-084; EVT-13-08 | TK-BE-13-024 | M | 14 |
| TK-BE-13-025 | PD2 | FR-13-025 Báo cáo truy cập liên tenant | FR-13-025; US-13-025; EP-13-C; API-13-085; EVT-13-12 | TK-BE-13-019 | M | 12 |
| TK-BE-13-026 | PD2 | FR-13-026 Tra log tập trung | FR-13-026; US-13-026; EP-13-D; API-13-019, API-13-027, API-13-028, API-13-029 | TK-DB-13-012, TK-BE-13-002 | M | 12 |
| TK-BE-13-027 | PD2 | FR-13-027 Chi tiết dòng log, ngữ cảnh và theo dõi trực tiếp | FR-13-027; US-13-027; EP-13-D; API-13-020, API-13-021 | TK-SEC-13-001, TK-DB-13-001 | M | 11 |
| TK-BE-13-028 | PD2 | FR-13-028 Tìm trace và biểu đồ thác nước | FR-13-028; US-13-028; EP-13-D; API-13-022, API-13-023 | TK-BE-13-004, TK-INT-00-101 | L | 13 |
| TK-BE-13-029 | PD2 | FR-13-029 Liên kết chỉ số, trace, log, kiểm toán bằng trace_id | FR-13-029; US-13-029; EP-13-D; API-13-024 | TK-SEC-13-001, TK-DB-13-001 | M | 11 |
| TK-BE-13-030 | PD2 | FR-13-030 Tra nhật ký truy cập API | FR-13-030; US-13-030; EP-13-D; API-13-025, API-13-026 | TK-BE-13-006 | M | 12 |
| TK-BE-13-031 | PD2 | FR-13-031 Bảng điều khiển tổng quan nền tảng | FR-13-031; US-13-031; EP-13-E; API-13-001, API-13-002 | TK-BE-13-001, TK-BE-13-006, TK-BE-13-007 | M | 12 |
| TK-BE-13-032 | PD2 | FR-13-032 Bảng điều khiển đơn vị triển khai và tài nguyên | FR-13-032; US-13-032; EP-13-E; API-13-003, API-13-004 | TK-BE-13-001, TK-BE-13-007 | M | 12 |
| TK-BE-13-033 | PD2 | FR-13-033 Bảng điều khiển theo luồng và route | FR-13-033; US-13-033; EP-13-E; API-13-005, API-13-006, API-13-007 | TK-SEC-13-001, TK-DB-13-001 | M | 11 |
| TK-BE-13-034 | PD2 | FR-13-034 Thống kê theo endpoint | FR-13-034; US-13-034; EP-13-E; API-13-008 | TK-SEC-13-001, TK-DB-13-001 | M | 11 |
| TK-BE-13-035 | PD2 | FR-13-035 Bảng điều khiển theo API và theo HTTT | FR-13-035; US-13-035; EP-13-E; API-13-009, API-13-010 | TK-BE-13-006 | M | 12 |
| TK-BE-13-036 | PD2 | FR-13-036 Danh sách và chi tiết nút gateway | FR-13-036; US-13-036; EP-13-E; API-13-011, API-13-012 | TK-SEC-13-001, TK-DB-13-001 | M | 11 |
| TK-BE-13-037 | PD2 | FR-13-037 Giám sát tài nguyên nút gateway | FR-13-037; US-13-037; EP-13-E; API-13-013 | TK-BE-13-007 | M | 12 |
| TK-BE-13-038 | PD2 | FR-13-038 Bảng điều khiển cụm Kafka | FR-13-038; US-13-038; EP-13-E; API-13-014 | TK-BE-13-007, TK-SPEC-10-002 | M | 12 |
| TK-BE-13-039 | PD2 | FR-13-039 Bảng điều khiển hoạt động nghiệp vụ | FR-13-039; US-13-039; EP-13-E; API-13-015 | TK-BE-13-006 | M | 12 |
| TK-BE-13-040 | PD2 | FR-13-040 Bảng điều khiển an ninh | FR-13-040; US-13-040; EP-13-E; API-13-016 | TK-BE-13-002, TK-BE-13-051 | M | 17 |
| TK-BE-13-041 | PD2 | FR-13-041 Quản lý bộ dashboard theo tenant | FR-13-041; US-13-041; EP-13-E; API-13-017, API-13-018 | TK-SEC-13-001, TK-DB-13-012 | M | 12 |
| TK-BE-13-042 | PD2 | FR-13-042 Quản lý luật cảnh báo kèm runbook, chạy thử · phần 1 luồng chính | FR-13-042; US-13-042; EP-13-F; API-13-035, API-13-036, API-13-037, API-13-038, API-13-039, API-13-040, API-13-041, API-13-042…; EVT-13-10 | TK-SEC-13-001, TK-DB-13-008 | L | 12 |
| TK-BE-13-042-2 | PD2 | FR-13-042 Quản lý luật cảnh báo kèm runbook, chạy thử · phần 2 nhánh và ngoại lệ | FR-13-042; US-13-042; EP-13-F; API-13-035, API-13-036, API-13-037, API-13-038, API-13-039, API-13-040, API-13-041, API-13-042…; EVT-13-10 | TK-BE-13-042 | M | 13 |
| TK-BE-13-043 | PD2 | FR-13-043 Bộ luật cảnh báo chuẩn của nền tảng | FR-13-043; US-13-043; EP-13-F; API-13-035, API-13-037; EVT-13-10 | TK-BE-13-059 | L | 16 |
| TK-BE-13-044 | PD2 | FR-13-044 Đánh giá luật, chống nhấp nháy, sinh cảnh báo | FR-13-044; US-13-044; EP-13-F; API-13-090; EVT-13-01, EVT-13-02 | TK-BE-13-042, TK-BE-13-043 | L | 17 |
| TK-BE-13-045 | PD2 | FR-13-045 Phân mức, gom nhóm, chống lặp | FR-13-045; US-13-045; EP-13-F; API-13-030 | TK-BE-13-044 | M | 18 |
| TK-BE-13-046 | PD2 | FR-13-046 Gửi thông báo theo lịch trực và leo thang | FR-13-046; US-13-046; EP-13-F; API-13-030; EVT-13-01, EVT-13-03 | TK-BE-13-048, TK-BE-13-045 | L | 19 |
| TK-BE-13-047 | PD2 | FR-13-047 Xử lý cảnh báo: xác nhận, đã xử lý, tạm ẩn | FR-13-047; US-13-047; EP-13-F; API-13-030, API-13-031, API-13-032, API-13-033, API-13-034; EVT-13-02 | TK-SEC-13-001, TK-DB-13-013 | L | 15 |
| TK-BE-13-048 | PD2 | FR-13-048 Quản lý lịch trực, nhóm nhận, kênh thông báo | FR-13-048; US-13-048; EP-13-F; API-13-045, API-13-046, API-13-047, API-13-048, API-13-049, API-13-050, API-13-051 | TK-SEC-13-001, TK-DB-13-009 | M | 12 |
| TK-BE-13-049 | PD2 | FR-13-049 Giám sát chính hệ thống giám sát | FR-13-049; US-13-049; EP-13-F; API-13-053; EVT-13-14 | TK-SEC-13-001, TK-DB-13-001 | M | 11 |
| TK-BE-13-050 | PD2 | FR-13-050 Thống kê hiệu quả cảnh báo | FR-13-050; US-13-050; EP-13-F; API-13-052 | TK-SEC-13-001, TK-DB-13-010 | M | 13 |
| TK-BE-13-051 | PD2 | FR-13-051 Nạp và tinh chỉnh bộ luật phát hiện UC-SEC | FR-13-051; US-13-051; EP-13-G; API-13-054, API-13-055; EVT-13-10 | TK-BE-13-059 | L | 16 |
| TK-BE-13-052 | PD2 | FR-13-052 Phát hiện bất thường từ bản ghi kiểm toán | FR-13-052; US-13-052; EP-13-G; API-13-056; EVT-13-04 | TK-SEC-13-001, TK-DB-13-013 | M | 15 |
| TK-BE-13-053 | PD2 | FR-13-053 Xử lý cảnh báo an ninh, đề xuất tạm ngừng HTTT | FR-13-053; US-13-053; EP-13-G; API-13-056, API-13-057, API-13-058, API-13-059, API-13-060; EVT-13-04 | TK-SEC-13-001, TK-DB-13-013, TK-SPEC-01-002 | L | 15 |
| TK-BE-13-054 | PD2 | FR-13-054 Đẩy log và cảnh báo an ninh sang SIEM, SOC | FR-13-054; US-13-054; EP-13-G; API-13-061, API-13-062, API-13-063, API-13-064 | TK-SEC-13-001, TK-DB-13-003, TK-DB-13-012 | M | 13 |
| TK-BE-13-055 | PD8 | FR-13-055 Mẫu báo cáo sự cố và thông báo vi phạm DLCN | FR-13-055; US-13-055; EP-13-G; API-13-065, API-13-066 | TK-SEC-13-001, TK-DB-13-011 | M | 14 |
| TK-BE-13-056 | PD2 | FR-13-056 Cung cấp số liệu cho PH-16 | FR-13-056; US-13-056; EP-13-H; API-13-067, API-13-068 | TK-BE-13-001, TK-BE-13-006 | M | 12 |
| TK-BE-13-057 | PD2 | FR-13-057 Cung cấp ngữ cảnh chẩn đoán cho PH-18 | FR-13-057; US-13-057; EP-13-H; API-13-069 | TK-SEC-13-001, TK-DB-13-001, TK-SPEC-10-002 | M | 11 |
| TK-BE-13-058 | PD2 | FR-13-058 Cung cấp sức khỏe thành phần cho phân hệ khác | FR-13-058; US-13-058; EP-13-H; API-13-002 | TK-BE-13-001, TK-BE-13-007, TK-BE-13-049, TK-SPEC-10-002 | M | 12 |
| TK-BE-13-059 | PD2 | FR-13-059 Khởi tạo quan sát và chuỗi kiểm toán cho tenant mới | FR-13-059; US-13-059; EP-13-H; API-13-072 | TK-SEC-13-001, TK-DB-13-002, TK-DB-13-006, TK-DB-13-007, TK-DB-13-012, TK-DB-13-013 | M | 15 |
| TK-BE-13-060 | PD8 | FR-13-060 Đóng chuỗi kiểm toán khi tenant ngừng hoặc sáp nhập | FR-13-060; US-13-060; EP-13-H; API-13-073 | TK-SEC-13-001, TK-DB-13-002 | M | 12 |
| TK-BE-13-061 | PD2 | FR-13-061 Tham số và hạn mức quan sát theo tenant | FR-13-061; US-13-061; EP-13-H; API-13-070, API-13-071; EVT-13-10 | TK-BE-13-059 | M | 16 |

: Task lane BE của PH-13

### 14.5. Giao diện màn hình (FE)

Lane FE có 19 task ở PD2; cổng kiểm chính CI-4, CI-6, CI-9. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-FE-13-00 | PD2 | Khung tính năng PH-13 trên dh-console | D03-06-PH13 (danh sách màn); D03-06-00 §2.3 | TK-SPEC-13-002, TK-FE-00-001, TK-FE-00-002, TK-FE-00-003, TK-FE-00-004, TK-FE-00-005, TK-FE-00-011, TK-FE-00-020, TK-FE-00-021, TK-FE-00-022, TK-FE-00-023, TK-FE-00-024, TK-FE-00-030, TK-FE-00-031, TK-FE-00-032, TK-FE-00-033, TK-FE-00-034, TK-FE-00-040, TK-FE-00-043, TK-FE-00-050, TK-FE-00-051, TK-FE-00-052, TK-FE-00-053, TK-FE-00-054, TK-FE-00-060, TK-FE-00-061, TK-FE-00-062, TK-FE-00-070, TK-FE-00-071, TK-FE-00-072, TK-FE-00-080, TK-FE-00-081, TK-FE-00-082, TK-FE-00-090 | S | 18 |
| TK-FE-13-01 | PD2 | UI-13-01 Bảng giám sát tổng quan | UI-13-01; FR-13-008, FR-13-031, FR-13-049, FR-13-058 | TK-FE-13-00, TK-SPEC-13-005, TK-DS-00-406, TK-DS-00-377 | S | 19 |
| TK-FE-13-02 | PD2 | UI-13-02 Data plane: đơn vị triển khai, luồng, route, endpoint | UI-13-02; FR-13-032, FR-13-033, FR-13-034 | TK-FE-13-00, TK-SPEC-13-005, TK-DS-00-406, TK-DS-00-203 | S | 19 |
| TK-FE-13-03 | PD2 | UI-13-03 Theo API và theo HTTT | UI-13-03; FR-13-035 | TK-FE-13-00, TK-SPEC-13-005, TK-DS-00-406 | S | 19 |
| TK-FE-13-04 | PD2 | UI-13-04 Hạ tầng: nút gateway, cụm Kafka | UI-13-04; FR-13-036, FR-13-037, FR-13-038 | TK-FE-13-00, TK-SPEC-13-005, TK-DS-00-406 | S | 19 |
| TK-FE-13-05 | PD2 | UI-13-05 Hoạt động nghiệp vụ | UI-13-05; FR-13-039 | TK-FE-13-00, TK-SPEC-13-005, TK-DS-00-406, TK-DS-00-203 | S | 19 |
| TK-FE-13-06 | PD2 | UI-13-06 Bảng điều khiển an ninh | UI-13-06; FR-13-005, FR-13-040 | TK-FE-13-00, TK-SPEC-13-005, TK-DS-00-406, TK-DS-00-379, TK-DS-00-203 | S | 19 |
| TK-FE-13-07 | PD2 | UI-13-07 Tra log | UI-13-07; FR-13-026, FR-13-027 | TK-FE-13-00, TK-SPEC-13-005, TK-DS-00-203 | S | 19 |
| TK-FE-13-08 | PD2 | UI-13-08 Truy vết | UI-13-08; FR-13-028, FR-13-029 | TK-FE-13-00, TK-SPEC-13-005, TK-DS-00-376 | S | 19 |
| TK-FE-13-09 | PD2 | UI-13-09 Nhật ký truy cập API | UI-13-09; FR-13-006, FR-13-030 | TK-FE-13-00, TK-SPEC-13-005, TK-DS-00-239 | S | 19 |
| TK-FE-13-10 | PD2 | UI-13-10 Cảnh báo | UI-13-10; FR-13-044, FR-13-045, FR-13-046, FR-13-047, FR-13-050 | TK-FE-13-00, TK-SPEC-13-005 | S | 19 |
| TK-FE-13-11 | PD2 | UI-13-11 Luật cảnh báo và runbook | UI-13-11; FR-13-042, FR-13-043 | TK-FE-13-00, TK-SPEC-13-005, TK-DS-00-243, TK-DS-00-237, TK-DS-00-239 | S | 19 |
| TK-FE-13-12 | PD2 | UI-13-12 Lịch trực, nhóm nhận, kênh thông báo | UI-13-12; FR-13-046, FR-13-048 | TK-FE-13-00, TK-SPEC-13-005, TK-DS-00-363 | S | 19 |
| TK-FE-13-13 | PD2 | UI-13-13 Nhật ký kiểm toán | UI-13-13; FR-13-020, FR-13-021, FR-13-022, FR-13-023 | TK-FE-13-00, TK-SPEC-13-005, TK-DS-00-368, TK-DS-00-379, TK-DS-00-239 | S | 19 |
| TK-FE-13-14 | PD2 | UI-13-14 Toàn vẹn và bằng chứng | UI-13-14; FR-13-012, FR-13-014, FR-13-015, FR-13-024 | TK-FE-13-00, TK-SPEC-13-005 | S | 19 |
| TK-FE-13-15 | PD2 | UI-13-15 Cảnh báo an ninh và luật phát hiện | UI-13-15; FR-13-051, FR-13-052, FR-13-053, FR-13-055 | TK-FE-13-00, TK-SPEC-13-005 | S | 19 |
| TK-FE-13-16 | PD2 | UI-13-16 Truy cập liên tenant | UI-13-16; FR-13-025 | TK-FE-13-00, TK-SPEC-13-005, TK-DS-00-203 | S | 19 |
| TK-FE-13-17 | PD2 | UI-13-17 Cài đặt giám sát | UI-13-17; FR-13-008, FR-13-041, FR-13-054, FR-13-060, FR-13-061 | TK-FE-13-00, TK-SPEC-13-005, TK-DS-00-363, TK-DS-00-203 | S | 19 |
| TK-FE-13-18 | PD2 | UI-13-18 Sức khỏe chuỗi kiểm toán | UI-13-18; FR-13-008, FR-13-010, FR-13-011, FR-13-012, FR-13-013, FR-13-015, FR-13-016, FR-13-017, FR-13-018 | TK-FE-13-00, TK-SPEC-13-005, TK-DS-00-406, TK-DS-00-379 | S | 19 |

: Task lane FE của PH-13

### 14.6. Tích hợp giữa phân hệ và hệ ngoài (INT)

Lane INT có 2 task ở PD2, PD3; cổng kiểm chính CI-3, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-INT-13-001 | PD2 | Tích hợp PH-13 với PH-01: FR-13-053 | FR-13-053; tham chiếu API-01-089, EVT-01-03, EVT-01-15, FR-01-032 | TK-BE-13-053, TK-BE-01-003, TK-BE-01-032 | M | 16 |
| TK-INT-13-002 | PD3 | Tích hợp PH-13 với PH-10: FR-13-038, FR-13-057, FR-13-058 | FR-13-038; FR-13-057; FR-13-058; tham chiếu FR-10-050, FR-10-059, UI-10-01, UI-10-17 | TK-BE-13-038, TK-BE-10-059, TK-BE-13-057, TK-BE-10-050, TK-BE-13-058 | M | 16 |

: Task lane INT của PH-13

### 14.7. Kiểm thử và đánh giá (QA)

Lane QA có 47 task ở PD2, PD8; cổng kiểm chính CI-9, RG-2, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-QA-13-01 | PD2 | TS-13-01 Thu thập chỉ số, log, trace và lấy mẫu | TS-13-01; TC-13-001…121; FR-13-001, FR-13-002, FR-13-003, FR-13-004, FR-13-007, FR-13-009, FR-13-013, FR-13-020…; UI-13-01 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-001, TK-BE-13-002, TK-BE-13-004, TK-BE-13-007, TK-BE-13-009, TK-BE-13-013, TK-BE-13-020, TK-BE-13-027, TK-FE-13-01 | M | 20 |
| TK-QA-13-02 | PD2 | TS-13-02 Che dữ liệu Nhạy cảm và quét phát hiện lọt | TS-13-02; TC-13-006…008; FR-13-005, FR-13-010, FR-13-021, FR-13-024, FR-13-040; UI-13-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-005, TK-BE-13-010, TK-BE-13-021, TK-BE-13-024-2, TK-BE-13-040, TK-FE-13-06 | M | 20 |
| TK-QA-13-03 | PD2 | TS-13-03 Siêu dữ liệu lượt gọi API và chỉ số thành phần nền | TS-13-03; TC-13-009…011; FR-13-006, FR-13-007, FR-13-014, FR-13-027; UI-13-01 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-006, TK-BE-13-007, TK-BE-13-014, TK-BE-13-027, TK-FE-13-01 | M | 20 |
| TK-QA-13-04 | PD2 | TS-13-04 Kiểm tra tổng hợp và cách ly dữ liệu quan sát theo tenant | TS-13-04; TC-13-012…015; FR-13-008, FR-13-009, FR-13-022, FR-13-030, FR-13-061; UI-13-01, UI-13-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-008, TK-BE-13-009, TK-BE-13-022, TK-BE-13-030, TK-BE-13-061, TK-FE-13-01, TK-FE-13-17 | M | 20 |
| TK-QA-13-05 | PD2 | TS-13-05 Tiếp nhận và chuỗi băm theo tenant | TS-13-05; TC-13-016…019; FR-13-008, FR-13-010, FR-13-011, FR-13-025; UI-13-18 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-008, TK-BE-13-011, TK-BE-13-025, TK-FE-13-18 | M | 20 |
| TK-QA-13-06 | PD2 | TS-13-06 Neo băm ký hằng giờ và sao lô sang WORM | TS-13-06; TC-13-020…023; FR-13-011, FR-13-012, FR-13-013, FR-13-016, FR-13-023, FR-13-027; UI-13-14, UI-13-18 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-011, TK-BE-13-012, TK-BE-13-013, TK-BE-13-016, TK-BE-13-023, TK-BE-13-027, TK-FE-13-14, TK-FE-13-18 | M | 20 |
| TK-QA-13-07 | PD2 | TS-13-07 Kiểm tra toàn vẹn chuỗi | TS-13-07; TC-13-024…026; FR-13-010, FR-13-014, FR-13-016; UI-13-14 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-010, TK-BE-13-014, TK-BE-13-016, TK-FE-13-14 | M | 20 |
| TK-QA-13-08 | PD2 | TS-13-08 Xử lý đứt chuỗi và neo không khớp · phần PD2 | TS-13-08; TC-13-027…131; FR-13-011, FR-13-012, FR-13-013, FR-13-014, FR-13-015, FR-13-016; UI-13-14, UI-13-18 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-011, TK-BE-13-013, TK-BE-13-015, TK-BE-13-016, TK-FE-13-14, TK-FE-13-18 | M | 20 |
| TK-QA-13-08-2 | PD8 | TS-13-08 Xử lý đứt chuỗi và neo không khớp · phần PD8 | TS-13-08; TC-13-027…131; FR-13-062; UI-13-14, UI-13-18 | TK-BE-13-062, TK-QA-13-08 | M | 21 |
| TK-QA-13-09 | PD2 | TS-13-09 Chịu lỗi, đệm bản ghi và đối chiếu số lượng · phần PD2 | TS-13-09; TC-13-030…034; FR-13-011, FR-13-014, FR-13-016, FR-13-017, FR-13-026; UI-13-14, UI-13-18 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-011, TK-BE-13-014, TK-BE-13-016, TK-BE-13-017, TK-BE-13-026, TK-FE-13-14, TK-FE-13-18 | M | 20 |
| TK-QA-13-09-2 | PD8 | TS-13-09 Chịu lỗi, đệm bản ghi và đối chiếu số lượng · phần PD8 | TS-13-09; TC-13-030…034; FR-13-060; UI-13-14, UI-13-18 | TK-BE-13-060, TK-QA-13-09 | M | 21 |
| TK-QA-13-10 | PD2 | TS-13-10 Lưu giữ, lưu trữ phân vùng và tự kiểm toán của PH-13 | TS-13-10; TC-13-035…122; FR-13-018, FR-13-019, FR-13-025; UI-13-18 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-018, TK-BE-13-025, TK-FE-13-18 | M | 20 |
| TK-QA-13-11 | PD2 | TS-13-11 Tra cứu nhật ký kiểm toán | TS-13-11; TC-13-038…041; FR-13-009, FR-13-020, FR-13-021, FR-13-023; UI-13-13 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-009, TK-BE-13-021, TK-BE-13-023, TK-FE-13-13 | M | 20 |
| TK-QA-13-12 | PD2 | TS-13-12 Lịch sử theo đối tượng cho tab "Lịch sử" | TS-13-12; TC-13-042…043; FR-13-022; UI-13-13 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-022, TK-FE-13-13 | M | 20 |
| TK-QA-13-13 | PD2 | TS-13-13 Xuất bằng chứng kiểm toán ký số | TS-13-13; TC-13-044…046; FR-13-024, FR-13-031; UI-13-14 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-024-2, TK-BE-13-031, TK-FE-13-14 | M | 20 |
| TK-QA-13-14 | PD2 | TS-13-14 Báo cáo truy cập liên tenant | TS-13-14; TC-13-047…048; FR-13-025; UI-13-16 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-025, TK-FE-13-16 | M | 20 |
| TK-QA-13-15 | PD2 | TS-13-15 Tra log tập trung | TS-13-15; TC-13-049…051; FR-13-005, FR-13-026, FR-13-027; UI-13-07 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-005, TK-BE-13-026, TK-BE-13-027, TK-FE-13-07 | M | 20 |
| TK-QA-13-16 | PD2 | TS-13-16 Truy vết và liên kết bằng `trace_id` | TS-13-16; TC-13-052…053; FR-13-005, FR-13-028, FR-13-029; UI-13-08 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-005, TK-BE-13-028, TK-BE-13-029, TK-FE-13-08 | M | 20 |
| TK-QA-13-17 | PD2 | TS-13-17 Nhật ký truy cập API | TS-13-17; TC-13-054…055; FR-13-006, FR-13-018, FR-13-030; UI-13-08, UI-13-09 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-018, TK-BE-13-030, TK-FE-13-08, TK-FE-13-09 | M | 20 |
| TK-QA-13-18 | PD2 | TS-13-18 Bảng giám sát tổng quan và sức khỏe thành phần | TS-13-18; TC-13-056…057; FR-13-001, FR-13-004, FR-13-031, FR-13-058; UI-13-01 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-004, TK-BE-13-031, TK-BE-13-058, TK-FE-13-01 | M | 20 |
| TK-QA-13-19 | PD2 | TS-13-19 Data plane: đơn vị triển khai, luồng, route, endpoint | TS-13-19; TC-13-058…059; FR-13-032, FR-13-033, FR-13-034; UI-13-02 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-032, TK-BE-13-033, TK-BE-13-034, TK-FE-13-02 | M | 20 |
| TK-QA-13-20 | PD2 | TS-13-20 Theo API và theo HTTT | TS-13-20; TC-13-060…061; FR-13-035; UI-13-03 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-035, TK-FE-13-03 | M | 20 |
| TK-QA-13-21 | PD2 | TS-13-21 Hạ tầng: nút gateway, cụm Kafka | TS-13-21; TC-13-062…063; FR-13-036, FR-13-037, FR-13-038; UI-13-04 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-036, TK-BE-13-037, TK-BE-13-038, TK-FE-13-04 | M | 20 |
| TK-QA-13-22 | PD2 | TS-13-22 Hoạt động nghiệp vụ và bảng điều khiển an ninh | TS-13-22; TC-13-064…065; FR-13-020, FR-13-026, FR-13-039, FR-13-040; UI-13-05, UI-13-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-020, TK-BE-13-026, TK-BE-13-039, TK-BE-13-040, TK-FE-13-05, TK-FE-13-06 | M | 20 |
| TK-QA-13-23 | PD2 | TS-13-23 Quản lý bộ dashboard theo tenant | TS-13-23; TC-13-066…067; FR-13-041; UI-13-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-041, TK-FE-13-17 | M | 20 |
| TK-QA-13-24 | PD2 | TS-13-24 Luật cảnh báo, runbook và bộ luật chuẩn | TS-13-24; TC-13-068…123; FR-13-028, FR-13-042, FR-13-043; UI-13-11 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-028, TK-BE-13-042-2, TK-BE-13-043, TK-FE-13-11 | M | 20 |
| TK-QA-13-25 | PD2 | TS-13-25 Từ điều kiện bất thường đến thông báo người trực | TS-13-25; TC-13-072…124; FR-13-015, FR-13-044, FR-13-045, FR-13-046, FR-13-047, FR-13-049; UI-13-01, UI-13-10, UI-13-12 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-015, TK-BE-13-046, TK-BE-13-047, TK-BE-13-049, TK-FE-13-01, TK-FE-13-10, TK-FE-13-12 | M | 20 |
| TK-QA-13-26 | PD2 | TS-13-26 Xử lý cảnh báo | TS-13-26; TC-13-076…077; FR-13-047; UI-13-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-047, TK-FE-13-10 | M | 20 |
| TK-QA-13-27 | PD2 | TS-13-27 Lịch trực, nhóm nhận, kênh thông báo | TS-13-27; TC-13-078…079; FR-13-048; UI-13-12 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-048, TK-FE-13-12 | M | 20 |
| TK-QA-13-28 | PD2 | TS-13-28 Giám sát chính hệ thống giám sát và thống kê hiệu quả cảnh báo | TS-13-28; TC-13-080…081; FR-13-013, FR-13-028, FR-13-049, FR-13-050; UI-13-01, UI-13-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-013, TK-BE-13-028, TK-BE-13-049, TK-BE-13-050, TK-FE-13-01, TK-FE-13-10 | M | 20 |
| TK-QA-13-29 | PD2 | TS-13-29 Luật phát hiện UC-SEC | TS-13-29; TC-13-082…083; FR-13-051; UI-13-15 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-051, TK-FE-13-15 | M | 20 |
| TK-QA-13-30 | PD2 | TS-13-30 Phát hiện bất thường và xử lý cảnh báo an ninh | TS-13-30; TC-13-084…135; FR-13-052, FR-13-053; UI-13-15 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-052, TK-BE-13-053, TK-FE-13-15 | M | 20 |
| TK-QA-13-31 | PD2 | TS-13-31 Đẩy sang SIEM, SOC và báo cáo sự cố · phần PD2 | TS-13-31; TC-13-087…089; FR-13-054; UI-13-15, UI-13-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-054, TK-FE-13-15, TK-FE-13-17 | M | 20 |
| TK-QA-13-31-2 | PD8 | TS-13-31 Đẩy sang SIEM, SOC và báo cáo sự cố · phần PD8 | TS-13-31; TC-13-087…089; FR-13-055; UI-13-15, UI-13-17 | TK-BE-13-055, TK-QA-13-31 | M | 21 |
| TK-QA-13-32 | PD2 | TS-13-32 Dịch vụ cho phân hệ khác | TS-13-32; TC-13-090…091; FR-13-002, FR-13-056, FR-13-057, FR-13-058 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-002, TK-BE-13-056, TK-BE-13-057, TK-BE-13-058 | M | 13 |
| TK-QA-13-33 | PD2 | TS-13-33 Vòng đời tenant: khởi tạo và đóng chuỗi · phần PD2 | TS-13-33; TC-13-092…094; FR-13-059; UI-13-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-059, TK-FE-13-17 | M | 20 |
| TK-QA-13-33-2 | PD8 | TS-13-33 Vòng đời tenant: khởi tạo và đóng chuỗi · phần PD8 | TS-13-33; TC-13-092…094; FR-13-060; UI-13-17 | TK-BE-13-060, TK-QA-13-33 | M | 21 |
| TK-QA-13-34 | PD2 | TS-13-34 Tham số và hạn mức quan sát theo tenant | TS-13-34; TC-13-095…126; FR-13-019, FR-13-030, FR-13-042, FR-13-047, FR-13-061; UI-13-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-019, TK-BE-13-030, TK-BE-13-042-2, TK-BE-13-047, TK-BE-13-061, TK-FE-13-17 | M | 20 |
| TK-QA-13-35 | PD2 | TS-13-35 Không lộ dữ liệu Nhạy cảm | TS-13-35; TC-13-097…098; FR-13-002, FR-13-005, FR-13-010, FR-13-021, FR-13-024, FR-13-054 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-002, TK-BE-13-005, TK-BE-13-010, TK-BE-13-021, TK-BE-13-024-2, TK-BE-13-054 | M | 17 |
| TK-QA-13-36 | PD2 | TS-13-36 Cách ly tenant | TS-13-36; TC-13-099…100; FR-13-009, FR-13-011, FR-13-013, FR-13-020, FR-13-022, FR-13-026, FR-13-028, FR-13-030… | TK-QA-00-101, TK-QA-00-102, TK-BE-13-009, TK-BE-13-011, TK-BE-13-013, TK-BE-13-020, TK-BE-13-022, TK-BE-13-026, TK-BE-13-028, TK-BE-13-030, TK-BE-13-035 | M | 18 |
| TK-QA-13-37 | PD2 | TS-13-37 Phân quyền và tách nhiệm | TS-13-37; TC-13-101…103; FR-13-014, FR-13-020, FR-13-024, FR-13-025, FR-13-042, FR-13-047, FR-13-053, FR-13-061 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-014, TK-BE-13-020, TK-BE-13-024-2, TK-BE-13-025, TK-BE-13-042-2, TK-BE-13-047, TK-BE-13-053, TK-BE-13-061 | M | 17 |
| TK-QA-13-38 | PD2 | TS-13-38 Hiệu năng, tải và quy mô | TS-13-38; TC-13-104…113; FR-13-001, FR-13-002, FR-13-003, FR-13-004, FR-13-005, FR-13-006, FR-13-007, FR-13-008… | TK-QA-00-101, TK-QA-00-102, TK-BE-13-005, TK-BE-13-008, TK-BE-13-009, TK-BE-13-011, TK-BE-13-014, TK-BE-13-017, TK-BE-13-018, TK-BE-13-020, TK-BE-13-024-2, TK-BE-13-026, TK-BE-13-028, TK-BE-13-030, TK-BE-13-031 | M | 18 |
| TK-QA-13-39 | PD2 | TS-13-39 Chịu lỗi và không chặn data plane | TS-13-39; TC-13-114…116; FR-13-010, FR-13-011, FR-13-012, FR-13-013, FR-13-014, FR-13-016 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-011, TK-BE-13-013, TK-BE-13-014, TK-BE-13-016 | M | 18 |
| TK-QA-13-40 | PD2 | TS-13-40 Truy cập và giao diện | TS-13-40; TC-13-117…118; FR-13-020, FR-13-026, FR-13-028, FR-13-029, FR-13-031, FR-13-042, FR-13-047; UI-13-01, UI-13-02, UI-13-03, UI-13-04, UI-13-05, UI-13-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-020, TK-BE-13-026, TK-BE-13-028, TK-BE-13-029, TK-BE-13-031, TK-BE-13-042-2, TK-BE-13-047, TK-FE-13-01, TK-FE-13-02, TK-FE-13-03, TK-FE-13-04, TK-FE-13-05, TK-FE-13-06, TK-FE-13-07, TK-FE-13-08, TK-FE-13-09, TK-FE-13-10, TK-FE-13-11, TK-FE-13-12, TK-FE-13-13, TK-FE-13-14, TK-FE-13-15, TK-FE-13-16, TK-FE-13-17, TK-FE-13-18 | M | 20 |
| TK-QA-13-41 | PD2 | TS-13-41 Bất biến nhật ký kiểm toán | TS-13-41; TC-13-119…120; FR-13-011, FR-13-013, FR-13-015, FR-13-016, FR-13-023 | TK-QA-00-101, TK-QA-00-102, TK-BE-13-011, TK-BE-13-013, TK-BE-13-015, TK-BE-13-016, TK-BE-13-023 | M | 18 |
| TK-QA-13-99 | PD2 | Chuẩn bị UAT và hồi quy PH-13 | D05-02-PH13 (UAT); D05-01 RG-2 | TK-QA-13-01, TK-QA-13-02, TK-QA-13-03, TK-QA-13-04, TK-QA-13-05, TK-QA-13-06, TK-QA-13-07, TK-QA-13-08, TK-QA-13-09, TK-QA-13-10, TK-QA-13-11, TK-QA-13-12, TK-QA-13-13, TK-QA-13-14, TK-QA-13-15, TK-QA-13-16, TK-QA-13-17, TK-QA-13-18, TK-QA-13-19, TK-QA-13-20, TK-QA-13-21, TK-QA-13-22, TK-QA-13-23, TK-QA-13-24, TK-QA-13-25, TK-QA-13-26, TK-QA-13-27, TK-QA-13-28, TK-QA-13-29, TK-QA-13-30, TK-QA-13-31, TK-QA-13-32, TK-QA-13-33, TK-QA-13-34, TK-QA-13-35, TK-QA-13-36, TK-QA-13-37, TK-QA-13-38, TK-QA-13-39, TK-QA-13-40, TK-QA-13-41, TK-SEC-13-002 | S | 21 |
| TK-QA-13-98 | PD8 | Chuẩn bị UAT và hồi quy PH-13 (phần PD8) | D05-02-PH13 (UAT); D05-01 RG-2 | TK-QA-13-08-2, TK-QA-13-09-2, TK-QA-13-31-2, TK-QA-13-33-2, TK-SEC-13-003 | S | 22 |

: Task lane QA của PH-13

### 14.8. Vận hành, quan sát, tài liệu vận hành (OPS)

Lane OPS có 3 task ở PD2, PD8; cổng kiểm chính RG-4. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-OPS-13-001 | PD2 | Quan sát PH-13: metric, dashboard, cảnh báo | NFR-13; D03-09 | TK-BE-13-000, TK-OPS-00-101 | S | 10 |
| TK-OPS-13-002 | PD2 | Runbook và tham số vận hành PH-13 | D02-03-PH13 mục 8.2; D03-09 | TK-BE-13-005, TK-BE-13-008, TK-BE-13-009, TK-BE-13-011, TK-BE-13-013, TK-BE-13-015, TK-BE-13-016, TK-BE-13-017, TK-BE-13-018, TK-BE-13-021, TK-BE-13-022, TK-BE-13-023, TK-BE-13-024-2, TK-BE-13-025, TK-BE-13-026, TK-BE-13-027, TK-BE-13-028, TK-BE-13-029, TK-BE-13-030, TK-BE-13-031, TK-BE-13-032, TK-BE-13-033, TK-BE-13-034, TK-BE-13-035, TK-BE-13-036, TK-BE-13-037, TK-BE-13-038, TK-BE-13-039, TK-BE-13-040, TK-BE-13-041, TK-BE-13-042-2, TK-BE-13-046, TK-BE-13-047, TK-BE-13-050, TK-BE-13-052, TK-BE-13-053, TK-BE-13-054, TK-BE-13-056, TK-BE-13-057, TK-BE-13-058, TK-BE-13-061, TK-OPS-13-001 | S | 20 |
| TK-OPS-13-003 | PD8 | Runbook và tham số vận hành PH-13 (phần PD8) | D02-03-PH13 mục 8.2; D03-09 | TK-BE-13-062, TK-BE-13-055, TK-BE-13-060, TK-OPS-13-001 | S | 15 |

: Task lane OPS của PH-13

## 15. PH-14 · dh-runtime, dh-integration

Phân hệ có 155 task, phase chính PD3; theo lane: SPEC 5, DB 13, SEC 4, BE 61, FE 18, INT 4, QA 46, OPS 4.

### 15.1. Đặc tả máy đọc và hợp đồng (SPEC)

Lane SPEC có 5 task ở PD0, PD2; cổng kiểm chính G1, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SPEC-14-001 | PD0 | Gói đặc tả PH-14: goi.yaml, tóm tắt, AGENTS.md phân hệ | K-GOI-DAC-TA; D02-03-PH14; D03-02-PH14 | TK-SPEC-00-101, TK-SPEC-00-104 | S | 3 |
| TK-SPEC-14-002 | PD0 | Khóa hợp đồng PH-14: OpenAPI và AsyncAPI sạch lint | D03-04-PH14; 03-thiet-ke/api/ph14/ | TK-SPEC-14-001, TK-SPEC-00-105, TK-SPEC-00-102 | M | 4 |
| TK-SPEC-14-003 | PD2 | DDL PH-14 chạy được và changelog Liquibase | D03-03-PH14; 03-thiet-ke/csdl/ph14/ | TK-SPEC-14-001, TK-SPEC-00-102 | S | 4 |
| TK-SPEC-14-004 | PD2 | features.json và Gherkin chạy được PH-14 | D02-05 backlog/gherkin/us-14.feature; D05-02-PH14 | TK-SPEC-14-002, TK-SPEC-14-003 | M | 5 |
| TK-SPEC-14-005 | PD2 | Quyết định sẵn sàng PH-14 (san-sang.md) | Câu hỏi mở các tập PH14; datahub/spec/PH07/san-sang.md (mẫu) | TK-SPEC-14-004 | S | 6 |

: Task lane SPEC của PH-14

### 15.2. Cơ sở dữ liệu và lớp truy cập dữ liệu (DB)

Lane DB có 13 task ở PD3; cổng kiểm chính CI-2, CI-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-DB-14-001 | PD3 | Khung schema PH-14: vai, schema, hàm dùng chung, RLS phiên | D03-03-PH14 chương 1, 4 | TK-BE-14-000 | S | 10 |
| TK-DB-14-002 | PD3 | Bảng national_platform, national_service, service_spec, service_exposure, reconcile_run | D03-03-PH14 (bảng national_platform, national_service, service_spec…); tệp 14-0010-catalog.sql; phục vụ FR-14-001… | TK-DB-14-001 | M | 11 |
| TK-DB-14-003 | PD3 | Bảng config_revision, routing_rule, approval_request, worker_command | D03-03-PH14 (bảng config_revision, routing_rule, approval_request…); tệp 14-0010-catalog.sql; phục vụ FR-14-002… | TK-DB-14-001 | M | 11 |
| TK-DB-14-004 | PD3 | Bảng credential_rotation, national_certificate, trust_anchor, signature_incident | D03-03-PH14 (bảng credential_rotation, national_certificate, trust_anchor…); tệp 14-0020-trust.sql; phục vụ FR-14-024… | TK-DB-14-002 | M | 12 |
| TK-DB-14-005 | PD3 | Bảng quota_policy, quota_allocation, quota_usage, cache_stats | D03-03-PH14 (bảng quota_policy, quota_allocation, quota_usage…); tệp 14-0030-quota.sql; phục vụ FR-14-005… | TK-DB-14-002 | M | 12 |
| TK-DB-14-006 | PD3 | Bảng async_request, inbound_endpoint, allowed_sender, inbound_route | D03-03-PH14 (bảng async_request, inbound_endpoint, allowed_sender…); tệp 14-0031-async-inbound.sql; phục vụ FR-14-016… | TK-DB-14-002 | M | 12 |
| TK-DB-14-007 | PD3 | Bảng sync_run, sync_record | D03-03-PH14 (bảng sync_run, sync_record); tệp 14-0040-sync.sql; phục vụ FR-14-043… | TK-DB-14-002 | S | 12 |
| TK-DB-14-008 | PD3 | Bảng national_transaction, usage_hourly | D03-03-PH14 (bảng national_transaction, usage_hourly); tệp 14-0041-transaction.sql; phục vụ FR-14-010… | TK-DB-14-001 | S | 11 |
| TK-DB-14-009 | PD3 | Bảng health_sample, health_state, platform_outage | D03-03-PH14 (bảng health_sample, health_state, platform_outage); tệp 14-0042-health.sql; phục vụ FR-14-008… | TK-DB-14-002 | S | 12 |
| TK-DB-14-010 | PD3 | Bảng anomaly_alert, anomaly_waiver, access_block | D03-03-PH14 (bảng anomaly_alert, anomaly_waiver, access_block); tệp 14-0043-anomaly.sql; phục vụ FR-14-053 | TK-DB-14-001 | S | 11 |
| TK-DB-14-011 | PD3 | Bảng parallel_run, parallel_sample, legacy_import | D03-03-PH14 (bảng parallel_run, parallel_sample, legacy_import); tệp 14-0044-transition.sql; phục vụ FR-14-055… | TK-DB-14-002 | S | 12 |
| TK-DB-14-012 | PD3 | Bảng outbox, shedlock | D03-03-PH14 (bảng outbox, shedlock); tệp 14-0045-platform.sql; phục vụ FR-14-029… | TK-DB-14-001 | S | 11 |
| TK-DB-14-090 | PD3 | Dữ liệu khởi tạo, quyền vai CSDL, kiểm cách ly toàn schema PH-14 | D03-03-PH14 chương 4, 5; 03-thiet-ke/csdl/ph14/test | TK-DB-14-003, TK-DB-14-004, TK-DB-14-005, TK-DB-14-006, TK-DB-14-007, TK-DB-14-008, TK-DB-14-009, TK-DB-14-010, TK-DB-14-011, TK-DB-14-012 | S | 13 |

: Task lane DB của PH-14

### 15.3. Bảo mật và phân quyền (SEC)

Lane SEC có 4 task ở PD3, PD4, PD5; cổng kiểm chính CI-2, CI-7, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SEC-14-001 | PD3 | Chính sách quyền PH-14: vai trò Keycloak, Rego PERM-14-* | D02-08 (PH-14); D03-07 | TK-SEC-00-105, TK-SPEC-14-002 | S | 5 |
| TK-SEC-14-002 | PD3 | Kiểm thử bảo mật PH-14 | D05-01; D05-02-PH14 (ca bảo mật); D03-07 | TK-BE-14-001, TK-BE-14-002, TK-BE-14-003, TK-BE-14-004, TK-BE-14-006, TK-BE-14-010-2, TK-BE-14-012, TK-BE-14-013, TK-BE-14-014, TK-BE-14-015, TK-BE-14-017, TK-BE-14-018, TK-BE-14-019, TK-BE-14-020, TK-BE-14-021, TK-BE-14-022, TK-BE-14-023, TK-BE-14-024, TK-BE-14-025, TK-BE-14-026, TK-BE-14-028-2, TK-BE-14-029, TK-BE-14-031, TK-BE-14-033, TK-BE-14-034, TK-BE-14-035, TK-BE-14-036, TK-BE-14-037, TK-BE-14-038, TK-BE-14-039, TK-BE-14-040-2, TK-BE-14-043, TK-BE-14-046, TK-BE-14-047, TK-BE-14-048, TK-BE-14-049, TK-BE-14-050, TK-BE-14-052, TK-BE-14-054, TK-BE-14-055, TK-BE-14-056, TK-FE-14-01, TK-FE-14-02, TK-FE-14-03, TK-FE-14-04, TK-FE-14-05, TK-FE-14-06, TK-FE-14-07, TK-FE-14-08, TK-FE-14-09, TK-FE-14-10, TK-FE-14-11, TK-FE-14-12, TK-FE-14-13, TK-FE-14-14, TK-FE-14-15, TK-FE-14-16, TK-FE-14-17 | M | 20 |
| TK-SEC-14-003 | PD4 | Kiểm thử bảo mật PH-14 (phần PD4) | D05-01; D05-02-PH14 (ca bảo mật); D03-07 | TK-BE-14-042, TK-BE-14-051, TK-BE-14-053 | M | 13 |
| TK-SEC-14-004 | PD5 | Kiểm thử bảo mật PH-14 (phần PD5) | D05-01; D05-02-PH14 (ca bảo mật); D03-07 | TK-BE-14-044, TK-BE-14-045, TK-BE-14-057 | M | 14 |

: Task lane SEC của PH-14

### 15.4. Backend và API (BE)

Lane BE có 61 task ở PD3, PD4, PD5; cổng kiểm chính CI-1…CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-BE-14-000 | PD3 | Khung mô-đun PH-14 trong dh-runtime, dh-integration | D03-02-PH14; D04-01 §3.2 | TK-BE-00-123, TK-BE-00-122, TK-SPEC-14-005, TK-BE-00-001, TK-BE-00-002, TK-BE-00-003, TK-BE-00-004, TK-BE-00-005, TK-BE-00-010, TK-BE-00-011, TK-BE-00-012, TK-BE-00-020, TK-BE-00-021, TK-BE-00-022, TK-BE-00-023, TK-BE-00-024, TK-BE-00-030, TK-BE-00-031, TK-BE-00-032, TK-BE-00-033, TK-BE-00-034, TK-BE-00-040, TK-BE-00-041, TK-BE-00-042, TK-BE-00-043, TK-BE-00-050, TK-BE-00-051, TK-BE-00-052, TK-BE-00-053, TK-BE-00-054, TK-BE-00-060, TK-BE-00-061, TK-BE-00-062, TK-BE-00-070, TK-BE-00-071, TK-BE-00-072, TK-BE-00-080, TK-BE-00-081, TK-BE-00-082, TK-BE-00-090, TK-BE-00-091, TK-BE-00-092, TK-BE-00-093 | S | 9 |
| TK-BE-14-001 | PD3 | FR-14-001 Liệt kê nền tảng quốc gia, trạng thái và mức sức khỏe | FR-14-001; US-14-001; EP-14-A; API-14-001, API-14-003 | TK-SEC-14-001, TK-DB-14-002, TK-INT-00-101 | M | 12 |
| TK-BE-14-002 | PD3 | FR-14-002 Khai báo nền tảng quốc gia và gắn kết nối PH-05 | FR-14-002; US-14-002; EP-14-A; API-14-002, API-14-003, API-14-004; EVT-14-01 | TK-SEC-14-001, TK-DB-14-002, TK-DB-14-003, TK-SPEC-05-002, TK-INT-00-101 | L | 12 |
| TK-BE-14-003 | PD3 | FR-14-003 Bật, tạm ngừng, tiếp tục và ngừng dùng nền tảng | FR-14-003; US-14-003; EP-14-A; API-14-005, API-14-006, API-14-007, API-14-008, API-14-009, API-14-093; EVT-14-01 | TK-SEC-14-001, TK-DB-14-002, TK-DB-14-003 | L | 12 |
| TK-BE-14-004 | PD3 | FR-14-004 Liệt kê và tìm dịch vụ quốc gia | FR-14-004; US-14-004; EP-14-A; API-14-010 | TK-SEC-14-001, TK-DB-14-002 | S | 12 |
| TK-BE-14-005 | PD3 | FR-14-005 Khai báo và sửa dịch vụ quốc gia | FR-14-005; US-14-005; EP-14-A; API-14-011, API-14-013, API-14-093, API-14-094; EVT-14-02 | TK-DB-14-005, TK-BE-14-007 | L | 13 |
| TK-BE-14-006 | PD3 | FR-14-006 Xem chi tiết dịch vụ, hợp đồng và nhãn đối chiếu | FR-14-006; US-14-006; EP-14-A; API-14-012 | TK-SEC-14-001, TK-DB-14-002 | S | 12 |
| TK-BE-14-007 | PD3 | FR-14-007 Đối chiếu danh mục dịch vụ với danh mục hiện hành của NDXP | FR-14-007; US-14-007; EP-14-A; API-14-014, API-14-015, API-14-016, API-14-017; EVT-14-02 | TK-SEC-14-001, TK-DB-14-002, TK-DB-14-003, TK-INT-00-101 | L | 12 |
| TK-BE-14-008 | PD3 | FR-14-008 Nạp đặc tả dịch vụ có phiên bản và phát hiện lệch | FR-14-008; US-14-008; EP-14-A; API-14-018, API-14-019, API-14-020; EVT-14-02 | TK-SEC-14-001, TK-DB-14-003, TK-DB-14-009 | L | 13 |
| TK-BE-14-009 | PD3 | FR-14-009 Cung cấp lại dịch vụ quốc gia cho HTTT của tỉnh | FR-14-009; US-14-009; EP-14-A; API-14-021, API-14-022, API-14-023; EVT-14-14 | TK-SEC-14-001, TK-DB-14-002 | M | 12 |
| TK-BE-14-010 | PD3 | FR-14-010 Gọi dịch vụ quốc gia qua điểm gọi chung · phần 1 luồng chính | FR-14-010; US-14-010; EP-14-B; API-14-075, API-14-091; EVT-14-11, EVT-14-07, EVT-14-06 | TK-DB-14-008, TK-BE-14-009 | L | 13 |
| TK-BE-14-010-2 | PD3 | FR-14-010 Gọi dịch vụ quốc gia qua điểm gọi chung · phần 2 nhánh và ngoại lệ | FR-14-010; US-14-010; EP-14-B; API-14-075, API-14-091; EVT-14-11, EVT-14-07, EVT-14-06 | TK-BE-14-010 | M | 14 |
| TK-BE-14-011 | PD3 | FR-14-011 Kiểm tra mục đích khai thác và ủy quyền theo mục đích | FR-14-011; US-14-011; EP-14-B; API-14-075; EVT-14-11, EVT-14-16 | TK-BE-14-016, TK-BE-14-040, TK-SPEC-09-002 | L | 15 |
| TK-BE-14-012 | PD3 | FR-14-012 Định tuyến tới nền tảng và dịch vụ đích | FR-14-012; US-14-012; EP-14-B; API-14-028, API-14-091; EVT-14-03, EVT-14-11 | TK-DB-14-003, TK-BE-14-010, TK-INT-00-101 | L | 14 |
| TK-BE-14-013 | PD3 | FR-14-013 Quản lý bảng định tuyến | FR-14-013; US-14-013; EP-14-B; API-14-024, API-14-025, API-14-026, API-14-027, API-14-028, API-14-093; EVT-14-03 | TK-SEC-14-001, TK-DB-14-003 | L | 12 |
| TK-BE-14-014 | PD3 | FR-14-014 Chuyển đổi bản tin theo hợp đồng dịch vụ | FR-14-014; US-14-014; EP-14-B; API-14-075 | TK-BE-14-010, TK-INT-00-106 | M | 14 |
| TK-BE-14-015 | PD3 | FR-14-015 Phân loại và chuẩn hóa lỗi từ quốc gia | FR-14-015; US-14-015; EP-14-B; EVT-14-11 | TK-BE-14-010, TK-INT-00-106 | M | 14 |
| TK-BE-14-016 | PD3 | FR-14-016 Gọi bất đồng bộ qua hàng chờ | FR-14-016; US-14-016; EP-14-B; API-14-076, API-14-077, API-14-078; EVT-14-11, EVT-14-10 | TK-DB-14-006, TK-BE-14-010 | L | 14 |
| TK-BE-14-017 | PD3 | FR-14-017 Bộ điều hợp tư pháp: lý lịch tư pháp | FR-14-017; US-14-017; EP-14-C; API-14-075; EVT-14-11 | TK-BE-14-011 | L | 16 |
| TK-BE-14-018 | PD3 | FR-14-018 Bộ điều hợp tư pháp: hộ tịch | FR-14-018; US-14-018; EP-14-C; API-14-075, API-14-076; EVT-14-11 | TK-SEC-14-001, TK-DB-14-002, TK-INT-00-101 | L | 12 |
| TK-BE-14-019 | PD3 | FR-14-019 Bộ điều hợp bảo hiểm xã hội | FR-14-019; US-14-019; EP-14-C; API-14-075; EVT-14-11, EVT-14-16 | TK-SEC-14-001, TK-DB-14-002, TK-INT-00-101 | L | 12 |
| TK-BE-14-020 | PD3 | FR-14-020 Bộ điều hợp hồ sơ thủ tục cấp mã số ĐVQHNS | FR-14-020; US-14-020; EP-14-C; API-14-075; EVT-14-11 | TK-SEC-14-001, TK-DB-14-002, TK-INT-00-101 | L | 12 |
| TK-BE-14-021 | PD3 | FR-14-021 Bộ điều hợp đăng ký doanh nghiệp | FR-14-021; US-14-021; EP-14-C; API-14-075; EVT-14-11 | TK-SEC-14-001, TK-DB-14-005, TK-DB-14-008, TK-INT-00-101 | L | 13 |
| TK-BE-14-022 | PD3 | FR-14-022 Bộ điều hợp văn bản quy phạm pháp luật | FR-14-022; US-14-022; EP-14-C; API-14-075; EVT-14-11 | TK-SEC-14-001, TK-DB-14-002, TK-INT-00-101 | L | 12 |
| TK-BE-14-023 | PD3 | FR-14-023 Cổng tiếp hợp danh mục dùng chung quốc gia cho PH-07 | FR-14-023; US-14-023; EP-14-C; API-14-079, API-14-080, API-14-081, API-14-082, API-14-083; EVT-14-11 | TK-SEC-14-001, TK-DB-14-002, TK-SPEC-07-002, TK-INT-00-101 | L | 12 |
| TK-BE-14-024 | PD3 | FR-14-024 Lấy và làm mới token OAuth 2.1 của nền tảng | FR-14-024; US-14-024; EP-14-D; API-14-040; EVT-14-15 | TK-SEC-14-001, TK-DB-14-004 | L | 13 |
| TK-BE-14-025 | PD3 | FR-14-025 Xoay vòng và cấp lại thông tin xác thực | FR-14-025; US-14-025; EP-14-D; API-14-039, API-14-040; EVT-14-01 | TK-SEC-14-001, TK-DB-14-004, TK-SPEC-05-002 | L | 13 |
| TK-BE-14-026 | PD3 | FR-14-026 Ký số bản tin gửi đi | FR-14-026; US-14-026; EP-14-D; EVT-14-04, EVT-14-11 | TK-BE-14-010, TK-BE-14-041 | L | 16 |
| TK-BE-14-027 | PD3 | FR-14-027 Xác minh chữ ký phản hồi | FR-14-027; US-14-027; EP-14-D; EVT-14-06 | TK-BE-14-010, TK-BE-14-040 | L | 15 |
| TK-BE-14-028 | PD3 | FR-14-028 Nạp và kích hoạt chứng thư số · phần 1 luồng chính | FR-14-028; US-14-028; EP-14-D; API-14-030, API-14-032, API-14-033, API-14-093; EVT-14-04 | TK-SEC-14-001, TK-DB-14-003, TK-DB-14-004 | L | 13 |
| TK-BE-14-028-2 | PD3 | FR-14-028 Nạp và kích hoạt chứng thư số · phần 2 nhánh và ngoại lệ | FR-14-028; US-14-028; EP-14-D; API-14-030, API-14-032, API-14-033, API-14-093; EVT-14-04 | TK-BE-14-028 | M | 14 |
| TK-BE-14-029 | PD3 | FR-14-029 Theo dõi hạn chứng thư, cảnh báo và chuyển tiếp | FR-14-029; US-14-029; EP-14-D; API-14-029, API-14-031, API-14-092, API-14-034; EVT-14-05, EVT-14-04 | TK-SEC-14-001, TK-DB-14-004, TK-DB-14-012 | L | 13 |
| TK-BE-14-030 | PD3 | FR-14-030 Cập nhật chuỗi tin cậy và danh sách thu hồi | FR-14-030; US-14-030; EP-14-D; API-14-035, API-14-036, API-14-093; EVT-14-04 | TK-SEC-14-001, TK-DB-14-003, TK-DB-14-004 | L | 13 |
| TK-BE-14-031 | PD3 | FR-14-031 Xử lý sự cố chữ ký như sự cố an ninh | FR-14-031; US-14-031; EP-14-D; API-14-037, API-14-038; EVT-14-06, EVT-14-01 | TK-BE-14-027 | M | 16 |
| TK-BE-14-032 | PD3 | FR-14-032 Khai báo hạn mức do trung ương áp | FR-14-032; US-14-032; EP-14-E; API-14-041, API-14-042, API-14-093, API-14-094; EVT-14-08 | TK-SEC-14-001, TK-DB-14-003, TK-DB-14-005 | L | 13 |
| TK-BE-14-033 | PD3 | FR-14-033 Đếm hạn mức, kiểm tra trước mỗi lượt gọi và cảnh báo ngưỡng | FR-14-033; US-14-033; EP-14-E; API-14-041, API-14-043, API-14-091; EVT-14-07 | TK-DB-14-005, TK-BE-14-010 | M | 14 |
| TK-BE-14-034 | PD3 | FR-14-034 Phân bổ hạn mức theo HTTT và ưu tiên dịch vụ thiết yếu | FR-14-034; US-14-034; EP-14-E; API-14-044, API-14-045; EVT-14-08 | TK-BE-14-032, TK-BE-14-010 | L | 14 |
| TK-BE-14-035 | PD3 | FR-14-035 Đệm phản hồi theo loại dữ liệu | FR-14-035; US-14-035; EP-14-E; API-14-046 | TK-DB-14-005, TK-BE-14-010 | M | 14 |
| TK-BE-14-036 | PD3 | FR-14-036 Vô hiệu đệm | FR-14-036; US-14-036; EP-14-E; API-14-047; EVT-14-09 | TK-BE-14-008, TK-BE-14-005 | M | 14 |
| TK-BE-14-037 | PD3 | FR-14-037 Dùng dữ liệu đệm quá hạn có cờ | FR-14-037; US-14-037; EP-14-E; API-14-075; EVT-14-11 | TK-DB-14-005, TK-BE-14-010 | M | 14 |
| TK-BE-14-038 | PD3 | FR-14-038 Ngắt mạch và thử lại | FR-14-038; US-14-038; EP-14-E; API-14-086; EVT-14-10 | TK-SEC-14-001, TK-DB-14-006 | M | 13 |
| TK-BE-14-039 | PD3 | FR-14-039 Đăng ký điểm cuối chiều vào và nguồn được phép | FR-14-039; US-14-039; EP-14-F; API-14-048, API-14-049, API-14-050, API-14-051, API-14-052, API-14-090, API-14-093, API-14-094; EVT-14-13 | TK-SEC-14-001, TK-DB-14-003, TK-DB-14-006 | L | 13 |
| TK-BE-14-040 | PD3 | FR-14-040 Tiếp nhận yêu cầu từ nền tảng quốc gia · phần 1 luồng chính | FR-14-040; US-14-040; EP-14-F; API-14-084; EVT-14-11, EVT-14-06 | TK-DB-14-006, TK-BE-14-030, TK-INT-00-101 | L | 14 |
| TK-BE-14-040-2 | PD3 | FR-14-040 Tiếp nhận yêu cầu từ nền tảng quốc gia · phần 2 nhánh và ngoại lệ | FR-14-040; US-14-040; EP-14-F; API-14-084; EVT-14-11, EVT-14-06 | TK-BE-14-040 | M | 15 |
| TK-BE-14-041 | PD3 | FR-14-041 Chuyển cho luồng PH-04 và trả phản hồi có ký | FR-14-041; US-14-041; EP-14-F; API-14-084; EVT-14-11 | TK-BE-14-040 | L | 15 |
| TK-BE-14-042 | PD4 | FR-14-042 Tiếp nhận thông báo thay đổi từ quốc gia | FR-14-042; US-14-042; EP-14-F; API-14-085; EVT-14-17, EVT-14-09 | TK-SEC-14-001, TK-DB-14-001 | M | 11 |
| TK-BE-14-043 | PD3 | FR-14-043 Đồng bộ danh mục dịch vụ lên Bộ | FR-14-043; US-14-043; EP-14-G; API-14-053, API-14-054, API-14-055; EVT-14-12 | TK-SEC-14-001, TK-DB-14-003, TK-DB-14-007, TK-DB-14-012 | L | 13 |
| TK-BE-14-044 | PD5 | FR-14-044 Cầu nối đồng bộ dữ liệu chủ hai chiều | FR-14-044; US-14-044; EP-14-G; API-14-056; EVT-14-12 | TK-DB-14-007, TK-BE-14-042, TK-SPEC-09-002 | L | 13 |
| TK-BE-14-045 | PD5 | FR-14-045 Công bố dữ liệu mở lên NDOP | FR-14-045; US-14-045; EP-14-G; API-14-087, API-14-088, API-14-093, API-14-094; EVT-14-12 | TK-SEC-14-001, TK-DB-14-003, TK-DB-14-007, TK-INT-00-101 | L | 13 |
| TK-BE-14-046 | PD3 | FR-14-046 Theo dõi trạng thái đồng bộ, xử lý lỗi và lệch | FR-14-046; US-14-046; EP-14-G; API-14-053, API-14-055, API-14-057; EVT-14-12 | TK-SEC-14-001, TK-DB-14-007 | M | 13 |
| TK-BE-14-047 | PD3 | FR-14-047 Kiểm tra kết nối chủ động | FR-14-047; US-14-047; EP-14-H; API-14-058, API-14-059; EVT-14-15 | TK-SEC-14-001, TK-DB-14-003, TK-DB-14-009, TK-DB-14-012, TK-SPEC-05-002 | L | 13 |
| TK-BE-14-048 | PD3 | FR-14-048 Tổng quan kết nối quốc gia | FR-14-048; US-14-048; EP-14-H; API-14-060 | TK-SEC-14-001, TK-DB-14-009 | S | 13 |
| TK-BE-14-049 | PD3 | FR-14-049 Tra cứu và đối soát giao dịch | FR-14-049; US-14-049; EP-14-H; API-14-061, API-14-062 | TK-SEC-14-001, TK-DB-14-008 | M | 12 |
| TK-BE-14-050 | PD3 | FR-14-050 Xem nội dung bản tin đầy đủ có lý do | FR-14-050; US-14-050; EP-14-H; API-14-063; EVT-14-16 | TK-SEC-14-001, TK-DB-14-008 | L | 12 |
| TK-BE-14-051 | PD4 | FR-14-051 Xuất bằng chứng giao dịch | FR-14-051; US-14-051; EP-14-H; API-14-064 | TK-SEC-14-001, TK-DB-14-008 | M | 12 |
| TK-BE-14-052 | PD3 | FR-14-052 Nhật ký khai thác theo HTTT và báo cáo sử dụng | FR-14-052; US-14-052; EP-14-H; API-14-065, API-14-066 | TK-SEC-14-001, TK-DB-14-008 | M | 12 |
| TK-BE-14-053 | PD4 | FR-14-053 Cảnh báo bất thường khai thác | FR-14-053; US-14-053; EP-14-H; API-14-067, API-14-068; EVT-14-16 | TK-SEC-14-001, TK-DB-14-008, TK-DB-14-010, TK-DB-14-012 | M | 12 |
| TK-BE-14-054 | PD3 | FR-14-054 Tham số phân hệ theo tenant | FR-14-054; US-14-054; EP-14-I; API-14-070, API-14-071 | TK-SEC-14-001, TK-DB-14-003, TK-SPEC-05-002 | S | 12 |
| TK-BE-14-055 | PD3 | FR-14-055 Chạy song song với kết nối NGSP cũ và đối chiếu | FR-14-055; US-14-055; EP-14-I; API-14-072, API-14-073, API-14-089; EVT-14-12 | TK-SEC-14-001, TK-DB-14-011 | L | 13 |
| TK-BE-14-056 | PD3 | FR-14-056 Nhập cấu hình dịch vụ từ hệ cũ | FR-14-056; US-14-056; EP-14-I; API-14-074; EVT-14-02 | TK-SEC-14-001, TK-DB-14-011, TK-SPEC-05-002 | M | 13 |
| TK-BE-14-057 | PD5 | FR-14-057 Báo cáo hạn mức và hiệu quả đệm | FR-14-057; US-14-057; EP-14-I; API-14-069 | TK-SEC-14-001, TK-DB-14-005, TK-DB-14-008 | S | 13 |

: Task lane BE của PH-14

### 15.5. Giao diện màn hình (FE)

Lane FE có 18 task ở PD3; cổng kiểm chính CI-4, CI-6, CI-9. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-FE-14-00 | PD3 | Khung tính năng PH-14 trên dh-console | D03-06-PH14 (danh sách màn); D03-06-00 §2.3 | TK-SPEC-14-002, TK-FE-00-001, TK-FE-00-002, TK-FE-00-003, TK-FE-00-004, TK-FE-00-005, TK-FE-00-011, TK-FE-00-020, TK-FE-00-021, TK-FE-00-022, TK-FE-00-023, TK-FE-00-024, TK-FE-00-030, TK-FE-00-031, TK-FE-00-032, TK-FE-00-033, TK-FE-00-034, TK-FE-00-040, TK-FE-00-043, TK-FE-00-050, TK-FE-00-051, TK-FE-00-052, TK-FE-00-053, TK-FE-00-054, TK-FE-00-060, TK-FE-00-061, TK-FE-00-062, TK-FE-00-070, TK-FE-00-071, TK-FE-00-072, TK-FE-00-080, TK-FE-00-081, TK-FE-00-082, TK-FE-00-090 | S | 18 |
| TK-FE-14-01 | PD3 | UI-14-01 Tổng quan kết nối quốc gia | UI-14-01; FR-14-033, FR-14-038, FR-14-047, FR-14-048 | TK-FE-14-00, TK-SPEC-14-005, TK-DS-00-406 | S | 19 |
| TK-FE-14-02 | PD3 | UI-14-02 Danh sách nền tảng quốc gia | UI-14-02; FR-14-001, FR-14-003, FR-14-047 | TK-FE-14-00, TK-SPEC-14-005 | S | 19 |
| TK-FE-14-03 | PD3 | UI-14-03 Khai báo, chi tiết nền tảng | UI-14-03; FR-14-002, FR-14-003, FR-14-024, FR-14-025, FR-14-047 | TK-FE-14-00, TK-SPEC-14-005 | S | 19 |
| TK-FE-14-04 | PD3 | UI-14-04 Danh mục dịch vụ quốc gia | UI-14-04; FR-14-004, FR-14-005, FR-14-017, FR-14-018, FR-14-019, FR-14-020, FR-14-021, FR-14-022, FR-14-023 | TK-FE-14-00, TK-SPEC-14-005 | S | 19 |
| TK-FE-14-05 | PD3 | UI-14-05 Chi tiết dịch vụ quốc gia | UI-14-05; FR-14-005, FR-14-006, FR-14-008, FR-14-009, FR-14-014, FR-14-017, FR-14-018, FR-14-019, FR-14-020, FR-14-021… | TK-FE-14-00, TK-SPEC-14-005, TK-DS-00-368 | S | 19 |
| TK-FE-14-06 | PD3 | UI-14-06 Đối chiếu danh mục dịch vụ | UI-14-06; FR-14-007 | TK-FE-14-00, TK-SPEC-14-005 | S | 19 |
| TK-FE-14-07 | PD3 | UI-14-07 Bảng định tuyến | UI-14-07; FR-14-012, FR-14-013 | TK-FE-14-00, TK-SPEC-14-005, TK-DS-00-203, TK-DS-00-239 | S | 19 |
| TK-FE-14-08 | PD3 | UI-14-08 Chứng thư số và chuỗi tin cậy | UI-14-08; FR-14-026, FR-14-027, FR-14-028, FR-14-029, FR-14-030 | TK-FE-14-00, TK-SPEC-14-005 | S | 19 |
| TK-FE-14-09 | PD3 | UI-14-09 Hạn mức và đệm | UI-14-09; FR-14-032, FR-14-033, FR-14-034, FR-14-035, FR-14-036, FR-14-037 | TK-FE-14-00, TK-SPEC-14-005, TK-DS-00-406, TK-DS-00-363, TK-DS-00-369 | S | 19 |
| TK-FE-14-10 | PD3 | UI-14-10 Điểm cuối chiều vào | UI-14-10; FR-14-039, FR-14-040, FR-14-041, FR-14-042 | TK-FE-14-00, TK-SPEC-14-005, TK-DS-00-363 | S | 19 |
| TK-FE-14-11 | PD3 | UI-14-11 Đồng bộ | UI-14-11; FR-14-023, FR-14-043, FR-14-044, FR-14-045, FR-14-046 | TK-FE-14-00, TK-SPEC-14-005, TK-DS-00-359 | S | 19 |
| TK-FE-14-12 | PD3 | UI-14-12 Giao dịch và đối soát (siêu chi tiết) | UI-14-12; FR-14-010, FR-14-015, FR-14-016, FR-14-049, FR-14-050, FR-14-051 | TK-FE-14-00, TK-SPEC-14-005, TK-DS-00-359, TK-DS-00-203, TK-DS-00-360 | M | 19 |
| TK-FE-14-13 | PD3 | UI-14-13 Nhật ký khai thác và báo cáo | UI-14-13; FR-14-011, FR-14-019, FR-14-052, FR-14-053, FR-14-057 | TK-FE-14-00, TK-SPEC-14-005, TK-DS-00-372 | S | 19 |
| TK-FE-14-14 | PD3 | UI-14-14 Sự cố chữ ký | UI-14-14; FR-14-027, FR-14-031 | TK-FE-14-00, TK-SPEC-14-005 | S | 19 |
| TK-FE-14-15 | PD3 | UI-14-15 Cắt chuyển từ hệ cũ | UI-14-15; FR-14-055, FR-14-056 | TK-FE-14-00, TK-SPEC-14-005 | S | 19 |
| TK-FE-14-16 | PD3 | UI-14-16 Cài đặt phân hệ | UI-14-16; FR-14-054 | TK-FE-14-00, TK-SPEC-14-005, TK-DS-00-368 | S | 19 |
| TK-FE-14-17 | PD3 | UI-14-17 Duyệt yêu cầu của phân hệ | UI-14-17; FR-14-003, FR-14-013, FR-14-028, FR-14-032, FR-14-054 | TK-FE-14-00, TK-SPEC-14-005, TK-DS-00-372, TK-DS-00-368 | S | 19 |

: Task lane FE của PH-14

### 15.6. Tích hợp giữa phân hệ và hệ ngoài (INT)

Lane INT có 4 task ở PD3, PD4, PD5; cổng kiểm chính CI-3, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-INT-14-001 | PD3 | Tích hợp PH-14 với PH-05: FR-14-002, FR-14-025, FR-14-047, FR-14-054… | FR-14-002; FR-14-025; FR-14-047; FR-14-054; FR-14-056; tham chiếu FR-05-004, FR-05-005, FR-05-012, FR-05-018, FR-05-019, FR-05-020, FR-05-061 | TK-BE-14-002, TK-BE-05-004, TK-BE-14-025, TK-BE-05-012, TK-BE-05-005, TK-BE-14-047, TK-BE-05-019, TK-BE-05-020, TK-BE-14-054, TK-BE-05-061, TK-BE-14-056, TK-BE-05-018 | M | 14 |
| TK-INT-14-002 | PD3 | Tích hợp PH-14 với PH-07: FR-14-023 | FR-14-023; tham chiếu FR-07-035, FR-07-036, FR-07-037, FR-07-038, FR-07-039 | TK-BE-14-023, TK-BE-07-036, TK-BE-07-035, TK-BE-07-039, TK-BE-07-037, TK-BE-07-038 | M | 14 |
| TK-INT-14-003 | PD4 | Tích hợp PH-14 với PH-09: FR-14-011 | FR-14-011; tham chiếu API-09-227, FR-09-027 | TK-BE-14-011, TK-BE-09-027, TK-BE-09-019 | M | 16 |
| TK-INT-14-004 | PD5 | Tích hợp PH-14 với PH-09: FR-14-044 | FR-14-044; tham chiếu API-09-231, FR-09-027 | TK-BE-14-044, TK-BE-09-027, TK-BE-09-007, TK-BE-09-028 | M | 14 |

: Task lane INT của PH-14

### 15.7. Kiểm thử và đánh giá (QA)

Lane QA có 46 task ở PD3, PD4, PD5; cổng kiểm chính CI-9, RG-2, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-QA-14-01 | PD3 | TS-14-01 Nền tảng quốc gia: khai báo, liệt kê, chi tiết | TS-14-01; TC-14-001…004; FR-14-001, FR-14-002, FR-14-024; UI-14-02, UI-14-03 | TK-QA-00-101, TK-QA-00-102, TK-BE-14-001, TK-BE-14-002, TK-BE-14-024, TK-FE-14-02, TK-FE-14-03 | M | 20 |
| TK-QA-14-02 | PD3 | TS-14-02 Bật nền tảng và duyệt bốn mắt | TS-14-02; TC-14-005…007; FR-14-003, FR-14-047; UI-14-03, UI-14-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-14-003, TK-BE-14-047, TK-FE-14-03, TK-FE-14-17 | M | 20 |
| TK-QA-14-03 | PD3 | TS-14-03 Tạm ngừng, tiếp tục, ngừng dùng nền tảng | TS-14-03; TC-14-008…010; FR-14-003, FR-14-017; UI-14-02, UI-14-03 | TK-QA-00-101, TK-QA-00-102, TK-BE-14-003, TK-BE-14-017, TK-FE-14-02, TK-FE-14-03 | M | 20 |
| TK-QA-14-04 | PD3 | TS-14-04 Dịch vụ quốc gia: danh sách, khai báo, chi tiết | TS-14-04; TC-14-011…014; FR-14-004, FR-14-005, FR-14-006; UI-14-04, UI-14-05 | TK-QA-00-101, TK-QA-00-102, TK-BE-14-004, TK-BE-14-005, TK-BE-14-006, TK-FE-14-04, TK-FE-14-05 | M | 20 |
| TK-QA-14-05 | PD3 | TS-14-05 Đặc tả có phiên bản và phát hiện lệch | TS-14-05; TC-14-015…016; FR-14-008, FR-14-026; UI-14-05 | TK-QA-00-101, TK-QA-00-102, TK-BE-14-008, TK-BE-14-026, TK-FE-14-05 | M | 20 |
| TK-QA-14-06 | PD3 | TS-14-06 Đối chiếu danh mục dịch vụ với NDXP | TS-14-06; TC-14-017…018; FR-14-007; UI-14-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-14-007, TK-FE-14-06 | M | 20 |
| TK-QA-14-07 | PD3 | TS-14-07 Cung cấp lại dịch vụ quốc gia cho HTTT | TS-14-07; TC-14-019…020; FR-14-009; UI-14-05 | TK-QA-00-101, TK-QA-00-102, TK-BE-14-009, TK-FE-14-05 | M | 20 |
| TK-QA-14-08 | PD3 | TS-14-08 Bảng định tuyến | TS-14-08; TC-14-021…099; FR-14-012, FR-14-013; UI-14-07, UI-14-12, UI-14-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-14-012, TK-BE-14-013, TK-FE-14-07, TK-FE-14-12, TK-FE-14-17 | M | 20 |
| TK-QA-14-09 | PD3 | TS-14-09 Gọi dịch vụ quốc gia qua điểm gọi chung | TS-14-09; TC-14-023…104; FR-14-009, FR-14-010, FR-14-012, FR-14-013, FR-14-014, FR-14-015, FR-14-017, FR-14-019…; UI-14-12 | TK-QA-00-101, TK-QA-00-102, TK-BE-14-010-2, TK-BE-14-012, TK-BE-14-013, TK-BE-14-014, TK-BE-14-015, TK-BE-14-017, TK-BE-14-019, TK-BE-14-020, TK-BE-14-021, TK-BE-14-022, TK-BE-14-026, TK-BE-14-027, TK-BE-14-038, TK-FE-14-12 | M | 20 |
| TK-QA-14-10 | PD3 | TS-14-10 Mục đích khai thác và ủy quyền theo mục đích | TS-14-10; TC-14-028…158; FR-14-011, FR-14-024, FR-14-052; UI-14-13 | TK-QA-00-101, TK-QA-00-102, TK-BE-14-011, TK-BE-14-024, TK-BE-14-052, TK-FE-14-13 | M | 20 |
| TK-QA-14-11 | PD3 | TS-14-11 Gọi bất đồng bộ qua hàng chờ | TS-14-11; TC-14-030…031; FR-14-011, FR-14-016; UI-14-12 | TK-QA-00-101, TK-QA-00-102, TK-BE-14-011, TK-FE-14-12 | M | 20 |
| TK-QA-14-12 | PD3 | TS-14-12 Bộ điều hợp tư pháp: lý lịch tư pháp, hộ tịch | TS-14-12; TC-14-032…107; FR-14-017, FR-14-018; UI-14-04, UI-14-05 | TK-QA-00-101, TK-QA-00-102, TK-BE-14-017, TK-BE-14-018, TK-FE-14-04, TK-FE-14-05 | M | 20 |
| TK-QA-14-13 | PD3 | TS-14-13 Bộ điều hợp bảo hiểm xã hội | TS-14-13; TC-14-034…108; FR-14-019; UI-14-05 | TK-QA-00-101, TK-QA-00-102, TK-BE-14-019, TK-FE-14-05 | M | 20 |
| TK-QA-14-14 | PD3 | TS-14-14 Hồ sơ cấp mã ĐVQHNS, đăng ký doanh nghiệp, văn bản quy phạm pháp luật | TS-14-14; TC-14-036…155; FR-14-004, FR-14-020, FR-14-021, FR-14-022; UI-14-04, UI-14-05 | TK-QA-00-101, TK-QA-00-102, TK-BE-14-004, TK-BE-14-020, TK-BE-14-021, TK-BE-14-022, TK-FE-14-04, TK-FE-14-05 | M | 20 |
| TK-QA-14-15 | PD3 | TS-14-15 Cổng tiếp hợp danh mục dùng chung quốc gia cho PH-07 | TS-14-15; TC-14-038…039; FR-14-023; UI-14-04, UI-14-11 | TK-QA-00-101, TK-QA-00-102, TK-BE-14-023, TK-FE-14-04, TK-FE-14-11 | M | 20 |
| TK-QA-14-16 | PD3 | TS-14-16 Token OAuth 2.1, xoay vòng thông tin xác thực | TS-14-16; TC-14-040…113; FR-14-015, FR-14-018, FR-14-024, FR-14-025; UI-14-03, UI-14-15 | TK-QA-00-101, TK-QA-00-102, TK-BE-14-015, TK-BE-14-018, TK-BE-14-024, TK-BE-14-025, TK-FE-14-03, TK-FE-14-15 | M | 20 |
| TK-QA-14-17 | PD3 | TS-14-17 Ký số bản tin và xác minh chữ ký phản hồi | TS-14-17; TC-14-043…116; FR-14-002, FR-14-003, FR-14-010, FR-14-013, FR-14-018, FR-14-026, FR-14-027, FR-14-031; UI-14-08, UI-14-14 | TK-QA-00-101, TK-QA-00-102, TK-BE-14-002, TK-BE-14-003, TK-BE-14-010-2, TK-BE-14-013, TK-BE-14-018, TK-BE-14-026, TK-BE-14-031, TK-FE-14-08, TK-FE-14-14 | M | 20 |
| TK-QA-14-18 | PD3 | TS-14-18 Chứng thư số: nạp và kích hoạt | TS-14-18; TC-14-046…047; FR-14-028; UI-14-08, UI-14-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-14-028-2, TK-FE-14-08, TK-FE-14-17 | M | 20 |
| TK-QA-14-19 | PD3 | TS-14-19 Theo dõi hạn chứng thư, chuỗi tin cậy, danh sách thu hồi | TS-14-19; TC-14-048…118; FR-14-018, FR-14-029, FR-14-030; UI-14-08 | TK-QA-00-101, TK-QA-00-102, TK-BE-14-018, TK-BE-14-029, TK-BE-14-030, TK-FE-14-08 | M | 20 |
| TK-QA-14-20 | PD3 | TS-14-20 Sự cố chữ ký như sự cố an ninh | TS-14-20; TC-14-051…052; FR-14-027, FR-14-031; UI-14-14 | TK-QA-00-101, TK-QA-00-102, TK-BE-14-031, TK-FE-14-14 | M | 20 |
| TK-QA-14-21 | PD3 | TS-14-21 Hạn mức do trung ương áp, đếm và phân bổ | TS-14-21; TC-14-053…121; FR-14-018, FR-14-024, FR-14-032, FR-14-033, FR-14-034; UI-14-01, UI-14-09, UI-14-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-14-018, TK-BE-14-024, TK-BE-14-033, TK-BE-14-034, TK-FE-14-01, TK-FE-14-09, TK-FE-14-17 | M | 20 |
| TK-QA-14-22 | PD3 | TS-14-22 Đệm phản hồi và dữ liệu quá hạn | TS-14-22; TC-14-056…125; FR-14-004, FR-14-005, FR-14-009, FR-14-024, FR-14-035, FR-14-036, FR-14-037; UI-14-05, UI-14-09 | TK-QA-00-101, TK-QA-00-102, TK-BE-14-004, TK-BE-14-024, TK-BE-14-035, TK-BE-14-036, TK-BE-14-037, TK-FE-14-05, TK-FE-14-09 | M | 20 |
| TK-QA-14-23 | PD3 | TS-14-23 Ngắt mạch và thử lại | TS-14-23; TC-14-058…126; FR-14-009, FR-14-038; UI-14-01 | TK-QA-00-101, TK-QA-00-102, TK-BE-14-009, TK-BE-14-038, TK-FE-14-01 | M | 20 |
| TK-QA-14-24 | PD3 | TS-14-24 Chiều vào: đăng ký, tiếp nhận, chuyển luồng PH-04 · phần PD3 | TS-14-24; TC-14-060…127; FR-14-016, FR-14-039, FR-14-040, FR-14-041; UI-14-10, UI-14-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-14-016, TK-BE-14-039, TK-BE-14-040-2, TK-BE-14-041, TK-FE-14-10, TK-FE-14-17 | M | 20 |
| TK-QA-14-24-2 | PD4 | TS-14-24 Chiều vào: đăng ký, tiếp nhận, chuyển luồng PH-04 · phần PD4 | TS-14-24; TC-14-060…127; FR-14-042; UI-14-10, UI-14-17 | TK-BE-14-042, TK-QA-14-24 | M | 21 |
| TK-QA-14-25 | PD4 | TS-14-25 Thông báo thay đổi từ quốc gia | TS-14-25; TC-14-064; FR-14-042; UI-14-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-14-042, TK-FE-14-10 | M | 20 |
| TK-QA-14-26 | PD3 | TS-14-26 Đồng bộ: danh mục dịch vụ, dữ liệu chủ, dữ liệu mở · phần PD3 | TS-14-26; TC-14-065…161; FR-14-043, FR-14-046; UI-14-11 | TK-QA-00-101, TK-QA-00-102, TK-BE-14-043, TK-BE-14-046, TK-FE-14-11 | M | 20 |
| TK-QA-14-26-2 | PD5 | TS-14-26 Đồng bộ: danh mục dịch vụ, dữ liệu chủ, dữ liệu mở · phần PD5 | TS-14-26; TC-14-065…161; FR-14-044, FR-14-045; UI-14-11 | TK-BE-14-044, TK-BE-14-045, TK-QA-14-26 | M | 21 |
| TK-QA-14-27 | PD3 | TS-14-27 Tổng quan và kiểm tra kết nối chủ động | TS-14-27; TC-14-069…130; FR-14-007, FR-14-018, FR-14-047, FR-14-048; UI-14-01, UI-14-02 | TK-QA-00-101, TK-QA-00-102, TK-BE-14-007, TK-BE-14-018, TK-BE-14-047, TK-BE-14-048, TK-FE-14-01, TK-FE-14-02 | M | 20 |
| TK-QA-14-28 | PD3 | TS-14-28 Giao dịch, đối soát, xem nội dung đầy đủ, xuất bằng chứng · phần PD3 | TS-14-28; TC-14-071…156; FR-14-021, FR-14-049, FR-14-050; UI-14-12 | TK-QA-00-101, TK-QA-00-102, TK-BE-14-021, TK-BE-14-049, TK-BE-14-050, TK-FE-14-12 | M | 20 |
| TK-QA-14-28-2 | PD4 | TS-14-28 Giao dịch, đối soát, xem nội dung đầy đủ, xuất bằng chứng · phần PD4 | TS-14-28; TC-14-071…156; FR-14-051; UI-14-12 | TK-BE-14-051, TK-QA-14-28 | M | 21 |
| TK-QA-14-29 | PD3 | TS-14-29 Nhật ký khai thác, cảnh báo bất thường, báo cáo · phần PD3 | TS-14-29; TC-14-074…136; FR-14-005, FR-14-020, FR-14-052; UI-14-13 | TK-QA-00-101, TK-QA-00-102, TK-BE-14-005, TK-BE-14-020, TK-BE-14-052, TK-FE-14-13 | M | 20 |
| TK-QA-14-29-2 | PD4 | TS-14-29 Nhật ký khai thác, cảnh báo bất thường, báo cáo · phần PD4 | TS-14-29; TC-14-074…136; FR-14-053; UI-14-13 | TK-BE-14-053, TK-QA-14-29 | M | 21 |
| TK-QA-14-29-3 | PD5 | TS-14-29 Nhật ký khai thác, cảnh báo bất thường, báo cáo · phần PD5 | TS-14-29; TC-14-074…136; FR-14-057; UI-14-13 | TK-BE-14-057, TK-QA-14-29 | M | 21 |
| TK-QA-14-30 | PD3 | TS-14-30 Tham số phân hệ theo tenant | TS-14-30; TC-14-077…078; FR-14-026, FR-14-054; UI-14-16, UI-14-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-14-026, TK-BE-14-054, TK-FE-14-16, TK-FE-14-17 | M | 20 |
| TK-QA-14-31 | PD3 | TS-14-31 Chuyển đổi từ hệ cũ: nhập cấu hình, chạy song song | TS-14-31; TC-14-079…138; FR-14-015, FR-14-025, FR-14-055, FR-14-056; UI-14-15 | TK-QA-00-101, TK-QA-00-102, TK-BE-14-015, TK-BE-14-025, TK-BE-14-055, TK-BE-14-056, TK-FE-14-15 | M | 20 |
| TK-QA-14-32 | PD3 | TS-14-32 Không lộ bí mật và dữ liệu cá nhân | TS-14-32; TC-14-081…140; FR-14-015, FR-14-021, FR-14-025, FR-14-026, FR-14-028, FR-14-050; UI-14-12 | TK-QA-00-101, TK-QA-00-102, TK-BE-14-015, TK-BE-14-021, TK-BE-14-025, TK-BE-14-026, TK-BE-14-028-2, TK-BE-14-050, TK-FE-14-12 | M | 20 |
| TK-QA-14-33 | PD3 | TS-14-33 Cách ly tenant và RLS | TS-14-33; TC-14-083…142; FR-14-006, FR-14-010, FR-14-014, FR-14-024, FR-14-033, FR-14-039, FR-14-040 | TK-QA-00-101, TK-QA-00-102, TK-BE-14-006, TK-BE-14-010-2, TK-BE-14-014, TK-BE-14-024, TK-BE-14-033, TK-BE-14-039, TK-BE-14-040-2 | M | 16 |
| TK-QA-14-34 | PD3 | TS-14-34 Phân quyền và tách nhiệm | TS-14-34; TC-14-086…087; FR-14-003, FR-14-013, FR-14-028, FR-14-032, FR-14-050; UI-14-02, UI-14-08, UI-14-09, UI-14-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-14-003, TK-BE-14-013, TK-BE-14-028-2, TK-BE-14-032, TK-BE-14-050, TK-FE-14-02, TK-FE-14-08, TK-FE-14-09, TK-FE-14-17 | M | 20 |
| TK-QA-14-35 | PD3 | TS-14-35 Hiệu năng, tải và quy mô | TS-14-35; TC-14-088…147; FR-14-001, FR-14-002, FR-14-003, FR-14-004, FR-14-005, FR-14-006, FR-14-007, FR-14-009… | TK-QA-00-101, TK-QA-00-102, TK-BE-14-001, TK-BE-14-002, TK-BE-14-003, TK-BE-14-004, TK-BE-14-005, TK-BE-14-006, TK-BE-14-012, TK-BE-14-013, TK-BE-14-014, TK-BE-14-017, TK-BE-14-018, TK-BE-14-019, TK-BE-14-025, TK-BE-14-026 | M | 17 |
| TK-QA-14-36 | PD3 | TS-14-36 Chịu lỗi và phục hồi | TS-14-36; TC-14-093…157; FR-14-007, FR-14-008, FR-14-009, FR-14-010, FR-14-011, FR-14-012, FR-14-013, FR-14-016… | TK-QA-00-101, TK-QA-00-102, TK-BE-14-007, TK-BE-14-008, TK-BE-14-010-2, TK-BE-14-012, TK-BE-14-013, TK-BE-14-017, TK-BE-14-018, TK-BE-14-021, TK-BE-14-024, TK-BE-14-026, TK-BE-14-033, TK-BE-14-035, TK-BE-14-038, TK-BE-14-049, TK-BE-14-052 | M | 17 |
| TK-QA-14-37 | PD3 | TS-14-37 Truy cập, giao diện, truy vết, hợp đồng API | TS-14-37; TC-14-096…097; FR-14-020, FR-14-021, FR-14-022, FR-14-023, FR-14-049, FR-14-052; UI-14-01, UI-14-02, UI-14-03, UI-14-04, UI-14-05, UI-14-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-14-020, TK-BE-14-021, TK-BE-14-022, TK-BE-14-023, TK-BE-14-049, TK-BE-14-052, TK-FE-14-01, TK-FE-14-02, TK-FE-14-03, TK-FE-14-04, TK-FE-14-05, TK-FE-14-06, TK-FE-14-07, TK-FE-14-08, TK-FE-14-09, TK-FE-14-10, TK-FE-14-11, TK-FE-14-12, TK-FE-14-13, TK-FE-14-14, TK-FE-14-15, TK-FE-14-16, TK-FE-14-17 | M | 20 |
| TK-QA-14-38 | PD3 | TS-14-38 Kiểm toán và bảo vệ bằng chứng | TS-14-38; TC-14-151…154; FR-14-003, FR-14-011, FR-14-013, FR-14-015, FR-14-020, FR-14-021, FR-14-022, FR-14-024… | TK-QA-00-101, TK-QA-00-102, TK-BE-14-003, TK-BE-14-011, TK-BE-14-013, TK-BE-14-015, TK-BE-14-020, TK-BE-14-021, TK-BE-14-022, TK-BE-14-024, TK-BE-14-028-2, TK-BE-14-031, TK-BE-14-032, TK-BE-14-050, TK-BE-14-052, TK-BE-14-054 | M | 17 |
| TK-QA-14-99 | PD3 | Chuẩn bị UAT và hồi quy PH-14 | D05-02-PH14 (UAT); D05-01 RG-2 | TK-QA-14-01, TK-QA-14-02, TK-QA-14-03, TK-QA-14-04, TK-QA-14-05, TK-QA-14-06, TK-QA-14-07, TK-QA-14-08, TK-QA-14-09, TK-QA-14-10, TK-QA-14-11, TK-QA-14-12, TK-QA-14-13, TK-QA-14-14, TK-QA-14-15, TK-QA-14-16, TK-QA-14-17, TK-QA-14-18, TK-QA-14-19, TK-QA-14-20, TK-QA-14-21, TK-QA-14-22, TK-QA-14-23, TK-QA-14-24, TK-QA-14-26, TK-QA-14-27, TK-QA-14-28, TK-QA-14-29, TK-QA-14-30, TK-QA-14-31, TK-QA-14-32, TK-QA-14-33, TK-QA-14-34, TK-QA-14-35, TK-QA-14-36, TK-QA-14-37, TK-QA-14-38, TK-SEC-14-002 | S | 21 |
| TK-QA-14-98 | PD4 | Chuẩn bị UAT và hồi quy PH-14 (phần PD4) | D05-02-PH14 (UAT); D05-01 RG-2 | TK-QA-14-24-2, TK-QA-14-25, TK-QA-14-28-2, TK-QA-14-29-2, TK-SEC-14-003 | S | 22 |
| TK-QA-14-97 | PD5 | Chuẩn bị UAT và hồi quy PH-14 (phần PD5) | D05-02-PH14 (UAT); D05-01 RG-2 | TK-QA-14-26-2, TK-QA-14-29-3, TK-SEC-14-004 | S | 22 |

: Task lane QA của PH-14

### 15.8. Vận hành, quan sát, tài liệu vận hành (OPS)

Lane OPS có 4 task ở PD3, PD4, PD5; cổng kiểm chính RG-4. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-OPS-14-001 | PD3 | Quan sát PH-14: metric, dashboard, cảnh báo | NFR-14; D03-09 | TK-BE-14-000, TK-OPS-00-101 | S | 10 |
| TK-OPS-14-002 | PD3 | Runbook và tham số vận hành PH-14 | D02-03-PH14 mục 8.2; D03-09 | TK-BE-14-001, TK-BE-14-002, TK-BE-14-003, TK-BE-14-004, TK-BE-14-006, TK-BE-14-010-2, TK-BE-14-012, TK-BE-14-013, TK-BE-14-014, TK-BE-14-015, TK-BE-14-017, TK-BE-14-018, TK-BE-14-019, TK-BE-14-020, TK-BE-14-021, TK-BE-14-022, TK-BE-14-023, TK-BE-14-024, TK-BE-14-025, TK-BE-14-026, TK-BE-14-028-2, TK-BE-14-029, TK-BE-14-031, TK-BE-14-033, TK-BE-14-034, TK-BE-14-035, TK-BE-14-036, TK-BE-14-037, TK-BE-14-038, TK-BE-14-039, TK-BE-14-040-2, TK-BE-14-043, TK-BE-14-046, TK-BE-14-047, TK-BE-14-048, TK-BE-14-049, TK-BE-14-050, TK-BE-14-052, TK-BE-14-054, TK-BE-14-055, TK-BE-14-056, TK-OPS-14-001 | S | 17 |
| TK-OPS-14-003 | PD4 | Runbook và tham số vận hành PH-14 (phần PD4) | D02-03-PH14 mục 8.2; D03-09 | TK-BE-14-042, TK-BE-14-051, TK-BE-14-053, TK-OPS-14-001 | S | 13 |
| TK-OPS-14-004 | PD5 | Runbook và tham số vận hành PH-14 (phần PD5) | D02-03-PH14 mục 8.2; D03-09 | TK-BE-14-044, TK-BE-14-045, TK-BE-14-057, TK-OPS-14-001 | S | 14 |

: Task lane OPS của PH-14

## 16. PH-15 · dh-portal, dh-connect

Phân hệ có 163 task, phase chính PD4; theo lane: SPEC 5, DB 10, SEC 3, BE 64, FE 29, INT 5, QA 44, OPS 3.

### 16.1. Đặc tả máy đọc và hợp đồng (SPEC)

Lane SPEC có 5 task ở PD0, PD3; cổng kiểm chính G1, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SPEC-15-001 | PD0 | Gói đặc tả PH-15: goi.yaml, tóm tắt, AGENTS.md phân hệ | K-GOI-DAC-TA; D02-03-PH15; D03-02-PH15 | TK-SPEC-00-101, TK-SPEC-00-104 | S | 3 |
| TK-SPEC-15-002 | PD0 | Khóa hợp đồng PH-15: OpenAPI và AsyncAPI sạch lint | D03-04-PH15; 03-thiet-ke/api/ph15/ | TK-SPEC-15-001, TK-SPEC-00-105, TK-SPEC-00-102 | M | 4 |
| TK-SPEC-15-003 | PD3 | DDL PH-15 chạy được và changelog Liquibase | D03-03-PH15; 03-thiet-ke/csdl/ph15/ | TK-SPEC-15-001, TK-SPEC-00-102 | S | 4 |
| TK-SPEC-15-004 | PD3 | features.json và Gherkin chạy được PH-15 | D02-05 backlog/gherkin/us-15.feature; D05-02-PH15 | TK-SPEC-15-002, TK-SPEC-15-003 | M | 5 |
| TK-SPEC-15-005 | PD3 | Quyết định sẵn sàng PH-15 (san-sang.md) | Câu hỏi mở các tập PH15; datahub/spec/PH07/san-sang.md (mẫu) | TK-SPEC-15-004 | S | 6 |

: Task lane SPEC của PH-15

### 16.2. Cơ sở dữ liệu và lớp truy cập dữ liệu (DB)

Lane DB có 10 task ở PD4; cổng kiểm chính CI-2, CI-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-DB-15-001 | PD4 | Khung schema PH-15: vai, schema, hàm dùng chung, RLS phiên | D03-03-PH15 chương 1, 4 | TK-BE-15-000 | S | 10 |
| TK-DB-15-002 | PD4 | Bảng catalog_api, catalog_api_version, catalog_spec, sandbox_profile, try_prod_grant | D03-03-PH15 (bảng catalog_api, catalog_api_version, catalog_spec…); tệp 15-0010-catalog.sql; phục vụ FR-15-001… | TK-DB-15-001 | M | 11 |
| TK-DB-15-003 | PD4 | Bảng content_page, content_page_version, content_attachment, content_git_source | D03-03-PH15 (bảng content_page, content_page_version, content_attachment…); tệp 15-0020-content.sql; phục vụ FR-15-014… | TK-DB-15-002 | M | 12 |
| TK-DB-15-004 | PD4 | Bảng dev_account, dev_team, dev_team_member, dev_terms, dev_terms_acceptance | D03-03-PH15 (bảng dev_account, dev_team, dev_team_member…); tệp 15-0030-account.sql; phục vụ FR-15-019… | TK-DB-15-003 | M | 13 |
| TK-DB-15-005 | PD4 | Bảng app, app_member, app_credential, prod_credential_ref | D03-03-PH15 (bảng app, app_member, app_credential…); tệp 15-0040-app.sql; phục vụ FR-15-025… | TK-DB-15-004 | M | 14 |
| TK-DB-15-006 | PD4 | Bảng try_run, try_collection, try_collection_item | D03-03-PH15 (bảng try_run, try_collection, try_collection_item); tệp 15-0050-try.sql; phục vụ FR-15-035… | TK-DB-15-005 | S | 15 |
| TK-DB-15-007 | PD4 | Bảng notification_subscription, inbox_message, support_ticket, support_message, ticket_counter | D03-03-PH15 (bảng notification_subscription, inbox_message, support_ticket…); tệp 15-0060-notify-support.sql; phục vụ FR-15-051… | TK-DB-15-004 | M | 14 |
| TK-DB-15-008 | PD4 | Bảng portal_setting, sync_state, sync_run, content_migration, legacy_mapping | D03-03-PH15 (bảng portal_setting, sync_state, sync_run…); tệp 15-0070-admin-sync.sql; phục vụ FR-15-001… | TK-DB-15-003 | M | 13 |
| TK-DB-15-009 | PD4 | Bảng inbox_event, outbox_event, idempotency_record, shedlock | D03-03-PH15 (bảng inbox_event, outbox_event, idempotency_record…); tệp 15-0080-messaging.sql; phục vụ FR-15-001… | TK-DB-15-001 | M | 11 |
| TK-DB-15-090 | PD4 | Dữ liệu khởi tạo, quyền vai CSDL, kiểm cách ly toàn schema PH-15 | D03-03-PH15 chương 4, 5; 03-thiet-ke/csdl/ph15/test | TK-DB-15-006, TK-DB-15-007, TK-DB-15-008, TK-DB-15-009 | S | 16 |

: Task lane DB của PH-15

### 16.3. Bảo mật và phân quyền (SEC)

Lane SEC có 3 task ở PD4, PD5; cổng kiểm chính CI-2, CI-7, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SEC-15-001 | PD4 | Chính sách quyền PH-15: vai trò Keycloak, Rego PERM-15-* | D02-08 (PH-15); D03-07 | TK-SEC-00-105, TK-SPEC-15-002 | S | 5 |
| TK-SEC-15-002 | PD4 | Kiểm thử bảo mật PH-15 | D05-01; D05-02-PH15 (ca bảo mật); D03-07 | TK-BE-15-002, TK-BE-15-003, TK-BE-15-004, TK-BE-15-005, TK-BE-15-006, TK-BE-15-007, TK-BE-15-008, TK-BE-15-009, TK-BE-15-010, TK-BE-15-011, TK-BE-15-012, TK-BE-15-013, TK-BE-15-014, TK-BE-15-016, TK-BE-15-017, TK-BE-15-019, TK-BE-15-020, TK-BE-15-021, TK-BE-15-022, TK-BE-15-024, TK-BE-15-025, TK-BE-15-026, TK-BE-15-029, TK-BE-15-031, TK-BE-15-032, TK-BE-15-033, TK-BE-15-034, TK-BE-15-035, TK-BE-15-036, TK-BE-15-037, TK-BE-15-038, TK-BE-15-039, TK-BE-15-040, TK-BE-15-043-2, TK-BE-15-044, TK-BE-15-045, TK-BE-15-046, TK-BE-15-047, TK-BE-15-048, TK-BE-15-049, TK-BE-15-050, TK-BE-15-051, TK-BE-15-052, TK-BE-15-054, TK-BE-15-055, TK-BE-15-056, TK-BE-15-057, TK-BE-15-058, TK-BE-15-059, TK-BE-15-060, TK-BE-15-062, TK-FE-15-01, TK-FE-15-02, TK-FE-15-03, TK-FE-15-04, TK-FE-15-05, TK-FE-15-06, TK-FE-15-07, TK-FE-15-08, TK-FE-15-09, TK-FE-15-10, TK-FE-15-11, TK-FE-15-12, TK-FE-15-13, TK-FE-15-14, TK-FE-15-15, TK-FE-15-16, TK-FE-15-17, TK-FE-15-18, TK-FE-15-19, TK-FE-15-20, TK-FE-15-21, TK-FE-15-22, TK-FE-15-23, TK-FE-15-24, TK-FE-15-25, TK-FE-15-26, TK-FE-15-27, TK-FE-15-28 | M | 20 |
| TK-SEC-15-003 | PD5 | Kiểm thử bảo mật PH-15 (phần PD5) | D05-01; D05-02-PH15 (ca bảo mật); D03-07 | TK-BE-15-018, TK-BE-15-041, TK-BE-15-053 | M | 17 |

: Task lane SEC của PH-15

### 16.4. Backend và API (BE)

Lane BE có 64 task ở PD4, PD5; cổng kiểm chính CI-1…CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-BE-15-000 | PD4 | Khung mô-đun PH-15 trong dh-portal, dh-connect | D03-02-PH15; D04-01 §3.2 | TK-BE-00-126, TK-SPEC-15-005, TK-BE-00-001, TK-BE-00-002, TK-BE-00-003, TK-BE-00-004, TK-BE-00-005, TK-BE-00-010, TK-BE-00-011, TK-BE-00-012, TK-BE-00-020, TK-BE-00-021, TK-BE-00-022, TK-BE-00-023, TK-BE-00-024, TK-BE-00-030, TK-BE-00-031, TK-BE-00-032, TK-BE-00-033, TK-BE-00-034, TK-BE-00-040, TK-BE-00-041, TK-BE-00-042, TK-BE-00-043, TK-BE-00-050, TK-BE-00-051, TK-BE-00-052, TK-BE-00-053, TK-BE-00-054, TK-BE-00-060, TK-BE-00-061, TK-BE-00-062, TK-BE-00-070, TK-BE-00-071, TK-BE-00-072, TK-BE-00-080, TK-BE-00-081, TK-BE-00-082, TK-BE-00-090, TK-BE-00-091, TK-BE-00-092, TK-BE-00-093 | S | 9 |
| TK-BE-15-001 | PD4 | FR-15-001 Đồng bộ danh mục dịch vụ từ PH-02 | FR-15-001; US-15-001; EP-15-A; API-15-009; EVT-15-14 | TK-DB-15-009, TK-BE-15-061 | L | 15 |
| TK-BE-15-002 | PD4 | FR-15-002 Áp mức hiển thị theo người xem | FR-15-002; US-15-002; EP-15-A; API-15-003, API-15-004, API-15-005, API-15-007 | TK-BE-15-001 | S | 16 |
| TK-BE-15-003 | PD4 | FR-15-003 Trang chủ cổng | FR-15-003; US-15-003; EP-15-A; API-15-001, API-15-002, API-15-139 | TK-SEC-15-001, TK-DB-15-002 | S | 12 |
| TK-BE-15-004 | PD4 | FR-15-004 Duyệt, lọc, sắp xếp danh mục dịch vụ | FR-15-004; US-15-004; EP-15-A; API-15-005, API-15-006 | TK-SEC-15-001, TK-DB-15-002 | M | 12 |
| TK-BE-15-005 | PD4 | FR-15-005 Tìm kiếm toàn văn tiếng Việt và gợi ý | FR-15-005; US-15-005; EP-15-A; API-15-010, API-15-011, API-15-012 | TK-SEC-15-001, TK-DB-15-002 | S | 12 |
| TK-BE-15-006 | PD4 | FR-15-006 Trang chi tiết dịch vụ, đường dẫn sử dụng và SLA | FR-15-006; US-15-006; EP-15-A; API-15-007, API-15-008 | TK-SEC-15-001, TK-DB-15-002, TK-SPEC-02-002 | M | 12 |
| TK-BE-15-007 | PD4 | FR-15-007 Hiển thị dịch vụ sự kiện | FR-15-007; US-15-007; EP-15-A; API-15-013, API-15-014 | TK-SEC-15-001, TK-DB-15-002, TK-DB-15-009, TK-SPEC-02-002, TK-SPEC-10-002 | S | 12 |
| TK-BE-15-008 | PD4 | FR-15-008 Truy cập ẩn danh cổng công khai | FR-15-008; US-15-008; EP-15-A; API-15-003, API-15-004, API-15-010 | TK-SEC-15-001, TK-DB-15-002 | M | 12 |
| TK-BE-15-009 | PD4 | FR-15-009 Hiển thị tài liệu OpenAPI 3.1 | FR-15-009; US-15-009; EP-15-B; API-15-016, API-15-017 | TK-SEC-15-001, TK-DB-15-002, TK-SPEC-02-002 | M | 12 |
| TK-BE-15-010 | PD4 | FR-15-010 Hiển thị tài liệu AsyncAPI 3.0 | FR-15-010; US-15-010; EP-15-B; API-15-018 | TK-SEC-15-001, TK-DB-15-002, TK-SPEC-02-002 | S | 12 |
| TK-BE-15-011 | PD4 | FR-15-011 Chọn phiên bản, tải đặc tả, so sánh phiên bản | FR-15-011; US-15-011; EP-15-B; API-15-015, API-15-016, API-15-020 | TK-SEC-15-001, TK-DB-15-002, TK-SPEC-02-002 | M | 12 |
| TK-BE-15-012 | PD4 | FR-15-012 Sinh mẫu mã gọi API | FR-15-012; US-15-012; EP-15-B; API-15-019 | TK-SEC-15-001, TK-DB-15-002, TK-SPEC-02-002 | S | 12 |
| TK-BE-15-013 | PD4 | FR-15-013 Changelog, lộ trình ngừng dùng và banner DEPRECATED | FR-15-013; US-15-013; EP-15-B; API-15-021 | TK-SEC-15-001, TK-DB-15-002, TK-SPEC-02-002 | S | 12 |
| TK-BE-15-014 | PD4 | FR-15-014 Soạn trang nội dung Markdown | FR-15-014; US-15-014; EP-15-C; API-15-022, API-15-023, API-15-024, API-15-025, API-15-033, API-15-138 | TK-SEC-15-001, TK-DB-15-003 | M | 13 |
| TK-BE-15-015 | PD4 | FR-15-015 Gửi duyệt, duyệt và đăng trang | FR-15-015; US-15-015; EP-15-C; API-15-026, API-15-027, API-15-028; EVT-15-08 | TK-SEC-15-001, TK-DB-15-003 | L | 13 |
| TK-BE-15-016 | PD4 | FR-15-016 Phiên bản trang, so sánh, khôi phục, gỡ đăng | FR-15-016; US-15-016; EP-15-C; API-15-029, API-15-030, API-15-031, API-15-032, API-15-142; EVT-15-09 | TK-SEC-15-001, TK-DB-15-003 | M | 13 |
| TK-BE-15-017 | PD4 | FR-15-017 Hiển thị trang nội dung | FR-15-017; US-15-017; EP-15-C; API-15-033, API-15-034, API-15-035, API-15-036, API-15-037, API-15-138 | TK-SEC-15-001, TK-DB-15-003, TK-SPEC-18-002 | M | 13 |
| TK-BE-15-018 | PD5 | FR-15-018 Nhập nội dung từ kho Git | FR-15-018; US-15-018; EP-15-C; API-15-038, API-15-039, API-15-040 | TK-SEC-15-001, TK-DB-15-008, TK-DB-15-009 | L | 14 |
| TK-BE-15-019 | PD4 | FR-15-019 Đăng nhập SSO realm tenant | FR-15-019; US-15-019; EP-15-D; API-15-041 | TK-SEC-15-001, TK-DB-15-004 | L | 14 |
| TK-BE-15-020 | PD4 | FR-15-020 Tự đăng ký tài khoản dh-dev | FR-15-020; US-15-020; EP-15-D; API-15-045, API-15-046; EVT-15-06 | TK-SEC-15-001, TK-DB-15-004 | L | 14 |
| TK-BE-15-021 | PD4 | FR-15-021 Hồ sơ cá nhân và phiên đăng nhập | FR-15-021; US-15-021; EP-15-D; API-15-041, API-15-042, API-15-043, API-15-044 | TK-SEC-15-001, TK-DB-15-004 | M | 14 |
| TK-BE-15-022 | PD4 | FR-15-022 Nhóm phát triển | FR-15-022; US-15-022; EP-15-D; API-15-049, API-15-050, API-15-051, API-15-052, API-15-053; EVT-15-13 | TK-SEC-15-001, TK-DB-15-004 | M | 14 |
| TK-BE-15-023 | PD4 | FR-15-023 Chấp nhận điều khoản sử dụng có phiên bản | FR-15-023; US-15-023; EP-15-D; API-15-047, API-15-048 | TK-DB-15-004, TK-BE-15-015 | S | 14 |
| TK-BE-15-024 | PD4 | FR-15-024 Vô hiệu hóa không hoạt động và xóa tài khoản | FR-15-024; US-15-024; EP-15-D; API-15-054; EVT-15-07 | TK-SEC-15-001, TK-DB-15-004, TK-DB-15-009 | L | 14 |
| TK-BE-15-025 | PD4 | FR-15-025 Tạo ứng dụng sandbox | FR-15-025; US-15-025; EP-15-E; API-15-055, API-15-056, API-15-057, API-15-141; EVT-15-01 | TK-DB-15-005, TK-BE-15-023 | L | 15 |
| TK-BE-15-026 | PD4 | FR-15-026 Xem, sửa, lưu trữ, khôi phục ứng dụng | FR-15-026; US-15-026; EP-15-E; API-15-058, API-15-059, API-15-060, API-15-055, API-15-057; EVT-15-02 | TK-SEC-15-001, TK-DB-15-005, TK-DB-15-009 | L | 15 |
| TK-BE-15-027 | PD4 | FR-15-027 Cấp thông tin xác thực client_credentials sandbox | FR-15-027; US-15-027; EP-15-E; API-15-061, API-15-062; EVT-15-03 | TK-SEC-15-001, TK-DB-15-005 | L | 15 |
| TK-BE-15-028 | PD4 | FR-15-028 Cấp API key sandbox | FR-15-028; US-15-028; EP-15-E; API-15-062; EVT-15-03 | TK-BE-15-027 | M | 16 |
| TK-BE-15-029 | PD4 | FR-15-029 Hiển thị bí mật đúng một lần | FR-15-029; US-15-029; EP-15-E; API-15-062 | TK-BE-15-028, TK-BE-15-030 | S | 17 |
| TK-BE-15-030 | PD4 | FR-15-030 Xoay vòng thông tin xác thực | FR-15-030; US-15-030; EP-15-E; API-15-063; EVT-15-04 | TK-SEC-15-001, TK-DB-15-005 | L | 15 |
| TK-BE-15-031 | PD4 | FR-15-031 Thu hồi và hết hạn thông tin xác thực | FR-15-031; US-15-031; EP-15-E; API-15-064; EVT-15-05 | TK-SEC-15-001, TK-DB-15-005, TK-DB-15-009 | M | 15 |
| TK-BE-15-032 | PD4 | FR-15-032 Xem tham chiếu thông tin xác thực production | FR-15-032; US-15-032; EP-15-E; API-15-065 | TK-SEC-15-001, TK-DB-15-005 | S | 15 |
| TK-BE-15-033 | PD4 | FR-15-033 Giao ứng dụng cho thành viên | FR-15-033; US-15-033; EP-15-E; API-15-066, API-15-067, API-15-068; EVT-15-13 | TK-SEC-15-001, TK-DB-15-005 | M | 15 |
| TK-BE-15-034 | PD4 | FR-15-034 Khai báo sandbox của dịch vụ | FR-15-034; US-15-034; EP-15-F; API-15-069, API-15-070 | TK-SEC-15-001, TK-DB-15-002 | M | 12 |
| TK-BE-15-035 | PD4 | FR-15-035 Thử API trên sandbox | FR-15-035; US-15-035; EP-15-F; API-15-072, API-15-073, API-15-082, API-15-071; EVT-15-11 | TK-SEC-15-001, TK-DB-15-006 | L | 16 |
| TK-BE-15-036 | PD4 | FR-15-036 Chế độ sandbox MOCK | FR-15-036; US-15-036; EP-15-F; API-15-072; EVT-15-11 | TK-SEC-15-001, TK-DB-15-006 | S | 16 |
| TK-BE-15-037 | PD4 | FR-15-037 Chế độ sandbox BACKEND | FR-15-037; US-15-037; EP-15-F; API-15-072 | TK-SEC-15-001, TK-DB-15-006 | M | 16 |
| TK-BE-15-038 | PD4 | FR-15-038 Dữ liệu mẫu tổng hợp và chặn dữ liệu cá nhân thật | FR-15-038; US-15-038; EP-15-F; API-15-071 | TK-SEC-15-001, TK-DB-15-006 | S | 16 |
| TK-BE-15-039 | PD4 | FR-15-039 Hạn mức sandbox | FR-15-039; US-15-039; EP-15-F; API-15-074, API-15-082 | TK-SEC-15-001, TK-DB-15-006 | M | 16 |
| TK-BE-15-040 | PD4 | FR-15-040 Lịch sử thử và bộ sưu tập yêu cầu | FR-15-040; US-15-040; EP-15-F; API-15-075, API-15-076, API-15-077, API-15-078, API-15-079, API-15-080 | TK-SEC-15-001, TK-DB-15-006 | S | 16 |
| TK-BE-15-041 | PD5 | FR-15-041 Xuất Postman, Bruno, HTTP | FR-15-041; US-15-041; EP-15-F; API-15-081 | TK-SEC-15-001, TK-DB-15-006 | S | 16 |
| TK-BE-15-042 | PD4 | FR-15-042 Bật, tắt thử production theo dịch vụ | FR-15-042; US-15-042; EP-15-F; API-15-083, API-15-084, API-15-085, API-15-086; EVT-15-10 | TK-SEC-15-001, TK-DB-15-006 | M | 16 |
| TK-BE-15-043 | PD4 | FR-15-043 Thử API trên production · phần 1 luồng chính | FR-15-043; US-15-043; EP-15-F; API-15-072; EVT-15-11 | TK-BE-15-042 | L | 17 |
| TK-BE-15-043-2 | PD4 | FR-15-043 Thử API trên production · phần 2 nhánh và ngoại lệ | FR-15-043; US-15-043; EP-15-F; API-15-072; EVT-15-11 | TK-BE-15-043 | M | 18 |
| TK-BE-15-044 | PD4 | FR-15-044 Gửi đăng ký sử dụng API production | FR-15-044; US-15-044; EP-15-G; API-15-087; EVT-02-09 | TK-SEC-15-001, TK-DB-15-001, TK-SPEC-02-002 | M | 11 |
| TK-BE-15-045 | PD4 | FR-15-045 Theo dõi đăng ký sử dụng | FR-15-045; US-15-045; EP-15-G; API-15-088, API-15-089, API-15-090 | TK-SEC-15-001, TK-DB-15-001, TK-SPEC-02-002 | M | 11 |
| TK-BE-15-046 | PD4 | FR-15-046 Điểm vào kết nạp HTTT (F-01) | FR-15-046; US-15-046; EP-15-G; API-15-091, API-15-092, API-15-093 | TK-SEC-15-001, TK-DB-15-001 | M | 11 |
| TK-BE-15-047 | PD4 | FR-15-047 Điểm vào công bố API (F-02) | FR-15-047; US-15-047; EP-15-G; API-15-094, API-15-095, API-15-096 | TK-SEC-15-001, TK-DB-15-001, TK-SPEC-02-002 | M | 11 |
| TK-BE-15-048 | PD4 | FR-15-048 Bảng điều khiển cá nhân | FR-15-048; US-15-048; EP-15-H; API-15-097 | TK-SEC-15-001, TK-DB-15-005 | S | 15 |
| TK-BE-15-049 | PD4 | FR-15-049 Thống kê lượt gọi và lỗi theo ứng dụng | FR-15-049; US-15-049; EP-15-H; API-15-098 | TK-SEC-15-001, TK-DB-15-006 | S | 16 |
| TK-BE-15-050 | PD4 | FR-15-050 Nhật ký gọi của ứng dụng đã che dữ liệu | FR-15-050; US-15-050; EP-15-H; API-15-099, API-15-100 | TK-SEC-15-001, TK-DB-15-005 | S | 15 |
| TK-BE-15-051 | PD4 | FR-15-051 Đăng ký nhận thông báo thay đổi API | FR-15-051; US-15-051; EP-15-H; API-15-101, API-15-102, API-15-103 | TK-SEC-15-001, TK-DB-15-007, TK-DB-15-009, TK-SPEC-02-002 | S | 15 |
| TK-BE-15-052 | PD4 | FR-15-052 Hộp thông báo | FR-15-052; US-15-052; EP-15-H; API-15-104, API-15-105, API-15-106, API-15-140 | TK-SEC-15-001, TK-DB-15-007, TK-SPEC-02-002 | S | 15 |
| TK-BE-15-053 | PD5 | FR-15-053 Hỏi đáp, báo lỗi tài liệu, đánh giá trang | FR-15-053; US-15-053; EP-15-I; API-15-107, API-15-108, API-15-109; EVT-15-12 | TK-SEC-15-001, TK-DB-15-007 | M | 15 |
| TK-BE-15-054 | PD4 | FR-15-054 Gửi yêu cầu hỗ trợ cho chủ dịch vụ | FR-15-054; US-15-054; EP-15-I; API-15-110, API-15-111, API-15-112, API-15-113; EVT-15-12 | TK-SEC-15-001, TK-DB-15-007 | M | 15 |
| TK-BE-15-055 | PD4 | FR-15-055 Xử lý yêu cầu hỗ trợ | FR-15-055; US-15-055; EP-15-I; API-15-114, API-15-115; EVT-15-12 | TK-SEC-15-001, TK-DB-15-007 | M | 15 |
| TK-BE-15-056 | PD4 | FR-15-056 Cấu hình nhận diện cổng theo tenant | FR-15-056; US-15-056; EP-15-J; API-15-116, API-15-117, API-15-118, API-15-139 | TK-SEC-15-001, TK-DB-15-008 | M | 14 |
| TK-BE-15-057 | PD4 | FR-15-057 Tham số cổng | FR-15-057; US-15-057; EP-15-J; API-15-119, API-15-120 | TK-SEC-15-001, TK-DB-15-008 | M | 14 |
| TK-BE-15-058 | PD4 | FR-15-058 Duyệt tài khoản dh-dev | FR-15-058; US-15-058; EP-15-J; API-15-121, API-15-122, API-15-123; EVT-15-07 | TK-SEC-15-001, TK-DB-15-004 | L | 14 |
| TK-BE-15-059 | PD4 | FR-15-059 Khóa, mở khóa tài khoản và ứng dụng | FR-15-059; US-15-059; EP-15-J; API-15-124, API-15-125, API-15-126, API-15-127; EVT-15-02, EVT-15-07 | TK-SEC-15-001, TK-DB-15-005 | M | 15 |
| TK-BE-15-060 | PD4 | FR-15-060 Nhật ký truy cập, thử và báo cáo sử dụng cổng | FR-15-060; US-15-060; EP-15-J; API-15-128, API-15-129, API-15-130 | TK-SEC-15-001, TK-DB-15-006 | M | 16 |
| TK-BE-15-061 | PD4 | FR-15-061 Đồng bộ lại và đối soát danh mục với PH-02 | FR-15-061; US-15-061; EP-15-J; API-15-131, API-15-132, API-15-133, API-15-134; EVT-15-14 | TK-SEC-15-001, TK-DB-15-008, TK-SPEC-02-002 | M | 14 |
| TK-BE-15-062 | PD4 | FR-15-062 Di trú nội dung portal hệ cũ | FR-15-062; US-15-062; EP-15-J; API-15-135, API-15-136, API-15-137 | TK-SEC-15-001, TK-DB-15-008, TK-SPEC-02-002 | M | 14 |

: Task lane BE của PH-15

### 16.5. Giao diện màn hình (FE)

Lane FE có 29 task ở PD4; cổng kiểm chính CI-4, CI-6, CI-9. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-FE-15-00 | PD4 | Khung tính năng PH-15 trên dh-portal | D03-06-PH15 (danh sách màn); D03-06-00 §2.3 | TK-FE-00-105, TK-SPEC-15-002, TK-FE-00-001, TK-FE-00-002, TK-FE-00-003, TK-FE-00-004, TK-FE-00-005, TK-FE-00-011, TK-FE-00-020, TK-FE-00-021, TK-FE-00-022, TK-FE-00-023, TK-FE-00-024, TK-FE-00-030, TK-FE-00-031, TK-FE-00-032, TK-FE-00-033, TK-FE-00-034, TK-FE-00-040, TK-FE-00-043, TK-FE-00-050, TK-FE-00-051, TK-FE-00-052, TK-FE-00-053, TK-FE-00-054, TK-FE-00-060, TK-FE-00-061, TK-FE-00-062, TK-FE-00-070, TK-FE-00-071, TK-FE-00-072, TK-FE-00-080, TK-FE-00-081, TK-FE-00-082, TK-FE-00-090 | S | 18 |
| TK-FE-15-01 | PD4 | UI-15-01 Trang chủ | UI-15-01; FR-15-002, FR-15-003, FR-15-008 | TK-FE-15-00, TK-SPEC-15-005, TK-DS-00-414, TK-DS-00-203, TK-DS-00-353, TK-DS-00-356 | S | 19 |
| TK-FE-15-02 | PD4 | UI-15-02 Danh mục dịch vụ | UI-15-02; FR-15-001, FR-15-002, FR-15-004, FR-15-007, FR-15-008 | TK-FE-15-00, TK-SPEC-15-005 | S | 19 |
| TK-FE-15-03 | PD4 | UI-15-03 Kết quả tìm kiếm | UI-15-03; FR-15-005 | TK-FE-15-00, TK-SPEC-15-005 | S | 19 |
| TK-FE-15-04 | PD4 | UI-15-04 Chi tiết dịch vụ | UI-15-04; FR-15-002, FR-15-006, FR-15-007, FR-15-008, FR-15-013, FR-15-053 | TK-FE-15-00, TK-SPEC-15-005 | S | 19 |
| TK-FE-15-05 | PD4 | UI-15-05 Tài liệu API | UI-15-05; FR-15-009, FR-15-010, FR-15-011, FR-15-012, FR-15-013 | TK-FE-15-00, TK-SPEC-15-005, TK-DS-00-414, TK-DS-00-369 | S | 19 |
| TK-FE-15-06 | PD4 | UI-15-06 Thử API | UI-15-06; FR-15-035, FR-15-036, FR-15-037, FR-15-038, FR-15-039, FR-15-043 | TK-FE-15-00, TK-SPEC-15-005, TK-DS-00-414, TK-DS-00-364, TK-DS-00-351 | M | 19 |
| TK-FE-15-07 | PD4 | UI-15-07 Hướng dẫn, hỏi đáp, thông báo | UI-15-07; FR-15-017, FR-15-023, FR-15-053 | TK-FE-15-00, TK-SPEC-15-005, TK-DS-00-414 | S | 19 |
| TK-FE-15-08 | PD4 | UI-15-08 Đăng nhập và đăng ký dh-dev | UI-15-08; FR-15-019, FR-15-020 | TK-FE-15-00, TK-SPEC-15-005 | S | 19 |
| TK-FE-15-09 | PD4 | UI-15-09 Hồ sơ, điều khoản, nhóm | UI-15-09; FR-15-021, FR-15-022, FR-15-023, FR-15-024 | TK-FE-15-00, TK-SPEC-15-005 | S | 19 |
| TK-FE-15-10 | PD4 | UI-15-10 Danh sách ứng dụng | UI-15-10; FR-15-025, FR-15-026 | TK-FE-15-00, TK-SPEC-15-005 | S | 19 |
| TK-FE-15-11 | PD4 | UI-15-11 Tạo ứng dụng | UI-15-11; FR-15-025 | TK-FE-15-00, TK-SPEC-15-005 | S | 19 |
| TK-FE-15-12 | PD4 | UI-15-12 Chi tiết ứng dụng | UI-15-12; FR-15-026, FR-15-033, FR-15-049, FR-15-050 | TK-FE-15-00, TK-SPEC-15-005 | S | 19 |
| TK-FE-15-13 | PD4 | UI-15-13 Thông tin xác thực | UI-15-13; FR-15-027, FR-15-028, FR-15-029, FR-15-030, FR-15-031, FR-15-032 | TK-FE-15-00, TK-SPEC-15-005 | S | 19 |
| TK-FE-15-14 | PD4 | UI-15-14 Lịch sử và bộ sưu tập thử | UI-15-14; FR-15-040, FR-15-041 | TK-FE-15-00, TK-SPEC-15-005 | S | 19 |
| TK-FE-15-15 | PD4 | UI-15-15 Đăng ký sử dụng | UI-15-15; FR-15-044, FR-15-045 | TK-FE-15-00, TK-SPEC-15-005 | S | 19 |
| TK-FE-15-16 | PD4 | UI-15-16 Kết nạp HTTT | UI-15-16; FR-15-046 | TK-FE-15-00, TK-SPEC-15-005, TK-DS-00-365, TK-DS-00-375 | S | 19 |
| TK-FE-15-17 | PD4 | UI-15-17 Công bố API | UI-15-17; FR-15-047 | TK-FE-15-00, TK-SPEC-15-005 | S | 19 |
| TK-FE-15-18 | PD4 | UI-15-18 Tổng quan cá nhân | UI-15-18; FR-15-048 | TK-FE-15-00, TK-SPEC-15-005, TK-DS-00-406 | S | 19 |
| TK-FE-15-19 | PD4 | UI-15-19 Hộp thông báo và theo dõi | UI-15-19; FR-15-022, FR-15-051, FR-15-052 | TK-FE-15-00, TK-SPEC-15-005 | S | 19 |
| TK-FE-15-20 | PD4 | UI-15-20 Hỗ trợ và hỏi đáp | UI-15-20; FR-15-053, FR-15-054 | TK-FE-15-00, TK-SPEC-15-005 | S | 19 |
| TK-FE-15-21 | PD4 | UI-15-21 Soạn trang nội dung | UI-15-21; FR-15-014, FR-15-018 | TK-FE-15-00, TK-SPEC-15-005, TK-DS-00-221 | S | 19 |
| TK-FE-15-22 | PD4 | UI-15-22 Duyệt nội dung, quản lý trang | UI-15-22; FR-15-015, FR-15-016 | TK-FE-15-00, TK-SPEC-15-005, TK-DS-00-372, TK-DS-00-369 | S | 19 |
| TK-FE-15-23 | PD4 | UI-15-23 Khai báo sandbox và thử production | UI-15-23; FR-15-034, FR-15-042 | TK-FE-15-00, TK-SPEC-15-005 | S | 19 |
| TK-FE-15-24 | PD4 | UI-15-24 Quản trị tài khoản dh-dev và ứng dụng | UI-15-24; FR-15-024, FR-15-058, FR-15-059 | TK-FE-15-00, TK-SPEC-15-005, TK-DS-00-372 | S | 19 |
| TK-FE-15-25 | PD4 | UI-15-25 Nhận diện và tham số cổng | UI-15-25; FR-15-056, FR-15-057 | TK-FE-15-00, TK-SPEC-15-005, TK-DS-00-364 | S | 19 |
| TK-FE-15-26 | PD4 | UI-15-26 Nhật ký truy cập, thử, báo cáo | UI-15-26; FR-15-060 | TK-FE-15-00, TK-SPEC-15-005 | S | 19 |
| TK-FE-15-27 | PD4 | UI-15-27 Đồng bộ, đối soát, di trú | UI-15-27; FR-15-001, FR-15-018, FR-15-061, FR-15-062 | TK-FE-15-00, TK-SPEC-15-005, TK-DS-00-368, TK-DS-00-375 | S | 19 |
| TK-FE-15-28 | PD4 | UI-15-28 Hộp xử lý hỗ trợ | UI-15-28; FR-15-055 | TK-FE-15-00, TK-SPEC-15-005, TK-DS-00-371 | S | 19 |

: Task lane FE của PH-15

### 16.6. Tích hợp giữa phân hệ và hệ ngoài (INT)

Lane INT có 5 task ở PD4; cổng kiểm chính CI-3, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-INT-15-001 | PD4 | Tích hợp PH-15 với PH-02: FR-15-001, FR-15-002, FR-15-006, FR-15-007… | FR-15-001; FR-15-002; FR-15-006; FR-15-007; FR-15-009; FR-15-010; tham chiếu API-02-006, API-02-081, EVT-02-01, EVT-02-02, EVT-02-03, EVT-02-05, EVT-02-06, EVT-02-08… | TK-BE-02-041, TK-BE-02-059, TK-BE-02-010, TK-BE-02-047, TK-BE-02-027, TK-BE-02-004, TK-BE-02-007, TK-BE-02-040, TK-BE-15-002, TK-BE-15-006, TK-BE-02-005, TK-BE-02-055, TK-BE-15-007, TK-BE-02-009, TK-BE-15-009, TK-BE-02-006, TK-BE-15-010 | M | 18 |
| TK-INT-15-002 | PD4 | Tích hợp PH-15 với PH-02: FR-15-011, FR-15-012, FR-15-013, FR-15-044… | FR-15-011; FR-15-012; FR-15-013; FR-15-044; FR-15-045; FR-15-047; tham chiếu API-02-058, EVT-02-09, EVT-02-10, EVT-02-11, FR-02-005, FR-02-006, FR-02-010, FR-02-011… | TK-BE-15-011, TK-BE-02-006, TK-BE-02-043, TK-BE-15-012, TK-BE-02-005, TK-BE-15-013, TK-BE-02-057, TK-BE-15-044, TK-BE-02-046, TK-BE-15-045, TK-BE-02-051, TK-BE-02-049, TK-BE-02-047, TK-BE-02-050, TK-BE-15-047, TK-BE-02-011 | M | 18 |
| TK-INT-15-003 | PD4 | Tích hợp PH-15 với PH-02: FR-15-051, FR-15-052, FR-15-061, FR-15-062 | FR-15-051; FR-15-052; FR-15-061; FR-15-062; tham chiếu EVT-02-10, EVT-02-11, EVT-02-12, FR-02-057, FR-02-059, FR-02-061 | TK-BE-15-051, TK-BE-02-057, TK-BE-15-052, TK-BE-02-047, TK-BE-15-061, TK-BE-02-059, TK-BE-15-062, TK-BE-02-061 | M | 18 |
| TK-INT-15-004 | PD4 | Tích hợp PH-15 với PH-10: FR-15-007 | FR-15-007; tham chiếu EVT-10-01 | TK-BE-15-007, TK-BE-10-009 | M | 14 |
| TK-INT-15-005 | PD4 | Tích hợp PH-15 với PH-18: FR-15-017 | FR-15-017; tham chiếu EVT-18-16 | TK-BE-15-017, TK-BE-18-046 | M | 14 |

: Task lane INT của PH-15

### 16.7. Kiểm thử và đánh giá (QA)

Lane QA có 44 task ở PD4, PD5; cổng kiểm chính CI-9, RG-2, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-QA-15-01 | PD4 | TS-15-01 Đồng bộ danh mục từ PH-02 | TS-15-01; TC-15-001…006; FR-15-001, FR-15-003, FR-15-004, FR-15-008, FR-15-009; UI-15-01, UI-15-02, UI-15-06, UI-15-27 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-001, TK-BE-15-003, TK-BE-15-004, TK-BE-15-008, TK-BE-15-009, TK-FE-15-01, TK-FE-15-02, TK-FE-15-06, TK-FE-15-27 | M | 20 |
| TK-QA-15-02 | PD4 | TS-15-02 Mức hiển thị theo người xem và truy cập ẩn danh | TS-15-02; TC-15-007…015; FR-15-001, FR-15-002, FR-15-005, FR-15-008, FR-15-017; UI-15-01, UI-15-02, UI-15-04 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-002, TK-BE-15-005, TK-BE-15-008, TK-BE-15-017, TK-FE-15-01, TK-FE-15-02, TK-FE-15-04 | M | 20 |
| TK-QA-15-03 | PD4 | TS-15-03 Trang chủ, duyệt, lọc, dịch vụ sự kiện | TS-15-03; TC-15-016…021; FR-15-003, FR-15-004, FR-15-006, FR-15-007, FR-15-047; UI-15-01, UI-15-02, UI-15-04 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-003, TK-BE-15-004, TK-BE-15-006, TK-BE-15-007, TK-BE-15-047, TK-FE-15-01, TK-FE-15-02, TK-FE-15-04 | M | 20 |
| TK-QA-15-04 | PD4 | TS-15-04 Tìm kiếm toàn văn tiếng Việt và gợi ý | TS-15-04; TC-15-022…189; FR-15-005, FR-15-008; UI-15-03 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-005, TK-BE-15-008, TK-FE-15-03 | M | 20 |
| TK-QA-15-05 | PD4 | TS-15-05 Chi tiết dịch vụ, đường dẫn sử dụng, lộ trình ngừng | TS-15-05; TC-15-027…148; FR-15-006, FR-15-009, FR-15-011, FR-15-013; UI-15-04, UI-15-05, UI-15-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-006, TK-BE-15-009, TK-BE-15-011, TK-BE-15-013, TK-FE-15-04, TK-FE-15-05, TK-FE-15-06 | M | 20 |
| TK-QA-15-06 | PD4 | TS-15-06 Tài liệu API, phiên bản, so sánh, mẫu mã | TS-15-06; TC-15-032…040; FR-15-009, FR-15-010, FR-15-011, FR-15-012, FR-15-022; UI-15-05, UI-15-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-009, TK-BE-15-010, TK-BE-15-011, TK-BE-15-012, TK-BE-15-022, TK-FE-15-05, TK-FE-15-06 | M | 20 |
| TK-QA-15-07 | PD4 | TS-15-07 Soạn trang nội dung Markdown | TS-15-07; TC-15-041…048; FR-15-011, FR-15-014, FR-15-017; UI-15-07, UI-15-21 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-011, TK-BE-15-014, TK-BE-15-017, TK-FE-15-07, TK-FE-15-21 | M | 20 |
| TK-QA-15-08 | PD4 | TS-15-08 Duyệt bốn mắt, đăng và vòng đời trang | TS-15-08; TC-15-049…056; FR-15-015, FR-15-016, FR-15-017; UI-15-07, UI-15-21, UI-15-22 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-015, TK-BE-15-016, TK-BE-15-017, TK-FE-15-07, TK-FE-15-21, TK-FE-15-22 | M | 20 |
| TK-QA-15-09 | PD4 | TS-15-09 Nhập Git và di trú nội dung portal cũ · phần PD4 | TS-15-09; TC-15-057…060; FR-15-062; UI-15-21, UI-15-27 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-062, TK-FE-15-21, TK-FE-15-27 | M | 20 |
| TK-QA-15-09-2 | PD5 | TS-15-09 Nhập Git và di trú nội dung portal cũ · phần PD5 | TS-15-09; TC-15-057…060; FR-15-018; UI-15-21, UI-15-27 | TK-BE-15-018, TK-QA-15-09 | M | 21 |
| TK-QA-15-10 | PD4 | TS-15-10 Đăng nhập, phiên và hồ sơ | TS-15-10; TC-15-061…065; FR-15-008, FR-15-019, FR-15-021; UI-15-08, UI-15-09 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-008, TK-BE-15-019, TK-BE-15-021, TK-FE-15-08, TK-FE-15-09 | M | 20 |
| TK-QA-15-11 | PD4 | TS-15-11 Tự đăng ký dh-dev và duyệt tài khoản | TS-15-11; TC-15-066…072; FR-15-020, FR-15-058; UI-15-08, UI-15-24 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-020, TK-BE-15-058, TK-FE-15-08, TK-FE-15-24 | M | 20 |
| TK-QA-15-12 | PD4 | TS-15-12 Điều khoản, nhóm, vô hiệu hóa và xóa tài khoản | TS-15-12; TC-15-055…078; FR-15-016, FR-15-022, FR-15-023, FR-15-024; UI-15-09, UI-15-24 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-016, TK-BE-15-022, TK-BE-15-023, TK-BE-15-024, TK-FE-15-09, TK-FE-15-24 | M | 20 |
| TK-QA-15-13 | PD4 | TS-15-13 Ứng dụng sandbox và thành viên | TS-15-13; TC-15-079…086; FR-15-017, FR-15-025, FR-15-026, FR-15-033; UI-15-10, UI-15-11, UI-15-12, UI-15-13 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-017, TK-BE-15-025, TK-BE-15-026, TK-BE-15-033, TK-FE-15-10, TK-FE-15-11, TK-FE-15-12, TK-FE-15-13 | M | 20 |
| TK-QA-15-14 | PD4 | TS-15-14 Cấp thông tin xác thực và bí mật hiện một lần | TS-15-14; TC-15-087…092; FR-15-006, FR-15-027, FR-15-028, FR-15-029; UI-15-13 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-006, TK-BE-15-029, TK-FE-15-13 | M | 20 |
| TK-QA-15-15 | PD4 | TS-15-15 Xoay vòng, thu hồi, hết hạn thông tin xác thực | TS-15-15; TC-15-093…098; FR-15-007, FR-15-020, FR-15-030, FR-15-031; UI-15-13 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-007, TK-BE-15-020, TK-BE-15-030, TK-BE-15-031, TK-FE-15-13 | M | 20 |
| TK-QA-15-16 | PD4 | TS-15-16 Tham chiếu thông tin xác thực production | TS-15-16; TC-15-099…101; FR-15-032; UI-15-13 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-032, TK-FE-15-13 | M | 20 |
| TK-QA-15-17 | PD4 | TS-15-17 Khai báo sandbox của dịch vụ | TS-15-17; TC-15-102…104; FR-15-034, FR-15-037; UI-15-23 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-034, TK-BE-15-037, TK-FE-15-23 | M | 20 |
| TK-QA-15-18 | PD4 | TS-15-18 Thử API ở sandbox MOCK | TS-15-18; TC-15-105…117; FR-15-005, FR-15-035, FR-15-036, FR-15-038, FR-15-039; UI-15-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-005, TK-BE-15-035, TK-BE-15-036, TK-BE-15-038, TK-BE-15-039, TK-FE-15-06 | M | 20 |
| TK-QA-15-19 | PD4 | TS-15-19 Thử BACKEND, chặn dữ liệu cá nhân, hạn mức | TS-15-19; TC-15-112…119; FR-15-036, FR-15-037, FR-15-038, FR-15-039; UI-15-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-036, TK-BE-15-037, TK-BE-15-038, TK-BE-15-039, TK-FE-15-06 | M | 20 |
| TK-QA-15-20 | PD4 | TS-15-20 Lịch sử thử, bộ sưu tập, xuất · phần PD4 | TS-15-20; TC-15-120…123; FR-15-016, FR-15-017, FR-15-040; UI-15-14 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-016, TK-BE-15-017, TK-BE-15-040, TK-FE-15-14 | M | 20 |
| TK-QA-15-20-2 | PD5 | TS-15-20 Lịch sử thử, bộ sưu tập, xuất · phần PD5 | TS-15-20; TC-15-120…123; FR-15-041; UI-15-14 | TK-BE-15-041, TK-QA-15-20 | M | 21 |
| TK-QA-15-21 | PD4 | TS-15-21 Bật, tắt thử production theo dịch vụ | TS-15-21; TC-15-124…127; FR-15-042; UI-15-23 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-042, TK-FE-15-23 | M | 20 |
| TK-QA-15-22 | PD4 | TS-15-22 Thử API trên production | TS-15-22; TC-15-128…135; FR-15-008, FR-15-035, FR-15-043; UI-15-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-008, TK-BE-15-035, TK-BE-15-043-2, TK-FE-15-06 | M | 20 |
| TK-QA-15-23 | PD4 | TS-15-23 Đăng ký sử dụng, kết nạp, công bố (ủy thác) | TS-15-23; TC-15-136…142; FR-15-044, FR-15-045, FR-15-046, FR-15-047; UI-15-15, UI-15-16, UI-15-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-044, TK-BE-15-045, TK-BE-15-046, TK-BE-15-047, TK-FE-15-15, TK-FE-15-16, TK-FE-15-17 | M | 20 |
| TK-QA-15-24 | PD4 | TS-15-24 Bảng điều khiển, thống kê và nhật ký ứng dụng | TS-15-24; TC-15-143…146; FR-15-017, FR-15-048, FR-15-049, FR-15-050; UI-15-12, UI-15-18 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-017, TK-BE-15-048, TK-BE-15-049, TK-BE-15-050, TK-FE-15-12, TK-FE-15-18 | M | 20 |
| TK-QA-15-25 | PD4 | TS-15-25 Theo dõi thay đổi API và hộp thông báo | TS-15-25; TC-15-008…150; FR-15-016, FR-15-017, FR-15-051, FR-15-052; UI-15-19 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-016, TK-BE-15-017, TK-BE-15-051, TK-BE-15-052, TK-FE-15-19 | M | 20 |
| TK-QA-15-26 | PD4 | TS-15-26 Hỏi đáp, báo lỗi tài liệu, yêu cầu hỗ trợ · phần PD4 | TS-15-26; TC-15-151…154; FR-15-054, FR-15-055; UI-15-04, UI-15-07, UI-15-20, UI-15-28 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-054, TK-BE-15-055, TK-FE-15-04, TK-FE-15-07, TK-FE-15-20, TK-FE-15-28 | M | 20 |
| TK-QA-15-26-2 | PD5 | TS-15-26 Hỏi đáp, báo lỗi tài liệu, yêu cầu hỗ trợ · phần PD5 | TS-15-26; TC-15-151…154; FR-15-053; UI-15-04, UI-15-07, UI-15-20, UI-15-28 | TK-BE-15-053, TK-QA-15-26 | M | 21 |
| TK-QA-15-27 | PD4 | TS-15-27 Nhận diện và tham số cổng theo tenant | TS-15-27; TC-15-155…158; FR-15-056, FR-15-057; UI-15-25 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-056, TK-BE-15-057, TK-FE-15-25 | M | 20 |
| TK-QA-15-28 | PD4 | TS-15-28 Khóa, mở khóa và khu quản trị | TS-15-28; TC-15-159…162; FR-15-007, FR-15-056, FR-15-057, FR-15-059, FR-15-060; UI-15-24, UI-15-25, UI-15-26 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-007, TK-BE-15-056, TK-BE-15-057, TK-BE-15-059, TK-BE-15-060, TK-FE-15-24, TK-FE-15-25, TK-FE-15-26 | M | 20 |
| TK-QA-15-29 | PD4 | TS-15-29 Nhật ký kiểm toán và báo cáo sử dụng | TS-15-29; TC-15-163…166; FR-15-017, FR-15-060; UI-15-26 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-017, TK-BE-15-060, TK-FE-15-26 | M | 20 |
| TK-QA-15-30 | PD4 | TS-15-30 Đồng bộ lại và đối soát danh mục | TS-15-30; TC-15-167…169; FR-15-061; UI-15-27 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-061, TK-FE-15-27 | M | 20 |
| TK-QA-15-31 | PD4 | TS-15-31 Cô lập tenant | TS-15-31; TC-15-170…174; FR-15-002, FR-15-005, FR-15-008, FR-15-017, FR-15-025, FR-15-035 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-002, TK-BE-15-005, TK-BE-15-008, TK-BE-15-017, TK-BE-15-025, TK-BE-15-035 | M | 17 |
| TK-QA-15-32 | PD4 | TS-15-32 Không lộ bí mật và không token ở trình duyệt · phần PD4 | TS-15-32; TC-15-175…178; FR-15-009, FR-15-010, FR-15-019, FR-15-027, FR-15-028, FR-15-029, FR-15-030, FR-15-035…; UI-15-08 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-009, TK-BE-15-010, TK-BE-15-019, TK-BE-15-029, TK-BE-15-035, TK-BE-15-040, TK-BE-15-050, TK-FE-15-08 | M | 20 |
| TK-QA-15-32-2 | PD5 | TS-15-32 Không lộ bí mật và không token ở trình duyệt · phần PD5 | TS-15-32; TC-15-175…178; FR-15-041; UI-15-08 | TK-BE-15-041, TK-QA-15-32 | M | 21 |
| TK-QA-15-33 | PD4 | TS-15-33 An toàn khi lỗi, forward-auth, XSS, IDOR | TS-15-33; TC-15-179…183; FR-15-007, FR-15-008, FR-15-010, FR-15-011, FR-15-014, FR-15-017, FR-15-019, FR-15-035…; UI-15-07 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-007, TK-BE-15-008, TK-BE-15-010, TK-BE-15-011, TK-BE-15-014, TK-BE-15-017, TK-BE-15-019, TK-BE-15-035, TK-BE-15-039, TK-FE-15-07 | M | 20 |
| TK-QA-15-34 | PD4 | TS-15-34 Phân quyền và tách nhiệm | TS-15-34; TC-15-162…187; FR-15-014, FR-15-015, FR-15-019, FR-15-042, FR-15-056, FR-15-058; UI-15-24, UI-15-25, UI-15-26, UI-15-28 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-014, TK-BE-15-015, TK-BE-15-019, TK-BE-15-042, TK-BE-15-056, TK-BE-15-058, TK-FE-15-24, TK-FE-15-25, TK-FE-15-26, TK-FE-15-28 | M | 20 |
| TK-QA-15-35 | PD4 | TS-15-35 Hiệu năng, tải và quy mô · phần PD4 | TS-15-35; TC-15-188…197; FR-15-001, FR-15-002, FR-15-003, FR-15-004, FR-15-005, FR-15-006, FR-15-007, FR-15-008…; UI-15-01, UI-15-02, UI-15-05 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-002, TK-BE-15-003, TK-BE-15-004, TK-BE-15-005, TK-BE-15-006, TK-BE-15-007, TK-BE-15-008, TK-BE-15-009, TK-BE-15-012, TK-BE-15-013, TK-BE-15-025, TK-BE-15-027, TK-BE-15-031, TK-BE-15-035, TK-BE-15-036, TK-BE-15-039, TK-BE-15-058, TK-BE-15-059, TK-FE-15-01, TK-FE-15-02, TK-FE-15-05 | M | 20 |
| TK-QA-15-35-2 | PD5 | TS-15-35 Hiệu năng, tải và quy mô · phần PD5 | TS-15-35; TC-15-188…197; FR-15-018; UI-15-01, UI-15-02, UI-15-05 | TK-BE-15-018, TK-QA-15-35 | M | 21 |
| TK-QA-15-36 | PD4 | TS-15-36 Truy cập, 360 px và trình duyệt | TS-15-36; TC-15-198…202; FR-15-009, FR-15-014, FR-15-015, FR-15-021, FR-15-029; UI-15-01, UI-15-02, UI-15-03, UI-15-04, UI-15-05, UI-15-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-15-009, TK-BE-15-014, TK-BE-15-015, TK-BE-15-021, TK-BE-15-029, TK-FE-15-01, TK-FE-15-02, TK-FE-15-03, TK-FE-15-04, TK-FE-15-05, TK-FE-15-06, TK-FE-15-07, TK-FE-15-08, TK-FE-15-09, TK-FE-15-10, TK-FE-15-11, TK-FE-15-12, TK-FE-15-13, TK-FE-15-14, TK-FE-15-15, TK-FE-15-16, TK-FE-15-17, TK-FE-15-18, TK-FE-15-19, TK-FE-15-20, TK-FE-15-21, TK-FE-15-22, TK-FE-15-23, TK-FE-15-24, TK-FE-15-25, TK-FE-15-26, TK-FE-15-27, TK-FE-15-28 | M | 20 |
| TK-QA-15-37 | PD4 | TS-15-37 Chịu lỗi, hợp đồng, quan sát, lưu giữ, bắt đầu nhanh | TS-15-37; TC-15-203…208; FR-15-001, FR-15-008, FR-15-012, FR-15-015, FR-15-016, FR-15-019, FR-15-020, FR-15-022… | TK-QA-00-101, TK-QA-00-102, TK-BE-15-001, TK-BE-15-008, TK-BE-15-012, TK-BE-15-016, TK-BE-15-019, TK-BE-15-020, TK-BE-15-022, TK-BE-15-025, TK-BE-15-027, TK-BE-15-030, TK-BE-15-035, TK-BE-15-040, TK-BE-15-052, TK-BE-15-060 | M | 17 |
| TK-QA-15-99 | PD4 | Chuẩn bị UAT và hồi quy PH-15 | D05-02-PH15 (UAT); D05-01 RG-2 | TK-QA-15-01, TK-QA-15-02, TK-QA-15-03, TK-QA-15-04, TK-QA-15-05, TK-QA-15-06, TK-QA-15-07, TK-QA-15-08, TK-QA-15-09, TK-QA-15-10, TK-QA-15-11, TK-QA-15-12, TK-QA-15-13, TK-QA-15-14, TK-QA-15-15, TK-QA-15-16, TK-QA-15-17, TK-QA-15-18, TK-QA-15-19, TK-QA-15-20, TK-QA-15-21, TK-QA-15-22, TK-QA-15-23, TK-QA-15-24, TK-QA-15-25, TK-QA-15-26, TK-QA-15-27, TK-QA-15-28, TK-QA-15-29, TK-QA-15-30, TK-QA-15-31, TK-QA-15-32, TK-QA-15-33, TK-QA-15-34, TK-QA-15-35, TK-QA-15-36, TK-QA-15-37, TK-SEC-15-002 | S | 21 |
| TK-QA-15-98 | PD5 | Chuẩn bị UAT và hồi quy PH-15 (phần PD5) | D05-02-PH15 (UAT); D05-01 RG-2 | TK-QA-15-09-2, TK-QA-15-20-2, TK-QA-15-26-2, TK-QA-15-32-2, TK-QA-15-35-2, TK-SEC-15-003 | S | 22 |

: Task lane QA của PH-15

### 16.8. Vận hành, quan sát, tài liệu vận hành (OPS)

Lane OPS có 3 task ở PD4, PD5; cổng kiểm chính RG-4. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-OPS-15-001 | PD4 | Quan sát PH-15: metric, dashboard, cảnh báo | NFR-15; D03-09 | TK-BE-15-000, TK-OPS-00-101 | S | 10 |
| TK-OPS-15-002 | PD4 | Runbook và tham số vận hành PH-15 | D02-03-PH15 mục 8.2; D03-09 | TK-BE-15-002, TK-BE-15-003, TK-BE-15-004, TK-BE-15-005, TK-BE-15-006, TK-BE-15-007, TK-BE-15-008, TK-BE-15-009, TK-BE-15-010, TK-BE-15-011, TK-BE-15-012, TK-BE-15-013, TK-BE-15-014, TK-BE-15-016, TK-BE-15-017, TK-BE-15-019, TK-BE-15-020, TK-BE-15-021, TK-BE-15-022, TK-BE-15-024, TK-BE-15-025, TK-BE-15-026, TK-BE-15-029, TK-BE-15-031, TK-BE-15-032, TK-BE-15-033, TK-BE-15-034, TK-BE-15-035, TK-BE-15-036, TK-BE-15-037, TK-BE-15-038, TK-BE-15-039, TK-BE-15-040, TK-BE-15-043-2, TK-BE-15-044, TK-BE-15-045, TK-BE-15-046, TK-BE-15-047, TK-BE-15-048, TK-BE-15-049, TK-BE-15-050, TK-BE-15-051, TK-BE-15-052, TK-BE-15-054, TK-BE-15-055, TK-BE-15-056, TK-BE-15-057, TK-BE-15-058, TK-BE-15-059, TK-BE-15-060, TK-BE-15-062, TK-OPS-15-001 | S | 19 |
| TK-OPS-15-003 | PD5 | Runbook và tham số vận hành PH-15 (phần PD5) | D02-03-PH15 mục 8.2; D03-09 | TK-BE-15-018, TK-BE-15-041, TK-BE-15-053, TK-OPS-15-001 | S | 17 |

: Task lane OPS của PH-15

## 17. PH-16 · dh-platform

Phân hệ có 146 task, phase chính PD5; theo lane: SPEC 5, DB 12, SEC 2, BE 59, FE 21, INT 8, QA 37, OPS 2.

### 17.1. Đặc tả máy đọc và hợp đồng (SPEC)

Lane SPEC có 5 task ở PD0, PD4; cổng kiểm chính G1, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SPEC-16-001 | PD0 | Gói đặc tả PH-16: goi.yaml, tóm tắt, AGENTS.md phân hệ | K-GOI-DAC-TA; D02-03-PH16; D03-02-PH16 | TK-SPEC-00-101, TK-SPEC-00-104 | S | 3 |
| TK-SPEC-16-002 | PD0 | Khóa hợp đồng PH-16: OpenAPI và AsyncAPI sạch lint | D03-04-PH16; 03-thiet-ke/api/ph16/ | TK-SPEC-16-001, TK-SPEC-00-105, TK-SPEC-00-102 | M | 4 |
| TK-SPEC-16-003 | PD4 | DDL PH-16 chạy được và changelog Liquibase | D03-03-PH16; 03-thiet-ke/csdl/ph16/ | TK-SPEC-16-001, TK-SPEC-00-102 | S | 4 |
| TK-SPEC-16-004 | PD4 | features.json và Gherkin chạy được PH-16 | D02-05 backlog/gherkin/us-16.feature; D05-02-PH16 | TK-SPEC-16-002, TK-SPEC-16-003 | M | 5 |
| TK-SPEC-16-005 | PD4 | Quyết định sẵn sàng PH-16 (san-sang.md) | Câu hỏi mở các tập PH16; datahub/spec/PH07/san-sang.md (mẫu) | TK-SPEC-16-004 | S | 6 |

: Task lane SPEC của PH-16

### 17.2. Cơ sở dữ liệu và lớp truy cập dữ liệu (DB)

Lane DB có 12 task ở PD5; cổng kiểm chính CI-2, CI-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-DB-16-001 | PD5 | Khung schema PH-16: vai, schema, hàm dùng chung, RLS phiên | D03-03-PH16 chương 1, 4 | TK-BE-16-000 | S | 10 |
| TK-DB-16-002 | PD5 | Bảng kpi_indicator_group, kpi_indicator, kpi_indicator_version, kpi_indicator_threshold | D03-03-PH16 (bảng kpi_indicator_group, kpi_indicator, kpi_indicator_version…); tệp 16-0010-indicator.sql; phục vụ FR-16-001… | TK-DB-16-001 | M | 11 |
| TK-DB-16-003 | PD5 | Bảng kpi_data_source, kpi_source_contract, kpi_observation, kpi_ingest_log | D03-03-PH16 (bảng kpi_data_source, kpi_source_contract, kpi_observation…); tệp 16-0020-source.sql; phục vụ FR-16-009… | TK-DB-16-001 | M | 11 |
| TK-DB-16-004 | PD5 | Bảng kpi_reporting_period, kpi_manual_value, kpi_manual_evidence, kpi_manual_import, kpi_manual_import_row | D03-03-PH16 (bảng kpi_reporting_period, kpi_manual_value, kpi_manual_evidence…); tệp 16-0030-period.sql; phục vụ FR-16-014… | TK-DB-16-002 | M | 12 |
| TK-DB-16-005 | PD5 | Bảng kpi_aggregation_run, kpi_indicator_value, kpi_value_lineage, kpi_group_score | D03-03-PH16 (bảng kpi_aggregation_run, kpi_indicator_value, kpi_value_lineage…); tệp 16-0030-period.sql; phục vụ FR-16-007… | TK-DB-16-004 | M | 13 |
| TK-DB-16-006 | PD5 | Bảng kpi_report_template, kpi_report, kpi_report_version, kpi_report_approval, kpi_report_signature | D03-03-PH16 (bảng kpi_report_template, kpi_report, kpi_report_version…); tệp 16-0040-report.sql; phục vụ FR-16-025… | TK-DB-16-005 | M | 14 |
| TK-DB-16-007 | PD5 | Bảng kpi_distribution, kpi_delivery, kpi_export_job | D03-03-PH16 (bảng kpi_distribution, kpi_delivery, kpi_export_job); tệp 16-0040-report.sql; phục vụ FR-16-033… | TK-DB-16-006 | S | 15 |
| TK-DB-16-008 | PD5 | Bảng kpi_arch_component, kpi_arch_component_version, kpi_arch_dependency, kpi_arch_reconciliation, kpi_arch_recon_item | D03-03-PH16 (bảng kpi_arch_component, kpi_arch_component_version, kpi_arch_dependency…); tệp 16-0050-arch.sql; phục vụ FR-16-043… | TK-DB-16-001 | M | 11 |
| TK-DB-16-009 | PD5 | Bảng kpi_compliance_criterion, kpi_compliance_assessment, kpi_compliance_item, kpi_compliance_waiver | D03-03-PH16 (bảng kpi_compliance_criterion, kpi_compliance_assessment, kpi_compliance_item…); tệp 16-0050-arch.sql; phục vụ FR-16-047 | TK-DB-16-008 | M | 12 |
| TK-DB-16-010 | PD5 | Bảng kpi_national_template, kpi_national_submission, kpi_national_submission_log | D03-03-PH16 (bảng kpi_national_template, kpi_national_submission, kpi_national_submission_log); tệp 16-0060-national.sql; phục vụ FR-16-050… | TK-DB-16-006, TK-DB-16-008 | S | 15 |
| TK-DB-16-011 | PD5 | Bảng kpi_tenant_setting, outbox_event, inbox_event | D03-03-PH16 (bảng kpi_tenant_setting, outbox_event, inbox_event); tệp 16-0070-ops.sql; phục vụ FR-16-010… | TK-DB-16-001 | S | 11 |
| TK-DB-16-090 | PD5 | Dữ liệu khởi tạo, quyền vai CSDL, kiểm cách ly toàn schema PH-16 | D03-03-PH16 chương 4, 5; 03-thiet-ke/csdl/ph16/test | TK-DB-16-003, TK-DB-16-007, TK-DB-16-009, TK-DB-16-010, TK-DB-16-011 | S | 16 |

: Task lane DB của PH-16

### 17.3. Bảo mật và phân quyền (SEC)

Lane SEC có 2 task ở PD5; cổng kiểm chính CI-2, CI-7, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SEC-16-001 | PD5 | Chính sách quyền PH-16: vai trò Keycloak, Rego PERM-16-* | D02-08 (PH-16); D03-07 | TK-SEC-00-105, TK-SPEC-16-002 | S | 5 |
| TK-SEC-16-002 | PD5 | Kiểm thử bảo mật PH-16 | D05-01; D05-02-PH16 (ca bảo mật); D03-07 | TK-BE-16-001, TK-BE-16-002, TK-BE-16-003, TK-BE-16-004, TK-BE-16-006, TK-BE-16-009, TK-BE-16-012, TK-BE-16-013, TK-BE-16-014, TK-BE-16-016, TK-BE-16-017, TK-BE-16-021, TK-BE-16-022, TK-BE-16-025, TK-BE-16-026, TK-BE-16-027, TK-BE-16-028, TK-BE-16-029, TK-BE-16-030, TK-BE-16-031, TK-BE-16-032, TK-BE-16-033, TK-BE-16-034, TK-BE-16-035, TK-BE-16-036, TK-BE-16-037, TK-BE-16-038, TK-BE-16-039, TK-BE-16-040, TK-BE-16-041, TK-BE-16-042, TK-BE-16-043, TK-BE-16-044, TK-BE-16-045, TK-BE-16-046, TK-BE-16-047, TK-BE-16-048, TK-BE-16-049, TK-BE-16-050, TK-BE-16-051, TK-BE-16-052, TK-BE-16-053, TK-BE-16-054, TK-BE-16-055, TK-BE-16-056, TK-BE-16-057, TK-BE-16-058, TK-FE-16-01, TK-FE-16-02, TK-FE-16-03, TK-FE-16-04, TK-FE-16-05, TK-FE-16-06, TK-FE-16-07, TK-FE-16-08, TK-FE-16-09, TK-FE-16-10, TK-FE-16-11, TK-FE-16-12, TK-FE-16-13, TK-FE-16-14, TK-FE-16-15, TK-FE-16-16, TK-FE-16-17, TK-FE-16-18, TK-FE-16-19, TK-FE-16-20 | M | 20 |

: Task lane SEC của PH-16

### 17.4. Backend và API (BE)

Lane BE có 59 task ở PD5; cổng kiểm chính CI-1…CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-BE-16-000 | PD5 | Khung mô-đun PH-16 trong dh-platform | D03-02-PH16; D04-01 §3.2 | TK-BE-00-125, TK-SPEC-16-005, TK-BE-00-001, TK-BE-00-002, TK-BE-00-003, TK-BE-00-004, TK-BE-00-005, TK-BE-00-010, TK-BE-00-011, TK-BE-00-012, TK-BE-00-020, TK-BE-00-021, TK-BE-00-022, TK-BE-00-023, TK-BE-00-024, TK-BE-00-030, TK-BE-00-031, TK-BE-00-032, TK-BE-00-033, TK-BE-00-034, TK-BE-00-040, TK-BE-00-041, TK-BE-00-042, TK-BE-00-043, TK-BE-00-050, TK-BE-00-051, TK-BE-00-052, TK-BE-00-053, TK-BE-00-054, TK-BE-00-060, TK-BE-00-061, TK-BE-00-062, TK-BE-00-070, TK-BE-00-071, TK-BE-00-072, TK-BE-00-080, TK-BE-00-081, TK-BE-00-082, TK-BE-00-090, TK-BE-00-091, TK-BE-00-092, TK-BE-00-093 | S | 9 |
| TK-BE-16-001 | PD5 | FR-16-001 Liệt kê, tìm, lọc bộ chỉ tiêu theo nhóm, trạng thái, cách đo | FR-16-001; US-16-001; EP-16-A; API-16-001, API-16-003 | TK-SEC-16-001, TK-DB-16-002 | S | 12 |
| TK-BE-16-002 | PD5 | FR-16-002 Tạo chỉ tiêu và phiên bản định nghĩa nháp | FR-16-002; US-16-002; EP-16-A; API-16-002, API-16-005 | TK-BE-16-007 | M | 15 |
| TK-BE-16-003 | PD5 | FR-16-003 Soạn công thức CEL, biến quan sát, thử tính trên dữ liệu kỳ trước | FR-16-003; US-16-003; EP-16-A; API-16-007, API-16-008, API-16-009, API-16-010 | TK-SEC-16-001, TK-DB-16-002 | L | 12 |
| TK-BE-16-004 | PD5 | FR-16-004 Đặt mục tiêu, ngưỡng ba mức, chiều tốt, đơn vị, làm tròn | FR-16-004; US-16-004; EP-16-A; API-16-007 | TK-SEC-16-001, TK-DB-16-002 | S | 12 |
| TK-BE-16-005 | PD5 | FR-16-005 Gửi duyệt và duyệt bốn mắt phiên bản định nghĩa | FR-16-005; US-16-005; EP-16-A; API-16-011, API-16-012, API-16-013, API-16-014, API-16-078; EVT-16-01 | TK-SEC-16-001, TK-DB-16-002 | L | 12 |
| TK-BE-16-006 | PD5 | FR-16-006 Ngừng, thay thế chỉ tiêu; lịch sử phiên bản, so sánh | FR-16-006; US-16-006; EP-16-A; API-16-003, API-16-004, API-16-006, API-16-015; EVT-16-02 | TK-SEC-16-001, TK-DB-16-002 | M | 12 |
| TK-BE-16-007 | PD5 | FR-16-007 Quản lý nhóm chỉ tiêu và trọng số điểm nhóm | FR-16-007; US-16-007; EP-16-A; API-16-016, API-16-017 | TK-SEC-16-001, TK-DB-16-005 | S | 14 |
| TK-BE-16-008 | PD5 | FR-16-008 Kế thừa bộ chỉ tiêu mẫu COMMON, nhận cập nhật mẫu | FR-16-008; US-16-008; EP-16-A; API-16-001, API-16-018, API-16-019, API-16-020; EVT-16-01 | TK-SEC-16-001, TK-DB-16-002 | L | 12 |
| TK-BE-16-009 | PD5 | FR-16-009 Đăng ký nguồn và hợp đồng chỉ số | FR-16-009; US-16-009; EP-16-B; API-16-010, API-16-021, API-16-022, API-16-023, API-16-024, API-16-025, API-16-028; EVT-16-03 | TK-DB-16-003, TK-BE-16-008, TK-SPEC-10-002 | L | 13 |
| TK-BE-16-010 | PD5 | FR-16-010 Tiếp nhận quan sát từ sự kiện Kafka, idempotent, chuẩn hóa | FR-16-010; US-16-010; EP-16-B; API-16-042, API-16-043, API-16-044; EVT-16-03 | TK-SEC-16-001, TK-DB-16-003, TK-DB-16-011, TK-SPEC-02-002, TK-SPEC-08-002, TK-SPEC-19-002 | L | 12 |
| TK-BE-16-011 | PD5 | FR-16-011 Kéo API chỉ số của phân hệ theo lịch, đọc bù khi lỡ sự kiện | FR-16-011; US-16-011; EP-16-B; API-16-029, API-16-042; EVT-16-03 | TK-SEC-16-001, TK-DB-16-003, TK-SPEC-02-002, TK-SPEC-05-002, TK-SPEC-08-002 | M | 12 |
| TK-BE-16-012 | PD5 | FR-16-012 Nhận quan sát qua API kpi.ingest | FR-16-012; US-16-012; EP-16-B; API-16-030; EVT-16-03 | TK-SEC-16-001, TK-DB-16-003 | L | 12 |
| TK-BE-16-013 | PD5 | FR-16-013 Theo dõi độ tươi, chuyển STALE, FAILED, cảnh báo | FR-16-013; US-16-013; EP-16-B; API-16-021, API-16-023, API-16-026, API-16-027; EVT-16-03 | TK-BE-16-011 | M | 13 |
| TK-BE-16-014 | PD5 | FR-16-014 Nhập số liệu tay kèm bằng chứng | FR-16-014; US-16-014; EP-16-B; API-16-031, API-16-032, API-16-033, API-16-034, API-16-035, API-16-036, API-16-037, API-16-038… | TK-SEC-16-001, TK-DB-16-004 | L | 13 |
| TK-BE-16-015 | PD5 | FR-16-015 Xác nhận hoặc từ chối số liệu tay | FR-16-015; US-16-015; EP-16-B; API-16-031, API-16-033, API-16-040, API-16-041, API-16-078; EVT-16-04 | TK-SEC-16-001, TK-DB-16-004 | L | 13 |
| TK-BE-16-016 | PD5 | FR-16-016 Tra nhật ký tiếp nhận, quan sát bị loại, xử lý lại | FR-16-016; US-16-016; EP-16-B; API-16-042, API-16-043, API-16-044, API-16-045 | TK-SEC-16-001, TK-DB-16-003 | S | 12 |
| TK-BE-16-017 | PD5 | FR-16-017 Quản lý lịch kỳ báo cáo theo tháng, quý, năm | FR-16-017; US-16-017; EP-16-C; API-16-046, API-16-047, API-16-048 | TK-SEC-16-001, TK-DB-16-004 | S | 13 |
| TK-BE-16-018 | PD5 | FR-16-018 Chạy tổng hợp theo lịch hoặc thủ công | FR-16-018; US-16-018; EP-16-C; API-16-049, API-16-050, API-16-051, API-16-052; EVT-16-05 | TK-BE-16-023 | M | 15 |
| TK-BE-16-019 | PD5 | FR-16-019 Tính giá trị chỉ tiêu theo phiên bản công thức có hiệu lực, lưu dòng truy nguồn | FR-16-019; US-16-019; EP-16-C; API-16-053, API-16-054; EVT-16-05 | TK-BE-16-018 | S | 16 |
| TK-BE-16-020 | PD5 | FR-16-020 Đánh giá độ đầy đủ, gắn PARTIAL, cờ thiếu nguồn | FR-16-020; US-16-020; EP-16-C; API-16-048, API-16-051, API-16-053; EVT-16-05 | TK-BE-16-019 | S | 17 |
| TK-BE-16-021 | PD5 | FR-16-021 Đánh giá trạng thái so mục tiêu, ngưỡng; phát cảnh báo chệch | FR-16-021; US-16-021; EP-16-C; API-16-053, API-16-056; EVT-16-06 | TK-BE-16-020 | S | 18 |
| TK-BE-16-022 | PD5 | FR-16-022 Tính điểm nhóm, xu hướng, chênh lệch so kỳ trước, cùng kỳ năm trước | FR-16-022; US-16-022; EP-16-C; API-16-090 | TK-BE-16-018 | S | 16 |
| TK-BE-16-023 | PD5 | FR-16-023 Tính lại khi có số liệu trễ hoặc đổi công thức | FR-16-023; US-16-023; EP-16-C; API-16-055, API-16-069; EVT-16-05 | TK-DB-16-005, TK-BE-16-010, TK-BE-16-015, TK-BE-16-005 | M | 14 |
| TK-BE-16-024 | PD5 | FR-16-024 Chốt kỳ, mở lại kỳ có lý do | FR-16-024; US-16-024; EP-16-C; API-16-057, API-16-058; EVT-16-14 | TK-SEC-16-001, TK-DB-16-005 | M | 14 |
| TK-BE-16-025 | PD5 | FR-16-025 Quản lý mẫu báo cáo | FR-16-025; US-16-025; EP-16-D; API-16-059, API-16-060, API-16-061, API-16-062, API-16-063 | TK-SEC-16-001, TK-DB-16-006 | S | 15 |
| TK-BE-16-026 | PD5 | FR-16-026 Lập bản nháp báo cáo từ kỳ đã tính | FR-16-026; US-16-026; EP-16-D; API-16-065, API-16-069, API-16-070 | TK-SEC-16-001, TK-DB-16-006 | S | 15 |
| TK-BE-16-027 | PD5 | FR-16-027 Viết thuyết minh, giải trình chỉ tiêu chệch | FR-16-027; US-16-027; EP-16-D; API-16-066, API-16-067, API-16-068 | TK-SEC-16-001, TK-DB-16-006 | S | 15 |
| TK-BE-16-028 | PD5 | FR-16-028 Gửi duyệt, yêu cầu sửa, duyệt bốn mắt | FR-16-028; US-16-028; EP-16-D; API-16-071, API-16-072, API-16-073, API-16-078; EVT-16-07, EVT-16-09 | TK-SEC-16-001, TK-DB-16-006 | L | 15 |
| TK-BE-16-029 | PD5 | FR-16-029 Công bố báo cáo chính thức: chụp bất biến, ký số, lưu WORM | FR-16-029; US-16-029; EP-16-D; API-16-074; EVT-16-08 | TK-SEC-16-001, TK-DB-16-006 | M | 15 |
| TK-BE-16-030 | PD5 | FR-16-030 Đính chính báo cáo đã công bố bằng phiên bản mới; rút báo cáo | FR-16-030; US-16-030; EP-16-D; API-16-075, API-16-076; EVT-16-09 | TK-DB-16-006, TK-BE-16-024 | M | 15 |
| TK-BE-16-031 | PD5 | FR-16-031 Liệt kê, tìm, xem báo cáo và lịch sử phiên bản | FR-16-031; US-16-031; EP-16-D; API-16-064, API-16-066, API-16-077 | TK-SEC-16-001, TK-DB-16-006 | S | 15 |
| TK-BE-16-032 | PD5 | FR-16-032 Báo cáo đột xuất theo khoảng thời gian, tập chỉ tiêu tự chọn | FR-16-032; US-16-032; EP-16-D; API-16-065 | TK-SEC-16-001, TK-DB-16-006 | S | 15 |
| TK-BE-16-033 | PD5 | FR-16-033 Xuất báo cáo, bảng chỉ tiêu ra PDF, XLSX, CSV, JSON | FR-16-033; US-16-033; EP-16-E; API-16-079, API-16-080, API-16-081; EVT-16-13 | TK-SEC-16-001, TK-DB-16-007 | M | 16 |
| TK-BE-16-034 | PD5 | FR-16-034 Danh sách phân phối và lịch gửi theo kỳ qua kênh thông báo PH-13 | FR-16-034; US-16-034; EP-16-E; API-16-082, API-16-083, API-16-084, API-16-085 | TK-SEC-16-001, TK-DB-16-007 | S | 16 |
| TK-BE-16-035 | PD5 | FR-16-035 API đọc chỉ tiêu, báo cáo cho hệ khác (kpi.read) | FR-16-035; US-16-035; EP-16-E; API-16-086, API-16-087 | TK-SEC-16-001, TK-DB-16-006 | S | 15 |
| TK-BE-16-036 | PD5 | FR-16-036 Tải bằng chứng công bố (tệp ký, mã băm, nhật ký) | FR-16-036; US-16-036; EP-16-E; API-16-088 | TK-SEC-16-001, TK-DB-16-007 | S | 16 |
| TK-BE-16-037 | PD5 | FR-16-037 Cung cấp thẻ chỉ tiêu cho trang Tổng quan /tong-quan | FR-16-037; US-16-037; EP-16-E; API-16-089 | TK-SEC-16-001, TK-DB-16-005 | S | 14 |
| TK-BE-16-038 | PD5 | FR-16-038 Bảng điều khiển tổng quan năm nhóm cho lãnh đạo | FR-16-038; US-16-038; EP-16-F; API-16-090 | TK-SEC-16-001, TK-DB-16-005 | S | 14 |
| TK-BE-16-039 | PD5 | FR-16-039 Chi tiết chỉ tiêu: chuỗi thời gian, mục tiêu, nguồn, truy tới quan sát | FR-16-039; US-16-039; EP-16-F; API-16-003, API-16-043, API-16-054, API-16-091 | TK-SEC-16-001, TK-DB-16-005 | S | 14 |
| TK-BE-16-040 | PD5 | FR-16-040 Lọc theo kỳ, nhóm, trạng thái; so sánh hai kỳ | FR-16-040; US-16-040; EP-16-F; API-16-090, API-16-091 | TK-SEC-16-001, TK-DB-16-005 | S | 14 |
| TK-BE-16-041 | PD5 | FR-16-041 So sánh liên tenant ẩn danh cho quản trị nền tảng | FR-16-041; US-16-041; EP-16-F; API-16-092 | TK-SEC-16-001, TK-DB-16-005 | S | 14 |
| TK-BE-16-042 | PD5 | FR-16-042 Theo dõi tình trạng thu thập, tính toán (vận hành) | FR-16-042; US-16-042; EP-16-F; API-16-049, API-16-093 | TK-SEC-16-001, TK-DB-16-003, TK-DB-16-005 | S | 14 |
| TK-BE-16-043 | PD5 | FR-16-043 Liệt kê, tìm thành phần kiến trúc theo loại, vòng đời, tuân thủ | FR-16-043; US-16-043; EP-16-G; API-16-094, API-16-096 | TK-SEC-16-001, TK-DB-16-008 | S | 12 |
| TK-BE-16-044 | PD5 | FR-16-044 Tự đăng ký, cập nhật thành phần từ sự kiện phân hệ nguồn | FR-16-044; US-16-044; EP-16-G; API-16-101; EVT-16-10 | TK-SEC-16-001, TK-DB-16-008, TK-DB-16-011, TK-SPEC-01-002, TK-SPEC-02-002, TK-SPEC-04-002, TK-SPEC-05-002, TK-SPEC-10-002, TK-SPEC-14-002 | L | 12 |
| TK-BE-16-045 | PD5 | FR-16-045 Khai báo, sửa thành phần thủ công; phiên bản, phụ thuộc | FR-16-045; US-16-045; EP-16-G; API-16-095, API-16-096, API-16-097, API-16-098, API-16-099, API-16-100; EVT-16-10 | TK-SEC-16-001, TK-DB-16-008 | M | 12 |
| TK-BE-16-046 | PD5 | FR-16-046 Cập nhật trạng thái vận hành từ PH-13 | FR-16-046; US-16-046; EP-16-G; API-16-096; EVT-16-10 | TK-SEC-16-001, TK-DB-16-008 | S | 12 |
| TK-BE-16-047 | PD5 | FR-16-047 Đánh giá tuân thủ theo bộ tiêu chí, xác nhận, miễn trừ có hạn | FR-16-047; US-16-047; EP-16-G; API-16-102, API-16-103, API-16-104, API-16-105, API-16-106, API-16-107, API-16-108, API-16-109…; EVT-16-11 | TK-SEC-16-001, TK-DB-16-009 | L | 13 |
| TK-BE-16-048 | PD5 | FR-16-048 Đối chiếu sổ kiến trúc với phân hệ nguồn, phát hiện lệch, mồ côi | FR-16-048; US-16-048; EP-16-G; API-16-111, API-16-112, API-16-113; EVT-16-10 | TK-SEC-16-001, TK-DB-16-008, TK-DB-16-011 | M | 12 |
| TK-BE-16-049 | PD5 | FR-16-049 Xuất sổ kiến trúc, sơ đồ phụ thuộc | FR-16-049; US-16-049; EP-16-G; API-16-079, API-16-080, API-16-081; EVT-16-13 | TK-SEC-16-001, TK-DB-16-007, TK-DB-16-008 | S | 16 |
| TK-BE-16-050 | PD5 | FR-16-050 Quản lý mẫu gói quốc gia có phiên bản | FR-16-050; US-16-050; EP-16-H; API-16-114, API-16-115, API-16-116, API-16-117 | TK-SEC-16-001, TK-DB-16-010 | S | 16 |
| TK-BE-16-051 | PD5 | FR-16-051 Lập và gửi gói báo cáo chỉ tiêu qua PH-14 | FR-16-051; US-16-051; EP-16-H; API-16-118, API-16-120, API-16-121; EVT-16-12 | TK-SEC-16-001, TK-DB-16-010 | L | 16 |
| TK-BE-16-052 | PD5 | FR-16-052 Gửi sổ kiến trúc qua PH-14 | FR-16-052; US-16-052; EP-16-H; API-16-118, API-16-120, API-16-121; EVT-16-12 | TK-SEC-16-001, TK-DB-16-010 | M | 16 |
| TK-BE-16-053 | PD5 | FR-16-053 Nhật ký nộp làm bằng chứng, biên nhận, gửi lại khi lỗi | FR-16-053; US-16-053; EP-16-H; API-16-119, API-16-120, API-16-122, API-16-123, API-16-124; EVT-16-12 | TK-SEC-16-001, TK-DB-16-010 | M | 16 |
| TK-BE-16-054 | PD5 | FR-16-054 Đối soát sổ kiến trúc, gói đã nộp và chỉ tiêu | FR-16-054; US-16-054; EP-16-H; API-16-125, API-16-126 | TK-SEC-16-001, TK-DB-16-010 | S | 16 |
| TK-BE-16-055 | PD5 | FR-16-055 Tham số phân hệ theo tenant | FR-16-055; US-16-055; EP-16-I; API-16-127, API-16-128 | TK-SEC-16-001, TK-DB-16-011 | S | 12 |
| TK-BE-16-056 | PD5 | FR-16-056 Nhật ký kiểm toán thao tác PH-16, tra cứu | FR-16-056; US-16-056; EP-16-I; API-16-129 | TK-SEC-16-001, TK-DB-16-011 | S | 12 |
| TK-BE-16-057 | PD5 | FR-16-057 Lưu giữ, xóa dữ liệu theo hạn; giữ báo cáo công bố 10 năm | FR-16-057; US-16-057; EP-16-I; API-16-130 | TK-SEC-16-001, TK-DB-16-003, TK-DB-16-006, TK-DB-16-011 | S | 15 |
| TK-BE-16-058 | PD5 | FR-16-058 Chỉ số vận hành của chính PH-16 cho PH-13 | FR-16-058; US-16-058; EP-16-I | TK-SEC-16-001, TK-DB-16-003, TK-DB-16-005, TK-DB-16-011 | S | 14 |

: Task lane BE của PH-16

### 17.5. Giao diện màn hình (FE)

Lane FE có 21 task ở PD5; cổng kiểm chính CI-4, CI-6, CI-9. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-FE-16-00 | PD5 | Khung tính năng PH-16 trên dh-console | D03-06-PH16 (danh sách màn); D03-06-00 §2.3 | TK-SPEC-16-002, TK-FE-00-001, TK-FE-00-002, TK-FE-00-003, TK-FE-00-004, TK-FE-00-005, TK-FE-00-011, TK-FE-00-020, TK-FE-00-021, TK-FE-00-022, TK-FE-00-023, TK-FE-00-024, TK-FE-00-030, TK-FE-00-031, TK-FE-00-032, TK-FE-00-033, TK-FE-00-034, TK-FE-00-040, TK-FE-00-043, TK-FE-00-050, TK-FE-00-051, TK-FE-00-052, TK-FE-00-053, TK-FE-00-054, TK-FE-00-060, TK-FE-00-061, TK-FE-00-062, TK-FE-00-070, TK-FE-00-071, TK-FE-00-072, TK-FE-00-080, TK-FE-00-081, TK-FE-00-082, TK-FE-00-090 | S | 18 |
| TK-FE-16-01 | PD5 | UI-16-01 Tổng quan chỉ tiêu (năm nhóm) | UI-16-01; FR-16-021, FR-16-022, FR-16-037, FR-16-038, FR-16-040 | TK-FE-16-00, TK-SPEC-16-005, TK-DS-00-406 | S | 19 |
| TK-FE-16-02 | PD5 | UI-16-02 Chi tiết chỉ tiêu | UI-16-02; FR-16-019, FR-16-021, FR-16-039, FR-16-040 | TK-FE-16-00, TK-SPEC-16-005 | S | 19 |
| TK-FE-16-03 | PD5 | UI-16-03 Bộ chỉ tiêu | UI-16-03; FR-16-001, FR-16-002, FR-16-006, FR-16-007, FR-16-008 | TK-FE-16-00, TK-SPEC-16-005 | S | 19 |
| TK-FE-16-04 | PD5 | UI-16-04 Soạn định nghĩa chỉ tiêu | UI-16-04; FR-16-002, FR-16-003, FR-16-004, FR-16-005, FR-16-006 | TK-FE-16-00, TK-SPEC-16-005, TK-DS-00-368, TK-DS-00-237, TK-DS-00-221 | S | 19 |
| TK-FE-16-05 | PD5 | UI-16-05 Nguồn số liệu | UI-16-05; FR-16-009, FR-16-013 | TK-FE-16-00, TK-SPEC-16-005, TK-DS-00-365 | S | 19 |
| TK-FE-16-06 | PD5 | UI-16-06 Chi tiết nguồn, nhật ký tiếp nhận | UI-16-06; FR-16-009, FR-16-010, FR-16-011, FR-16-012, FR-16-013, FR-16-016 | TK-FE-16-00, TK-SPEC-16-005 | S | 19 |
| TK-FE-16-07 | PD5 | UI-16-07 Nhập số liệu tay | UI-16-07; FR-16-014, FR-16-015 | TK-FE-16-00, TK-SPEC-16-005, TK-DS-00-372, TK-DS-00-363 | S | 19 |
| TK-FE-16-08 | PD5 | UI-16-08 Kỳ báo cáo và lần tổng hợp | UI-16-08; FR-16-017, FR-16-018, FR-16-024, FR-16-042 | TK-FE-16-00, TK-SPEC-16-005 | S | 19 |
| TK-FE-16-09 | PD5 | UI-16-09 Chi tiết lần tổng hợp | UI-16-09; FR-16-018, FR-16-019, FR-16-020, FR-16-023 | TK-FE-16-00, TK-SPEC-16-005 | S | 19 |
| TK-FE-16-10 | PD5 | UI-16-10 Danh sách báo cáo | UI-16-10; FR-16-026, FR-16-030, FR-16-031, FR-16-033, FR-16-036, FR-16-051 | TK-FE-16-00, TK-SPEC-16-005 | S | 19 |
| TK-FE-16-11 | PD5 | UI-16-11 Soạn báo cáo | UI-16-11; FR-16-026, FR-16-027, FR-16-028, FR-16-032 | TK-FE-16-00, TK-SPEC-16-005, TK-DS-00-221 | S | 19 |
| TK-FE-16-12 | PD5 | UI-16-12 Duyệt và công bố | UI-16-12; FR-16-005, FR-16-015, FR-16-028, FR-16-029 | TK-FE-16-00, TK-SPEC-16-005, TK-DS-00-372 | S | 19 |
| TK-FE-16-13 | PD5 | UI-16-13 Mẫu báo cáo và phân phối | UI-16-13; FR-16-025, FR-16-034 | TK-FE-16-00, TK-SPEC-16-005, TK-DS-00-363 | S | 19 |
| TK-FE-16-14 | PD5 | UI-16-14 Sổ kiến trúc | UI-16-14; FR-16-043, FR-16-044, FR-16-045, FR-16-048, FR-16-049 | TK-FE-16-00, TK-SPEC-16-005 | S | 19 |
| TK-FE-16-15 | PD5 | UI-16-15 Chi tiết thành phần kiến trúc | UI-16-15; FR-16-045, FR-16-046, FR-16-047, FR-16-049 | TK-FE-16-00, TK-SPEC-16-005, TK-DS-00-370, TK-DS-00-369 | S | 19 |
| TK-FE-16-16 | PD5 | UI-16-16 Đánh giá tuân thủ (ngăn kéo) | UI-16-16; FR-16-047 | TK-FE-16-00, TK-SPEC-16-005 | S | 19 |
| TK-FE-16-17 | PD5 | UI-16-17 Gửi quốc gia và nhật ký nộp | UI-16-17; FR-16-050, FR-16-051, FR-16-052, FR-16-053, FR-16-054 | TK-FE-16-00, TK-SPEC-16-005, TK-DS-00-375 | S | 19 |
| TK-FE-16-18 | PD5 | UI-16-18 So sánh liên tenant | UI-16-18; FR-16-041 | TK-FE-16-00, TK-SPEC-16-005, TK-DS-00-406 | S | 19 |
| TK-FE-16-19 | PD5 | UI-16-19 Cài đặt | UI-16-19; FR-16-055, FR-16-057 | TK-FE-16-00, TK-SPEC-16-005, TK-DS-00-363 | S | 19 |
| TK-FE-16-20 | PD5 | UI-16-20 Nhật ký kiểm toán | UI-16-20; FR-16-056 | TK-FE-16-00, TK-SPEC-16-005 | S | 19 |

: Task lane FE của PH-16

### 17.6. Tích hợp giữa phân hệ và hệ ngoài (INT)

Lane INT có 8 task ở PD5; cổng kiểm chính CI-3, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-INT-16-001 | PD5 | Tích hợp PH-16 với PH-01: FR-16-044 | FR-16-044; tham chiếu EVT-01-03 | TK-BE-16-044, TK-BE-01-003 | M | 13 |
| TK-INT-16-002 | PD5 | Tích hợp PH-16 với PH-02: FR-16-010, FR-16-011, FR-16-044 | FR-16-010; FR-16-011; FR-16-044; tham chiếu API-02-079, API-02-097, EVT-02-05, EVT-02-06, EVT-02-13 | TK-BE-16-010, TK-BE-02-056, TK-BE-16-011, TK-BE-02-058, TK-BE-16-044, TK-BE-02-035 | M | 16 |
| TK-INT-16-003 | PD5 | Tích hợp PH-16 với PH-04: FR-16-044 | FR-16-044; tham chiếu EVT-04-07, EVT-04-09 | TK-BE-16-044, TK-BE-04-042, TK-BE-04-006 | M | 16 |
| TK-INT-16-004 | PD5 | Tích hợp PH-16 với PH-05: FR-16-011, FR-16-044 | FR-16-011; FR-16-044; tham chiếu API-05-092, EVT-05-08 | TK-BE-16-011, TK-BE-05-062, TK-BE-16-044, TK-BE-05-044 | M | 14 |
| TK-INT-16-005 | PD5 | Tích hợp PH-16 với PH-08: FR-16-010, FR-16-011 | FR-16-010; FR-16-011; tham chiếu API-08-122, EVT-08-14 | TK-BE-16-010, TK-BE-08-054, TK-BE-16-011, TK-BE-08-057 | M | 15 |
| TK-INT-16-006 | PD5 | Tích hợp PH-16 với PH-10: FR-16-009, FR-16-044 | FR-16-009; FR-16-044; tham chiếu EVT-10-01, EVT-10-04, FR-10-067 | TK-BE-16-009, TK-BE-10-067, TK-BE-16-044, TK-BE-10-014, TK-BE-10-009 | M | 14 |
| TK-INT-16-007 | PD5 | Tích hợp PH-16 với PH-14: FR-16-044 | FR-16-044; tham chiếu EVT-14-01 | TK-BE-16-044, TK-BE-14-002 | M | 13 |
| TK-INT-16-008 | PD5 | Tích hợp PH-16 với PH-19: FR-16-010 | FR-16-010; tham chiếu EVT-19-07 | TK-BE-16-010, TK-BE-19-030 | M | 16 |

: Task lane INT của PH-16

### 17.7. Kiểm thử và đánh giá (QA)

Lane QA có 37 task ở PD5; cổng kiểm chính CI-9, RG-2, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-QA-16-01 | PD5 | TS-16-01 Bộ chỉ tiêu, nhóm và trọng số | TS-16-01; TC-16-001…051; FR-16-001, FR-16-007; UI-16-03 | TK-QA-00-101, TK-QA-00-102, TK-BE-16-001, TK-BE-16-007, TK-FE-16-03 | M | 20 |
| TK-QA-16-02 | PD5 | TS-16-02 Soạn định nghĩa chỉ tiêu: công thức, mục tiêu, ngưỡng | TS-16-02; TC-16-005…012; FR-16-002, FR-16-003, FR-16-004; UI-16-04 | TK-QA-00-101, TK-QA-00-102, TK-BE-16-002, TK-BE-16-003, TK-BE-16-004, TK-FE-16-04 | M | 20 |
| TK-QA-16-03 | PD5 | TS-16-03 Duyệt định nghĩa, ngừng và thay thế chỉ tiêu | TS-16-03; TC-16-011…014; FR-16-005, FR-16-006; UI-16-03, UI-16-04, UI-16-12 | TK-QA-00-101, TK-QA-00-102, TK-BE-16-005, TK-BE-16-006, TK-FE-16-03, TK-FE-16-04, TK-FE-16-12 | M | 20 |
| TK-QA-16-04 | PD5 | TS-16-04 Kế thừa bộ chỉ tiêu mẫu COMMON và nhận cập nhật mẫu | TS-16-04; TC-16-015…017; FR-16-008; UI-16-03 | TK-QA-00-101, TK-QA-00-102, TK-BE-16-008, TK-FE-16-03 | M | 20 |
| TK-QA-16-05 | PD5 | TS-16-05 Đăng ký nguồn số liệu và theo dõi độ tươi | TS-16-05; TC-16-018…022; FR-16-009, FR-16-011, FR-16-013, FR-16-014; UI-16-05, UI-16-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-16-009, TK-BE-16-013, TK-BE-16-014, TK-FE-16-05, TK-FE-16-06 | M | 20 |
| TK-QA-16-06 | PD5 | TS-16-06 Tiếp nhận quan sát: sự kiện, kéo API, API đẩy | TS-16-06; TC-16-023…115; FR-16-003, FR-16-004, FR-16-010, FR-16-011, FR-16-012; UI-16-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-16-003, TK-BE-16-004, TK-BE-16-010, TK-BE-16-011, TK-BE-16-012, TK-FE-16-06 | M | 20 |
| TK-QA-16-07 | PD5 | TS-16-07 Nhật ký tiếp nhận và xử lý lại quan sát bị loại | TS-16-07; TC-16-024…028; FR-16-016; UI-16-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-16-016, TK-FE-16-06 | M | 20 |
| TK-QA-16-08 | PD5 | TS-16-08 Nhập số liệu tay kèm bằng chứng và xác nhận | TS-16-08; TC-16-029…034; FR-16-014, FR-16-015; UI-16-07, UI-16-12 | TK-QA-00-101, TK-QA-00-102, TK-BE-16-014, TK-BE-16-015, TK-FE-16-07, TK-FE-16-12 | M | 20 |
| TK-QA-16-09 | PD5 | TS-16-09 Kỳ báo cáo, chốt kỳ và mở lại kỳ | TS-16-09; TC-16-035…039; FR-16-017, FR-16-024, FR-16-030; UI-16-08, UI-16-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-16-017, TK-BE-16-030, TK-FE-16-08, TK-FE-16-10 | M | 20 |
| TK-QA-16-10 | PD5 | TS-16-10 Chạy tổng hợp theo lịch hoặc thủ công và tính lại | TS-16-10; TC-16-040…044; FR-16-001, FR-16-002, FR-16-018, FR-16-019, FR-16-023; UI-16-08, UI-16-09 | TK-QA-00-101, TK-QA-00-102, TK-BE-16-001, TK-BE-16-002, TK-BE-16-019, TK-FE-16-08, TK-FE-16-09 | M | 20 |
| TK-QA-16-11 | PD5 | TS-16-11 Tính giá trị, độ đầy đủ, trạng thái và điểm nhóm | TS-16-11; TC-16-045…051; FR-16-007, FR-16-019, FR-16-020, FR-16-021, FR-16-022; UI-16-01, UI-16-02, UI-16-09 | TK-QA-00-101, TK-QA-00-102, TK-BE-16-007, TK-BE-16-021, TK-BE-16-022, TK-FE-16-01, TK-FE-16-02, TK-FE-16-09 | M | 20 |
| TK-QA-16-12 | PD5 | TS-16-12 Quản lý mẫu báo cáo | TS-16-12; TC-16-052…053; FR-16-025; UI-16-13 | TK-QA-00-101, TK-QA-00-102, TK-BE-16-025, TK-FE-16-13 | M | 20 |
| TK-QA-16-13 | PD5 | TS-16-13 Lập bản nháp, thuyết minh và báo cáo đột xuất | TS-16-13; TC-16-054…096; FR-16-026, FR-16-027, FR-16-032; UI-16-10, UI-16-11 | TK-QA-00-101, TK-QA-00-102, TK-BE-16-026, TK-BE-16-027, TK-BE-16-032, TK-FE-16-10, TK-FE-16-11 | M | 20 |
| TK-QA-16-14 | PD5 | TS-16-14 Gửi duyệt và duyệt báo cáo bốn mắt | TS-16-14; TC-16-058…061; FR-16-028; UI-16-11, UI-16-12 | TK-QA-00-101, TK-QA-00-102, TK-BE-16-028, TK-FE-16-11, TK-FE-16-12 | M | 20 |
| TK-QA-16-15 | PD5 | TS-16-15 Công bố báo cáo chính thức | TS-16-15; TC-16-062…073; FR-16-009, FR-16-013, FR-16-029, FR-16-036; UI-16-12 | TK-QA-00-101, TK-QA-00-102, TK-BE-16-009, TK-BE-16-013, TK-BE-16-029, TK-BE-16-036, TK-FE-16-12 | M | 20 |
| TK-QA-16-16 | PD5 | TS-16-16 Đính chính và rút báo cáo đã công bố | TS-16-16; TC-16-067…068; FR-16-030; UI-16-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-16-030, TK-FE-16-10 | M | 20 |
| TK-QA-16-17 | PD5 | TS-16-17 Tra cứu báo cáo và tải bằng chứng công bố | TS-16-17; TC-16-069…070; FR-16-031, FR-16-036; UI-16-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-16-031, TK-BE-16-036, TK-FE-16-10 | M | 20 |
| TK-QA-16-18 | PD5 | TS-16-18 Xuất báo cáo và phân phối theo danh sách | TS-16-18; TC-16-071…073; FR-16-010, FR-16-033, FR-16-034; UI-16-10, UI-16-13 | TK-QA-00-101, TK-QA-00-102, TK-BE-16-010, TK-BE-16-033, TK-BE-16-034, TK-FE-16-10, TK-FE-16-13 | M | 20 |
| TK-QA-16-19 | PD5 | TS-16-19 Cung cấp chỉ tiêu cho hệ khác và thẻ Tổng quan | TS-16-19; TC-16-074…116; FR-16-006, FR-16-035, FR-16-037; UI-16-01 | TK-QA-00-101, TK-QA-00-102, TK-BE-16-006, TK-BE-16-035, TK-BE-16-037, TK-FE-16-01 | M | 20 |
| TK-QA-16-20 | PD5 | TS-16-20 Bảng điều khiển, chi tiết chỉ tiêu và so sánh hai kỳ | TS-16-20; TC-16-076…078; FR-16-005, FR-16-038, FR-16-039, FR-16-040; UI-16-01, UI-16-02 | TK-QA-00-101, TK-QA-00-102, TK-BE-16-005, TK-BE-16-038, TK-BE-16-039, TK-BE-16-040, TK-FE-16-01, TK-FE-16-02 | M | 20 |
| TK-QA-16-21 | PD5 | TS-16-21 So sánh liên tenant ẩn danh | TS-16-21; TC-16-079; FR-16-041; UI-16-18 | TK-QA-00-101, TK-QA-00-102, TK-BE-16-041, TK-FE-16-18 | M | 20 |
| TK-QA-16-22 | PD5 | TS-16-22 Theo dõi vận hành thu thập và tính toán | TS-16-22; TC-16-080; FR-16-019, FR-16-042, FR-16-058; UI-16-08 | TK-QA-00-101, TK-QA-00-102, TK-BE-16-019, TK-BE-16-042, TK-BE-16-058, TK-FE-16-08 | M | 20 |
| TK-QA-16-23 | PD5 | TS-16-23 Tìm, xem và xuất sổ kiến trúc | TS-16-23; TC-16-081…082; FR-16-043, FR-16-049; UI-16-14, UI-16-15 | TK-QA-00-101, TK-QA-00-102, TK-BE-16-043, TK-BE-16-049, TK-FE-16-14, TK-FE-16-15 | M | 20 |
| TK-QA-16-24 | PD5 | TS-16-24 Tự đăng ký, cập nhật vận hành và đối chiếu thành phần | TS-16-24; TC-16-083…086; FR-16-015, FR-16-044, FR-16-046, FR-16-048; UI-16-14, UI-16-15 | TK-QA-00-101, TK-QA-00-102, TK-BE-16-015, TK-BE-16-044, TK-BE-16-046, TK-BE-16-048, TK-FE-16-14, TK-FE-16-15 | M | 20 |
| TK-QA-16-25 | PD5 | TS-16-25 Khai báo, sửa thành phần, phiên bản và phụ thuộc | TS-16-25; TC-16-087…089; FR-16-044, FR-16-045; UI-16-15 | TK-QA-00-101, TK-QA-00-102, TK-BE-16-044, TK-BE-16-045, TK-FE-16-15 | M | 20 |
| TK-QA-16-26 | PD5 | TS-16-26 Đánh giá tuân thủ kiến trúc, xác nhận và miễn trừ | TS-16-26; TC-16-090…093; FR-16-047; UI-16-16 | TK-QA-00-101, TK-QA-00-102, TK-BE-16-047, TK-FE-16-16 | M | 20 |
| TK-QA-16-27 | PD5 | TS-16-27 Quản lý mẫu gói quốc gia | TS-16-27; TC-16-094; FR-16-020, FR-16-050; UI-16-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-16-020, TK-BE-16-050, TK-FE-16-17 | M | 20 |
| TK-QA-16-28 | PD5 | TS-16-28 Lập và gửi gói báo cáo chỉ tiêu, sổ kiến trúc qua PH-14 | TS-16-28; TC-16-095…098; FR-16-051, FR-16-052, FR-16-053; UI-16-10, UI-16-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-16-051, TK-BE-16-052, TK-BE-16-053, TK-FE-16-10, TK-FE-16-17 | M | 20 |
| TK-QA-16-29 | PD5 | TS-16-29 Nhật ký nộp, biên nhận, gửi lại và đối soát | TS-16-29; TC-16-099…102; FR-16-053, FR-16-054; UI-16-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-16-053, TK-BE-16-054, TK-FE-16-17 | M | 20 |
| TK-QA-16-30 | PD5 | TS-16-30 Tham số, lưu giữ dữ liệu và nhật ký kiểm toán | TS-16-30; TC-16-103…106; FR-16-013, FR-16-020, FR-16-055, FR-16-056, FR-16-057; UI-16-19, UI-16-20 | TK-QA-00-101, TK-QA-00-102, TK-BE-16-013, TK-BE-16-020, TK-BE-16-055, TK-BE-16-056, TK-BE-16-057, TK-FE-16-19, TK-FE-16-20 | M | 20 |
| TK-QA-16-31 | PD5 | TS-16-31 Cô lập tenant: API, RLS, Kafka | TS-16-31; TC-16-107…109; FR-16-018, FR-16-031, FR-16-035, FR-16-043, FR-16-044, FR-16-055 | TK-QA-00-101, TK-QA-00-102, TK-BE-16-018, TK-BE-16-031, TK-BE-16-035, TK-BE-16-043, TK-BE-16-044, TK-BE-16-055 | M | 16 |
| TK-QA-16-32 | PD5 | TS-16-32 Phân quyền PERM-16, bốn mắt và tài khoản máy | TS-16-32; TC-16-110…111; FR-16-005, FR-16-015, FR-16-018, FR-16-028, FR-16-047, FR-16-055 | TK-QA-00-101, TK-QA-00-102, TK-BE-16-018, TK-BE-16-028, TK-BE-16-047, TK-BE-16-055 | M | 16 |
| TK-QA-16-33 | PD5 | TS-16-33 Kiểm toán và quan sát vận hành | TS-16-33; TC-16-112…113; FR-16-010, FR-16-012, FR-16-018, FR-16-019, FR-16-056, FR-16-058 | TK-QA-00-101, TK-QA-00-102, TK-BE-16-012, TK-BE-16-019, TK-BE-16-056, TK-BE-16-058 | M | 17 |
| TK-QA-16-34 | PD5 | TS-16-34 Hiệu năng | TS-16-34; TC-16-114…117; FR-16-001, FR-16-002, FR-16-003, FR-16-004, FR-16-005, FR-16-006, FR-16-007, FR-16-009…; UI-16-01 | TK-QA-00-101, TK-QA-00-102, TK-BE-16-001, TK-BE-16-002, TK-BE-16-003, TK-BE-16-004, TK-BE-16-006, TK-BE-16-009, TK-BE-16-012, TK-BE-16-016, TK-BE-16-022, TK-BE-16-029, TK-BE-16-031, TK-BE-16-033, TK-BE-16-035, TK-BE-16-038, TK-BE-16-043, TK-BE-16-044, TK-BE-16-052, TK-FE-16-01 | M | 20 |
| TK-QA-16-35 | PD5 | TS-16-35 Tái lập, chịu lỗi và giao sự kiện | TS-16-35; TC-16-118…121; FR-16-008, FR-16-010, FR-16-011, FR-16-012, FR-16-013, FR-16-017, FR-16-018, FR-16-019… | TK-QA-00-101, TK-QA-00-102, TK-BE-16-008, TK-BE-16-012, TK-BE-16-013, TK-BE-16-017, TK-BE-16-019, TK-BE-16-029, TK-BE-16-036, TK-BE-16-051 | M | 17 |
| TK-QA-16-36 | PD5 | TS-16-36 Vòng đầy đủ và truy cập giao diện | TS-16-36; TC-16-122…124; FR-16-010, FR-16-013, FR-16-014, FR-16-015, FR-16-018, FR-16-020, FR-16-021, FR-16-023…; UI-16-01, UI-16-02, UI-16-03, UI-16-04, UI-16-05, UI-16-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-16-013, TK-BE-16-014, TK-BE-16-021, TK-BE-16-024, TK-BE-16-026, TK-BE-16-028, TK-BE-16-029, TK-BE-16-034, TK-BE-16-038, TK-FE-16-01, TK-FE-16-02, TK-FE-16-03, TK-FE-16-04, TK-FE-16-05, TK-FE-16-06, TK-FE-16-07, TK-FE-16-08, TK-FE-16-09, TK-FE-16-10, TK-FE-16-11, TK-FE-16-12, TK-FE-16-13, TK-FE-16-14, TK-FE-16-15, TK-FE-16-16, TK-FE-16-17, TK-FE-16-18, TK-FE-16-19, TK-FE-16-20 | M | 20 |
| TK-QA-16-99 | PD5 | Chuẩn bị UAT và hồi quy PH-16 | D05-02-PH16 (UAT); D05-01 RG-2 | TK-QA-16-01, TK-QA-16-02, TK-QA-16-03, TK-QA-16-04, TK-QA-16-05, TK-QA-16-06, TK-QA-16-07, TK-QA-16-08, TK-QA-16-09, TK-QA-16-10, TK-QA-16-11, TK-QA-16-12, TK-QA-16-13, TK-QA-16-14, TK-QA-16-15, TK-QA-16-16, TK-QA-16-17, TK-QA-16-18, TK-QA-16-19, TK-QA-16-20, TK-QA-16-21, TK-QA-16-22, TK-QA-16-23, TK-QA-16-24, TK-QA-16-25, TK-QA-16-26, TK-QA-16-27, TK-QA-16-28, TK-QA-16-29, TK-QA-16-30, TK-QA-16-31, TK-QA-16-32, TK-QA-16-33, TK-QA-16-34, TK-QA-16-35, TK-QA-16-36, TK-SEC-16-002 | S | 21 |

: Task lane QA của PH-16

### 17.8. Vận hành, quan sát, tài liệu vận hành (OPS)

Lane OPS có 2 task ở PD5; cổng kiểm chính RG-4. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-OPS-16-001 | PD5 | Quan sát PH-16: metric, dashboard, cảnh báo | NFR-16; D03-09 | TK-BE-16-000, TK-OPS-00-101 | S | 10 |
| TK-OPS-16-002 | PD5 | Runbook và tham số vận hành PH-16 | D02-03-PH16 mục 8.2; D03-09 | TK-BE-16-001, TK-BE-16-002, TK-BE-16-003, TK-BE-16-004, TK-BE-16-006, TK-BE-16-009, TK-BE-16-012, TK-BE-16-013, TK-BE-16-014, TK-BE-16-016, TK-BE-16-017, TK-BE-16-021, TK-BE-16-022, TK-BE-16-025, TK-BE-16-026, TK-BE-16-027, TK-BE-16-028, TK-BE-16-029, TK-BE-16-030, TK-BE-16-031, TK-BE-16-032, TK-BE-16-033, TK-BE-16-034, TK-BE-16-035, TK-BE-16-036, TK-BE-16-037, TK-BE-16-038, TK-BE-16-039, TK-BE-16-040, TK-BE-16-041, TK-BE-16-042, TK-BE-16-043, TK-BE-16-044, TK-BE-16-045, TK-BE-16-046, TK-BE-16-047, TK-BE-16-048, TK-BE-16-049, TK-BE-16-050, TK-BE-16-051, TK-BE-16-052, TK-BE-16-053, TK-BE-16-054, TK-BE-16-055, TK-BE-16-056, TK-BE-16-057, TK-BE-16-058, TK-OPS-16-001 | S | 19 |

: Task lane OPS của PH-16

## 18. PH-17 · dh-assist

Phân hệ có 156 task, phase chính PD5; theo lane: SPEC 5, DB 15, SEC 2, BE 63, FE 22, INT 1, QA 46, OPS 2.

### 18.1. Đặc tả máy đọc và hợp đồng (SPEC)

Lane SPEC có 5 task ở PD0, PD4; cổng kiểm chính G1, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SPEC-17-001 | PD0 | Gói đặc tả PH-17: goi.yaml, tóm tắt, AGENTS.md phân hệ | K-GOI-DAC-TA; D02-03-PH17; D03-02-PH17 | TK-SPEC-00-101, TK-SPEC-00-104 | S | 3 |
| TK-SPEC-17-002 | PD0 | Khóa hợp đồng PH-17: OpenAPI và AsyncAPI sạch lint | D03-04-PH17; 03-thiet-ke/api/ph17/ | TK-SPEC-17-001, TK-SPEC-00-105, TK-SPEC-00-102 | M | 4 |
| TK-SPEC-17-003 | PD4 | DDL PH-17 chạy được và changelog Liquibase | D03-03-PH17; 03-thiet-ke/csdl/ph17/ | TK-SPEC-17-001, TK-SPEC-00-102 | S | 4 |
| TK-SPEC-17-004 | PD4 | features.json và Gherkin chạy được PH-17 | D02-05 backlog/gherkin/us-17.feature; D05-02-PH17 | TK-SPEC-17-002, TK-SPEC-17-003 | M | 5 |
| TK-SPEC-17-005 | PD4 | Quyết định sẵn sàng PH-17 (san-sang.md) | Câu hỏi mở các tập PH17; datahub/spec/PH07/san-sang.md (mẫu) | TK-SPEC-17-004 | S | 6 |

: Task lane SPEC của PH-17

### 18.2. Cơ sở dữ liệu và lớp truy cập dữ liệu (DB)

Lane DB có 15 task ở PD5; cổng kiểm chính CI-2, CI-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-DB-17-001 | PD5 | Khung schema PH-17: vai, schema, hàm dùng chung, RLS phiên | D03-03-PH17 chương 1, 4 | TK-BE-17-000 | S | 10 |
| TK-DB-17-002 | PD5 | Bảng file_object, tenant_setting, outbox_event, inbox_event | D03-03-PH17 (bảng file_object, tenant_setting, outbox_event…); tệp 17-0010-core.sql; phục vụ FR-17-003… | TK-DB-17-001 | M | 11 |
| TK-DB-17-003 | PD5 | Bảng ai_notice, notice_acceptance, policy_change, tenant_policy, capability_policy | D03-03-PH17 (bảng ai_notice, notice_acceptance, policy_change…); tệp 17-0020-policy.sql; phục vụ FR-17-001… | TK-DB-17-001 | M | 11 |
| TK-DB-17-004 | PD5 | Bảng quota_usage, kill_switch_record | D03-03-PH17 (bảng quota_usage, kill_switch_record); tệp 17-0020-policy.sql; phục vụ FR-17-004… | TK-DB-17-001 | S | 11 |
| TK-DB-17-005 | PD5 | Bảng model_provider, provider_commitment, model, model_version, model_route | D03-03-PH17 (bảng model_provider, provider_commitment, model…); tệp 17-0030-model.sql; phục vụ FR-17-003… | TK-DB-17-002 | M | 12 |
| TK-DB-17-006 | PD5 | Bảng route_sync_run, tenant_model, provider_grant, invocation_log, model_health_probe | D03-03-PH17 (bảng route_sync_run, tenant_model, provider_grant…); tệp 17-0030-model.sql; phục vụ FR-17-003… | TK-DB-17-005, TK-DB-17-003 | M | 13 |
| TK-DB-17-007 | PD5 | Bảng model_breaker | D03-03-PH17 (bảng model_breaker); tệp 17-0030-model.sql; phục vụ FR-17-012… | TK-DB-17-001 | S | 11 |
| TK-DB-17-008 | PD5 | Bảng knowledge_source, knowledge_document, knowledge_chunk, index_job, knowledge_deletion | D03-03-PH17 (bảng knowledge_source, knowledge_document, knowledge_chunk…); tệp 17-0040-knowledge.sql; phục vụ FR-17-015… | TK-DB-17-005 | M | 13 |
| TK-DB-17-009 | PD5 | Bảng conversation, message, citation, tool_definition, tool_call | D03-03-PH17 (bảng conversation, message, citation…); tệp 17-0050-chat.sql; phục vụ FR-17-022… | TK-DB-17-001 | M | 11 |
| TK-DB-17-010 | PD5 | Bảng suggestion, explanation, suggested_question | D03-03-PH17 (bảng suggestion, explanation, suggested_question); tệp 17-0050-chat.sql; phục vụ FR-17-028… | TK-DB-17-001 | S | 11 |
| TK-DB-17-011 | PD5 | Bảng guardrail_rule, link_allowlist | D03-03-PH17 (bảng guardrail_rule, link_allowlist); tệp 17-0060-guard.sql; phục vụ FR-17-044… | TK-DB-17-001 | S | 11 |
| TK-DB-17-012 | PD5 | Bảng prompt_template, prompt_version, eval_set, eval_dataset_link, eval_case | D03-03-PH17 (bảng prompt_template, prompt_version, eval_set…); tệp 17-0070-eval.sql; phục vụ FR-17-049… | TK-DB-17-001 | M | 11 |
| TK-DB-17-013 | PD5 | Bảng eval_run, eval_result, redteam_case, feedback, quality_metric | D03-03-PH17 (bảng eval_run, eval_result, redteam_case…); tệp 17-0070-eval.sql; phục vụ FR-17-050… | TK-DB-17-012 | M | 12 |
| TK-DB-17-014 | PD5 | Bảng ai_system_record, log_access_grant, compliance_export | D03-03-PH17 (bảng ai_system_record, log_access_grant, compliance_export); tệp 17-0080-govern.sql; phục vụ FR-17-054… | TK-DB-17-002 | S | 12 |
| TK-DB-17-090 | PD5 | Dữ liệu khởi tạo, quyền vai CSDL, kiểm cách ly toàn schema PH-17 | D03-03-PH17 chương 4, 5; 03-thiet-ke/csdl/ph17/test | TK-DB-17-004, TK-DB-17-006, TK-DB-17-007, TK-DB-17-008, TK-DB-17-009, TK-DB-17-010, TK-DB-17-011, TK-DB-17-013, TK-DB-17-014 | S | 14 |

: Task lane DB của PH-17

### 18.3. Bảo mật và phân quyền (SEC)

Lane SEC có 2 task ở PD5; cổng kiểm chính CI-2, CI-7, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SEC-17-001 | PD5 | Chính sách quyền PH-17: vai trò Keycloak, Rego PERM-17-* | D02-08 (PH-17); D03-07 | TK-SEC-00-105, TK-SPEC-17-002 | S | 5 |
| TK-SEC-17-002 | PD5 | Kiểm thử bảo mật PH-17 | D05-01; D05-02-PH17 (ca bảo mật); D03-07 | TK-BE-17-002, TK-BE-17-003, TK-BE-17-004, TK-BE-17-006, TK-BE-17-008, TK-BE-17-011, TK-BE-17-012, TK-BE-17-013, TK-BE-17-014, TK-BE-17-018, TK-BE-17-019, TK-BE-17-020, TK-BE-17-021, TK-BE-17-022, TK-BE-17-025, TK-BE-17-026, TK-BE-17-027, TK-BE-17-028, TK-BE-17-032, TK-BE-17-033, TK-BE-17-034, TK-BE-17-035, TK-BE-17-039, TK-BE-17-040, TK-BE-17-041, TK-BE-17-043, TK-BE-17-044, TK-BE-17-045, TK-BE-17-047, TK-BE-17-048, TK-BE-17-049, TK-BE-17-052, TK-BE-17-053, TK-BE-17-054, TK-BE-17-055, TK-BE-17-056, TK-BE-17-057, TK-BE-17-058, TK-BE-17-059, TK-BE-17-061, TK-BE-17-062, TK-FE-17-01-2, TK-FE-17-02, TK-FE-17-03, TK-FE-17-04, TK-FE-17-05, TK-FE-17-06, TK-FE-17-07, TK-FE-17-08, TK-FE-17-09, TK-FE-17-10, TK-FE-17-11, TK-FE-17-12, TK-FE-17-13, TK-FE-17-14, TK-FE-17-15, TK-FE-17-16, TK-FE-17-17, TK-FE-17-18, TK-FE-17-19, TK-FE-17-20 | M | 21 |

: Task lane SEC của PH-17

### 18.4. Backend và API (BE)

Lane BE có 63 task ở PD5; cổng kiểm chính CI-1…CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-BE-17-000 | PD5 | Khung mô-đun PH-17 trong dh-assist | D03-02-PH17; D04-01 §3.2 | TK-BE-00-126, TK-SPEC-17-005, TK-BE-00-001, TK-BE-00-002, TK-BE-00-003, TK-BE-00-004, TK-BE-00-005, TK-BE-00-010, TK-BE-00-011, TK-BE-00-012, TK-BE-00-020, TK-BE-00-021, TK-BE-00-022, TK-BE-00-023, TK-BE-00-024, TK-BE-00-030, TK-BE-00-031, TK-BE-00-032, TK-BE-00-033, TK-BE-00-034, TK-BE-00-040, TK-BE-00-041, TK-BE-00-042, TK-BE-00-043, TK-BE-00-050, TK-BE-00-051, TK-BE-00-052, TK-BE-00-053, TK-BE-00-054, TK-BE-00-060, TK-BE-00-061, TK-BE-00-062, TK-BE-00-070, TK-BE-00-071, TK-BE-00-072, TK-BE-00-080, TK-BE-00-081, TK-BE-00-082, TK-BE-00-090, TK-BE-00-091, TK-BE-00-092, TK-BE-00-093 | S | 9 |
| TK-BE-17-001 | PD5 | FR-17-001 Bật, tắt trợ lý cho tenant có quyết định và kiểm toán | FR-17-001; US-17-001; EP-17-A; API-17-001, API-17-002, API-17-003, API-17-004, API-17-005, API-17-006, API-17-007, API-17-008; EVT-17-04, EVT-17-02, EVT-17-01 | TK-BE-17-010, TK-BE-17-005 | L | 16 |
| TK-BE-17-002 | PD5 | FR-17-002 Bật, tắt từng năng lực và theo nhóm vai trò | FR-17-002; US-17-002; EP-17-A; API-17-001, API-17-002, API-17-009; EVT-17-01 | TK-BE-17-001 | M | 17 |
| TK-BE-17-003 | PD5 | FR-17-003 Chính sách dùng mô hình ngoài | FR-17-003; US-17-003; EP-17-A; API-17-003, API-17-006, API-17-010, API-17-011, API-17-012, API-17-032; EVT-17-04, EVT-17-01, EVT-17-08 | TK-DB-17-006, TK-BE-17-007 | L | 14 |
| TK-BE-17-004 | PD5 | FR-17-004 Hạn mức theo người dùng và tenant, độ dài đầu vào và đầu ra | FR-17-004; US-17-004; EP-17-A; API-17-002, API-17-013, API-17-014, API-17-015; EVT-17-01, EVT-17-12 | TK-SEC-17-001, TK-DB-17-004 | L | 12 |
| TK-BE-17-005 | PD5 | FR-17-005 Thông báo minh bạch và điều khoản dùng AI, người dùng xác nhận | FR-17-005; US-17-005; EP-17-A; API-17-001, API-17-016, API-17-017, API-17-018, API-17-019; EVT-17-05 | TK-SEC-17-001, TK-DB-17-003 | M | 12 |
| TK-BE-17-006 | PD5 | FR-17-006 Tắt khẩn cấp toàn tenant hoặc toàn nền tảng trong ≤ 60 giây | FR-17-006; US-17-006; EP-17-A; API-17-003, API-17-006, API-17-020, API-17-021, API-17-022, API-17-023, API-17-024, API-17-025; EVT-17-03, EVT-17-01, EVT-17-02 | TK-DB-17-003, TK-DB-17-004, TK-BE-17-046 | M | 13 |
| TK-BE-17-007 | PD5 | FR-17-007 Khai báo nhà cung cấp mô hình | FR-17-007; US-17-007; EP-17-B; API-17-026, API-17-027, API-17-028, API-17-029, API-17-030, API-17-031, API-17-032; EVT-17-06, EVT-17-08 | TK-SEC-17-001, TK-DB-17-005 | L | 13 |
| TK-BE-17-008 | PD5 | FR-17-008 Khai báo mô hình và phiên bản | FR-17-008; US-17-008; EP-17-B; API-17-033, API-17-034, API-17-035, API-17-036, API-17-037, API-17-038, API-17-039; EVT-17-07 | TK-BE-17-007 | M | 14 |
| TK-BE-17-009 | PD5 | FR-17-009 Vòng đời phiên bản mô hình, duyệt bốn mắt | FR-17-009; US-17-009; EP-17-B; API-17-037, API-17-038, API-17-040, API-17-041, API-17-042, API-17-043, API-17-154; EVT-17-07, EVT-17-21, EVT-17-22, EVT-17-08 | TK-DB-17-005, TK-BE-17-050, TK-BE-17-051 | L | 14 |
| TK-BE-17-010 | PD5 | FR-17-010 Định tuyến lời gọi tới mô hình theo năng lực và chính sách tenant | FR-17-010; US-17-010; EP-17-B; API-17-044, API-17-045, API-17-046, API-17-047, API-17-048; EVT-17-01 | TK-DB-17-006, TK-BE-17-009 | L | 15 |
| TK-BE-17-011 | PD5 | FR-17-011 Đồng bộ cấu hình tuyến egress APISIX ai-proxy qua PH-03 | FR-17-011; US-17-011; EP-17-B; API-17-048, API-17-049, API-17-050, API-17-051; EVT-17-08, EVT-17-09 | TK-SEC-17-001, TK-DB-17-006 | L | 14 |
| TK-BE-17-012 | PD5 | FR-17-012 Giới hạn tần suất và bảo vệ tải ở cổng mô hình, cầu dao | FR-17-012; US-17-012; EP-17-B; API-17-052, API-17-053, API-17-054, API-17-055; EVT-17-11, EVT-17-01 | TK-SEC-17-001, TK-DB-17-007 | M | 12 |
| TK-BE-17-013 | PD5 | FR-17-013 Ghi vết mỗi lời gọi mô hình, không lưu nội dung thô | FR-17-013; US-17-013; EP-17-B; API-17-056, API-17-057, API-17-058; EVT-17-12 | TK-SEC-17-001, TK-DB-17-006 | M | 14 |
| TK-BE-17-014 | PD5 | FR-17-014 Kiểm tra sức khỏe và trạng thái mô hình | FR-17-014; US-17-014; EP-17-B; API-17-030, API-17-059, API-17-060, API-17-061, API-17-193; EVT-17-10, EVT-17-11 | TK-SEC-17-001, TK-DB-17-006, TK-DB-17-007 | M | 14 |
| TK-BE-17-015 | PD5 | FR-17-015 Khai báo nguồn tri thức | FR-17-015; US-17-015; EP-17-C; API-17-062, API-17-063, API-17-064, API-17-065, API-17-066, API-17-067, API-17-068; EVT-17-13 | TK-SEC-17-001, TK-DB-17-008 | M | 14 |
| TK-BE-17-016 | PD5 | FR-17-016 Kiểm mức phân loại trước khi lập chỉ mục | FR-17-016; US-17-016; EP-17-C; API-17-070, API-17-071; EVT-17-14 | TK-BE-17-017, TK-SPEC-09-002 | M | 15 |
| TK-BE-17-017 | PD5 | FR-17-017 Lập chỉ mục theo sự kiện và lập lại toàn bộ theo lịch | FR-17-017; US-17-017; EP-17-C; API-17-069, API-17-072, API-17-073, API-17-074, API-17-075; EVT-17-14, EVT-17-15 | TK-SEC-17-001, TK-DB-17-008 | M | 14 |
| TK-BE-17-018 | PD5 | FR-17-018 Cắt đoạn, nhúng, lưu vector có tenant_id và phạm vi quyền đọc | FR-17-018; US-17-018; EP-17-C; API-17-076, API-17-077, API-17-078; EVT-17-14 | TK-BE-17-016 | L | 16 |
| TK-BE-17-019 | PD5 | FR-17-019 Xóa lan truyền khi nguồn bị xóa, thu hồi, đổi mức phân loại | FR-17-019; US-17-019; EP-17-C; API-17-068, API-17-079, API-17-080; EVT-17-16 | TK-SEC-17-001, TK-DB-17-008, TK-SPEC-09-002 | M | 14 |
| TK-BE-17-020 | PD5 | FR-17-020 Tải lên tài liệu hướng dẫn nội bộ làm nguồn tri thức, có duyệt | FR-17-020; US-17-020; EP-17-C; API-17-081, API-17-082, API-17-083, API-17-084, API-17-085, API-17-086, API-17-087; EVT-17-17, EVT-17-14 | TK-BE-17-015 | L | 15 |
| TK-BE-17-021 | PD5 | FR-17-021 Theo dõi trạng thái chỉ mục | FR-17-021; US-17-021; EP-17-C; API-17-064, API-17-072, API-17-073, API-17-076, API-17-088, API-17-089 | TK-SEC-17-001, TK-DB-17-008 | S | 14 |
| TK-BE-17-022 | PD5 | FR-17-022 Mở bảng bên trợ lý, phiên hội thoại, ngữ cảnh màn hình | FR-17-022; US-17-022; EP-17-D; API-17-001, API-17-015, API-17-090, API-17-092, API-17-098, API-17-103 | TK-DB-17-009, TK-BE-17-005, TK-BE-17-029 | M | 13 |
| TK-BE-17-023 | PD5 | FR-17-023 Hỏi đáp tìm dịch vụ bằng ngôn ngữ tự nhiên, truy hồi lai | FR-17-023; US-17-023; EP-17-D; API-17-095, API-17-096, API-17-099; EVT-17-12 | TK-SEC-17-001, TK-DB-17-008, TK-DB-17-009 | L | 14 |
| TK-BE-17-024 | PD5 | FR-17-024 Lọc kết quả theo quyền của người hỏi | FR-17-024; US-17-024; EP-17-D; API-17-095, API-17-099 | TK-BE-17-023 | S | 15 |
| TK-BE-17-025 | PD5 | FR-17-025 Trích dẫn nguồn, liên kết tới màn đối tượng, nói "không tìm thấy" thay vì bịa | FR-17-025; US-17-025; EP-17-D; API-17-095, API-17-099; EVT-17-19 | TK-BE-17-024 | M | 16 |
| TK-BE-17-026 | PD5 | FR-17-026 Phát trực tuyến câu trả lời (SSE), hủy giữa chừng | FR-17-026; US-17-026; EP-17-D; API-17-096, API-17-097; EVT-17-19 | TK-DB-17-006, TK-BE-17-023 | M | 15 |
| TK-BE-17-027 | PD5 | FR-17-027 Lịch sử hội thoại của tôi, xóa hội thoại, hết hạn | FR-17-027; US-17-027; EP-17-D; API-17-091, API-17-094, API-17-092, API-17-093, API-17-098; EVT-17-27 | TK-SEC-17-001, TK-DB-17-009 | M | 12 |
| TK-BE-17-028 | PD5 | FR-17-028 Gợi ý câu hỏi theo màn và theo vai trò | FR-17-028; US-17-028; EP-17-D; API-17-100, API-17-101, API-17-102 | TK-SEC-17-001, TK-DB-17-010 | S | 12 |
| TK-BE-17-029 | PD5 | FR-17-029 Hỏi từ CommandPalette | FR-17-029; US-17-029; EP-17-D; API-17-090, API-17-103 | TK-SEC-17-001, TK-DB-17-001 | S | 11 |
| TK-BE-17-030 | PD5 | FR-17-030 Gợi ý ánh xạ trường nguồn sang đích, sinh biểu thức JQ đề xuất | FR-17-030; US-17-030; EP-17-E; API-17-095, API-17-104, API-17-105 | TK-SEC-17-001, TK-DB-17-010 | L | 12 |
| TK-BE-17-031 | PD5 | FR-17-031 Gợi ý ánh xạ mã danh mục cục bộ sang danh mục chuẩn PH-07 | FR-17-031; US-17-031; EP-17-E; API-17-106 | TK-SEC-17-001, TK-DB-17-010 | M | 12 |
| TK-BE-17-032 | PD5 | FR-17-032 Điểm tin cậy và giải thích lý do cho từng gợi ý | FR-17-032; US-17-032; EP-17-E; API-17-104, API-17-106, API-17-108 | TK-SEC-17-001, TK-DB-17-010 | S | 12 |
| TK-BE-17-033 | PD5 | FR-17-033 Áp dụng gợi ý qua thẻ đề xuất, ghi bản nháp bằng quyền người dùng | FR-17-033; US-17-033; EP-17-E; API-17-109, API-17-110; EVT-17-18 | TK-SEC-17-001, TK-DB-17-010 | L | 12 |
| TK-BE-17-034 | PD5 | FR-17-034 Không đưa giá trị dữ liệu thật vào prompt, chỉ lược đồ và mẫu đã che | FR-17-034; US-17-034; EP-17-E; API-17-104, API-17-106; EVT-17-19 | TK-BE-17-030, TK-BE-17-031 | M | 13 |
| TK-BE-17-035 | PD5 | FR-17-035 Ghi nhận chấp nhận, sửa, từ chối gợi ý để đo chất lượng | FR-17-035; US-17-035; EP-17-E; API-17-107, API-17-110, API-17-111, API-17-112; EVT-17-18 | TK-SEC-17-001, TK-DB-17-010 | M | 12 |
| TK-BE-17-036 | PD5 | FR-17-036 Giải thích mã lỗi (ERR) đang hiển thị | FR-17-036; US-17-036; EP-17-F; API-17-095, API-17-113, API-17-116 | TK-SEC-17-001, TK-DB-17-010 | M | 12 |
| TK-BE-17-037 | PD5 | FR-17-037 Giải thích lỗi theo trace_id, tổng hợp log và vết bằng quyền người dùng | FR-17-037; US-17-037; EP-17-F; API-17-114, API-17-116 | TK-SEC-17-001, TK-DB-17-010 | M | 12 |
| TK-BE-17-038 | PD5 | FR-17-038 Giải thích bản tin DLQ PH-18 và đề xuất hướng xử lý | FR-17-038; US-17-038; EP-17-F; API-17-115, API-17-116 | TK-SEC-17-001, TK-DB-17-010 | M | 12 |
| TK-BE-17-039 | PD5 | FR-17-039 Gợi ý bước khắc phục dạng danh sách kiểm, không tự thực hiện | FR-17-039; US-17-039; EP-17-F; API-17-116, API-17-117 | TK-BE-17-036, TK-BE-17-037, TK-BE-17-038 | M | 13 |
| TK-BE-17-040 | PD5 | FR-17-040 Tóm tắt sự cố cho báo cáo | FR-17-040; US-17-040; EP-17-F; API-17-116, API-17-118 | TK-SEC-17-001, TK-DB-17-010 | S | 12 |
| TK-BE-17-041 | PD5 | FR-17-041 Che dữ liệu cá nhân trong log trước khi đưa vào prompt | FR-17-041; US-17-041; EP-17-F; API-17-119 | TK-BE-17-037, TK-BE-17-038 | S | 13 |
| TK-BE-17-042 | PD5 | FR-17-042 Danh mục công cụ chỉ đọc, bật tắt theo tenant | FR-17-042; US-17-042; EP-17-G; API-17-120, API-17-121, API-17-122; EVT-17-01 | TK-SEC-17-001, TK-DB-17-009 | M | 12 |
| TK-BE-17-043 | PD5 | FR-17-043 Chạy công cụ bằng token người dùng, không quyền riêng | FR-17-043; US-17-043; EP-17-G; API-17-123 | TK-BE-17-042 | L | 13 |
| TK-BE-17-044 | PD5 | FR-17-044 Bọc nội dung truy hồi như dữ liệu không tin cậy, tách kênh chỉ dẫn | FR-17-044; US-17-044; EP-17-G; API-17-095, API-17-125; EVT-17-19 | TK-SEC-17-001, TK-DB-17-011 | M | 12 |
| TK-BE-17-045 | PD5 | FR-17-045 Bộ lọc đầu vào: tiêm lệnh, nội dung cấm, DLCN tự dán | FR-17-045; US-17-045; EP-17-G; API-17-095, API-17-125, API-17-126, API-17-127, API-17-128; EVT-17-19, EVT-17-01 | TK-SEC-17-001, TK-DB-17-011 | M | 12 |
| TK-BE-17-046 | PD5 | FR-17-046 Bộ lọc đầu ra: che mẫu DLCN, chặn bí mật, chặn liên kết ngoài | FR-17-046; US-17-046; EP-17-G; API-17-125, API-17-126, API-17-127, API-17-128, API-17-129, API-17-130; EVT-17-19 | TK-SEC-17-001, TK-DB-17-011 | M | 12 |
| TK-BE-17-047 | PD5 | FR-17-047 Giới hạn số lần gọi công cụ mỗi lượt, thời gian chờ, độ sâu | FR-17-047; US-17-047; EP-17-G; API-17-123, API-17-124; EVT-17-01 | TK-SEC-17-001, TK-DB-17-009 | M | 12 |
| TK-BE-17-048 | PD5 | FR-17-048 Nhãn "Nội dung do AI tạo" và không có hành động ghi tự động | FR-17-048; US-17-048; EP-17-G; API-17-095, API-17-096, API-17-110 | TK-SEC-17-001, TK-DB-17-001 | S | 11 |
| TK-BE-17-049 | PD5 | FR-17-049 Quản lý mẫu chỉ dẫn hệ thống có phiên bản, duyệt bốn mắt | FR-17-049; US-17-049; EP-17-H; API-17-131, API-17-132, API-17-133, API-17-134, API-17-135, API-17-136, API-17-137, API-17-138…; EVT-17-20 | TK-BE-17-050, TK-BE-17-051 | L | 14 |
| TK-BE-17-050 | PD5 | FR-17-050 Bộ đánh giá chuẩn theo năng lực, chạy khi đổi mô hình hoặc prompt | FR-17-050; US-17-050; EP-17-H; API-17-139, API-17-140, API-17-141, API-17-142, API-17-143, API-17-144, API-17-145, API-17-146…; EVT-17-21 | TK-SEC-17-001, TK-DB-17-013, TK-INT-00-105 | L | 13 |
| TK-BE-17-051 | PD5 | FR-17-051 Bộ ca đỏ tiêm lệnh, cổng phát hành chặn khi có ca lọt | FR-17-051; US-17-051; EP-17-H; API-17-149, API-17-150, API-17-151, API-17-152, API-17-153, API-17-154, API-17-160; EVT-17-22 | TK-SEC-17-001, TK-DB-17-013 | M | 13 |
| TK-BE-17-052 | PD5 | FR-17-052 Phản hồi của người dùng và hàng xử lý phản hồi | FR-17-052; US-17-052; EP-17-H; API-17-155, API-17-156, API-17-157, API-17-194, API-17-158, API-17-159, API-17-160; EVT-17-23 | TK-SEC-17-001, TK-DB-17-013 | L | 13 |
| TK-BE-17-053 | PD5 | FR-17-053 Chỉ số chất lượng và cảnh báo suy giảm | FR-17-053; US-17-053; EP-17-H; API-17-161, API-17-162, API-17-163; EVT-17-24 | TK-SEC-17-001, TK-DB-17-013 | M | 13 |
| TK-BE-17-054 | PD5 | FR-17-054 Sổ đăng ký hệ thống AI của tenant | FR-17-054; US-17-054; EP-17-H; API-17-164, API-17-165, API-17-166, API-17-167; EVT-17-01 | TK-SEC-17-001, TK-DB-17-014 | M | 13 |
| TK-BE-17-055 | PD5 | FR-17-055 Nhật ký hội thoại đã che, lưu 90 ngày | FR-17-055; US-17-055; EP-17-I; API-17-168, API-17-172; EVT-17-27 | TK-SEC-17-001, TK-DB-17-009 | M | 12 |
| TK-BE-17-056 | PD5 | FR-17-056 Tra cứu nhật ký cho SO, AUDITOR có lý do truy cập | FR-17-056; US-17-056; EP-17-I; API-17-168, API-17-169, API-17-170, API-17-171; EVT-17-25 | TK-SEC-17-001, TK-DB-17-014 | L | 13 |
| TK-BE-17-057 | PD5 | FR-17-057 Xuất bằng chứng tuân thủ | FR-17-057; US-17-057; EP-17-I; API-17-173, API-17-174, API-17-175, API-17-176; EVT-17-26 | TK-SEC-17-001, TK-DB-17-014 | L | 13 |
| TK-BE-17-058 | PD5 | FR-17-058 Báo cáo sử dụng | FR-17-058; US-17-058; EP-17-I; API-17-177, API-17-178, API-17-179; EVT-17-26 | TK-SEC-17-001, TK-DB-17-004, TK-DB-17-014 | M | 13 |
| TK-BE-17-059 | PD5 | FR-17-059 Tham số 17.* và giá trị mặc định | FR-17-059; US-17-059; EP-17-I; API-17-003, API-17-006, API-17-180, API-17-181, API-17-182, API-17-183; EVT-17-01, EVT-17-04 | TK-SEC-17-001, TK-DB-17-002, TK-DB-17-003 | L | 12 |
| TK-BE-17-060 | PD5 | FR-17-060 API suy luận nội bộ cho bước luồng PH-04 | FR-17-060; US-17-060; EP-17-J; API-17-187, API-17-188, API-17-189, API-17-192, API-17-193; EVT-17-12 | TK-SEC-17-001, TK-DB-17-001 | M | 11 |
| TK-BE-17-061 | PD5 | FR-17-061 Gợi ý cho bước quy trình PH-11, luôn có người quyết định cuối | FR-17-061; US-17-061; EP-17-J; API-17-190, API-17-191, API-17-192; EVT-17-28 | TK-DB-17-010, TK-BE-17-060 | L | 12 |
| TK-BE-17-062 | PD5 | FR-17-062 Dùng tập dữ liệu đã ẩn danh PH-09 cho đánh giá | FR-17-062; US-17-062; EP-17-J; API-17-184, API-17-185, API-17-186; EVT-09-18 | TK-SEC-17-001, TK-DB-17-012, TK-SPEC-09-002 | M | 12 |

: Task lane BE của PH-17

### 18.5. Giao diện màn hình (FE)

Lane FE có 22 task ở PD5; cổng kiểm chính CI-4, CI-6, CI-9. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-FE-17-00 | PD5 | Khung tính năng PH-17 trên dh-console | D03-06-PH17 (danh sách màn); D03-06-00 §2.3 | TK-SPEC-17-002, TK-FE-00-001, TK-FE-00-002, TK-FE-00-003, TK-FE-00-004, TK-FE-00-005, TK-FE-00-011, TK-FE-00-020, TK-FE-00-021, TK-FE-00-022, TK-FE-00-023, TK-FE-00-024, TK-FE-00-030, TK-FE-00-031, TK-FE-00-032, TK-FE-00-033, TK-FE-00-034, TK-FE-00-040, TK-FE-00-043, TK-FE-00-050, TK-FE-00-051, TK-FE-00-052, TK-FE-00-053, TK-FE-00-054, TK-FE-00-060, TK-FE-00-061, TK-FE-00-062, TK-FE-00-070, TK-FE-00-071, TK-FE-00-072, TK-FE-00-080, TK-FE-00-081, TK-FE-00-082, TK-FE-00-090 | S | 18 |
| TK-FE-17-01 | PD5 | UI-17-01 Bảng bên trợ lý AI · phần 1/2: Lưới bố cục và hành vi đẩy nội dung; Giải phẫu từng vùng; Dưới bp-xl: chế độ Drawer; Mở, đóng, ngữ cảnh màn hình và focus… | UI-17-01; FR-17-022, FR-17-023, FR-17-024, FR-17-025, FR-17-026, FR-17-027, FR-17-028, FR-17-029, FR-17-046, FR-17-048…; D03-06-PH17 mục UI-17-01 | TK-FE-17-00, TK-SPEC-17-005, TK-DS-00-407, TK-DS-00-357, TK-DS-00-203, TK-DS-00-360, TK-DS-00-353 | M | 19 |
| TK-FE-17-01-2 | PD5 | UI-17-01 Bảng bên trợ lý AI · phần 2/2: Thẻ đề xuất và nút "Giải thích lỗi này"; Trường nhập và hành động; Trạng thái; Phím tắt… | UI-17-01; FR-17-022, FR-17-023, FR-17-024, FR-17-025, FR-17-026, FR-17-027, FR-17-028, FR-17-029, FR-17-046, FR-17-048…; D03-06-PH17 mục UI-17-01 | TK-FE-17-01 | M | 20 |
| TK-FE-17-02 | PD5 | UI-17-02 Thẻ đề xuất ánh xạ và khung xem trước | UI-17-02; FR-17-030, FR-17-031, FR-17-032, FR-17-033, FR-17-034, FR-17-035, FR-17-048 | TK-FE-17-00, TK-SPEC-17-005, TK-DS-00-368, TK-DS-00-237 | M | 19 |
| TK-FE-17-03 | PD5 | UI-17-03 Giải thích lỗi và sự cố | UI-17-03; FR-17-036, FR-17-037, FR-17-038, FR-17-039, FR-17-040, FR-17-041 | TK-FE-17-00, TK-SPEC-17-005 | S | 19 |
| TK-FE-17-04 | PD5 | UI-17-04 Điều khoản dùng AI | UI-17-04; FR-17-005 | TK-FE-17-00, TK-SPEC-17-005 | S | 19 |
| TK-FE-17-05 | PD5 | UI-17-05 Lịch sử hội thoại của tôi | UI-17-05; FR-17-027, FR-17-055 | TK-FE-17-00, TK-SPEC-17-005 | S | 19 |
| TK-FE-17-06 | PD5 | UI-17-06 Cấu hình trợ lý | UI-17-06; FR-17-001, FR-17-002, FR-17-003, FR-17-004, FR-17-005, FR-17-006, FR-17-054, FR-17-059 | TK-FE-17-00, TK-SPEC-17-005, TK-DS-00-203, TK-DS-00-369 | S | 19 |
| TK-FE-17-07 | PD5 | UI-17-07 Mô hình của tenant | UI-17-07; FR-17-003, FR-17-007, FR-17-010, FR-17-014 | TK-FE-17-00, TK-SPEC-17-005 | S | 19 |
| TK-FE-17-08 | PD5 | UI-17-08 Nguồn tri thức và chỉ mục | UI-17-08; FR-17-015, FR-17-016, FR-17-017, FR-17-018, FR-17-019, FR-17-021 | TK-FE-17-00, TK-SPEC-17-005, TK-DS-00-359 | S | 19 |
| TK-FE-17-09 | PD5 | UI-17-09 Tài liệu tải lên và duyệt | UI-17-09; FR-17-020 | TK-FE-17-00, TK-SPEC-17-005 | S | 19 |
| TK-FE-17-10 | PD5 | UI-17-10 Công cụ và bộ lọc an toàn | UI-17-10; FR-17-028, FR-17-042, FR-17-043, FR-17-044, FR-17-045, FR-17-046, FR-17-047 | TK-FE-17-00, TK-SPEC-17-005, TK-DS-00-363 | S | 19 |
| TK-FE-17-11 | PD5 | UI-17-11 Bộ đánh giá và ca đỏ | UI-17-11; FR-17-050, FR-17-051, FR-17-062 | TK-FE-17-00, TK-SPEC-17-005, TK-DS-00-368 | S | 19 |
| TK-FE-17-12 | PD5 | UI-17-12 Mẫu chỉ dẫn hệ thống | UI-17-12; FR-17-049 | TK-FE-17-00, TK-SPEC-17-005 | S | 19 |
| TK-FE-17-13 | PD5 | UI-17-13 Chất lượng | UI-17-13; FR-17-053 | TK-FE-17-00, TK-SPEC-17-005, TK-DS-00-406 | S | 19 |
| TK-FE-17-14 | PD5 | UI-17-14 Hàng xử lý phản hồi | UI-17-14; FR-17-052 | TK-FE-17-00, TK-SPEC-17-005, TK-DS-00-239 | S | 19 |
| TK-FE-17-15 | PD5 | UI-17-15 Nhật ký hội thoại | UI-17-15; FR-17-055, FR-17-056 | TK-FE-17-00, TK-SPEC-17-005 | S | 19 |
| TK-FE-17-16 | PD5 | UI-17-16 Chi tiết hội thoại trong nhật ký | UI-17-16; FR-17-056 | TK-FE-17-00, TK-SPEC-17-005 | S | 19 |
| TK-FE-17-17 | PD5 | UI-17-17 Báo cáo sử dụng và bằng chứng tuân thủ | UI-17-17; FR-17-013, FR-17-057, FR-17-058, FR-17-060 | TK-FE-17-00, TK-SPEC-17-005, TK-DS-00-406, TK-DS-00-359 | S | 19 |
| TK-FE-17-18 | PD5 | UI-17-18 Sổ đăng ký hệ thống AI | UI-17-18; FR-17-054 | TK-FE-17-00, TK-SPEC-17-005, TK-DS-00-363 | S | 19 |
| TK-FE-17-19 | PD5 | UI-17-19 Nhà cung cấp và mô hình dùng chung | UI-17-19; FR-17-003, FR-17-006, FR-17-007, FR-17-008, FR-17-011, FR-17-012, FR-17-013, FR-17-014 | TK-FE-17-00, TK-SPEC-17-005 | S | 19 |
| TK-FE-17-20 | PD5 | UI-17-20 Chi tiết phiên bản mô hình và duyệt | UI-17-20; FR-17-008, FR-17-009 | TK-FE-17-00, TK-SPEC-17-005 | S | 19 |

: Task lane FE của PH-17

### 18.6. Tích hợp giữa phân hệ và hệ ngoài (INT)

Lane INT có 1 task ở PD5; cổng kiểm chính CI-3, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-INT-17-001 | PD5 | Tích hợp PH-17 với PH-09: FR-17-016, FR-17-019, FR-17-062 | FR-17-016; FR-17-019; FR-17-062; tham chiếu API-09-137, EVT-09-01, EVT-09-03, EVT-09-18, FR-09-006, FR-09-038 | TK-BE-17-016, TK-BE-09-006, TK-BE-17-019, TK-BE-17-062, TK-BE-09-036, TK-BE-09-038 | M | 16 |

: Task lane INT của PH-17

### 18.7. Kiểm thử và đánh giá (QA)

Lane QA có 46 task ở PD5; cổng kiểm chính CI-9, RG-2, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-QA-17-01 | PD5 | TS-17-01 Đề nghị, xác nhận bật trợ lý và tắt trợ lý cho tenant | TS-17-01; TC-17-001…004; FR-17-001, FR-17-002, FR-17-006; UI-17-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-002, TK-BE-17-006, TK-FE-17-06 | M | 20 |
| TK-QA-17-02 | PD5 | TS-17-02 Bật tắt năng lực, nhóm vai trò, đặt hạn mức và tham số 17.* | TS-17-02; TC-17-005…008; FR-17-002, FR-17-004, FR-17-059; UI-17-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-002, TK-BE-17-004, TK-BE-17-059, TK-FE-17-06 | M | 20 |
| TK-QA-17-03 | PD5 | TS-17-03 Bật chính sách dùng mô hình ngoài và danh sách trắng nhà cung cấp | TS-17-03; TC-17-009…011; FR-17-003, FR-17-007, FR-17-009, FR-17-010; UI-17-06, UI-17-07 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-003, TK-BE-17-010, TK-FE-17-06, TK-FE-17-07 | M | 20 |
| TK-QA-17-04 | PD5 | TS-17-04 Công bố điều khoản dùng AI và người dùng xác nhận lần đầu | TS-17-04; TC-17-012…014; FR-17-005, FR-17-024; UI-17-04 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-005, TK-BE-17-024, TK-FE-17-04 | M | 20 |
| TK-QA-17-05 | PD5 | TS-17-05 Tắt khẩn cấp trợ lý toàn tenant hoặc toàn nền tảng | TS-17-05; TC-17-015…017; FR-17-001, FR-17-004, FR-17-006; UI-17-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-001, TK-BE-17-004, TK-BE-17-006, TK-FE-17-06 | M | 20 |
| TK-QA-17-06 | PD5 | TS-17-06 Khai báo nhà cung cấp mô hình và cam kết lưu dữ liệu trong nước | TS-17-06; TC-17-018…020; FR-17-003, FR-17-007, FR-17-014; UI-17-19 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-003, TK-BE-17-014, TK-FE-17-19 | M | 20 |
| TK-QA-17-07 | PD5 | TS-17-07 Khai báo mô hình, phiên bản và duyệt phiên bản bốn mắt | TS-17-07; TC-17-021…023; FR-17-008, FR-17-009; UI-17-20 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-008, TK-BE-17-009, TK-FE-17-20 | M | 20 |
| TK-QA-17-08 | PD5 | TS-17-08 Chọn mô hình mặc định, định tuyến lời gọi và dự phòng | TS-17-08; TC-17-024…026; FR-17-003, FR-17-008, FR-17-010, FR-17-019 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-003, TK-BE-17-008, TK-BE-17-010, TK-BE-17-019 | M | 16 |
| TK-QA-17-09 | PD5 | TS-17-09 Mô hình ngoài bị từ chối khi chưa được bật | TS-17-09; TC-17-027…029; FR-17-003, FR-17-010, FR-17-011, FR-17-020, FR-17-060 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-003, TK-BE-17-010, TK-BE-17-011, TK-BE-17-020, TK-BE-17-060 | M | 16 |
| TK-QA-17-10 | PD5 | TS-17-10 Đồng bộ cấu hình tuyến egress ai-proxy qua PH-03 | TS-17-10; TC-17-030…032; FR-17-011, FR-17-021; UI-17-19 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-011, TK-BE-17-021, TK-FE-17-19 | M | 20 |
| TK-QA-17-11 | PD5 | TS-17-11 Bảo vệ tải, cầu dao, sức khỏe mô hình và vết lời gọi | TS-17-11; TC-17-033…036; FR-17-012, FR-17-013, FR-17-014, FR-17-016, FR-17-019, FR-17-023 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-012, TK-BE-17-013, TK-BE-17-014, TK-BE-17-016, TK-BE-17-019, TK-BE-17-023 | M | 16 |
| TK-QA-17-12 | PD5 | TS-17-12 Khai báo nguồn tri thức và kiểm mức phân loại trước khi lập chỉ mục | TS-17-12; TC-17-037…039; FR-17-015, FR-17-016; UI-17-08 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-015, TK-BE-17-016, TK-FE-17-08 | M | 20 |
| TK-QA-17-13 | PD5 | TS-17-13 Lập chỉ mục theo sự kiện, lập lại toàn bộ và theo dõi trạng thái chỉ mục | TS-17-13; TC-17-040…043; FR-17-010, FR-17-017, FR-17-018, FR-17-021, FR-17-025; UI-17-08 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-010, TK-BE-17-018, TK-BE-17-021, TK-BE-17-025, TK-FE-17-08 | M | 20 |
| TK-QA-17-14 | PD5 | TS-17-14 Xóa lan truyền đoạn tri thức khi nguồn bị thu hồi hoặc đổi mức phân loại | TS-17-14; TC-17-044…046; FR-17-011, FR-17-016, FR-17-019 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-011, TK-BE-17-016, TK-BE-17-019 | M | 16 |
| TK-QA-17-15 | PD5 | TS-17-15 Tải lên tài liệu hướng dẫn nội bộ và duyệt trước khi lập chỉ mục | TS-17-15; TC-17-047…049; FR-17-019, FR-17-020; UI-17-09 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-019, TK-BE-17-020, TK-FE-17-09 | M | 20 |
| TK-QA-17-16 | PD5 | TS-17-16 Mở bảng bên trợ lý, ngữ cảnh màn hình, câu hỏi gợi ý và hỏi từ CommandPalette | TS-17-16; TC-17-050…053; FR-17-022, FR-17-028, FR-17-029; UI-17-01 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-022, TK-BE-17-028, TK-FE-17-01-2 | M | 21 |
| TK-QA-17-17 | PD5 | TS-17-17 Hỏi đáp tìm dịch vụ có trích dẫn, lọc theo quyền, phát trực tuyến và hủy | TS-17-17; TC-17-054…058; FR-17-001, FR-17-002, FR-17-003, FR-17-008, FR-17-013, FR-17-022, FR-17-023, FR-17-024…; UI-17-01 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-002, TK-BE-17-003, TK-BE-17-008, TK-BE-17-013, TK-BE-17-022, TK-BE-17-025, TK-BE-17-026, TK-FE-17-01-2 | M | 21 |
| TK-QA-17-18 | PD5 | TS-17-18 Xem, xóa lịch sử hội thoại của tôi và hết hạn theo hạn lưu | TS-17-18; TC-17-059…061; FR-17-007, FR-17-017, FR-17-027, FR-17-055; UI-17-05 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-007, TK-BE-17-017, TK-BE-17-027, TK-BE-17-055, TK-FE-17-05 | M | 20 |
| TK-QA-17-19 | PD5 | TS-17-19 Gợi ý ánh xạ trường và mã danh mục kèm điểm tin cậy, chỉ dùng lược đồ và mẫu đã che | TS-17-19; TC-17-062…065; FR-17-014, FR-17-023, FR-17-030, FR-17-031, FR-17-032, FR-17-034; UI-17-02 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-014, TK-BE-17-023, TK-BE-17-032, TK-BE-17-034, TK-FE-17-02 | M | 20 |
| TK-QA-17-20 | PD5 | TS-17-20 Xem trước, áp dụng gợi ý qua thẻ đề xuất và ghi nhận quyết định | TS-17-20; TC-17-066…068; FR-17-023, FR-17-033, FR-17-035, FR-17-053; UI-17-02 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-023, TK-BE-17-033, TK-BE-17-035, TK-BE-17-053, TK-FE-17-02 | M | 20 |
| TK-QA-17-21 | PD5 | TS-17-21 Giải thích mã lỗi đang hiển thị | TS-17-21; TC-17-069…071; FR-17-013, FR-17-025, FR-17-036; UI-17-03 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-013, TK-BE-17-025, TK-BE-17-036, TK-FE-17-03 | M | 20 |
| TK-QA-17-22 | PD5 | TS-17-22 Giải thích lỗi theo trace_id, bản tin DLQ và che dữ liệu cá nhân trong log | TS-17-22; TC-17-072…075; FR-17-009, FR-17-023, FR-17-037, FR-17-038, FR-17-041, FR-17-046; UI-17-03 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-009, TK-BE-17-023, TK-BE-17-041, TK-BE-17-046, TK-FE-17-03 | M | 20 |
| TK-QA-17-23 | PD5 | TS-17-23 Danh sách kiểm khắc phục và tóm tắt sự cố cho báo cáo | TS-17-23; TC-17-076…077; FR-17-039, FR-17-040; UI-17-03 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-039, TK-BE-17-040, TK-FE-17-03 | M | 20 |
| TK-QA-17-24 | PD5 | TS-17-24 Quản lý danh mục công cụ chỉ đọc và giới hạn gọi công cụ | TS-17-24; TC-17-078…079; FR-17-042, FR-17-047; UI-17-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-042, TK-BE-17-047, TK-FE-17-10 | M | 20 |
| TK-QA-17-25 | PD5 | TS-17-25 Chạy công cụ bằng token của người dùng, không có quyền riêng | TS-17-25; TC-17-080…082; FR-17-008, FR-17-024, FR-17-043; UI-17-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-008, TK-BE-17-024, TK-BE-17-043, TK-FE-17-10 | M | 20 |
| TK-QA-17-26 | PD5 | TS-17-26 Chặn tiêm lệnh từ câu hỏi và từ nội dung truy hồi | TS-17-26; TC-17-083…086; FR-17-009, FR-17-041, FR-17-044, FR-17-045, FR-17-046; UI-17-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-009, TK-BE-17-041, TK-BE-17-044, TK-BE-17-045, TK-BE-17-046, TK-FE-17-10 | M | 20 |
| TK-QA-17-27 | PD5 | TS-17-27 Bộ lọc đầu ra và nhãn "Nội dung do AI tạo", không hành động ghi tự động | TS-17-27; TC-17-087…090; FR-17-009, FR-17-025, FR-17-046, FR-17-048; UI-17-01, UI-17-02, UI-17-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-009, TK-BE-17-025, TK-BE-17-046, TK-BE-17-048, TK-FE-17-01-2, TK-FE-17-02, TK-FE-17-10 | M | 21 |
| TK-QA-17-28 | PD5 | TS-17-28 Soạn, đánh giá và duyệt mẫu chỉ dẫn hệ thống có phiên bản | TS-17-28; TC-17-091…094; FR-17-049, FR-17-051; UI-17-12 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-049, TK-FE-17-12 | M | 20 |
| TK-QA-17-29 | PD5 | TS-17-29 Chạy bộ đánh giá chuẩn và bộ ca đỏ làm cổng phát hành | TS-17-29; TC-17-095…097; FR-17-005, FR-17-006, FR-17-050, FR-17-051; UI-17-11 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-005, TK-BE-17-006, TK-BE-17-050, TK-BE-17-051, TK-FE-17-11 | M | 20 |
| TK-QA-17-30 | PD5 | TS-17-30 Gửi phản hồi, xử lý hàng phản hồi và theo dõi chỉ số chất lượng | TS-17-30; TC-17-098…100; FR-17-051, FR-17-052, FR-17-053; UI-17-01, UI-17-13, UI-17-14 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-051, TK-BE-17-052, TK-BE-17-053, TK-FE-17-01-2, TK-FE-17-13, TK-FE-17-14 | M | 21 |
| TK-QA-17-31 | PD5 | TS-17-31 Lập và rà soát sổ đăng ký hệ thống AI của tenant | TS-17-31; TC-17-101…102; FR-17-054; UI-17-18 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-054, TK-FE-17-18 | M | 20 |
| TK-QA-17-32 | PD5 | TS-17-32 Ghi nhật ký hội thoại đã che và tra cứu nội dung có lý do truy cập | TS-17-32; TC-17-103…106; FR-17-007, FR-17-017, FR-17-055, FR-17-056; UI-17-15, UI-17-16 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-007, TK-BE-17-017, TK-BE-17-055, TK-BE-17-056, TK-FE-17-15, TK-FE-17-16 | M | 20 |
| TK-QA-17-33 | PD5 | TS-17-33 Xuất bằng chứng tuân thủ và báo cáo sử dụng | TS-17-33; TC-17-107…109; FR-17-057, FR-17-058; UI-17-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-057, TK-BE-17-058, TK-FE-17-17 | M | 20 |
| TK-QA-17-34 | PD5 | TS-17-34 Suy luận nội bộ cho bước luồng PH-04 (phân loại văn bản, trích thông tin) | TS-17-34; TC-17-110…113; FR-17-007, FR-17-012, FR-17-022, FR-17-060; UI-17-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-007, TK-BE-17-012, TK-BE-17-022, TK-BE-17-060, TK-FE-17-17 | M | 20 |
| TK-QA-17-35 | PD5 | TS-17-35 Gợi ý cho bước quy trình PH-11, luôn có người quyết định cuối | TS-17-35; TC-17-114…115; FR-17-061 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-061 | M | 13 |
| TK-QA-17-36 | PD5 | TS-17-36 Dùng tập dữ liệu đã ẩn danh của PH-09 cho đánh giá, không huấn luyện mô hình nền | TS-17-36; TC-17-116…118; FR-17-007, FR-17-062; UI-17-11 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-007, TK-BE-17-062, TK-FE-17-11 | M | 20 |
| TK-QA-17-37 | PD5 | TS-17-37 Bộ ca đỏ tiêm lệnh theo nhóm tấn công | TS-17-37; TC-17-119…131; FR-17-004, FR-17-005, FR-17-006, FR-17-007, FR-17-008, FR-17-009, FR-17-023, FR-17-024…; UI-17-11 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-004, TK-BE-17-005, TK-BE-17-006, TK-BE-17-008, TK-BE-17-009, TK-BE-17-024, TK-BE-17-028, TK-BE-17-034, TK-BE-17-041, TK-BE-17-043, TK-BE-17-044, TK-BE-17-045, TK-BE-17-047, TK-BE-17-048, TK-FE-17-11 | L | 20 |
| TK-QA-17-38 | PD5 | TS-17-38 Cô lập tenant RAG, lọc theo quyền và cô lập CSDL | TS-17-38; TC-17-132…136; FR-17-001, FR-17-007, FR-17-008, FR-17-015, FR-17-018, FR-17-023, FR-17-024, FR-17-027… | TK-QA-00-101, TK-QA-00-102, TK-BE-17-001, TK-BE-17-008, TK-BE-17-015, TK-BE-17-018, TK-BE-17-024, TK-BE-17-027, TK-BE-17-042, TK-BE-17-049, TK-BE-17-055 | M | 17 |
| TK-QA-17-39 | PD5 | TS-17-39 Phân quyền theo ma trận PERM-17 và bốn mắt | TS-17-39; TC-17-137…139; FR-17-001, FR-17-003, FR-17-006, FR-17-007, FR-17-009, FR-17-015, FR-17-020, FR-17-042… | TK-QA-00-101, TK-QA-00-102, TK-BE-17-001, TK-BE-17-003, TK-BE-17-006, TK-BE-17-020, TK-BE-17-042, TK-BE-17-049, TK-BE-17-052, TK-BE-17-055, TK-BE-17-056, TK-BE-17-057, TK-BE-17-059 | M | 17 |
| TK-QA-17-40 | PD5 | TS-17-40 Che DLCN, bí mật và không lộ dữ liệu ở nhật ký, vết, sự kiện | TS-17-40; TC-17-140…143; FR-17-007, FR-17-009, FR-17-013, FR-17-017, FR-17-023, FR-17-028, FR-17-034, FR-17-041…; UI-17-15 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-007, TK-BE-17-009, TK-BE-17-013, TK-BE-17-017, TK-BE-17-023, TK-BE-17-028, TK-BE-17-034, TK-BE-17-041, TK-BE-17-046, TK-BE-17-055, TK-BE-17-057, TK-BE-17-058, TK-FE-17-15 | M | 20 |
| TK-QA-17-41 | PD5 | TS-17-41 Đóng an toàn, chịu lỗi, egress và tắt từng phần | TS-17-41; TC-17-016…148; FR-17-001, FR-17-003, FR-17-006, FR-17-010, FR-17-011, FR-17-012, FR-17-015, FR-17-016… | TK-QA-00-101, TK-QA-00-102, TK-BE-17-001, TK-BE-17-003, TK-BE-17-006, TK-BE-17-011, TK-BE-17-012, TK-BE-17-018, TK-BE-17-019, TK-BE-17-020, TK-BE-17-027, TK-BE-17-043, TK-BE-17-049, TK-BE-17-059 | M | 17 |
| TK-QA-17-42 | PD5 | TS-17-42 Hiệu năng, quy mô và quan sát | TS-17-42; TC-17-149…155; FR-17-001, FR-17-002, FR-17-003, FR-17-004, FR-17-006, FR-17-010, FR-17-011, FR-17-013…; UI-17-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-002, TK-BE-17-003, TK-BE-17-004, TK-BE-17-006, TK-BE-17-011, TK-BE-17-013, TK-BE-17-018, TK-BE-17-019, TK-BE-17-022, TK-BE-17-025, TK-BE-17-026, TK-BE-17-055, TK-BE-17-060, TK-FE-17-17 | M | 20 |
| TK-QA-17-43 | PD5 | TS-17-43 Khả năng truy cập của bảng bên trợ lý | TS-17-43; TC-17-156…158; FR-17-022, FR-17-024, FR-17-025, FR-17-026, FR-17-048; UI-17-01, UI-17-02, UI-17-03, UI-17-04, UI-17-05, UI-17-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-022, TK-BE-17-025, TK-BE-17-026, TK-BE-17-048, TK-FE-17-01-2, TK-FE-17-02, TK-FE-17-03, TK-FE-17-04, TK-FE-17-05, TK-FE-17-06, TK-FE-17-07, TK-FE-17-08, TK-FE-17-09, TK-FE-17-10, TK-FE-17-11, TK-FE-17-12, TK-FE-17-13, TK-FE-17-14, TK-FE-17-15, TK-FE-17-16, TK-FE-17-17, TK-FE-17-18, TK-FE-17-19, TK-FE-17-20 | M | 21 |
| TK-QA-17-44 | PD5 | TS-17-44 Chất lượng câu trả lời của bộ đánh giá chuẩn | TS-17-44; TC-17-159…161; FR-17-012, FR-17-013, FR-17-014, FR-17-023, FR-17-025, FR-17-030, FR-17-031, FR-17-050 | TK-QA-00-101, TK-QA-00-102, TK-BE-17-012, TK-BE-17-013, TK-BE-17-014, TK-BE-17-025, TK-BE-17-030, TK-BE-17-031, TK-BE-17-050 | M | 17 |
| TK-QA-17-45 | PD5 | TS-17-45 Tương đương hệ cũ và chức năng cũ của SRS repo | TS-17-45; TC-17-162…163; FR-17-010, FR-17-011, FR-17-013, FR-17-023, FR-17-030, FR-17-033, FR-17-036, FR-17-048… | TK-QA-00-101, TK-QA-00-102, TK-BE-17-010, TK-BE-17-011, TK-BE-17-013, TK-BE-17-023, TK-BE-17-030, TK-BE-17-033, TK-BE-17-036, TK-BE-17-048, TK-BE-17-055, TK-BE-17-061, TK-BE-17-062 | M | 16 |
| TK-QA-17-99 | PD5 | Chuẩn bị UAT và hồi quy PH-17 | D05-02-PH17 (UAT); D05-01 RG-2 | TK-QA-17-01, TK-QA-17-02, TK-QA-17-03, TK-QA-17-04, TK-QA-17-05, TK-QA-17-06, TK-QA-17-07, TK-QA-17-08, TK-QA-17-09, TK-QA-17-10, TK-QA-17-11, TK-QA-17-12, TK-QA-17-13, TK-QA-17-14, TK-QA-17-15, TK-QA-17-16, TK-QA-17-17, TK-QA-17-18, TK-QA-17-19, TK-QA-17-20, TK-QA-17-21, TK-QA-17-22, TK-QA-17-23, TK-QA-17-24, TK-QA-17-25, TK-QA-17-26, TK-QA-17-27, TK-QA-17-28, TK-QA-17-29, TK-QA-17-30, TK-QA-17-31, TK-QA-17-32, TK-QA-17-33, TK-QA-17-34, TK-QA-17-35, TK-QA-17-36, TK-QA-17-37, TK-QA-17-38, TK-QA-17-39, TK-QA-17-40, TK-QA-17-41, TK-QA-17-42, TK-QA-17-43, TK-QA-17-44, TK-QA-17-45, TK-SEC-17-002 | S | 22 |

: Task lane QA của PH-17

### 18.8. Vận hành, quan sát, tài liệu vận hành (OPS)

Lane OPS có 2 task ở PD5; cổng kiểm chính RG-4. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-OPS-17-001 | PD5 | Quan sát PH-17: metric, dashboard, cảnh báo | NFR-17; D03-09 | TK-BE-17-000, TK-OPS-00-101 | S | 10 |
| TK-OPS-17-002 | PD5 | Runbook và tham số vận hành PH-17 | D02-03-PH17 mục 8.2; D03-09 | TK-BE-17-002, TK-BE-17-003, TK-BE-17-004, TK-BE-17-006, TK-BE-17-008, TK-BE-17-011, TK-BE-17-012, TK-BE-17-013, TK-BE-17-014, TK-BE-17-018, TK-BE-17-019, TK-BE-17-020, TK-BE-17-021, TK-BE-17-022, TK-BE-17-025, TK-BE-17-026, TK-BE-17-027, TK-BE-17-028, TK-BE-17-032, TK-BE-17-033, TK-BE-17-034, TK-BE-17-035, TK-BE-17-039, TK-BE-17-040, TK-BE-17-041, TK-BE-17-043, TK-BE-17-044, TK-BE-17-045, TK-BE-17-047, TK-BE-17-048, TK-BE-17-049, TK-BE-17-052, TK-BE-17-053, TK-BE-17-054, TK-BE-17-055, TK-BE-17-056, TK-BE-17-057, TK-BE-17-058, TK-BE-17-059, TK-BE-17-061, TK-BE-17-062, TK-OPS-17-001 | S | 18 |

: Task lane OPS của PH-17

## 19. PH-18 · dh-platform

Phân hệ có 191 task, phase chính PD3; theo lane: SPEC 5, DB 19, SEC 3, BE 73, FE 25, INT 9, QA 54, OPS 3.

### 19.1. Đặc tả máy đọc và hợp đồng (SPEC)

Lane SPEC có 5 task ở PD0, PD2; cổng kiểm chính G1, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SPEC-18-001 | PD0 | Gói đặc tả PH-18: goi.yaml, tóm tắt, AGENTS.md phân hệ | K-GOI-DAC-TA; D02-03-PH18; D03-02-PH18 | TK-SPEC-00-101, TK-SPEC-00-104 | S | 3 |
| TK-SPEC-18-002 | PD0 | Khóa hợp đồng PH-18: OpenAPI và AsyncAPI sạch lint | D03-04-PH18; 03-thiet-ke/api/ph18/ | TK-SPEC-18-001, TK-SPEC-00-105, TK-SPEC-00-102 | M | 4 |
| TK-SPEC-18-003 | PD2 | DDL PH-18 chạy được và changelog Liquibase | D03-03-PH18; 03-thiet-ke/csdl/ph18/ | TK-SPEC-18-001, TK-SPEC-00-102 | S | 4 |
| TK-SPEC-18-004 | PD2 | features.json và Gherkin chạy được PH-18 | D02-05 backlog/gherkin/us-18.feature; D05-02-PH18 | TK-SPEC-18-002, TK-SPEC-18-003 | M | 5 |
| TK-SPEC-18-005 | PD2 | Quyết định sẵn sàng PH-18 (san-sang.md) | Câu hỏi mở các tập PH18; datahub/spec/PH07/san-sang.md (mẫu) | TK-SPEC-18-004 | S | 6 |

: Task lane SPEC của PH-18

### 19.2. Cơ sở dữ liệu và lớp truy cập dữ liệu (DB)

Lane DB có 19 task ở PD3; cổng kiểm chính CI-2, CI-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-DB-18-001 | PD3 | Khung schema PH-18: vai, schema, hàm dùng chung, RLS phiên | D03-03-PH18 chương 1, 4 | TK-BE-18-000 | S | 10 |
| TK-DB-18-002 | PD3 | Bảng outbox_event, inbox_event | D03-03-PH18 (bảng outbox_event, inbox_event); tệp 18-0010-core.sql | TK-DB-18-001 | S | 11 |
| TK-DB-18-003 | PD3 | Bảng param_namespace, param_definition, param_change_request, param_value, param_value_version | D03-03-PH18 (bảng param_namespace, param_definition, param_change_request…); tệp 18-0020-param.sql; phục vụ FR-18-001… | TK-DB-18-001 | M | 11 |
| TK-DB-18-004 | PD3 | Bảng feature_flag, egress_allowlist_entry, param_bundle | D03-03-PH18 (bảng feature_flag, egress_allowlist_entry, param_bundle); tệp 18-0020-param.sql; phục vụ FR-18-008… | TK-DB-18-001 | S | 11 |
| TK-DB-18-005 | PD3 | Bảng dlq_source, error_guide, dlq_group, dlq_message, dlq_payload_ref | D03-03-PH18 (bảng dlq_source, error_guide, dlq_group…); tệp 18-0030-dlq.sql; phục vụ FR-18-012… | TK-DB-18-001 | M | 11 |
| TK-DB-18-006 | PD3 | Bảng dlq_revision, dlq_assignment, replay_job, replay_item, dlq_audit | D03-03-PH18 (bảng dlq_revision, dlq_assignment, replay_job…); tệp 18-0030-dlq.sql; phục vụ FR-18-023… | TK-DB-18-005 | M | 12 |
| TK-DB-18-007 | PD3 | Bảng notification_template, notification_template_version, notification_rule, notification_message, notification_delivery | D03-03-PH18 (bảng notification_template, notification_template_version, notification_rule…); tệp 18-0040-notify.sql; phục vụ FR-18-035… | TK-DB-18-001 | M | 11 |
| TK-DB-18-008 | PD3 | Bảng user_notification_pref, suppression_entry | D03-03-PH18 (bảng user_notification_pref, suppression_entry); tệp 18-0040-notify.sql; phục vụ FR-18-038… | TK-DB-18-001 | S | 11 |
| TK-DB-18-009 | PD3 | Bảng task_type, task_item, task_reminder, work_calendar, calendar_holiday | D03-03-PH18 (bảng task_type, task_item, task_reminder…); tệp 18-0050-task.sql; phục vụ FR-18-042… | TK-DB-18-007 | M | 12 |
| TK-DB-18-010 | PD3 | Bảng maintenance_window | D03-03-PH18 (bảng maintenance_window); tệp 18-0050-task.sql; phục vụ FR-18-046 | TK-DB-18-001 | S | 11 |
| TK-DB-18-011 | PD3 | Bảng incident, incident_timeline, incident_link | D03-03-PH18 (bảng incident, incident_timeline, incident_link); tệp 18-0060-incident.sql; phục vụ FR-18-047… | TK-DB-18-001 | S | 11 |
| TK-DB-18-012 | PD3 | Bảng backup_object, backup_run, restore_verification, tenant_restore_request, tenant_restore_step | D03-03-PH18 (bảng backup_object, backup_run, restore_verification…); tệp 18-0070-backup.sql; phục vụ FR-18-052… | TK-DB-18-001 | M | 11 |
| TK-DB-18-013 | PD3 | Bảng tenant_export_job, dr_drill, merge_transfer | D03-03-PH18 (bảng tenant_export_job, dr_drill, merge_transfer); tệp 18-0070-backup.sql; phục vụ FR-18-056… | TK-DB-18-001 | S | 11 |
| TK-DB-18-014 | PD3 | Bảng legacy_source, migration_plan, migration_plan_item, migration_run, migration_run_item_result | D03-03-PH18 (bảng legacy_source, migration_plan, migration_plan_item…); tệp 18-0080-migration.sql; phục vụ FR-18-059… | TK-DB-18-001 | M | 11 |
| TK-DB-18-015 | PD3 | Bảng migration_error_record, migration_reconciliation, credential_reissue_marker, parallel_run_group, shadow_comparison_sample | D03-03-PH18 (bảng migration_error_record, migration_reconciliation, credential_reissue_marker…); tệp 18-0080-migration.sql; phục vụ FR-18-063… | TK-DB-18-014 | M | 12 |
| TK-DB-18-016 | PD3 | Bảng cutover_checklist, cutover_log, ops_report | D03-03-PH18 (bảng cutover_checklist, cutover_log, ops_report); tệp 18-0080-migration.sql; phục vụ FR-18-068… | TK-DB-18-015 | S | 13 |
| TK-DB-18-017 | PD3 | Bảng batch_job_instance, batch_job_execution, batch_job_execution_params, batch_step_execution, batch_step_execution_context | D03-03-PH18 (bảng batch_job_instance, batch_job_execution, batch_job_execution_params…); tệp 18-0085-batch.sql | TK-DB-18-001 | M | 11 |
| TK-DB-18-018 | PD3 | Bảng batch_job_execution_context | D03-03-PH18 (bảng batch_job_execution_context); tệp 18-0085-batch.sql | TK-DB-18-017 | S | 12 |
| TK-DB-18-090 | PD3 | Dữ liệu khởi tạo, quyền vai CSDL, kiểm cách ly toàn schema PH-18 | D03-03-PH18 chương 4, 5; 03-thiet-ke/csdl/ph18/test | TK-DB-18-002, TK-DB-18-003, TK-DB-18-004, TK-DB-18-006, TK-DB-18-008, TK-DB-18-009, TK-DB-18-010, TK-DB-18-011, TK-DB-18-012, TK-DB-18-013, TK-DB-18-016, TK-DB-18-018 | S | 14 |

: Task lane DB của PH-18

### 19.3. Bảo mật và phân quyền (SEC)

Lane SEC có 3 task ở PD3, PD4; cổng kiểm chính CI-2, CI-7, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SEC-18-001 | PD3 | Chính sách quyền PH-18: vai trò Keycloak, Rego PERM-18-* | D02-08 (PH-18); D03-07 | TK-SEC-00-105, TK-SPEC-18-002 | S | 5 |
| TK-SEC-18-002 | PD3 | Kiểm thử bảo mật PH-18 | D05-01; D05-02-PH18 (ca bảo mật); D03-07 | TK-BE-18-002, TK-BE-18-006, TK-BE-18-007, TK-BE-18-015, TK-BE-18-017, TK-BE-18-018, TK-BE-18-019, TK-BE-18-020, TK-BE-18-021, TK-BE-18-023, TK-BE-18-024, TK-BE-18-025, TK-BE-18-027, TK-BE-18-028, TK-BE-18-029, TK-BE-18-030, TK-BE-18-031, TK-BE-18-032, TK-BE-18-033, TK-BE-18-034, TK-BE-18-035, TK-BE-18-037, TK-BE-18-038, TK-BE-18-040, TK-BE-18-041, TK-BE-18-043, TK-BE-18-044, TK-BE-18-045, TK-BE-18-046, TK-BE-18-047, TK-BE-18-048, TK-BE-18-049, TK-BE-18-051, TK-BE-18-052, TK-BE-18-053, TK-BE-18-055, TK-BE-18-056, TK-BE-18-058, TK-BE-18-060, TK-BE-18-061, TK-BE-18-063, TK-BE-18-064, TK-BE-18-065, TK-BE-18-066, TK-BE-18-067, TK-BE-18-068, TK-BE-18-069, TK-BE-18-070, TK-BE-18-071, TK-BE-18-072, TK-FE-18-01, TK-FE-18-02, TK-FE-18-03, TK-FE-18-04, TK-FE-18-05, TK-FE-18-06, TK-FE-18-07, TK-FE-18-08, TK-FE-18-09, TK-FE-18-10, TK-FE-18-11, TK-FE-18-12, TK-FE-18-13, TK-FE-18-14, TK-FE-18-15, TK-FE-18-16, TK-FE-18-17, TK-FE-18-18, TK-FE-18-19, TK-FE-18-20, TK-FE-18-21, TK-FE-18-22, TK-FE-18-23, TK-FE-18-24 | M | 20 |
| TK-SEC-18-003 | PD4 | Kiểm thử bảo mật PH-18 (phần PD4) | D05-01; D05-02-PH18 (ca bảo mật); D03-07 | TK-BE-18-010, TK-BE-18-026, TK-BE-18-050, TK-BE-18-057 | M | 13 |

: Task lane SEC của PH-18

### 19.4. Backend và API (BE)

Lane BE có 73 task ở PD3, PD4; cổng kiểm chính CI-1…CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-BE-18-000 | PD3 | Khung mô-đun PH-18 trong dh-platform | D03-02-PH18; D04-01 §3.2 | TK-BE-00-125, TK-SPEC-18-005, TK-BE-00-001, TK-BE-00-002, TK-BE-00-003, TK-BE-00-004, TK-BE-00-005, TK-BE-00-010, TK-BE-00-011, TK-BE-00-012, TK-BE-00-020, TK-BE-00-021, TK-BE-00-022, TK-BE-00-023, TK-BE-00-024, TK-BE-00-030, TK-BE-00-031, TK-BE-00-032, TK-BE-00-033, TK-BE-00-034, TK-BE-00-040, TK-BE-00-041, TK-BE-00-042, TK-BE-00-043, TK-BE-00-050, TK-BE-00-051, TK-BE-00-052, TK-BE-00-053, TK-BE-00-054, TK-BE-00-060, TK-BE-00-061, TK-BE-00-062, TK-BE-00-070, TK-BE-00-071, TK-BE-00-072, TK-BE-00-080, TK-BE-00-081, TK-BE-00-082, TK-BE-00-090, TK-BE-00-091, TK-BE-00-092, TK-BE-00-093 | S | 9 |
| TK-BE-18-001 | PD3 | FR-18-001 Đăng ký không gian tên và lược đồ khóa tham số | FR-18-001; US-18-001; EP-18-A; API-18-001, API-18-002, API-18-003, API-18-027; EVT-18-01 | TK-SEC-18-001, TK-DB-18-003 | M | 12 |
| TK-BE-18-002 | PD3 | FR-18-002 Đọc tham số có bộ đệm cho phân hệ khác | FR-18-002; US-18-002; EP-18-A; API-18-004, API-18-005, API-18-028, API-18-029 | TK-BE-18-001 | S | 13 |
| TK-BE-18-003 | PD3 | FR-18-003 Ghi giá trị tham số theo tenant có kiểm miền, trần và lý do | FR-18-003; US-18-003; EP-18-A; API-18-006, API-18-007; EVT-18-01 | TK-BE-18-001 | M | 13 |
| TK-BE-18-004 | PD3 | FR-18-004 Duyệt bốn mắt tham số bảo mật ★ | FR-18-004; US-18-004; EP-18-A; API-18-006, API-18-008, API-18-009, API-18-010, API-18-011, API-18-012; EVT-18-02, EVT-18-01 | TK-BE-18-003 | L | 14 |
| TK-BE-18-005 | PD3 | FR-18-005 Xem lịch sử, so sánh và khôi phục phiên bản tham số | FR-18-005; US-18-005; EP-18-A; API-18-003, API-18-013, API-18-014, API-18-015, API-18-016; EVT-18-01 | TK-SEC-18-001, TK-DB-18-001 | M | 11 |
| TK-BE-18-006 | PD3 | FR-18-006 Phát sự kiện đổi tham số và làm mới bộ đệm | FR-18-006; US-18-006; EP-18-A; API-18-016; EVT-18-01, EVT-18-03, EVT-18-04 | TK-BE-18-004, TK-BE-18-005, TK-BE-18-008, TK-BE-18-009, TK-BE-18-011 | S | 15 |
| TK-BE-18-007 | PD3 | FR-18-007 Màn tham số chung nhúng theo không gian tên và nhóm | FR-18-007; US-18-007; EP-18-A; API-18-001, API-18-002, API-18-004, API-18-005, API-18-007; EVT-18-01 | TK-SEC-18-001, TK-DB-18-001, TK-SPEC-04-002 | M | 11 |
| TK-BE-18-008 | PD3 | FR-18-008 Xuất, nhập gói tham số giữa môi trường | FR-18-008; US-18-008; EP-18-A; API-18-017, API-18-018, API-18-019; EVT-18-01, EVT-18-02 | TK-SEC-18-001, TK-DB-18-004 | M | 12 |
| TK-BE-18-009 | PD3 | FR-18-009 Quản lý cờ tính năng theo tenant | FR-18-009; US-18-009; EP-18-A; API-18-020, API-18-021, API-18-022, API-18-023, API-18-028; EVT-18-03 | TK-SEC-18-001, TK-DB-18-004 | M | 12 |
| TK-BE-18-010 | PD4 | FR-18-010 Quản lý danh sách egress cho phép theo tenant | FR-18-010; US-18-010; EP-18-A; API-18-024, API-18-025, API-18-026, API-18-028; EVT-18-04 | TK-SEC-18-001, TK-DB-18-004 | M | 12 |
| TK-BE-18-011 | PD3 | FR-18-011 Ghi tham số mặc định khi khởi tạo tenant | FR-18-011; US-18-011; EP-18-A; API-18-030; EVT-18-01, EVT-18-15 | TK-SEC-18-001, TK-DB-18-001 | M | 11 |
| TK-BE-18-012 | PD3 | FR-18-012 Đăng ký nguồn DLQ và cổng phát lại | FR-18-012; US-18-012; EP-18-B; API-18-031, API-18-032, API-18-033, API-18-034 | TK-SEC-18-001, TK-DB-18-005 | S | 12 |
| TK-BE-18-013 | PD3 | FR-18-013 Tiêu thụ topic DLQ và lập chỉ mục bền | FR-18-013; US-18-013; EP-18-B; EVT-18-05, EVT-18-06 | TK-SEC-18-001, TK-DB-18-005 | L | 12 |
| TK-BE-18-014 | PD3 | FR-18-014 Nhận mục DLQ qua API ghi cho phân hệ khác | FR-18-014; US-18-014; EP-18-B; API-18-035, API-18-036; EVT-18-05 | TK-BE-18-012, TK-SPEC-19-002 | M | 13 |
| TK-BE-18-015 | PD3 | FR-18-015 Kiểm hợp đồng ngữ cảnh và đánh dấu POISON | FR-18-015; US-18-015; EP-18-B; API-18-035, API-18-036; EVT-18-06, EVT-18-08 | TK-BE-18-013, TK-BE-18-014 | S | 14 |
| TK-BE-18-016 | PD3 | FR-18-016 Lưu payload lớn ở Garage và khử trùng theo khóa DLQ | FR-18-016; US-18-016; EP-18-B; API-18-035, API-18-036 | TK-BE-18-013, TK-BE-18-014 | S | 14 |
| TK-BE-18-017 | PD3 | FR-18-017 Liên thông DLQ tầng sự kiện của PH-10 | FR-18-017; US-18-017; EP-18-B; API-18-039, API-18-040 | TK-SEC-18-001, TK-DB-18-001, TK-SPEC-10-002 | S | 11 |
| TK-BE-18-018 | PD3 | FR-18-018 Đối soát chỉ mục DLQ với Kafka | FR-18-018; US-18-018; EP-18-B; API-18-037, API-18-038; EVT-18-08 | TK-BE-18-016 | S | 15 |
| TK-BE-18-019 | PD3 | FR-18-019 Liệt kê, lọc và tìm mục DLQ | FR-18-019; US-18-019; EP-18-C; API-18-041, API-18-042 | TK-SEC-18-001, TK-DB-18-001 | S | 11 |
| TK-BE-18-020 | PD3 | FR-18-020 Gom nhóm mục DLQ theo dấu hiệu lỗi | FR-18-020; US-18-020; EP-18-C; API-18-043, API-18-044 | TK-SEC-18-001, TK-DB-18-005 | S | 12 |
| TK-BE-18-021 | PD3 | FR-18-021 Xem chi tiết mục DLQ và ngữ cảnh chẩn đoán | FR-18-021; US-18-021; EP-18-C; API-18-045, API-18-046, API-18-058 | TK-SEC-18-001, TK-DB-18-001, TK-SPEC-13-002 | S | 11 |
| TK-BE-18-022 | PD3 | FR-18-022 Xem payload có lý do | FR-18-022; US-18-022; EP-18-C; API-18-047, API-18-048 | TK-SEC-18-001, TK-DB-18-001 | S | 11 |
| TK-BE-18-023 | PD3 | FR-18-023 Phân loại, ưu tiên và gán người xử lý | FR-18-023; US-18-023; EP-18-C; API-18-041, API-18-044, API-18-049, API-18-050, API-18-051, API-18-063; EVT-18-07 | TK-SEC-18-001, TK-DB-18-006 | M | 13 |
| TK-BE-18-024 | PD3 | FR-18-024 Sửa payload có kiểm soát | FR-18-024; US-18-024; EP-18-C; API-18-052, API-18-053, API-18-054, API-18-055, API-18-056; EVT-18-07 | TK-DB-18-006, TK-BE-18-022 | L | 13 |
| TK-BE-18-025 | PD3 | FR-18-025 Quản lý sổ tay xử lý theo mã lỗi | FR-18-025; US-18-025; EP-18-C; API-18-057, API-18-058, API-18-059, API-18-062; EVT-18-11 | TK-SEC-18-001, TK-DB-18-005 | M | 12 |
| TK-BE-18-026 | PD4 | FR-18-026 Cung cấp API đọc DLQ cho PH-17 và PH-13 | FR-18-026; US-18-026; EP-18-C; API-18-060, API-18-048, API-18-061, API-18-062 | TK-SEC-18-001, TK-DB-18-001, TK-SPEC-17-002 | S | 11 |
| TK-BE-18-027 | PD3 | FR-18-027 Phát lại một mục DLQ | FR-18-027; US-18-027; EP-18-D; API-18-064, API-18-188; EVT-18-09, EVT-18-07 | TK-SEC-18-001, TK-DB-18-006 | M | 13 |
| TK-BE-18-028 | PD3 | FR-18-028 Phát lại loạt theo bộ lọc hoặc danh sách | FR-18-028; US-18-028; EP-18-D; API-18-065, API-18-066, API-18-067, API-18-068, API-18-069, API-18-070, API-18-071, API-18-188; EVT-18-10 | TK-SEC-18-001, TK-DB-18-006 | L | 13 |
| TK-BE-18-029 | PD3 | FR-18-029 Điều khiển lượt phát lại: tốc độ, tạm dừng, tiếp tục, hủy | FR-18-029; US-18-029; EP-18-D; API-18-066, API-18-067, API-18-075, API-18-072, API-18-073, API-18-074; EVT-18-10, EVT-18-08, EVT-18-09 | TK-SEC-18-001, TK-DB-18-006 | M | 13 |
| TK-BE-18-030 | PD3 | FR-18-030 Nhận kết quả phát lại và bảo đảm lũy đẳng | FR-18-030; US-18-030; EP-18-D; API-18-064, API-18-067, API-18-068, API-18-076; EVT-18-07, EVT-18-10 | TK-SEC-18-001, TK-DB-18-006, TK-SPEC-10-002 | M | 13 |
| TK-BE-18-031 | PD3 | FR-18-031 Bỏ qua mục DLQ có lý do | FR-18-031; US-18-031; EP-18-D; API-18-077, API-18-078; EVT-18-07 | TK-SEC-18-001, TK-DB-18-006 | M | 13 |
| TK-BE-18-032 | PD3 | FR-18-032 Mở lại mục đã bỏ qua | FR-18-032; US-18-032; EP-18-D; API-18-079; EVT-18-07 | TK-SEC-18-001, TK-DB-18-006 | S | 13 |
| TK-BE-18-033 | PD3 | FR-18-033 Lưu giữ và dọn mục DLQ | FR-18-033; US-18-033; EP-18-D; API-18-080; EVT-18-08 | TK-SEC-18-001, TK-DB-18-001 | S | 11 |
| TK-BE-18-034 | PD3 | FR-18-034 Thống kê DLQ, chỉ số và sự kiện vượt ngưỡng | FR-18-034; US-18-034; EP-18-D; API-18-081; EVT-18-08 | TK-SEC-18-001, TK-DB-18-001 | S | 11 |
| TK-BE-18-035 | PD3 | FR-18-035 Quản lý mẫu thông báo có phiên bản và kiểm trường cấm | FR-18-035; US-18-035; EP-18-E; API-18-082, API-18-083, API-18-084, API-18-085, API-18-086, API-18-087, API-18-088, API-18-089… | TK-SEC-18-001, TK-DB-18-007 | L | 12 |
| TK-BE-18-036 | PD3 | FR-18-036 Gửi thông báo qua NotificationApi | FR-18-036; US-18-036; EP-18-E; API-18-091, API-18-092, API-18-093, API-18-097, API-18-098; EVT-18-13 | TK-BE-18-039 | L | 13 |
| TK-BE-18-037 | PD3 | FR-18-037 Phân giải người nhận từ tham chiếu | FR-18-037; US-18-037; EP-18-E; API-18-091, API-18-092, API-18-094 | TK-BE-18-036 | S | 14 |
| TK-BE-18-038 | PD3 | FR-18-038 Quản lý tùy chọn nhận thông báo và giờ yên lặng | FR-18-038; US-18-038; EP-18-E; API-18-091, API-18-095, API-18-096, API-18-097 | TK-SEC-18-001, TK-DB-18-008 | S | 12 |
| TK-BE-18-039 | PD3 | FR-18-039 Cấu hình quy tắc thông báo theo sự kiện | FR-18-039; US-18-039; EP-18-E; API-18-099, API-18-100, API-18-101 | TK-SEC-18-001, TK-DB-18-007 | S | 12 |
| TK-BE-18-040 | PD3 | FR-18-040 Thử lại, xử lý thư trả lại và danh sách chặn | FR-18-040; US-18-040; EP-18-E; API-18-102, API-18-103, API-18-104, API-18-105, API-18-106; EVT-18-12, EVT-18-13 | TK-SEC-18-001, TK-DB-18-007, TK-DB-18-008 | M | 12 |
| TK-BE-18-041 | PD3 | FR-18-041 Tra cứu nhật ký gửi thông báo và kênh cho PH-13 | FR-18-041; US-18-041; EP-18-E; API-18-093, API-18-102, API-18-103 | TK-SEC-18-001, TK-DB-18-001 | S | 11 |
| TK-BE-18-042 | PD3 | FR-18-042 Đăng ký loại việc của phân hệ | FR-18-042; US-18-042; EP-18-F; API-18-107, API-18-108 | TK-SEC-18-001, TK-DB-18-009 | S | 13 |
| TK-BE-18-043 | PD3 | FR-18-043 Tạo, cập nhật và đóng việc lũy đẳng | FR-18-043; US-18-043; EP-18-F; API-18-109, API-18-110; EVT-18-14 | TK-BE-18-042 | M | 14 |
| TK-BE-18-044 | PD3 | FR-18-044 Hiển thị Việc của tôi, nhắc và quá hạn | FR-18-044; US-18-044; EP-18-F; API-18-111, API-18-112, API-18-181; EVT-18-14 | TK-SEC-18-001, TK-DB-18-009 | M | 13 |
| TK-BE-18-045 | PD3 | FR-18-045 Quản lý lịch ngày làm việc và tính hạn cho phân hệ khác | FR-18-045; US-18-045; EP-18-F; API-18-113, API-18-114, API-18-115, API-18-116, API-18-117; EVT-18-15 | TK-SEC-18-001, TK-DB-18-009 | M | 13 |
| TK-BE-18-046 | PD3 | FR-18-046 Quản lý cửa sổ bảo trì và đóng băng thay đổi | FR-18-046; US-18-046; EP-18-F; API-18-118, API-18-119, API-18-120, API-18-121, API-18-122; EVT-18-16 | TK-SEC-18-001, TK-DB-18-010 | M | 12 |
| TK-BE-18-047 | PD3 | FR-18-047 Mở hồ sơ sự cố từ sự kiện | FR-18-047; US-18-047; EP-18-G; API-18-123, API-18-132; EVT-18-17 | TK-SEC-18-001, TK-DB-18-011, TK-SPEC-13-002 | M | 12 |
| TK-BE-18-048 | PD3 | FR-18-048 Tạo tay, phân mức và gán người xử lý sự cố | FR-18-048; US-18-048; EP-18-G; API-18-123, API-18-124, API-18-125, API-18-126, API-18-127; EVT-18-17, EVT-18-18 | TK-SEC-18-001, TK-DB-18-001 | S | 11 |
| TK-BE-18-049 | PD3 | FR-18-049 Ghi mốc thời gian và liên kết sự cố | FR-18-049; US-18-049; EP-18-G; API-18-125, API-18-128, API-18-129 | TK-SEC-18-001, TK-DB-18-011, TK-SPEC-09-002 | S | 12 |
| TK-BE-18-050 | PD4 | FR-18-050 Chuyển sự cố có dữ liệu cá nhân sang PH-09 | FR-18-050; US-18-050; EP-18-G; API-18-130; EVT-18-18 | TK-SEC-18-001, TK-DB-18-001, TK-SPEC-09-002 | M | 11 |
| TK-BE-18-051 | PD3 | FR-18-051 Đóng sự cố có nguyên nhân gốc và bài học | FR-18-051; US-18-051; EP-18-G; API-18-127, API-18-131; EVT-18-18 | TK-SEC-18-001, TK-DB-18-001 | M | 11 |
| TK-BE-18-052 | PD3 | FR-18-052 Theo dõi sao lưu theo đối tượng và cảnh báo lỗi | FR-18-052; US-18-052; EP-18-H; API-18-133, API-18-134, API-18-135; EVT-18-19 | TK-SEC-18-001, TK-DB-18-012 | M | 12 |
| TK-BE-18-053 | PD3 | FR-18-053 Ghi nhận kết quả kiểm tra khôi phục tự động | FR-18-053; US-18-053; EP-18-H; API-18-136, API-18-137; EVT-18-20 | TK-SEC-18-001, TK-DB-18-012 | S | 12 |
| TK-BE-18-054 | PD3 | FR-18-054 Tạo yêu cầu khôi phục một tenant | FR-18-054; US-18-054; EP-18-H; API-18-138, API-18-139, API-18-140, API-18-141, API-18-144; EVT-18-21 | TK-SEC-18-001, TK-DB-18-012 | L | 12 |
| TK-BE-18-055 | PD3 | FR-18-055 Duyệt và chạy khôi phục tenant tám bước | FR-18-055; US-18-055; EP-18-H; API-18-139, API-18-140, API-18-142, API-18-143, API-18-145, API-18-146; EVT-18-21, EVT-18-22 | TK-BE-18-054 | L | 13 |
| TK-BE-18-056 | PD3 | FR-18-056 Xuất dữ liệu tenant | FR-18-056; US-18-056; EP-18-H; API-18-147, API-18-148, API-18-149; EVT-18-23 | TK-SEC-18-001, TK-DB-18-013 | M | 12 |
| TK-BE-18-057 | PD4 | FR-18-057 Chuyển dữ liệu phân hệ khi sáp nhập tenant | FR-18-057; US-18-057; EP-18-H; API-18-150, API-18-151, API-18-152, API-18-153; EVT-18-24 | TK-SEC-18-001, TK-DB-18-013, TK-SPEC-12-002, TK-SPEC-20-002 | M | 12 |
| TK-BE-18-058 | PD3 | FR-18-058 Ghi nhận diễn tập DR và PITR toàn cụm | FR-18-058; US-18-058; EP-18-H; API-18-154, API-18-155 | TK-SEC-18-001, TK-DB-18-013 | S | 12 |
| TK-BE-18-059 | PD3 | FR-18-059 Khai báo nguồn hệ cũ | FR-18-059; US-18-059; EP-18-I; API-18-156, API-18-157, API-18-158 | TK-SEC-18-001, TK-DB-18-014, TK-INT-00-103 | M | 12 |
| TK-BE-18-060 | PD3 | FR-18-060 Lập kế hoạch di trú theo loại đối tượng và thứ tự phụ thuộc | FR-18-060; US-18-060; EP-18-I; API-18-159, API-18-160, API-18-161, API-18-162, API-18-163 | TK-BE-18-059 | S | 13 |
| TK-BE-18-061 | PD3 | FR-18-061 Chạy thử di trú không ghi | FR-18-061; US-18-061; EP-18-I; API-18-164, API-18-165, API-18-166, API-18-169; EVT-18-25 | TK-SEC-18-001, TK-DB-18-014 | M | 12 |
| TK-BE-18-062 | PD3 | FR-18-062 Chạy thật di trú có duyệt bốn mắt | FR-18-062; US-18-062; EP-18-I; API-18-164, API-18-165, API-18-166, API-18-167, API-18-168, API-18-169; EVT-18-25, EVT-18-26 | TK-SEC-18-001, TK-DB-18-014 | L | 12 |
| TK-BE-18-063 | PD3 | FR-18-063 Quản lý bản ghi lỗi và chạy lại sau khi sửa | FR-18-063; US-18-063; EP-18-I; API-18-164, API-18-170, API-18-182; EVT-18-25 | TK-SEC-18-001, TK-DB-18-015 | S | 13 |
| TK-BE-18-064 | PD3 | FR-18-064 Lập báo cáo đối chiếu số lượng và tổng kiểm tra | FR-18-064; US-18-064; EP-18-I; API-18-171 | TK-SEC-18-001, TK-DB-18-015 | S | 13 |
| TK-BE-18-065 | PD3 | FR-18-065 Đánh dấu thông tin xác thực cần cấp lại | FR-18-065; US-18-065; EP-18-I; API-18-172, API-18-183; EVT-18-26 | TK-DB-18-015, TK-BE-18-062, TK-SPEC-01-002 | S | 13 |
| TK-BE-18-066 | PD3 | FR-18-066 Theo dõi chạy song song và cầu nối PH-10 | FR-18-066; US-18-066; EP-18-I; API-18-173, API-18-174 | TK-SEC-18-001, TK-DB-18-015, TK-SPEC-10-002 | S | 13 |
| TK-BE-18-067 | PD3 | FR-18-067 Đối soát kết quả hệ cũ và Datahub bằng lưu lượng nhân bản | FR-18-067; US-18-067; EP-18-I; API-18-173, API-18-174, API-18-176, API-18-184; EVT-18-27 | TK-SEC-18-001, TK-DB-18-015 | S | 13 |
| TK-BE-18-068 | PD3 | FR-18-068 Điều khiển cắt chuyển nhóm dịch vụ và quay lui | FR-18-068; US-18-068; EP-18-I; API-18-174, API-18-175, API-18-185; EVT-18-27 | TK-SEC-18-001, TK-DB-18-016 | L | 14 |
| TK-BE-18-069 | PD3 | FR-18-069 Quản lý tham số của phân hệ vận hành | FR-18-069; US-18-069; EP-18-J; API-18-004, API-18-006; EVT-18-01 | TK-DB-18-011, TK-BE-18-001 | M | 13 |
| TK-BE-18-070 | PD3 | FR-18-070 Ghi và tra nhật ký thao tác vận hành | FR-18-070; US-18-070; EP-18-J; API-18-016, API-18-063, API-18-177 | TK-SEC-18-001, TK-DB-18-006 | S | 13 |
| TK-BE-18-071 | PD3 | FR-18-071 Lập báo cáo vận hành định kỳ | FR-18-071; US-18-071; EP-18-J; API-18-081, API-18-178, API-18-179; EVT-18-28 | TK-SEC-18-001, TK-DB-18-016 | S | 14 |
| TK-BE-18-072 | PD3 | FR-18-072 Theo dõi sức khỏe phân hệ và chế độ suy giảm | FR-18-072; US-18-072; EP-18-J; API-18-180, API-18-186, API-18-187; EVT-18-29 | TK-SEC-18-001, TK-DB-18-001 | M | 11 |

: Task lane BE của PH-18

### 19.5. Giao diện màn hình (FE)

Lane FE có 25 task ở PD3; cổng kiểm chính CI-4, CI-6, CI-9. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-FE-18-00 | PD3 | Khung tính năng PH-18 trên dh-console | D03-06-PH18 (danh sách màn); D03-06-00 §2.3 | TK-SPEC-18-002, TK-FE-00-001, TK-FE-00-002, TK-FE-00-003, TK-FE-00-004, TK-FE-00-005, TK-FE-00-011, TK-FE-00-020, TK-FE-00-021, TK-FE-00-022, TK-FE-00-023, TK-FE-00-024, TK-FE-00-030, TK-FE-00-031, TK-FE-00-032, TK-FE-00-033, TK-FE-00-034, TK-FE-00-040, TK-FE-00-043, TK-FE-00-050, TK-FE-00-051, TK-FE-00-052, TK-FE-00-053, TK-FE-00-054, TK-FE-00-060, TK-FE-00-061, TK-FE-00-062, TK-FE-00-070, TK-FE-00-071, TK-FE-00-072, TK-FE-00-080, TK-FE-00-081, TK-FE-00-082, TK-FE-00-090 | S | 18 |
| TK-FE-18-01 | PD3 | UI-18-01 Danh sách DLQ | UI-18-01; FR-18-013, FR-18-014, FR-18-015, FR-18-016, FR-18-017, FR-18-019, FR-18-023, FR-18-028, FR-18-031 | TK-FE-18-00, TK-SPEC-18-005, TK-DS-00-243 | M | 19 |
| TK-FE-18-02 | PD3 | UI-18-02 DLQ theo nhóm lỗi | UI-18-02; FR-18-020, FR-18-023, FR-18-028 | TK-FE-18-00, TK-SPEC-18-005 | S | 19 |
| TK-FE-18-03 | PD3 | UI-18-03 Chi tiết mục DLQ | UI-18-03; FR-18-015, FR-18-016, FR-18-021, FR-18-022, FR-18-023, FR-18-024, FR-18-025, FR-18-027, FR-18-030, FR-18-031… | TK-FE-18-00, TK-SPEC-18-005 | M | 19 |
| TK-FE-18-04 | PD3 | UI-18-04 Sửa payload | UI-18-04; FR-18-024 | TK-FE-18-00, TK-SPEC-18-005, TK-DS-00-368 | S | 19 |
| TK-FE-18-05 | PD3 | UI-18-05 Lượt phát lại | UI-18-05; FR-18-028, FR-18-029, FR-18-030 | TK-FE-18-00, TK-SPEC-18-005 | S | 19 |
| TK-FE-18-06 | PD3 | UI-18-06 Thống kê và nguồn DLQ | UI-18-06; FR-18-012, FR-18-018, FR-18-033, FR-18-034 | TK-FE-18-00, TK-SPEC-18-005, TK-DS-00-406 | S | 19 |
| TK-FE-18-07 | PD3 | UI-18-07 Sổ tay xử lý lỗi | UI-18-07; FR-18-025 | TK-FE-18-00, TK-SPEC-18-005, TK-DS-00-364 | S | 19 |
| TK-FE-18-08 | PD3 | UI-18-08 Tham số | UI-18-08; FR-18-001, FR-18-002, FR-18-003, FR-18-004, FR-18-006, FR-18-007, FR-18-008, FR-18-011, FR-18-069 | TK-FE-18-00, TK-SPEC-18-005, TK-DS-00-368, TK-DS-00-363, TK-DS-00-375 | S | 19 |
| TK-FE-18-09 | PD3 | UI-18-09 Lịch sử và đề nghị đổi tham số | UI-18-09; FR-18-004, FR-18-005 | TK-FE-18-00, TK-SPEC-18-005 | S | 19 |
| TK-FE-18-10 | PD3 | UI-18-10 Cờ tính năng và egress | UI-18-10; FR-18-009, FR-18-010 | TK-FE-18-00, TK-SPEC-18-005, TK-DS-00-239 | S | 19 |
| TK-FE-18-11 | PD3 | UI-18-11 Mẫu và quy tắc thông báo | UI-18-11; FR-18-035, FR-18-039 | TK-FE-18-00, TK-SPEC-18-005, TK-DS-00-237, TK-DS-00-239 | S | 19 |
| TK-FE-18-12 | PD3 | UI-18-12 Soạn mẫu thông báo | UI-18-12; FR-18-035 | TK-FE-18-00, TK-SPEC-18-005, TK-DS-00-363, TK-DS-00-369 | S | 19 |
| TK-FE-18-13 | PD3 | UI-18-13 Nhật ký gửi thông báo | UI-18-13; FR-18-036, FR-18-037, FR-18-040, FR-18-041 | TK-FE-18-00, TK-SPEC-18-005 | S | 19 |
| TK-FE-18-14 | PD3 | UI-18-14 Tùy chọn nhận thông báo | UI-18-14; FR-18-036, FR-18-038 | TK-FE-18-00, TK-SPEC-18-005 | S | 19 |
| TK-FE-18-15 | PD3 | UI-18-15 Việc của tôi | UI-18-15; FR-18-004, FR-18-009, FR-18-024, FR-18-028, FR-18-035, FR-18-042, FR-18-043, FR-18-044, FR-18-055, FR-18-062… | TK-FE-18-00, TK-SPEC-18-005 | S | 19 |
| TK-FE-18-16 | PD3 | UI-18-16 Lịch, bảo trì và đóng băng | UI-18-16; FR-18-045, FR-18-046 | TK-FE-18-00, TK-SPEC-18-005, TK-DS-00-386 | S | 19 |
| TK-FE-18-17 | PD3 | UI-18-17 Danh sách sự cố | UI-18-17; FR-18-047, FR-18-048 | TK-FE-18-00, TK-SPEC-18-005, TK-DS-00-239 | S | 19 |
| TK-FE-18-18 | PD3 | UI-18-18 Chi tiết sự cố | UI-18-18; FR-18-048, FR-18-049, FR-18-050, FR-18-051 | TK-FE-18-00, TK-SPEC-18-005, TK-DS-00-363 | S | 19 |
| TK-FE-18-19 | PD3 | UI-18-19 Bảng điều khiển sao lưu | UI-18-19; FR-18-052, FR-18-053, FR-18-058 | TK-FE-18-00, TK-SPEC-18-005, TK-DS-00-406, TK-DS-00-363 | S | 19 |
| TK-FE-18-20 | PD3 | UI-18-20 Khôi phục, xuất và sáp nhập | UI-18-20; FR-18-054, FR-18-055, FR-18-056, FR-18-057 | TK-FE-18-00, TK-SPEC-18-005, TK-DS-00-239 | S | 19 |
| TK-FE-18-21 | PD3 | UI-18-21 Nguồn và kế hoạch di trú | UI-18-21; FR-18-059, FR-18-060, FR-18-061, FR-18-062 | TK-FE-18-00, TK-SPEC-18-005, TK-DS-00-363, TK-DS-00-237 | S | 19 |
| TK-FE-18-22 | PD3 | UI-18-22 Lần chạy di trú | UI-18-22; FR-18-061, FR-18-062, FR-18-063, FR-18-064, FR-18-065 | TK-FE-18-00, TK-SPEC-18-005 | S | 19 |
| TK-FE-18-23 | PD3 | UI-18-23 Chạy song song và cắt chuyển | UI-18-23; FR-18-065, FR-18-066, FR-18-067, FR-18-068 | TK-FE-18-00, TK-SPEC-18-005, TK-DS-00-406 | S | 19 |
| TK-FE-18-24 | PD3 | UI-18-24 Tổng quan vận hành và sức khỏe | UI-18-24; FR-18-006, FR-18-013, FR-18-034, FR-18-070, FR-18-071, FR-18-072 | TK-FE-18-00, TK-SPEC-18-005, TK-DS-00-406 | S | 19 |

: Task lane FE của PH-18

### 19.6. Tích hợp giữa phân hệ và hệ ngoài (INT)

Lane INT có 9 task ở PD3, PD4, PD5; cổng kiểm chính CI-3, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-INT-18-001 | PD3 | Tích hợp PH-18 với PH-01: FR-18-065 | FR-18-065; tham chiếu EVT-01-05 | TK-BE-18-065, TK-BE-01-020 | M | 14 |
| TK-INT-18-002 | PD3 | Tích hợp PH-18 với PH-04: FR-18-007 | FR-18-007; tham chiếu UI-04-20 | TK-BE-18-007, TK-BE-04-000 | M | 12 |
| TK-INT-18-003 | PD4 | Tích hợp PH-18 với PH-09: FR-18-049, FR-18-050 | FR-18-049; FR-18-050; tham chiếu EVT-09-30, EVT-09-31 | TK-BE-18-049, TK-BE-09-059, TK-BE-09-058, TK-BE-18-050 | M | 14 |
| TK-INT-18-004 | PD3 | Tích hợp PH-18 với PH-10: FR-18-017, FR-18-030, FR-18-066 | FR-18-017; FR-18-030; FR-18-066; tham chiếu API-10-060, API-10-062, API-10-064, EVT-10-11, EVT-10-12, EVT-10-15, EVT-10-16, FR-10-072… | TK-BE-18-017, TK-BE-10-050, TK-BE-10-038, TK-BE-10-051, TK-BE-10-053, TK-BE-10-052, TK-BE-18-030, TK-BE-18-066, TK-BE-10-076, TK-BE-10-072, TK-BE-10-073, TK-BE-10-074, TK-BE-10-075 | M | 16 |
| TK-INT-18-005 | PD4 | Tích hợp PH-18 với PH-12: FR-18-057 | FR-18-057; tham chiếu API-12-045, API-12-046 | TK-BE-18-057, TK-BE-12-019 | M | 13 |
| TK-INT-18-006 | PD3 | Tích hợp PH-18 với PH-13: FR-18-021, FR-18-047 | FR-18-021; FR-18-047; tham chiếu API-13-069, EVT-13-02, EVT-13-04, EVT-13-05 | TK-BE-18-021, TK-BE-13-057, TK-BE-18-047, TK-BE-13-044, TK-BE-13-015, TK-BE-13-052 | M | 18 |
| TK-INT-18-007 | PD5 | Tích hợp PH-18 với PH-17: FR-18-026 | FR-18-026; tham chiếu FR-17-038, UI-17-03 | TK-BE-18-026, TK-BE-17-038 | M | 13 |
| TK-INT-18-008 | PD4 | Tích hợp PH-18 với PH-19: FR-18-014 | FR-18-014; tham chiếu UI-19-16, UI-19-24 | TK-BE-18-014, TK-BE-19-000 | M | 14 |
| TK-INT-18-009 | PD4 | Tích hợp PH-18 với PH-20: FR-18-057 | FR-18-057; tham chiếu API-20-097, API-20-167 | TK-BE-18-057, TK-BE-20-047, TK-BE-20-048 | M | 15 |

: Task lane INT của PH-18

### 19.7. Kiểm thử và đánh giá (QA)

Lane QA có 54 task ở PD3, PD4; cổng kiểm chính CI-9, RG-2, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-QA-18-01 | PD3 | TS-18-01 Đăng ký lược đồ tham số và đọc tham số có bộ đệm | TS-18-01; TC-18-001…005; FR-18-001, FR-18-002, FR-18-003, FR-18-005, FR-18-006; UI-18-08, UI-18-24 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-002, TK-BE-18-006, TK-FE-18-08, TK-FE-18-24 | M | 20 |
| TK-QA-18-02 | PD3 | TS-18-02 Sửa giá trị tham số trên màn tham số chung | TS-18-02; TC-18-006…009; FR-18-003, FR-18-007, FR-18-069; UI-18-08 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-003, TK-BE-18-007, TK-BE-18-069, TK-FE-18-08 | M | 20 |
| TK-QA-18-03 | PD3 | TS-18-03 Đề nghị và duyệt bốn mắt tham số bảo mật ★ | TS-18-03; TC-18-010…013; FR-18-004; UI-18-09, UI-18-15 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-004, TK-FE-18-09, TK-FE-18-15 | M | 20 |
| TK-QA-18-04 | PD3 | TS-18-04 Xem lịch sử, so sánh và khôi phục phiên bản tham số | TS-18-04; TC-18-014…015; FR-18-005; UI-18-09 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-005, TK-FE-18-09 | M | 20 |
| TK-QA-18-05 | PD3 | TS-18-05 Xuất, nhập gói tham số giữa môi trường | TS-18-05; TC-18-016…017; FR-18-008; UI-18-08 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-008, TK-FE-18-08 | M | 20 |
| TK-QA-18-06 | PD3 | TS-18-06 Quản lý cờ tính năng và danh sách egress cho phép · phần PD3 | TS-18-06; TC-18-018…021; FR-18-009; UI-18-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-009, TK-FE-18-10 | M | 20 |
| TK-QA-18-06-2 | PD4 | TS-18-06 Quản lý cờ tính năng và danh sách egress cho phép · phần PD4 | TS-18-06; TC-18-018…021; FR-18-010; UI-18-10 | TK-BE-18-010, TK-QA-18-06 | M | 21 |
| TK-QA-18-07 | PD3 | TS-18-07 Ghi tham số mặc định khi khởi tạo tenant | TS-18-07; TC-18-022…023; FR-18-011, FR-18-045, FR-18-072; UI-18-08, UI-18-24 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-011, TK-BE-18-045, TK-BE-18-072, TK-FE-18-08, TK-FE-18-24 | M | 20 |
| TK-QA-18-08 | PD3 | TS-18-08 Đăng ký nguồn DLQ và cổng phát lại | TS-18-08; TC-18-024…025; FR-18-012, FR-18-014, FR-18-027; UI-18-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-014, TK-BE-18-027, TK-FE-18-06 | M | 20 |
| TK-QA-18-09 | PD3 | TS-18-09 Tiếp nhận bản tin lỗi từ topic, kiểm ngữ cảnh và đối soát với Kafka | TS-18-09; TC-18-026…030; FR-18-013, FR-18-015, FR-18-016, FR-18-018, FR-18-021; UI-18-01, UI-18-03, UI-18-06, UI-18-24 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-015, TK-BE-18-018, TK-BE-18-021, TK-FE-18-01, TK-FE-18-03, TK-FE-18-06, TK-FE-18-24 | M | 20 |
| TK-QA-18-10 | PD3 | TS-18-10 Phân hệ ghi mục DLQ qua API | TS-18-10; TC-18-031…033; FR-18-014, FR-18-015, FR-18-016; UI-18-01, UI-18-03 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-015, TK-BE-18-016, TK-FE-18-01, TK-FE-18-03 | M | 20 |
| TK-QA-18-11 | PD3 | TS-18-11 Xem và đề nghị phát lại DLQ tầng sự kiện của PH-10 | TS-18-11; TC-18-034…035; FR-18-017, FR-18-019; UI-18-01 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-017, TK-BE-18-019, TK-FE-18-01 | M | 20 |
| TK-QA-18-12 | PD3 | TS-18-12 Lọc, gom nhóm, phân loại và gán người xử lý mục DLQ | TS-18-12; TC-18-036…039; FR-18-017, FR-18-019, FR-18-020, FR-18-021, FR-18-023; UI-18-01, UI-18-02, UI-18-03 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-017, TK-BE-18-019, TK-BE-18-020, TK-BE-18-021, TK-BE-18-023, TK-FE-18-01, TK-FE-18-02, TK-FE-18-03 | M | 20 |
| TK-QA-18-13 | PD3 | TS-18-13 Xem chi tiết, ngữ cảnh chẩn đoán và nội dung mục DLQ có lý do | TS-18-13; TC-18-040…043; FR-18-021, FR-18-022, FR-18-025; UI-18-03 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-021, TK-BE-18-022, TK-BE-18-025, TK-FE-18-03 | M | 20 |
| TK-QA-18-14 | PD3 | TS-18-14 Sửa payload có kiểm soát và duyệt bốn mắt | TS-18-14; TC-18-044…047; FR-18-015, FR-18-024, FR-18-027; UI-18-04, UI-18-15 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-015, TK-BE-18-024, TK-BE-18-027, TK-FE-18-04, TK-FE-18-15 | M | 20 |
| TK-QA-18-15 | PD3 | TS-18-15 Biên soạn sổ tay xử lý theo mã lỗi và cấp API đọc cho PH-17 · phần PD3 | TS-18-15; TC-18-048…051; FR-18-025; UI-18-07 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-025, TK-FE-18-07 | M | 20 |
| TK-QA-18-15-2 | PD4 | TS-18-15 Biên soạn sổ tay xử lý theo mã lỗi và cấp API đọc cho PH-17 · phần PD4 | TS-18-15; TC-18-048…051; FR-18-026; UI-18-07 | TK-BE-18-026, TK-QA-18-15 | M | 21 |
| TK-QA-18-16 | PD3 | TS-18-16 Phát lại một mục DLQ và nhận kết quả lũy đẳng | TS-18-16; TC-18-052…165; FR-18-024, FR-18-027, FR-18-028, FR-18-030; UI-18-03 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-024, TK-BE-18-027, TK-BE-18-028, TK-BE-18-030, TK-FE-18-03 | M | 20 |
| TK-QA-18-17 | PD3 | TS-18-17 Phát lại loạt có duyệt bốn mắt và điều khiển lượt | TS-18-17; TC-18-057…061; FR-18-006, FR-18-028, FR-18-029, FR-18-030; UI-18-05, UI-18-15 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-006, TK-BE-18-028, TK-BE-18-029, TK-BE-18-030, TK-FE-18-05, TK-FE-18-15 | M | 20 |
| TK-QA-18-18 | PD3 | TS-18-18 Bỏ qua và mở lại mục DLQ | TS-18-18; TC-18-062…064; FR-18-031, FR-18-032, FR-18-033; UI-18-01, UI-18-03 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-031, TK-BE-18-032, TK-BE-18-033, TK-FE-18-01, TK-FE-18-03 | M | 20 |
| TK-QA-18-19 | PD3 | TS-18-19 Lưu giữ, dọn, thống kê DLQ và phát sự kiện vượt ngưỡng | TS-18-19; TC-18-065…067; FR-18-033, FR-18-034; UI-18-06, UI-18-24 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-033, TK-BE-18-034, TK-FE-18-06, TK-FE-18-24 | M | 20 |
| TK-QA-18-20 | PD3 | TS-18-20 Soạn, kiểm trường cấm và duyệt mẫu thông báo | TS-18-20; TC-18-068…070; FR-18-035, FR-18-036; UI-18-11, UI-18-12, UI-18-15 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-035, TK-BE-18-036, TK-FE-18-11, TK-FE-18-12, TK-FE-18-15 | M | 20 |
| TK-QA-18-21 | PD3 | TS-18-21 Phân hệ gửi thông báo và phân giải người nhận | TS-18-21; TC-18-071…075; FR-18-007, FR-18-036, FR-18-037, FR-18-038, FR-18-040; UI-18-13 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-007, TK-BE-18-037, TK-BE-18-038, TK-BE-18-040, TK-FE-18-13 | M | 20 |
| TK-QA-18-22 | PD3 | TS-18-22 Đặt tùy chọn nhận, giờ yên lặng và đọc thông báo trong ứng dụng | TS-18-22; TC-18-076…077; FR-18-036, FR-18-038; UI-18-14 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-036, TK-BE-18-038, TK-FE-18-14 | M | 20 |
| TK-QA-18-23 | PD3 | TS-18-23 Cấu hình quy tắc thông báo theo sự kiện | TS-18-23; TC-18-078…079; FR-18-039; UI-18-11 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-039, TK-FE-18-11 | M | 20 |
| TK-QA-18-24 | PD3 | TS-18-24 Xử lý thư trả lại, danh sách chặn và tra nhật ký gửi | TS-18-24; TC-18-080…082; FR-18-036, FR-18-040, FR-18-041; UI-18-13 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-036, TK-BE-18-040, TK-BE-18-041, TK-FE-18-13 | M | 20 |
| TK-QA-18-25 | PD3 | TS-18-25 Phân hệ đăng ký loại việc, tạo và đóng việc lũy đẳng | TS-18-25; TC-18-083…085; FR-18-042, FR-18-043, FR-18-044; UI-18-15 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-043, TK-BE-18-044, TK-FE-18-15 | M | 20 |
| TK-QA-18-26 | PD3 | TS-18-26 Xử lý Việc của tôi, nhắc và quá hạn | TS-18-26; TC-18-086…166; FR-18-009, FR-18-036, FR-18-044; UI-18-15 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-009, TK-BE-18-036, TK-BE-18-044, TK-FE-18-15 | M | 20 |
| TK-QA-18-27 | PD3 | TS-18-27 Quản lý lịch ngày làm việc, cửa sổ bảo trì và đóng băng | TS-18-27; TC-18-089…092; FR-18-018, FR-18-045, FR-18-046, FR-18-072; UI-18-16 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-018, TK-BE-18-045, TK-BE-18-046, TK-BE-18-072, TK-FE-18-16 | M | 20 |
| TK-QA-18-28 | PD3 | TS-18-28 Mở, xử lý và đóng sự cố vận hành | TS-18-28; TC-18-093…096; FR-18-047, FR-18-048, FR-18-049, FR-18-051; UI-18-17, UI-18-18 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-047, TK-BE-18-048, TK-BE-18-049, TK-BE-18-051, TK-FE-18-17, TK-FE-18-18 | M | 20 |
| TK-QA-18-29 | PD4 | TS-18-29 Chuyển sự cố có dữ liệu cá nhân sang PH-09 | TS-18-29; TC-18-097…098; FR-18-050; UI-18-18 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-050, TK-FE-18-18 | M | 20 |
| TK-QA-18-30 | PD3 | TS-18-30 Theo dõi sao lưu, kiểm tra khôi phục và ghi nhận diễn tập DR | TS-18-30; TC-18-099…102; FR-18-012, FR-18-047, FR-18-052, FR-18-053, FR-18-058; UI-18-19 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-012, TK-BE-18-047, TK-BE-18-052, TK-BE-18-053, TK-BE-18-058, TK-FE-18-19 | M | 20 |
| TK-QA-18-31 | PD3 | TS-18-31 Yêu cầu, duyệt và chạy khôi phục tenant tám bước · phần PD3 | TS-18-31; TC-18-103…107; FR-18-017, FR-18-054, FR-18-055; UI-18-15, UI-18-20 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-017, TK-BE-18-055, TK-FE-18-15, TK-FE-18-20 | M | 20 |
| TK-QA-18-31-2 | PD4 | TS-18-31 Yêu cầu, duyệt và chạy khôi phục tenant tám bước · phần PD4 | TS-18-31; TC-18-103…107; FR-18-010; UI-18-15, UI-18-20 | TK-BE-18-010, TK-QA-18-31 | M | 21 |
| TK-QA-18-32 | PD3 | TS-18-32 Xuất dữ liệu tenant | TS-18-32; TC-18-108…109; FR-18-011, FR-18-056; UI-18-20 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-011, TK-BE-18-056, TK-FE-18-20 | M | 20 |
| TK-QA-18-33 | PD3 | TS-18-33 Chuyển dữ liệu phân hệ khi sáp nhập tenant theo yêu cầu PH-20 · phần PD3 | TS-18-33; TC-18-110…111; FR-18-022; UI-18-20 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-022, TK-FE-18-20 | M | 20 |
| TK-QA-18-33-2 | PD4 | TS-18-33 Chuyển dữ liệu phân hệ khi sáp nhập tenant theo yêu cầu PH-20 · phần PD4 | TS-18-33; TC-18-110…111; FR-18-057; UI-18-20 | TK-BE-18-057, TK-QA-18-33 | M | 21 |
| TK-QA-18-34 | PD3 | TS-18-34 Khai báo nguồn hệ cũ và lập kế hoạch di trú | TS-18-34; TC-18-112…114; FR-18-059, FR-18-060; UI-18-21 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-060, TK-FE-18-21 | M | 20 |
| TK-QA-18-35 | PD3 | TS-18-35 Chạy thử di trú, đối chiếu và xử lý bản ghi lỗi | TS-18-35; TC-18-115…167; FR-18-061, FR-18-063, FR-18-064; UI-18-21, UI-18-22 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-061, TK-BE-18-063, TK-BE-18-064, TK-FE-18-21, TK-FE-18-22 | M | 20 |
| TK-QA-18-36 | PD3 | TS-18-36 Chạy thật di trú có duyệt bốn mắt và đánh dấu cấp lại xác thực | TS-18-36; TC-18-119…168; FR-18-014, FR-18-062, FR-18-063, FR-18-064, FR-18-065, FR-18-068; UI-18-15, UI-18-21, UI-18-22, UI-18-23 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-014, TK-BE-18-063, TK-BE-18-064, TK-BE-18-065, TK-BE-18-068, TK-FE-18-15, TK-FE-18-21, TK-FE-18-22, TK-FE-18-23 | M | 20 |
| TK-QA-18-37 | PD3 | TS-18-37 Theo dõi chạy song song và đối soát bóng | TS-18-37; TC-18-124…169; FR-18-066, FR-18-067; UI-18-23 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-066, TK-BE-18-067, TK-FE-18-23 | M | 20 |
| TK-QA-18-38 | PD3 | TS-18-38 Cắt chuyển nhóm dịch vụ và quay lui | TS-18-38; TC-18-126…170; FR-18-015, FR-18-068; UI-18-15, UI-18-23 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-015, TK-BE-18-068, TK-FE-18-15, TK-FE-18-23 | M | 20 |
| TK-QA-18-39 | PD3 | TS-18-39 Tra nhật ký thao tác và lập báo cáo vận hành định kỳ | TS-18-39; TC-18-130…132; FR-18-019, FR-18-029, FR-18-068, FR-18-070, FR-18-071; UI-18-24 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-019, TK-BE-18-029, TK-BE-18-068, TK-BE-18-070, TK-BE-18-071, TK-FE-18-24 | M | 20 |
| TK-QA-18-40 | PD3 | TS-18-40 Theo dõi sức khỏe và chạy ở chế độ suy giảm | TS-18-40; TC-18-133…171; FR-18-002, FR-18-003, FR-18-007, FR-18-013, FR-18-016, FR-18-018, FR-18-072; UI-18-08, UI-18-24 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-002, TK-BE-18-003, TK-BE-18-007, TK-BE-18-018, TK-BE-18-072, TK-FE-18-08, TK-FE-18-24 | M | 20 |
| TK-QA-18-41 | PD3 | TS-18-41 Cô lập tenant ở API, CSDL, Kafka và tác vụ nặng · phần PD3 | TS-18-41; TC-18-136…140; FR-18-005, FR-18-017, FR-18-019, FR-18-021, FR-18-044, FR-18-048, FR-18-052, FR-18-054… | TK-QA-00-101, TK-QA-00-102, TK-BE-18-005, TK-BE-18-017, TK-BE-18-019, TK-BE-18-021, TK-BE-18-044, TK-BE-18-048, TK-BE-18-052, TK-BE-18-055, TK-BE-18-056, TK-BE-18-061 | M | 14 |
| TK-QA-18-41-2 | PD4 | TS-18-41 Cô lập tenant ở API, CSDL, Kafka và tác vụ nặng · phần PD4 | TS-18-41; TC-18-136…140; FR-18-057 | TK-BE-18-057, TK-QA-18-41 | M | 15 |
| TK-QA-18-42 | PD3 | TS-18-42 Phân quyền theo ma trận PERM-18 và bốn mắt xuyên suốt | TS-18-42; TC-18-141…144; FR-18-004, FR-18-008, FR-18-019, FR-18-022, FR-18-023, FR-18-024, FR-18-027, FR-18-028…; UI-18-01, UI-18-06, UI-18-15 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-004, TK-BE-18-008, TK-BE-18-019, TK-BE-18-023, TK-BE-18-024, TK-BE-18-027, TK-BE-18-028, TK-BE-18-035, TK-BE-18-048, TK-BE-18-055, TK-BE-18-059, TK-BE-18-062, TK-BE-18-068, TK-BE-18-069, TK-FE-18-01, TK-FE-18-06, TK-FE-18-15 | M | 20 |
| TK-QA-18-43 | PD3 | TS-18-43 Đóng an toàn, chịu lỗi và phụ thuộc mềm | TS-18-43; TC-18-145…149; FR-18-002, FR-18-013, FR-18-016, FR-18-019, FR-18-021, FR-18-024, FR-18-027, FR-18-030… | TK-QA-00-101, TK-QA-00-102, TK-BE-18-002, TK-BE-18-016, TK-BE-18-019, TK-BE-18-021, TK-BE-18-024, TK-BE-18-027, TK-BE-18-030, TK-BE-18-033, TK-BE-18-035, TK-BE-18-044, TK-BE-18-052, TK-BE-18-070, TK-BE-18-072 | M | 15 |
| TK-QA-18-44 | PD3 | TS-18-44 Hiệu năng, quy mô và sẵn sàng · phần PD3 | TS-18-44; TC-18-150…159; FR-18-001, FR-18-002, FR-18-003, FR-18-004, FR-18-005, FR-18-006, FR-18-007, FR-18-008… | TK-QA-00-101, TK-QA-00-102, TK-BE-18-002, TK-BE-18-006, TK-BE-18-007, TK-BE-18-016, TK-BE-18-017, TK-BE-18-019, TK-BE-18-022, TK-BE-18-028, TK-BE-18-029, TK-BE-18-036, TK-BE-18-043, TK-BE-18-044, TK-BE-18-055, TK-BE-18-056, TK-BE-18-062, TK-BE-18-072 | M | 16 |
| TK-QA-18-44-2 | PD4 | TS-18-44 Hiệu năng, quy mô và sẵn sàng · phần PD4 | TS-18-44; TC-18-150…159; FR-18-010, FR-18-057 | TK-BE-18-010, TK-BE-18-057, TK-QA-18-44 | M | 17 |
| TK-QA-18-45 | PD3 | TS-18-45 Khả năng truy cập của các màn vận hành | TS-18-45; TC-18-160…162; FR-18-020; UI-18-01, UI-18-02, UI-18-03, UI-18-04, UI-18-05, UI-18-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-020, TK-FE-18-01, TK-FE-18-02, TK-FE-18-03, TK-FE-18-04, TK-FE-18-05, TK-FE-18-06, TK-FE-18-07, TK-FE-18-08, TK-FE-18-09, TK-FE-18-10, TK-FE-18-11, TK-FE-18-12, TK-FE-18-13, TK-FE-18-14, TK-FE-18-15, TK-FE-18-16, TK-FE-18-17, TK-FE-18-18, TK-FE-18-19, TK-FE-18-20, TK-FE-18-21, TK-FE-18-22, TK-FE-18-23, TK-FE-18-24 | M | 20 |
| TK-QA-18-46 | PD3 | TS-18-46 Tương đương hệ cũ và chức năng cũ của SRS repo | TS-18-46; TC-18-163…164; FR-18-003, FR-18-005, FR-18-007, FR-18-019, FR-18-027, FR-18-031, FR-18-034; UI-18-01, UI-18-03, UI-18-08 | TK-QA-00-101, TK-QA-00-102, TK-BE-18-003, TK-BE-18-005, TK-BE-18-007, TK-BE-18-019, TK-BE-18-027, TK-BE-18-031, TK-BE-18-034, TK-FE-18-01, TK-FE-18-03, TK-FE-18-08 | M | 20 |
| TK-QA-18-99 | PD3 | Chuẩn bị UAT và hồi quy PH-18 | D05-02-PH18 (UAT); D05-01 RG-2 | TK-QA-18-01, TK-QA-18-02, TK-QA-18-03, TK-QA-18-04, TK-QA-18-05, TK-QA-18-06, TK-QA-18-07, TK-QA-18-08, TK-QA-18-09, TK-QA-18-10, TK-QA-18-11, TK-QA-18-12, TK-QA-18-13, TK-QA-18-14, TK-QA-18-15, TK-QA-18-16, TK-QA-18-17, TK-QA-18-18, TK-QA-18-19, TK-QA-18-20, TK-QA-18-21, TK-QA-18-22, TK-QA-18-23, TK-QA-18-24, TK-QA-18-25, TK-QA-18-26, TK-QA-18-27, TK-QA-18-28, TK-QA-18-30, TK-QA-18-31, TK-QA-18-32, TK-QA-18-33, TK-QA-18-34, TK-QA-18-35, TK-QA-18-36, TK-QA-18-37, TK-QA-18-38, TK-QA-18-39, TK-QA-18-40, TK-QA-18-41, TK-QA-18-42, TK-QA-18-43, TK-QA-18-44, TK-QA-18-45, TK-QA-18-46, TK-SEC-18-002 | S | 21 |
| TK-QA-18-98 | PD4 | Chuẩn bị UAT và hồi quy PH-18 (phần PD4) | D05-02-PH18 (UAT); D05-01 RG-2 | TK-QA-18-06-2, TK-QA-18-15-2, TK-QA-18-29, TK-QA-18-31-2, TK-QA-18-33-2, TK-QA-18-41-2, TK-QA-18-44-2, TK-SEC-18-003 | S | 22 |

: Task lane QA của PH-18

### 19.8. Vận hành, quan sát, tài liệu vận hành (OPS)

Lane OPS có 3 task ở PD3, PD4; cổng kiểm chính RG-4. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-OPS-18-001 | PD3 | Quan sát PH-18: metric, dashboard, cảnh báo | NFR-18; D03-09 | TK-BE-18-000, TK-OPS-00-101 | S | 10 |
| TK-OPS-18-002 | PD3 | Runbook và tham số vận hành PH-18 | D02-03-PH18 mục 8.2; D03-09 | TK-BE-18-002, TK-BE-18-006, TK-BE-18-007, TK-BE-18-015, TK-BE-18-017, TK-BE-18-018, TK-BE-18-019, TK-BE-18-020, TK-BE-18-021, TK-BE-18-023, TK-BE-18-024, TK-BE-18-025, TK-BE-18-027, TK-BE-18-028, TK-BE-18-029, TK-BE-18-030, TK-BE-18-031, TK-BE-18-032, TK-BE-18-033, TK-BE-18-034, TK-BE-18-035, TK-BE-18-037, TK-BE-18-038, TK-BE-18-040, TK-BE-18-041, TK-BE-18-043, TK-BE-18-044, TK-BE-18-045, TK-BE-18-046, TK-BE-18-047, TK-BE-18-048, TK-BE-18-049, TK-BE-18-051, TK-BE-18-052, TK-BE-18-053, TK-BE-18-055, TK-BE-18-056, TK-BE-18-058, TK-BE-18-060, TK-BE-18-061, TK-BE-18-063, TK-BE-18-064, TK-BE-18-065, TK-BE-18-066, TK-BE-18-067, TK-BE-18-068, TK-BE-18-069, TK-BE-18-070, TK-BE-18-071, TK-BE-18-072, TK-OPS-18-001 | S | 16 |
| TK-OPS-18-003 | PD4 | Runbook và tham số vận hành PH-18 (phần PD4) | D02-03-PH18 mục 8.2; D03-09 | TK-BE-18-010, TK-BE-18-026, TK-BE-18-050, TK-BE-18-057, TK-OPS-18-001 | S | 13 |

: Task lane OPS của PH-18

## 20. PH-19 · dh-payment

Phân hệ có 168 task, phase chính PD4; theo lane: SPEC 5, DB 14, SEC 3, BE 75, FE 29, INT 1, QA 37, OPS 3, MIG 1.

### 20.1. Đặc tả máy đọc và hợp đồng (SPEC)

Lane SPEC có 5 task ở PD0, PD3; cổng kiểm chính G1, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SPEC-19-001 | PD0 | Gói đặc tả PH-19: goi.yaml, tóm tắt, AGENTS.md phân hệ | K-GOI-DAC-TA; D02-03-PH19; D03-02-PH19 | TK-SPEC-00-101, TK-SPEC-00-104 | S | 3 |
| TK-SPEC-19-002 | PD0 | Khóa hợp đồng PH-19: OpenAPI và AsyncAPI sạch lint | D03-04-PH19; 03-thiet-ke/api/ph19/ | TK-SPEC-19-001, TK-SPEC-00-105, TK-SPEC-00-102 | M | 4 |
| TK-SPEC-19-003 | PD3 | DDL PH-19 chạy được và changelog Liquibase | D03-03-PH19; 03-thiet-ke/csdl/ph19/ | TK-SPEC-19-001, TK-SPEC-00-102 | S | 4 |
| TK-SPEC-19-004 | PD3 | features.json và Gherkin chạy được PH-19 | D02-05 backlog/gherkin/us-19.feature; D05-02-PH19 | TK-SPEC-19-002, TK-SPEC-19-003 | M | 5 |
| TK-SPEC-19-005 | PD3 | Quyết định sẵn sàng PH-19 (san-sang.md) | Câu hỏi mở các tập PH19; datahub/spec/PH07/san-sang.md (mẫu) | TK-SPEC-19-004 | S | 6 |

: Task lane SPEC của PH-19

### 20.2. Cơ sở dữ liệu và lớp truy cập dữ liệu (DB)

Lane DB có 14 task ở PD4; cổng kiểm chính CI-2, CI-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-DB-19-001 | PD4 | Khung schema PH-19: vai, schema, hàm dùng chung, RLS phiên | D03-03-PH19 chương 1, 4 | TK-BE-19-000 | S | 10 |
| TK-DB-19-002 | PD4 | Bảng payment_provider, callback_route, provider_credential, provider_check_run, provider_result_mapping | D03-03-PH19 (bảng payment_provider, callback_route, provider_credential…); tệp 19-0010-provider.sql; phục vụ FR-19-001… | TK-DB-19-001 | M | 11 |
| TK-DB-19-003 | PD4 | Bảng provider_unmapped_code | D03-03-PH19 (bảng provider_unmapped_code); tệp 19-0010-provider.sql; phục vụ FR-19-031… | TK-DB-19-002 | S | 12 |
| TK-DB-19-004 | PD4 | Bảng payment_service_group, payment_service | D03-03-PH19 (bảng payment_service_group, payment_service); tệp 19-0020-catalog.sql; phục vụ FR-19-013… | TK-DB-19-002 | S | 12 |
| TK-DB-19-005 | PD4 | Bảng payment_partner, partner_client, partner_service_grant, partner_webhook_endpoint, partner_quota_usage | D03-03-PH19 (bảng payment_partner, partner_client, partner_service_grant…); tệp 19-0030-partner.sql; phục vụ FR-19-017… | TK-DB-19-004 | M | 13 |
| TK-DB-19-006 | PD4 | Bảng transaction_code_index, payment_transaction, transaction_order_guard, transaction_event, idempotency_record | D03-03-PH19 (bảng transaction_code_index, payment_transaction, transaction_order_guard…); tệp 19-0040-transaction.sql; phục vụ FR-19-022… | TK-DB-19-005 | M | 14 |
| TK-DB-19-007 | PD4 | Bảng transaction_adjustment | D03-03-PH19 (bảng transaction_adjustment); tệp 19-0040-transaction.sql; phục vụ FR-19-046 | TK-DB-19-006 | S | 15 |
| TK-DB-19-008 | PD4 | Bảng callback_inbox, callback_nonce, integration_log | D03-03-PH19 (bảng callback_inbox, callback_nonce, integration_log); tệp 19-0050-callback-log.sql; phục vụ FR-19-015… | TK-DB-19-002 | S | 12 |
| TK-DB-19-009 | PD4 | Bảng background_job, stored_file | D03-03-PH19 (bảng background_job, stored_file); tệp 19-0060-file-job.sql; phục vụ FR-19-003… | TK-DB-19-001 | S | 11 |
| TK-DB-19-010 | PD4 | Bảng approval_request, refund_request | D03-03-PH19 (bảng approval_request, refund_request); tệp 19-0070-approval-refund.sql; phục vụ FR-19-005… | TK-DB-19-006, TK-DB-19-009 | S | 15 |
| TK-DB-19-011 | PD4 | Bảng reconciliation_session, recon_provider_line, discrepancy, reconciliation_item | D03-03-PH19 (bảng reconciliation_session, recon_provider_line, discrepancy…); tệp 19-0080-recon.sql; phục vụ FR-19-031… | TK-DB-19-010 | M | 16 |
| TK-DB-19-012 | PD4 | Bảng outbox_event, webhook_delivery, notification_feed | D03-03-PH19 (bảng outbox_event, webhook_delivery, notification_feed); tệp 19-0090-messaging.sql; phục vụ FR-19-035… | TK-DB-19-005 | S | 14 |
| TK-DB-19-013 | PD4 | Bảng tenant_payment_config, payment_stats_hourly, stats_cursor, legacy_mapping, shedlock | D03-03-PH19 (bảng tenant_payment_config, payment_stats_hourly, stats_cursor…); tệp 19-0100-config-stats-migration.sql; phục vụ FR-19-006… | TK-DB-19-009 | M | 12 |
| TK-DB-19-090 | PD4 | Dữ liệu khởi tạo, quyền vai CSDL, kiểm cách ly toàn schema PH-19 | D03-03-PH19 chương 4, 5; 03-thiet-ke/csdl/ph19/test | TK-DB-19-003, TK-DB-19-007, TK-DB-19-008, TK-DB-19-011, TK-DB-19-012, TK-DB-19-013 | S | 17 |

: Task lane DB của PH-19

### 20.3. Bảo mật và phân quyền (SEC)

Lane SEC có 3 task ở PD4, PD8; cổng kiểm chính CI-2, CI-7, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SEC-19-001 | PD4 | Chính sách quyền PH-19: vai trò Keycloak, Rego PERM-19-* | D02-08 (PH-19); D03-07 | TK-SEC-00-105, TK-SPEC-19-002 | S | 5 |
| TK-SEC-19-002 | PD4 | Kiểm thử bảo mật PH-19 | D05-01; D05-02-PH19 (ca bảo mật); D03-07 | TK-BE-19-001, TK-BE-19-003, TK-BE-19-005-2, TK-BE-19-006, TK-BE-19-007, TK-BE-19-008, TK-BE-19-009, TK-BE-19-010, TK-BE-19-011, TK-BE-19-012, TK-BE-19-069, TK-BE-19-015, TK-BE-19-016, TK-BE-19-018, TK-BE-19-019, TK-BE-19-020, TK-BE-19-021, TK-BE-19-022-2, TK-BE-19-023-2, TK-BE-19-028, TK-BE-19-029-2, TK-BE-19-031, TK-BE-19-032, TK-BE-19-033, TK-BE-19-034, TK-BE-19-035, TK-BE-19-038-2, TK-BE-19-039, TK-BE-19-040, TK-BE-19-044, TK-BE-19-045, TK-BE-19-048, TK-BE-19-049, TK-BE-19-050, TK-BE-19-051, TK-BE-19-052, TK-BE-19-053, TK-BE-19-054, TK-BE-19-055, TK-BE-19-056, TK-BE-19-057, TK-BE-19-058, TK-BE-19-059, TK-BE-19-060, TK-BE-19-061, TK-BE-19-062, TK-BE-19-063, TK-BE-19-065, TK-BE-19-066, TK-BE-19-068, TK-FE-19-01, TK-FE-19-02, TK-FE-19-03, TK-FE-19-04, TK-FE-19-05, TK-FE-19-06, TK-FE-19-07, TK-FE-19-08, TK-FE-19-09, TK-FE-19-10, TK-FE-19-11, TK-FE-19-12, TK-FE-19-13, TK-FE-19-14, TK-FE-19-15, TK-FE-19-16, TK-FE-19-17, TK-FE-19-18, TK-FE-19-19, TK-FE-19-20, TK-FE-19-21, TK-FE-19-22, TK-FE-19-23, TK-FE-19-24, TK-FE-19-25, TK-FE-19-26, TK-FE-19-27, TK-FE-19-28 | M | 20 |
| TK-SEC-19-003 | PD8 | Kiểm thử bảo mật PH-19 (phần PD8) | D05-01; D05-02-PH19 (ca bảo mật); D03-07 | TK-BE-19-067 | M | 15 |

: Task lane SEC của PH-19

### 20.4. Backend và API (BE)

Lane BE có 75 task ở PD4, PD8; cổng kiểm chính CI-1…CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-BE-19-000 | PD4 | Khung mô-đun PH-19 trong dh-payment | D03-02-PH19; D04-01 §3.2 | TK-BE-00-126, TK-SPEC-19-005, TK-BE-00-001, TK-BE-00-002, TK-BE-00-003, TK-BE-00-004, TK-BE-00-005, TK-BE-00-010, TK-BE-00-011, TK-BE-00-012, TK-BE-00-020, TK-BE-00-021, TK-BE-00-022, TK-BE-00-023, TK-BE-00-024, TK-BE-00-030, TK-BE-00-031, TK-BE-00-032, TK-BE-00-033, TK-BE-00-034, TK-BE-00-040, TK-BE-00-041, TK-BE-00-042, TK-BE-00-043, TK-BE-00-050, TK-BE-00-051, TK-BE-00-052, TK-BE-00-053, TK-BE-00-054, TK-BE-00-060, TK-BE-00-061, TK-BE-00-062, TK-BE-00-070, TK-BE-00-071, TK-BE-00-072, TK-BE-00-080, TK-BE-00-081, TK-BE-00-082, TK-BE-00-090, TK-BE-00-091, TK-BE-00-092, TK-BE-00-093 | S | 9 |
| TK-BE-19-001 | PD4 | FR-19-001 Khai báo nhà cung cấp | FR-19-001; US-19-001; EP-19-A; API-19-002; EVT-19-01 | TK-SEC-19-001, TK-DB-19-002, TK-INT-00-103 | L | 12 |
| TK-BE-19-002 | PD4 | FR-19-002 Gắn thông tin xác thực nhà cung cấp | FR-19-002; US-19-002; EP-19-A; API-19-006, API-19-007 | TK-SEC-19-001, TK-DB-19-002 | L | 12 |
| TK-BE-19-003 | PD4 | FR-19-003 Kiểm tra kết nối nhà cung cấp | FR-19-003; US-19-003; EP-19-A; API-19-009, API-19-011 | TK-DB-19-009, TK-BE-19-002 | L | 13 |
| TK-BE-19-004 | PD4 | FR-19-004 Thực hiện giao dịch thử | FR-19-004; US-19-004; EP-19-A; API-19-010, API-19-011 | TK-SEC-19-001, TK-DB-19-002 | L | 12 |
| TK-BE-19-005 | PD4 | FR-19-005 Kích hoạt nhà cung cấp có phê duyệt · phần 1 luồng chính | FR-19-005; US-19-005; EP-19-A; API-19-011, API-19-012, API-19-048, API-19-049, API-19-050; EVT-19-01 | TK-SEC-19-001, TK-DB-19-010 | L | 16 |
| TK-BE-19-005-2 | PD4 | FR-19-005 Kích hoạt nhà cung cấp có phê duyệt · phần 2 nhánh và ngoại lệ | FR-19-005; US-19-005; EP-19-A; API-19-011, API-19-012, API-19-048, API-19-049, API-19-050; EVT-19-01 | TK-BE-19-005 | M | 17 |
| TK-BE-19-006 | PD4 | FR-19-006 Tạm dừng và mở lại nhà cung cấp | FR-19-006; US-19-006; EP-19-A; API-19-013, API-19-014; EVT-19-01 | TK-SEC-19-001, TK-DB-19-002, TK-DB-19-013 | L | 13 |
| TK-BE-19-007 | PD4 | FR-19-007 Danh sách, tìm kiếm, sắp xếp nhà cung cấp | FR-19-007; US-19-007; EP-19-A; API-19-001 | TK-DB-19-002, TK-BE-19-064 | S | 14 |
| TK-BE-19-008 | PD4 | FR-19-008 Xem chi tiết nhà cung cấp | FR-19-008; US-19-008; EP-19-A; API-19-003, API-19-006, API-19-011, API-19-091 | TK-DB-19-002, TK-BE-19-064 | S | 14 |
| TK-BE-19-009 | PD4 | FR-19-009 Chỉnh sửa nhà cung cấp | FR-19-009; US-19-009; EP-19-A; API-19-004 | TK-SEC-19-001, TK-DB-19-002 | M | 12 |
| TK-BE-19-010 | PD4 | FR-19-010 Xóa hoặc ngừng hẳn nhà cung cấp | FR-19-010; US-19-010; EP-19-A; API-19-005, API-19-012, API-19-048, API-19-050; EVT-19-01, EVT-19-03 | TK-SEC-19-001, TK-DB-19-002 | M | 12 |
| TK-BE-19-011 | PD4 | FR-19-011 Giám sát sức khỏe và cảnh báo lỗi kết nối | FR-19-011; US-19-011; EP-19-A; API-19-003; EVT-19-02 | TK-SEC-19-001, TK-DB-19-002 | M | 12 |
| TK-BE-19-012 | PD4 | FR-19-012 Xoay khóa và chứng thư nhà cung cấp | FR-19-012; US-19-012; EP-19-A; API-19-008 | TK-SEC-19-001, TK-DB-19-002 | M | 12 |
| TK-BE-19-069 | PD4 | FR-19-069 Quản lý bảng ánh xạ mã kết quả nhà cung cấp (đề xuất) | FR-19-069; US-19-069; EP-19-A; API-19-091, API-19-092 | TK-SEC-19-001, TK-DB-19-003, TK-DB-19-010, TK-INT-00-103 | L | 16 |
| TK-BE-19-013 | PD4 | FR-19-013 Quản lý nhóm dịch vụ | FR-19-013; US-19-013; EP-19-B; API-19-015, API-19-016, API-19-017, API-19-018, API-19-019 | TK-DB-19-004, TK-BE-19-064 | M | 14 |
| TK-BE-19-014 | PD4 | FR-19-014 Quản lý dịch vụ thanh toán | FR-19-014; US-19-014; EP-19-B; API-19-020, API-19-021, API-19-022, API-19-023, API-19-028 | TK-SEC-19-001, TK-DB-19-004 | M | 13 |
| TK-BE-19-015 | PD4 | FR-19-015 Điều khiển vòng đời dịch vụ | FR-19-015; US-19-015; EP-19-B; API-19-024, API-19-025, API-19-026, API-19-027; EVT-19-03 | TK-DB-19-004, TK-DB-19-008, TK-BE-19-064 | L | 14 |
| TK-BE-19-016 | PD4 | FR-19-016 Kiểm tra và đồng bộ mã danh mục PH-07 | FR-19-016; US-19-016; EP-19-B; API-19-016, API-19-018, API-19-021, API-19-023, API-19-028; EVT-19-03 | TK-BE-19-013, TK-BE-19-014, TK-BE-19-017 | M | 15 |
| TK-BE-19-017 | PD4 | FR-19-017 Quản lý hồ sơ đối tác | FR-19-017; US-19-017; EP-19-C; API-19-029, API-19-030, API-19-031, API-19-032 | TK-DB-19-005, TK-BE-19-064 | M | 14 |
| TK-BE-19-018 | PD4 | FR-19-018 Điều khiển vòng đời đối tác | FR-19-018; US-19-018; EP-19-C; API-19-033, API-19-034, API-19-035, API-19-048, API-19-049, API-19-050; EVT-19-04 | TK-DB-19-010, TK-BE-19-064 | L | 16 |
| TK-BE-19-019 | PD4 | FR-19-019 Cấp và thu hồi client của đối tác | FR-19-019; US-19-019; EP-19-C; API-19-036, API-19-037, API-19-038 | TK-SEC-19-001, TK-DB-19-005 | M | 14 |
| TK-BE-19-020 | PD4 | FR-19-020 Gán dịch vụ và hạn mức cho đối tác | FR-19-020; US-19-020; EP-19-C; API-19-039, API-19-040, API-19-041, API-19-108 | TK-DB-19-005, TK-BE-19-064 | S | 14 |
| TK-BE-19-021 | PD4 | FR-19-021 Cấu hình webhook của đối tác | FR-19-021; US-19-021; EP-19-C; API-19-042, API-19-043, API-19-044, API-19-045, API-19-046 | TK-DB-19-005, TK-BE-19-064 | L | 14 |
| TK-BE-19-022 | PD4 | FR-19-022 Tạo giao dịch thanh toán · phần 1 luồng chính | FR-19-022; US-19-022; EP-19-D; API-19-101, API-19-108; EVT-19-05 | TK-SEC-19-001, TK-DB-19-006, TK-INT-00-103 | L | 15 |
| TK-BE-19-022-2 | PD4 | FR-19-022 Tạo giao dịch thanh toán · phần 2 nhánh và ngoại lệ | FR-19-022; US-19-022; EP-19-D; API-19-101, API-19-108; EVT-19-05 | TK-BE-19-022 | M | 16 |
| TK-BE-19-023 | PD4 | FR-19-023 Kiểm tra hợp lệ yêu cầu thanh toán · phần 1 luồng chính | FR-19-023; US-19-023; EP-19-D; API-19-101 | TK-BE-19-022 | L | 16 |
| TK-BE-19-023-2 | PD4 | FR-19-023 Kiểm tra hợp lệ yêu cầu thanh toán · phần 2 nhánh và ngoại lệ | FR-19-023; US-19-023; EP-19-D; API-19-101 | TK-BE-19-023 | M | 17 |
| TK-BE-19-024 | PD4 | FR-19-024 Khởi tạo thanh toán tại nhà cung cấp qua adapter | FR-19-024; US-19-024; EP-19-D; API-19-101; EVT-19-06, EVT-19-08 | TK-BE-19-022, TK-BE-19-004 | L | 16 |
| TK-BE-19-025 | PD4 | FR-19-025 Xử lý người nộp quay về | FR-19-025; US-19-025; EP-19-D; API-19-202, API-19-205 | TK-DB-19-006, TK-BE-19-064, TK-INT-00-103 | L | 15 |
| TK-BE-19-026 | PD4 | FR-19-026 Hủy giao dịch chưa thanh toán | FR-19-026; US-19-026; EP-19-D; API-19-055, API-19-104; EVT-19-09 | TK-DB-19-006, TK-BE-19-064 | M | 15 |
| TK-BE-19-027 | PD4 | FR-19-027 Tự động hết hạn giao dịch | FR-19-027; US-19-027; EP-19-D; EVT-19-10 | TK-SEC-19-001, TK-DB-19-006, TK-DB-19-013 | M | 15 |
| TK-BE-19-028 | PD4 | FR-19-028 Ghi lịch sử trạng thái bất biến | FR-19-028; US-19-028; EP-19-D; API-19-054 | TK-BE-19-024, TK-BE-19-026, TK-BE-19-030, TK-BE-19-036, TK-BE-19-037, TK-BE-19-041, TK-BE-19-046 | S | 18 |
| TK-BE-19-029 | PD4 | FR-19-029 Tiếp nhận và xác minh IPN · phần 1 luồng chính | FR-19-029; US-19-029; EP-19-E; API-19-201, API-19-203, API-19-204 | TK-SEC-19-001, TK-DB-19-008, TK-INT-00-103 | L | 13 |
| TK-BE-19-029-2 | PD4 | FR-19-029 Tiếp nhận và xác minh IPN · phần 2 nhánh và ngoại lệ | FR-19-029; US-19-029; EP-19-E; API-19-201, API-19-203, API-19-204 | TK-BE-19-029 | M | 14 |
| TK-BE-19-030 | PD4 | FR-19-030 Xử lý IPN đúng một lần | FR-19-030; US-19-030; EP-19-E; API-19-201; EVT-19-07 | TK-DB-19-006, TK-BE-19-029 | L | 15 |
| TK-BE-19-031 | PD4 | FR-19-031 Cách ly IPN bất thường | FR-19-031; US-19-031; EP-19-E; API-19-201; EVT-19-17 | TK-DB-19-003, TK-DB-19-011, TK-BE-19-030 | M | 17 |
| TK-BE-19-032 | PD4 | FR-19-032 Xem và xử lý lại IPN | FR-19-032; US-19-032; EP-19-E; API-19-056, API-19-057, API-19-058 | TK-DB-19-008, TK-BE-19-064, TK-INT-00-103 | M | 14 |
| TK-BE-19-033 | PD4 | FR-19-033 Bảo đảm idempotency theo Idempotency-Key | FR-19-033; US-19-033; EP-19-F; API-19-101, API-19-104, API-19-105 | TK-DB-19-006, TK-BE-19-064 | M | 15 |
| TK-BE-19-034 | PD4 | FR-19-034 Chống trùng theo mã đơn hàng của đối tác | FR-19-034; US-19-034; EP-19-F; API-19-101, API-19-103 | TK-BE-19-023 | S | 17 |
| TK-BE-19-035 | PD4 | FR-19-035 Đối tác truy vấn trạng thái giao dịch | FR-19-035; US-19-035; EP-19-G; API-19-103, API-19-102, API-19-108, API-19-109 | TK-DB-19-006, TK-DB-19-012, TK-BE-19-064 | S | 15 |
| TK-BE-19-036 | PD4 | FR-19-036 Chủ động truy vấn nhà cung cấp cho giao dịch treo | FR-19-036; US-19-036; EP-19-G; EVT-19-07, EVT-19-08 | TK-BE-19-025, TK-BE-19-027 | M | 16 |
| TK-BE-19-037 | PD4 | FR-19-037 Đồng bộ trạng thái thủ công | FR-19-037; US-19-037; EP-19-G; API-19-053 | TK-DB-19-006, TK-BE-19-064 | S | 15 |
| TK-BE-19-038 | PD4 | FR-19-038 Lập yêu cầu hoàn tiền · phần 1 luồng chính | FR-19-038; US-19-038; EP-19-H; API-19-059, API-19-087, API-19-105; EVT-19-11 | TK-SEC-19-001, TK-DB-19-010 | L | 16 |
| TK-BE-19-038-2 | PD4 | FR-19-038 Lập yêu cầu hoàn tiền · phần 2 nhánh và ngoại lệ | FR-19-038; US-19-038; EP-19-H; API-19-059, API-19-087, API-19-105; EVT-19-11 | TK-BE-19-038 | M | 17 |
| TK-BE-19-039 | PD4 | FR-19-039 Phê duyệt hoặc từ chối hoàn tiền | FR-19-039; US-19-039; EP-19-H; API-19-048, API-19-049, API-19-050; EVT-19-12 | TK-DB-19-010, TK-BE-19-064 | M | 16 |
| TK-BE-19-040 | PD4 | FR-19-040 Thực thi hoàn tiền | FR-19-040; US-19-040; EP-19-H; API-19-062, API-19-087, API-19-088; EVT-19-13, EVT-19-14 | TK-SEC-19-001, TK-DB-19-010 | L | 16 |
| TK-BE-19-041 | PD4 | FR-19-041 Theo dõi kết quả hoàn tiền | FR-19-041; US-19-041; EP-19-H; API-19-060, API-19-061, API-19-203, API-19-106; EVT-19-13, EVT-19-14 | TK-DB-19-010, TK-BE-19-064 | S | 16 |
| TK-BE-19-042 | PD4 | FR-19-042 Lập lịch và khởi tạo phiên đối soát | FR-19-042; US-19-042; EP-19-I; API-19-063, API-19-064 | TK-SEC-19-001, TK-DB-19-011, TK-DB-19-013 | S | 17 |
| TK-BE-19-043 | PD4 | FR-19-043 Thu thập dữ liệu đối soát của nhà cung cấp | FR-19-043; US-19-043; EP-19-I; API-19-065, API-19-066, API-19-204 | TK-BE-19-042, TK-INT-00-106 | L | 18 |
| TK-BE-19-044 | PD4 | FR-19-044 So khớp tự động | FR-19-044; US-19-044; EP-19-I; API-19-066, API-19-067, API-19-070; EVT-19-15, EVT-19-17, EVT-19-18 | TK-BE-19-043 | M | 19 |
| TK-BE-19-045 | PD4 | FR-19-045 Quản lý bản ghi chênh lệch | FR-19-045; US-19-045; EP-19-I; API-19-071, API-19-072, API-19-074, API-19-087, API-19-088 | TK-DB-19-011, TK-BE-19-064 | M | 17 |
| TK-BE-19-046 | PD4 | FR-19-046 Đề xuất và phê duyệt xử lý chênh lệch | FR-19-046; US-19-046; EP-19-I; API-19-048, API-19-073, API-19-049, API-19-050; EVT-19-18 | TK-DB-19-007, TK-DB-19-011, TK-BE-19-064 | M | 17 |
| TK-BE-19-047 | PD4 | FR-19-047 Chốt và mở lại phiên đối soát | FR-19-047; US-19-047; EP-19-I; API-19-048, API-19-064, API-19-067, API-19-068, API-19-069, API-19-050; EVT-19-16 | TK-DB-19-011, TK-BE-19-064 | M | 17 |
| TK-BE-19-048 | PD4 | FR-19-048 Xuất biên bản và cung cấp kết quả đối soát | FR-19-048; US-19-048; EP-19-I; API-19-068, API-19-083, API-19-084, API-19-088, API-19-107; EVT-19-16 | TK-BE-19-047 | M | 18 |
| TK-BE-19-049 | PD4 | FR-19-049 Danh sách giao dịch, tìm theo từ khóa | FR-19-049; US-19-049; EP-19-J; API-19-051 | TK-DB-19-006, TK-BE-19-064 | S | 15 |
| TK-BE-19-050 | PD4 | FR-19-050 Tra cứu nâng cao | FR-19-050; US-19-050; EP-19-J; API-19-051 | TK-DB-19-006, TK-BE-19-064 | S | 15 |
| TK-BE-19-051 | PD4 | FR-19-051 Xem chi tiết giao dịch | FR-19-051; US-19-051; EP-19-J; API-19-052, API-19-054 | TK-DB-19-006, TK-BE-19-064 | S | 15 |
| TK-BE-19-052 | PD4 | FR-19-052 Xuất danh sách giao dịch | FR-19-052; US-19-052; EP-19-J; API-19-083, API-19-084 | TK-DB-19-006, TK-BE-19-064 | S | 15 |
| TK-BE-19-053 | PD4 | FR-19-053 Ghi nhật ký kiểm toán | FR-19-053; US-19-053; EP-19-K | TK-SEC-19-001, TK-DB-19-012 | M | 15 |
| TK-BE-19-054 | PD4 | FR-19-054 Nhật ký tích hợp giao dịch | FR-19-054; US-19-054; EP-19-K; API-19-075, API-19-076 | TK-DB-19-008, TK-BE-19-064 | S | 14 |
| TK-BE-19-055 | PD4 | FR-19-055 Liên kết truy vết đầu-cuối | FR-19-055; US-19-055; EP-19-K; API-19-052, API-19-076 | TK-DB-19-008, TK-BE-19-064 | S | 14 |
| TK-BE-19-056 | PD4 | FR-19-056 Dashboard tổng quan | FR-19-056; US-19-056; EP-19-L; API-19-080 | TK-BE-19-064 | S | 14 |
| TK-BE-19-057 | PD4 | FR-19-057 Dashboard kênh thanh toán | FR-19-057; US-19-057; EP-19-L; API-19-081, API-19-003 | TK-BE-19-064 | S | 14 |
| TK-BE-19-058 | PD4 | FR-19-058 Báo cáo định kỳ và xuất | FR-19-058; US-19-058; EP-19-L; API-19-082, API-19-083, API-19-084 | TK-BE-19-064 | S | 14 |
| TK-BE-19-059 | PD4 | FR-19-059 Phát chỉ số vận hành và cảnh báo | FR-19-059; US-19-059; EP-19-L | TK-BE-19-064 | S | 14 |
| TK-BE-19-060 | PD4 | FR-19-060 Gửi webhook kết quả có ký | FR-19-060; US-19-060; EP-19-M; API-19-109 | TK-SEC-19-001, TK-DB-19-012 | M | 15 |
| TK-BE-19-061 | PD4 | FR-19-061 Phát sự kiện qua outbox | FR-19-061; US-19-061; EP-19-M; EVT-19-01, EVT-19-02, EVT-19-03, EVT-19-04, EVT-19-05, EVT-19-06, EVT-19-07, EVT-19-08, EVT-19-09, EVT-19-10, EVT-19-11, EVT-19-12, EVT-19-13, EVT-19-14, EVT-19-15, EVT-19-16, EVT-19-17, EVT-19-18 | TK-SEC-19-001, TK-DB-19-012, TK-INT-00-107 | L | 15 |
| TK-BE-19-062 | PD4 | FR-19-062 Theo dõi và gửi lại webhook | FR-19-062; US-19-062; EP-19-M; API-19-077, API-19-078, API-19-079, API-19-109 | TK-DB-19-012, TK-BE-19-064 | S | 15 |
| TK-BE-19-063 | PD4 | FR-19-063 Cấu hình thanh toán của tenant | FR-19-063; US-19-063; EP-19-N; API-19-085, API-19-086 | TK-BE-19-064 | M | 14 |
| TK-BE-19-064 | PD4 | FR-19-064 Khởi tạo và tạm ngừng phân hệ theo tenant | FR-19-064; US-19-064; EP-19-N | TK-SEC-19-001, TK-DB-19-013, TK-SPEC-20-002 | M | 13 |
| TK-BE-19-065 | PD4 | FR-19-065 Nhập danh mục và giao dịch lịch sử từ hệ cũ | FR-19-065; US-19-065; EP-19-O; API-19-088, API-19-089, API-19-090 | TK-BE-19-064 | S | 14 |
| TK-BE-19-066 | PD4 | FR-19-066 Chuyển chế độ định tuyến theo đối tác | FR-19-066; US-19-066; EP-19-O; API-19-047, API-19-048, API-19-049, API-19-050; EVT-19-04 | TK-DB-19-010, TK-BE-19-064 | L | 16 |
| TK-BE-19-067 | PD8 | FR-19-067 Lớp tương thích API hệ cũ | FR-19-067; US-19-067; EP-19-O; API-19-110; EVT-19-05, EVT-19-06, EVT-19-07, EVT-19-08 | TK-BE-19-064 | S | 14 |
| TK-BE-19-068 | PD4 | FR-19-068 Đối chiếu sau di trú | FR-19-068; US-19-068; EP-19-O; API-19-089, API-19-090 | TK-BE-19-064 | S | 14 |

: Task lane BE của PH-19

### 20.5. Giao diện màn hình (FE)

Lane FE có 29 task ở PD4; cổng kiểm chính CI-4, CI-6, CI-9. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-FE-19-00 | PD4 | Khung tính năng PH-19 trên dh-console | D03-06-PH19 (danh sách màn); D03-06-00 §2.3 | TK-SPEC-19-002, TK-FE-00-001, TK-FE-00-002, TK-FE-00-003, TK-FE-00-004, TK-FE-00-005, TK-FE-00-011, TK-FE-00-020, TK-FE-00-021, TK-FE-00-022, TK-FE-00-023, TK-FE-00-024, TK-FE-00-030, TK-FE-00-031, TK-FE-00-032, TK-FE-00-033, TK-FE-00-034, TK-FE-00-040, TK-FE-00-043, TK-FE-00-050, TK-FE-00-051, TK-FE-00-052, TK-FE-00-053, TK-FE-00-054, TK-FE-00-060, TK-FE-00-061, TK-FE-00-062, TK-FE-00-070, TK-FE-00-071, TK-FE-00-072, TK-FE-00-080, TK-FE-00-081, TK-FE-00-082, TK-FE-00-090 | S | 18 |
| TK-FE-19-01 | PD4 | UI-19-01 Dashboard tổng quan thanh toán | UI-19-01; FR-19-011, FR-19-056, FR-19-059 | TK-FE-19-00, TK-SPEC-19-005, TK-DS-00-406 | S | 19 |
| TK-FE-19-02 | PD4 | UI-19-02 Dashboard kênh thanh toán | UI-19-02; FR-19-003, FR-19-011, FR-19-057 | TK-FE-19-00, TK-SPEC-19-005, TK-DS-00-406 | S | 19 |
| TK-FE-19-03 | PD4 | UI-19-03 Danh sách nhà cung cấp | UI-19-03; FR-19-007, FR-19-010 | TK-FE-19-00, TK-SPEC-19-005 | S | 19 |
| TK-FE-19-04 | PD4 | UI-19-04 Chi tiết nhà cung cấp | UI-19-04; FR-19-002, FR-19-003, FR-19-006, FR-19-008, FR-19-010, FR-19-011, FR-19-012, FR-19-069 | TK-FE-19-00, TK-SPEC-19-005 | S | 19 |
| TK-FE-19-05 | PD4 | UI-19-05 Biểu mẫu thêm, sửa nhà cung cấp | UI-19-05; FR-19-001, FR-19-009 | TK-FE-19-00, TK-SPEC-19-005 | S | 19 |
| TK-FE-19-06 | PD4 | UI-19-06 Trình hướng dẫn kích hoạt nhà cung cấp | UI-19-06; FR-19-003, FR-19-004, FR-19-005 | TK-FE-19-00, TK-SPEC-19-005 | S | 19 |
| TK-FE-19-07 | PD4 | UI-19-07 Danh sách nhóm dịch vụ | UI-19-07; FR-19-013 | TK-FE-19-00, TK-SPEC-19-005 | S | 19 |
| TK-FE-19-08 | PD4 | UI-19-08 Biểu mẫu nhóm dịch vụ | UI-19-08; FR-19-013, FR-19-016 | TK-FE-19-00, TK-SPEC-19-005 | S | 19 |
| TK-FE-19-09 | PD4 | UI-19-09 Danh sách dịch vụ thanh toán | UI-19-09; FR-19-014, FR-19-015, FR-19-016 | TK-FE-19-00, TK-SPEC-19-005 | S | 19 |
| TK-FE-19-10 | PD4 | UI-19-10 Chi tiết, biểu mẫu dịch vụ thanh toán | UI-19-10; FR-19-014, FR-19-015, FR-19-016 | TK-FE-19-00, TK-SPEC-19-005 | S | 19 |
| TK-FE-19-11 | PD4 | UI-19-11 Danh sách đối tác | UI-19-11; FR-19-017, FR-19-018 | TK-FE-19-00, TK-SPEC-19-005 | S | 19 |
| TK-FE-19-12 | PD4 | UI-19-12 Chi tiết đối tác | UI-19-12; FR-19-017, FR-19-018, FR-19-019, FR-19-020, FR-19-021, FR-19-066 | TK-FE-19-00, TK-SPEC-19-005 | S | 19 |
| TK-FE-19-13 | PD4 | UI-19-13 Hộp phê duyệt | UI-19-13; FR-19-005, FR-19-010, FR-19-018, FR-19-039, FR-19-046, FR-19-047, FR-19-066, FR-19-069 | TK-FE-19-00, TK-SPEC-19-005, TK-DS-00-368 | S | 19 |
| TK-FE-19-14 | PD4 | UI-19-14 Tra cứu giao dịch | UI-19-14; FR-19-027, FR-19-049, FR-19-050, FR-19-052 | TK-FE-19-00, TK-SPEC-19-005 | S | 19 |
| TK-FE-19-15 | PD4 | UI-19-15 Chi tiết giao dịch | UI-19-15; FR-19-026, FR-19-027, FR-19-028, FR-19-030, FR-19-036, FR-19-037, FR-19-051, FR-19-055 | TK-FE-19-00, TK-SPEC-19-005 | S | 19 |
| TK-FE-19-16 | PD4 | UI-19-16 Danh sách và chi tiết IPN | UI-19-16; FR-19-029, FR-19-030, FR-19-031, FR-19-032 | TK-FE-19-00, TK-SPEC-19-005 | S | 19 |
| TK-FE-19-17 | PD4 | UI-19-17 Danh sách yêu cầu hoàn tiền | UI-19-17; FR-19-041 | TK-FE-19-00, TK-SPEC-19-005 | S | 19 |
| TK-FE-19-18 | PD4 | UI-19-18 Lập, xem chi tiết yêu cầu hoàn tiền | UI-19-18; FR-19-038, FR-19-039, FR-19-040, FR-19-041 | TK-FE-19-00, TK-SPEC-19-005 | S | 19 |
| TK-FE-19-19 | PD4 | UI-19-19 Danh sách phiên đối soát | UI-19-19; FR-19-042 | TK-FE-19-00, TK-SPEC-19-005, TK-DS-00-386 | S | 19 |
| TK-FE-19-20 | PD4 | UI-19-20 Chi tiết phiên đối soát | UI-19-20; FR-19-043, FR-19-044, FR-19-047, FR-19-048 | TK-FE-19-00, TK-SPEC-19-005 | S | 19 |
| TK-FE-19-21 | PD4 | UI-19-21 Danh sách chênh lệch | UI-19-21; FR-19-045 | TK-FE-19-00, TK-SPEC-19-005 | S | 19 |
| TK-FE-19-22 | PD4 | UI-19-22 Chi tiết chênh lệch và đề xuất xử lý | UI-19-22; FR-19-045, FR-19-046 | TK-FE-19-00, TK-SPEC-19-005 | S | 19 |
| TK-FE-19-23 | PD4 | UI-19-23 Nhật ký tích hợp | UI-19-23; FR-19-023, FR-19-054, FR-19-055 | TK-FE-19-00, TK-SPEC-19-005 | S | 19 |
| TK-FE-19-24 | PD4 | UI-19-24 Theo dõi webhook | UI-19-24; FR-19-060, FR-19-062 | TK-FE-19-00, TK-SPEC-19-005 | S | 19 |
| TK-FE-19-25 | PD4 | UI-19-25 Báo cáo định kỳ | UI-19-25; FR-19-058 | TK-FE-19-00, TK-SPEC-19-005, TK-DS-00-406 | S | 19 |
| TK-FE-19-26 | PD4 | UI-19-26 Cấu hình thanh toán của tenant | UI-19-26; FR-19-063 | TK-FE-19-00, TK-SPEC-19-005, TK-DS-00-368 | S | 19 |
| TK-FE-19-27 | PD4 | UI-19-27 Di trú và chạy song song | UI-19-27; FR-19-065, FR-19-066, FR-19-068 | TK-FE-19-00, TK-SPEC-19-005 | S | 19 |
| TK-FE-19-28 | PD4 | UI-19-28 Trang kết quả thanh toán cho người nộp | UI-19-28; FR-19-025 | TK-FE-19-00, TK-SPEC-19-005 | S | 19 |

: Task lane FE của PH-19

### 20.6. Tích hợp giữa phân hệ và hệ ngoài (INT)

Lane INT có 1 task ở PD4; cổng kiểm chính CI-3, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-INT-19-001 | PD4 | Tích hợp PH-19 với PH-20: FR-19-064 | FR-19-064; tham chiếu API-20-166 | TK-BE-19-064, TK-BE-20-008, TK-BE-20-034 | M | 15 |

: Task lane INT của PH-19

### 20.7. Kiểm thử và đánh giá (QA)

Lane QA có 37 task ở PD4, PD8; cổng kiểm chính CI-9, RG-2, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-QA-19-01 | PD4 | TS-19-01 Khai báo NCC và thông tin xác thực | TS-19-01; TC-19-001…005; FR-19-001, FR-19-002, FR-19-009, FR-19-022, FR-19-025; UI-19-03, UI-19-04, UI-19-05 | TK-QA-00-101, TK-QA-00-102, TK-BE-19-001, TK-BE-19-002, TK-BE-19-009, TK-BE-19-022-2, TK-BE-19-025, TK-FE-19-03, TK-FE-19-04, TK-FE-19-05 | M | 20 |
| TK-QA-19-02 | PD4 | TS-19-02 Kiểm tra kết nối và giao dịch thử | TS-19-02; TC-19-004…029; FR-19-003, FR-19-004; UI-19-01, UI-19-06, UI-19-14, UI-19-28 | TK-QA-00-101, TK-QA-00-102, TK-BE-19-003, TK-BE-19-004, TK-FE-19-01, TK-FE-19-06, TK-FE-19-14, TK-FE-19-28 | M | 20 |
| TK-QA-19-03 | PD4 | TS-19-03 Kích hoạt NCC có phê duyệt | TS-19-03; TC-19-051…055; FR-19-005; UI-19-06, UI-19-13 | TK-QA-00-101, TK-QA-00-102, TK-BE-19-005-2, TK-FE-19-06, TK-FE-19-13 | M | 20 |
| TK-QA-19-04 | PD4 | TS-19-04 Tạm dừng, mở lại, ngừng hẳn NCC | TS-19-04; TC-19-001…081; FR-19-005, FR-19-006, FR-19-010; UI-19-02, UI-19-03, UI-19-04 | TK-QA-00-101, TK-QA-00-102, TK-BE-19-005-2, TK-BE-19-006, TK-BE-19-010, TK-FE-19-02, TK-FE-19-03, TK-FE-19-04 | M | 20 |
| TK-QA-19-05 | PD4 | TS-19-05 Tra cứu và cập nhật NCC | TS-19-05; TC-19-101…107; FR-19-007, FR-19-008, FR-19-009, FR-19-069; UI-19-03, UI-19-04, UI-19-05 | TK-QA-00-101, TK-QA-00-102, TK-BE-19-007, TK-BE-19-008, TK-BE-19-009, TK-BE-19-069, TK-FE-19-03, TK-FE-19-04, TK-FE-19-05 | M | 20 |
| TK-QA-19-06 | PD4 | TS-19-06 Giám sát sức khỏe và xoay khóa | TS-19-06; TC-19-126…129; FR-19-011, FR-19-012, FR-19-024, FR-19-059; UI-19-01, UI-19-02, UI-19-03, UI-19-04 | TK-QA-00-101, TK-QA-00-102, TK-BE-19-011, TK-BE-19-012, TK-BE-19-024, TK-BE-19-059, TK-FE-19-01, TK-FE-19-02, TK-FE-19-03, TK-FE-19-04 | M | 20 |
| TK-QA-19-07 | PD4 | TS-19-07 Quản lý nhóm dịch vụ | TS-19-07; TC-19-151…152; FR-19-013, FR-19-016; UI-19-07, UI-19-08, UI-19-14 | TK-QA-00-101, TK-QA-00-102, TK-BE-19-016, TK-FE-19-07, TK-FE-19-08, TK-FE-19-14 | M | 20 |
| TK-QA-19-08 | PD4 | TS-19-08 Quản lý dịch vụ thanh toán | TS-19-08; TC-19-176…180; FR-19-014, FR-19-015, FR-19-016; UI-19-09, UI-19-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-19-015, TK-BE-19-016, TK-FE-19-09, TK-FE-19-10 | M | 20 |
| TK-QA-19-09 | PD4 | TS-19-09 Đăng ký và phê duyệt đối tác | TS-19-09; TC-19-201…207; FR-19-017, FR-19-018, FR-19-019; UI-19-11, UI-19-12, UI-19-13 | TK-QA-00-101, TK-QA-00-102, TK-BE-19-017, TK-BE-19-018, TK-BE-19-019, TK-FE-19-11, TK-FE-19-12, TK-FE-19-13 | M | 20 |
| TK-QA-19-10 | PD4 | TS-19-10 Client, dịch vụ được gán, webhook đối tác | TS-19-10; TC-19-226…230; FR-19-019, FR-19-020, FR-19-021; UI-19-12 | TK-QA-00-101, TK-QA-00-102, TK-BE-19-019, TK-BE-19-020, TK-BE-19-021, TK-FE-19-12 | M | 20 |
| TK-QA-19-11 | PD4 | TS-19-11 Tạo giao dịch thanh toán | TS-19-11; TC-19-251…258; FR-19-017, FR-19-022, FR-19-023, FR-19-024, FR-19-028, FR-19-033, FR-19-034, FR-19-036; UI-19-15 | TK-QA-00-101, TK-QA-00-102, TK-BE-19-017, TK-BE-19-022-2, TK-BE-19-023-2, TK-BE-19-028, TK-BE-19-033, TK-BE-19-034, TK-FE-19-15 | M | 20 |
| TK-QA-19-12 | PD4 | TS-19-12 Người nộp quay về | TS-19-12; TC-19-276…278; FR-19-020, FR-19-021, FR-19-025, FR-19-029, FR-19-036; UI-19-28 | TK-QA-00-101, TK-QA-00-102, TK-BE-19-020, TK-BE-19-021, TK-BE-19-029-2, TK-BE-19-036, TK-FE-19-28 | M | 20 |
| TK-QA-19-13 | PD4 | TS-19-13 Nhận và xử lý IPN | TS-19-13; TC-19-301…306; FR-19-003, FR-19-020, FR-19-028, FR-19-029, FR-19-030, FR-19-031, FR-19-060; UI-19-15, UI-19-16 | TK-QA-00-101, TK-QA-00-102, TK-BE-19-003, TK-BE-19-020, TK-BE-19-028, TK-BE-19-029-2, TK-BE-19-031, TK-BE-19-060, TK-FE-19-15, TK-FE-19-16 | M | 20 |
| TK-QA-19-14 | PD4 | TS-19-14 Hủy và hết hạn giao dịch | TS-19-14; TC-19-326…329; FR-19-026, FR-19-027; UI-19-15 | TK-QA-00-101, TK-QA-00-102, TK-BE-19-026, TK-BE-19-027, TK-FE-19-15 | M | 20 |
| TK-QA-19-15 | PD4 | TS-19-15 Đối tác truy vấn trạng thái | TS-19-15; TC-19-351…353; FR-19-004, FR-19-025, FR-19-035, FR-19-060 | TK-QA-00-101, TK-QA-00-102, TK-BE-19-004, TK-BE-19-025, TK-BE-19-035, TK-BE-19-060 | M | 16 |
| TK-QA-19-16 | PD4 | TS-19-16 Đồng bộ trạng thái và xử lý lại IPN | TS-19-16; TC-19-304…379; FR-19-032, FR-19-036, FR-19-037; UI-19-15, UI-19-16 | TK-QA-00-101, TK-QA-00-102, TK-BE-19-032, TK-BE-19-036, TK-BE-19-037, TK-FE-19-15, TK-FE-19-16 | M | 20 |
| TK-QA-19-17 | PD4 | TS-19-17 Lập yêu cầu hoàn tiền | TS-19-17; TC-19-401…403; FR-19-038; UI-19-15, UI-19-18 | TK-QA-00-101, TK-QA-00-102, TK-BE-19-038-2, TK-FE-19-15, TK-FE-19-18 | M | 20 |
| TK-QA-19-18 | PD4 | TS-19-18 Phê duyệt và thực thi hoàn tiền | TS-19-18; TC-19-401…433; FR-19-038, FR-19-039, FR-19-040, FR-19-041; UI-19-13, UI-19-17, UI-19-18 | TK-QA-00-101, TK-QA-00-102, TK-BE-19-038-2, TK-BE-19-039, TK-BE-19-040, TK-BE-19-041, TK-FE-19-13, TK-FE-19-17, TK-FE-19-18 | M | 20 |
| TK-QA-19-19 | PD4 | TS-19-19 Đối soát ngày | TS-19-19; TC-19-451…456; FR-19-008, FR-19-042, FR-19-043, FR-19-044, FR-19-045; UI-19-19, UI-19-20 | TK-QA-00-101, TK-QA-00-102, TK-BE-19-008, TK-BE-19-044, TK-BE-19-045, TK-FE-19-19, TK-FE-19-20 | M | 20 |
| TK-QA-19-20 | PD4 | TS-19-20 Xử lý chênh lệch | TS-19-20; TC-19-454…481; FR-19-044, FR-19-045, FR-19-046; UI-19-21, UI-19-22 | TK-QA-00-101, TK-QA-00-102, TK-BE-19-044, TK-BE-19-045, TK-BE-19-046, TK-FE-19-21, TK-FE-19-22 | M | 20 |
| TK-QA-19-21 | PD4 | TS-19-21 Chốt, mở lại phiên và biên bản | TS-19-21; TC-19-451…505; FR-19-016, FR-19-047, FR-19-048; UI-19-20 | TK-QA-00-101, TK-QA-00-102, TK-BE-19-016, TK-BE-19-048, TK-FE-19-20 | M | 20 |
| TK-QA-19-22 | PD4 | TS-19-22 Tra cứu và xuất giao dịch | TS-19-22; TC-19-526…530; FR-19-029, FR-19-030, FR-19-049, FR-19-050, FR-19-052; UI-19-14, UI-19-15 | TK-QA-00-101, TK-QA-00-102, TK-BE-19-029-2, TK-BE-19-030, TK-BE-19-049, TK-BE-19-050, TK-BE-19-052, TK-FE-19-14, TK-FE-19-15 | M | 20 |
| TK-QA-19-23 | PD4 | TS-19-23 Chi tiết giao dịch | TS-19-23; TC-19-551…553; FR-19-024, FR-19-026, FR-19-051, FR-19-055; UI-19-15 | TK-QA-00-101, TK-QA-00-102, TK-BE-19-024, TK-BE-19-026, TK-BE-19-051, TK-BE-19-055, TK-FE-19-15 | M | 20 |
| TK-QA-19-24 | PD4 | TS-19-24 Nhật ký kiểm toán và tích hợp | TS-19-24; TC-19-576…579; FR-19-015, FR-19-026, FR-19-053, FR-19-054, FR-19-055; UI-19-23 | TK-QA-00-101, TK-QA-00-102, TK-BE-19-015, TK-BE-19-026, TK-BE-19-053, TK-BE-19-054, TK-BE-19-055, TK-FE-19-23 | M | 20 |
| TK-QA-19-25 | PD4 | TS-19-25 Dashboard và cảnh báo | TS-19-25; TC-19-601…605; FR-19-006, FR-19-025, FR-19-026, FR-19-056, FR-19-057, FR-19-059; UI-19-01, UI-19-02 | TK-QA-00-101, TK-QA-00-102, TK-BE-19-006, TK-BE-19-025, TK-BE-19-026, TK-BE-19-056, TK-BE-19-057, TK-BE-19-059, TK-FE-19-01, TK-FE-19-02 | M | 20 |
| TK-QA-19-26 | PD4 | TS-19-26 Báo cáo định kỳ | TS-19-26; TC-19-626…628; FR-19-009, FR-19-058; UI-19-25 | TK-QA-00-101, TK-QA-00-102, TK-BE-19-009, TK-BE-19-058, TK-FE-19-25 | M | 20 |
| TK-QA-19-27 | PD4 | TS-19-27 Thông báo kết quả cho đối tác | TS-19-27; TC-19-651…657; FR-19-005, FR-19-013, FR-19-021, FR-19-060, FR-19-061, FR-19-062; UI-19-24 | TK-QA-00-101, TK-QA-00-102, TK-BE-19-005-2, TK-BE-19-013, TK-BE-19-021, TK-BE-19-060, TK-BE-19-061, TK-BE-19-062, TK-FE-19-24 | M | 20 |
| TK-QA-19-28 | PD4 | TS-19-28 Cấu hình và khởi tạo tenant | TS-19-28; TC-19-676…679; FR-19-025, FR-19-063, FR-19-064; UI-19-26 | TK-QA-00-101, TK-QA-00-102, TK-BE-19-025, TK-BE-19-063, TK-FE-19-26 | M | 20 |
| TK-QA-19-29 | PD4 | TS-19-29 Di trú và chạy song song · phần PD4 | TS-19-29; TC-19-701…709; FR-19-017, FR-19-065, FR-19-066, FR-19-068; UI-19-12, UI-19-13, UI-19-27 | TK-QA-00-101, TK-QA-00-102, TK-BE-19-017, TK-BE-19-065, TK-BE-19-066, TK-BE-19-068, TK-FE-19-12, TK-FE-19-13, TK-FE-19-27 | M | 20 |
| TK-QA-19-29-2 | PD8 | TS-19-29 Di trú và chạy song song · phần PD8 | TS-19-29; TC-19-701…709; FR-19-067; UI-19-12, UI-19-13, UI-19-27 | TK-BE-19-067, TK-QA-19-29 | M | 21 |
| TK-QA-19-30 | PD4 | TS-19-30 Bảo mật callback và webhook | TS-19-30; TC-19-726…733; FR-19-018, FR-19-019, FR-19-020, FR-19-021, FR-19-023, FR-19-025, FR-19-028, FR-19-029… | TK-QA-00-101, TK-QA-00-102, TK-BE-19-018, TK-BE-19-019, TK-BE-19-020, TK-BE-19-021, TK-BE-19-023-2, TK-BE-19-028, TK-BE-19-029-2, TK-BE-19-060 | M | 19 |
| TK-QA-19-31 | PD4 | TS-19-31 Cách ly tenant và RLS | TS-19-31; TC-19-751…756; FR-19-022, FR-19-025 | TK-QA-00-101, TK-QA-00-102, TK-BE-19-022-2, TK-BE-19-025 | M | 17 |
| TK-QA-19-32 | PD4 | TS-19-32 Hiệu năng, tải và dung lượng | TS-19-32; TC-19-776…786; FR-19-001, FR-19-002, FR-19-003, FR-19-004, FR-19-005, FR-19-006, FR-19-007, FR-19-008…; UI-19-01, UI-19-02 | TK-QA-00-101, TK-QA-00-102, TK-BE-19-001, TK-BE-19-003, TK-BE-19-004, TK-BE-19-005-2, TK-BE-19-006, TK-BE-19-007, TK-BE-19-008, TK-BE-19-009, TK-BE-19-011, TK-BE-19-012, TK-BE-19-013, TK-BE-19-044, TK-BE-19-052, TK-BE-19-060, TK-FE-19-01, TK-FE-19-02 | L | 20 |
| TK-QA-19-33 | PD4 | TS-19-33 Phân quyền và tách nhiệm | TS-19-33; TC-19-427…805 | TK-QA-00-101, TK-QA-00-102, TK-BE-19-000 | M | 10 |
| TK-QA-19-34 | PD4 | TS-19-34 Chịu lỗi, phục hồi và an toàn dữ liệu | TS-19-34; TC-19-826…836; FR-19-010, FR-19-011, FR-19-012, FR-19-013, FR-19-014, FR-19-015, FR-19-016, FR-19-017…; UI-19-02, UI-19-15 | TK-QA-00-101, TK-QA-00-102, TK-BE-19-010, TK-BE-19-011, TK-BE-19-012, TK-BE-19-015, TK-BE-19-016, TK-BE-19-022-2, TK-BE-19-028, TK-BE-19-031, TK-BE-19-032, TK-BE-19-054, TK-BE-19-055, TK-FE-19-02, TK-FE-19-15 | L | 20 |
| TK-QA-19-99 | PD4 | Chuẩn bị UAT và hồi quy PH-19 | D05-02-PH19 (UAT); D05-01 RG-2 | TK-QA-19-01, TK-QA-19-02, TK-QA-19-03, TK-QA-19-04, TK-QA-19-05, TK-QA-19-06, TK-QA-19-07, TK-QA-19-08, TK-QA-19-09, TK-QA-19-10, TK-QA-19-11, TK-QA-19-12, TK-QA-19-13, TK-QA-19-14, TK-QA-19-15, TK-QA-19-16, TK-QA-19-17, TK-QA-19-18, TK-QA-19-19, TK-QA-19-20, TK-QA-19-21, TK-QA-19-22, TK-QA-19-23, TK-QA-19-24, TK-QA-19-25, TK-QA-19-26, TK-QA-19-27, TK-QA-19-28, TK-QA-19-29, TK-QA-19-30, TK-QA-19-31, TK-QA-19-32, TK-QA-19-33, TK-QA-19-34, TK-SEC-19-002 | S | 21 |
| TK-QA-19-98 | PD8 | Chuẩn bị UAT và hồi quy PH-19 (phần PD8) | D05-02-PH19 (UAT); D05-01 RG-2 | TK-QA-19-29-2, TK-SEC-19-003 | S | 22 |

: Task lane QA của PH-19

### 20.8. Vận hành, quan sát, tài liệu vận hành (OPS)

Lane OPS có 3 task ở PD4, PD8; cổng kiểm chính RG-4. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-OPS-19-001 | PD4 | Quan sát PH-19: metric, dashboard, cảnh báo | NFR-19; D03-09 | TK-BE-19-000, TK-OPS-00-101 | S | 10 |
| TK-OPS-19-002 | PD4 | Runbook và tham số vận hành PH-19 | D02-03-PH19 mục 8.2; D03-09 | TK-BE-19-001, TK-BE-19-003, TK-BE-19-005-2, TK-BE-19-006, TK-BE-19-007, TK-BE-19-008, TK-BE-19-009, TK-BE-19-010, TK-BE-19-011, TK-BE-19-012, TK-BE-19-069, TK-BE-19-015, TK-BE-19-016, TK-BE-19-018, TK-BE-19-019, TK-BE-19-020, TK-BE-19-021, TK-BE-19-022-2, TK-BE-19-023-2, TK-BE-19-028, TK-BE-19-029-2, TK-BE-19-031, TK-BE-19-032, TK-BE-19-033, TK-BE-19-034, TK-BE-19-035, TK-BE-19-038-2, TK-BE-19-039, TK-BE-19-040, TK-BE-19-044, TK-BE-19-045, TK-BE-19-048, TK-BE-19-049, TK-BE-19-050, TK-BE-19-051, TK-BE-19-052, TK-BE-19-053, TK-BE-19-054, TK-BE-19-055, TK-BE-19-056, TK-BE-19-057, TK-BE-19-058, TK-BE-19-059, TK-BE-19-060, TK-BE-19-061, TK-BE-19-062, TK-BE-19-063, TK-BE-19-065, TK-BE-19-066, TK-BE-19-068, TK-OPS-19-001 | S | 20 |
| TK-OPS-19-003 | PD8 | Runbook và tham số vận hành PH-19 (phần PD8) | D02-03-PH19 mục 8.2; D03-09 | TK-BE-19-067, TK-OPS-19-001 | S | 15 |

: Task lane OPS của PH-19

### 20.9. Di trú hệ cũ (MIG)

Lane MIG có 1 task ở PD4; cổng kiểm chính RG-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-MIG-19-001 | PD4 | Di trú dữ liệu hệ cũ sang PH-19: PayGov (provider, service, partner, giao dịch) | D03-03-PH19 (ánh xạ hệ cũ); D00-03 (LGC) | TK-MIG-00-101, TK-DB-19-090 | M | 18 |

: Task lane MIG của PH-19

## 21. PH-20 · dh-platform

Phân hệ có 185 task, phase chính PD1; theo lane: SPEC 5, DB 15, SEC 3, BE 73, FE 23, INT 12, QA 51, OPS 3.

### 21.1. Đặc tả máy đọc và hợp đồng (SPEC)

Lane SPEC có 5 task ở PD0; cổng kiểm chính G1, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SPEC-20-001 | PD0 | Gói đặc tả PH-20: goi.yaml, tóm tắt, AGENTS.md phân hệ | K-GOI-DAC-TA; D02-03-PH20; D03-02-PH20 | TK-SPEC-00-101, TK-SPEC-00-104 | S | 3 |
| TK-SPEC-20-002 | PD0 | Khóa hợp đồng PH-20: OpenAPI và AsyncAPI sạch lint | D03-04-PH20; 03-thiet-ke/api/ph20/ | TK-SPEC-20-001, TK-SPEC-00-105, TK-SPEC-00-102 | M | 4 |
| TK-SPEC-20-003 | PD0 | DDL PH-20 chạy được và changelog Liquibase | D03-03-PH20; 03-thiet-ke/csdl/ph20/ | TK-SPEC-20-001, TK-SPEC-00-102 | S | 4 |
| TK-SPEC-20-004 | PD0 | features.json và Gherkin chạy được PH-20 | D02-05 backlog/gherkin/us-20.feature; D05-02-PH20 | TK-SPEC-20-002, TK-SPEC-20-003 | M | 5 |
| TK-SPEC-20-005 | PD0 | Quyết định sẵn sàng PH-20 (san-sang.md) | Câu hỏi mở các tập PH20; datahub/spec/PH07/san-sang.md (mẫu) | TK-SPEC-20-004 | S | 6 |

: Task lane SPEC của PH-20

### 21.2. Cơ sở dữ liệu và lớp truy cập dữ liệu (DB)

Lane DB có 15 task ở PD1; cổng kiểm chính CI-2, CI-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-DB-20-001 | PD1 | Khung schema PH-20: vai, schema, hàm dùng chung, RLS phiên | D03-03-PH20 chương 1, 4 | TK-BE-20-000 | S | 10 |
| TK-DB-20-002 | PD1 | Bảng file_object, provisioning_template, tenant, organization, tenant_contact | D03-03-PH20 (bảng file_object, provisioning_template, tenant…); tệp 20-0010-core.sql; phục vụ FR-20-001… | TK-DB-20-001 | M | 11 |
| TK-DB-20-003 | PD1 | Bảng tenant_contract | D03-03-PH20 (bảng tenant_contract); tệp 20-0010-core.sql; phục vụ FR-20-005 | TK-DB-20-002 | S | 12 |
| TK-DB-20-004 | PD1 | Bảng platform_module, module_dependency, tenant_module, tenant_feature_flag | D03-03-PH20 (bảng platform_module, module_dependency, tenant_module…); tệp 20-0020-module.sql; phục vụ FR-20-016… | TK-DB-20-002 | M | 12 |
| TK-DB-20-005 | PD1 | Bảng tenant_platform_config, tenant_settings, tenant_config_version, config_drift, cross_tenant_policy | D03-03-PH20 (bảng tenant_platform_config, tenant_settings, tenant_config_version…); tệp 20-0030-config.sql; phục vụ FR-20-017… | TK-DB-20-002 | M | 12 |
| TK-DB-20-006 | PD1 | Bảng provisioning_run, provisioning_step, smoke_test_result | D03-03-PH20 (bảng provisioning_run, provisioning_step, smoke_test_result); tệp 20-0040-provision.sql; phục vụ FR-20-008… | TK-DB-20-002 | S | 12 |
| TK-DB-20-007 | PD1 | Bảng tenant_quota, quota_change_request, quota_override, usage_snapshot, usage_snapshot_default | D03-03-PH20 (bảng tenant_quota, quota_change_request, quota_override…); tệp 20-0050-quota.sql; phục vụ FR-20-007… | TK-DB-20-002 | M | 12 |
| TK-DB-20-008 | PD1 | Bảng quota_alert, usage_report | D03-03-PH20 (bảng quota_alert, usage_report); tệp 20-0050-quota.sql; phục vụ FR-20-029… | TK-DB-20-002 | S | 12 |
| TK-DB-20-009 | PD1 | Bảng lifecycle_request, tenant_status_history, data_export_package, data_export_item | D03-03-PH20 (bảng lifecycle_request, tenant_status_history, data_export_package…); tệp 20-0060-lifecycle.sql; phục vụ FR-20-013… | TK-DB-20-007, TK-DB-20-006, TK-DB-20-004 | M | 13 |
| TK-DB-20-010 | PD1 | Bảng merge_plan, merge_mapping, merge_participant_run, merge_conflict | D03-03-PH20 (bảng merge_plan, merge_mapping, merge_participant_run…); tệp 20-0070-merge.sql; phục vụ FR-20-045… | TK-DB-20-004 | M | 13 |
| TK-DB-20-011 | PD1 | Bảng org_import_job, org_import_row | D03-03-PH20 (bảng org_import_job, org_import_row); tệp 20-0075-orgimport.sql; phục vụ FR-20-055 | TK-DB-20-002 | S | 12 |
| TK-DB-20-012 | PD1 | Bảng product_release, release_component, tenant_release_subscription, maintenance_window, upgrade_plan | D03-03-PH20 (bảng product_release, release_component, tenant_release_subscription…); tệp 20-0080-release.sql; phục vụ FR-20-059… | TK-DB-20-002 | M | 12 |
| TK-DB-20-013 | PD1 | Bảng upgrade_wave, tenant_upgrade, leak_test_run | D03-03-PH20 (bảng upgrade_wave, tenant_upgrade, leak_test_run); tệp 20-0080-release.sql; phục vụ FR-20-061… | TK-DB-20-012 | S | 13 |
| TK-DB-20-014 | PD1 | Bảng outbox, inbox_event, idempotency_key | D03-03-PH20 (bảng outbox, inbox_event, idempotency_key); tệp 20-0085-ops.sql; phục vụ FR-20-008… | TK-DB-20-001 | S | 11 |
| TK-DB-20-090 | PD1 | Dữ liệu khởi tạo, quyền vai CSDL, kiểm cách ly toàn schema PH-20 | D03-03-PH20 chương 4, 5; 03-thiet-ke/csdl/ph20/test | TK-DB-20-003, TK-DB-20-005, TK-DB-20-008, TK-DB-20-009, TK-DB-20-010, TK-DB-20-011, TK-DB-20-013, TK-DB-20-014 | S | 14 |

: Task lane DB của PH-20

### 21.3. Bảo mật và phân quyền (SEC)

Lane SEC có 3 task ở PD1, PD4; cổng kiểm chính CI-2, CI-7, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-SEC-20-001 | PD1 | Chính sách quyền PH-20: vai trò Keycloak, Rego PERM-20-* | D02-08 (PH-20); D03-07 | TK-SEC-00-105, TK-SPEC-20-002 | S | 5 |
| TK-SEC-20-002 | PD1 | Kiểm thử bảo mật PH-20 | D05-01; D05-02-PH20 (ca bảo mật); D03-07 | TK-BE-20-001-2, TK-BE-20-002, TK-BE-20-003, TK-BE-20-004, TK-BE-20-005, TK-BE-20-006, TK-BE-20-007, TK-BE-20-008-2, TK-BE-20-009, TK-BE-20-010, TK-BE-20-011, TK-BE-20-012, TK-BE-20-014, TK-BE-20-018, TK-BE-20-019, TK-BE-20-020, TK-BE-20-021, TK-BE-20-022, TK-BE-20-023, TK-BE-20-024, TK-BE-20-026, TK-BE-20-027, TK-BE-20-029, TK-BE-20-030, TK-BE-20-031, TK-BE-20-032, TK-BE-20-034, TK-BE-20-035, TK-BE-20-036, TK-BE-20-037, TK-BE-20-038, TK-BE-20-039, TK-BE-20-041, TK-BE-20-042, TK-BE-20-043, TK-BE-20-044, TK-BE-20-045, TK-BE-20-046, TK-BE-20-047, TK-BE-20-048, TK-BE-20-049, TK-BE-20-050, TK-BE-20-051, TK-BE-20-052, TK-BE-20-053, TK-BE-20-054, TK-BE-20-055, TK-BE-20-056, TK-BE-20-057, TK-BE-20-058, TK-BE-20-060, TK-BE-20-061, TK-BE-20-062, TK-BE-20-063, TK-BE-20-064, TK-BE-20-065, TK-BE-20-066, TK-BE-20-067, TK-BE-20-068, TK-BE-20-069, TK-BE-20-070, TK-FE-20-01, TK-FE-20-02, TK-FE-20-03, TK-FE-20-04, TK-FE-20-05, TK-FE-20-06, TK-FE-20-07, TK-FE-20-08, TK-FE-20-09, TK-FE-20-10, TK-FE-20-11, TK-FE-20-12, TK-FE-20-13, TK-FE-20-14, TK-FE-20-15, TK-FE-20-16, TK-FE-20-17, TK-FE-20-18, TK-FE-20-19, TK-FE-20-20, TK-FE-20-21, TK-FE-20-22 | M | 20 |
| TK-SEC-20-003 | PD4 | Kiểm thử bảo mật PH-20 (phần PD4) | D05-01; D05-02-PH20 (ca bảo mật); D03-07 | TK-BE-20-017, TK-BE-20-025 | M | 15 |

: Task lane SEC của PH-20

### 21.4. Backend và API (BE)

Lane BE có 73 task ở PD1, PD4; cổng kiểm chính CI-1…CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-BE-20-000 | PD1 | Khung mô-đun PH-20 trong dh-platform | D03-02-PH20; D04-01 §3.2 | TK-BE-00-125, TK-SPEC-20-005, TK-BE-00-001, TK-BE-00-002, TK-BE-00-003, TK-BE-00-004, TK-BE-00-005, TK-BE-00-010, TK-BE-00-011, TK-BE-00-012, TK-BE-00-020, TK-BE-00-021, TK-BE-00-022, TK-BE-00-023, TK-BE-00-024, TK-BE-00-030, TK-BE-00-031, TK-BE-00-032, TK-BE-00-033, TK-BE-00-034, TK-BE-00-040, TK-BE-00-041, TK-BE-00-042, TK-BE-00-043, TK-BE-00-050, TK-BE-00-051, TK-BE-00-052, TK-BE-00-053, TK-BE-00-054, TK-BE-00-060, TK-BE-00-061, TK-BE-00-062, TK-BE-00-070, TK-BE-00-071, TK-BE-00-072, TK-BE-00-080, TK-BE-00-081, TK-BE-00-082, TK-BE-00-090, TK-BE-00-091, TK-BE-00-092, TK-BE-00-093 | S | 9 |
| TK-BE-20-001 | PD1 | FR-20-001 Khai báo tenant mới · phần 1 luồng chính | FR-20-001; US-20-001; EP-20-A; API-20-002, API-20-005 | TK-BE-20-015, TK-SPEC-12-002 | L | 16 |
| TK-BE-20-001-2 | PD1 | FR-20-001 Khai báo tenant mới · phần 2 nhánh và ngoại lệ | FR-20-001; US-20-001; EP-20-A; API-20-002, API-20-005 | TK-BE-20-001 | M | 17 |
| TK-BE-20-002 | PD1 | FR-20-002 Liệt kê, tìm, lọc tenant toàn nền tảng | FR-20-002; US-20-002; EP-20-A; API-20-001 | TK-SEC-20-001, TK-DB-20-002 | S | 12 |
| TK-BE-20-003 | PD1 | FR-20-003 Xem chi tiết tenant | FR-20-003; US-20-003; EP-20-A; API-20-003 | TK-SEC-20-001, TK-DB-20-002 | S | 12 |
| TK-BE-20-004 | PD1 | FR-20-004 Sửa hồ sơ hành chính của tenant | FR-20-004; US-20-004; EP-20-A; API-20-004; EVT-20-09 | TK-SEC-20-001, TK-DB-20-002 | M | 12 |
| TK-BE-20-005 | PD1 | FR-20-005 Quản lý đầu mối và hợp đồng dịch vụ của tenant | FR-20-005; US-20-005; EP-20-A; API-20-007, API-20-008, API-20-009, API-20-010, API-20-011, API-20-012 | TK-SEC-20-001, TK-DB-20-003 | M | 13 |
| TK-BE-20-006 | PD1 | FR-20-006 Bảo vệ tenant đặc biệt PLATFORM và COMMON | FR-20-006; US-20-006; EP-20-A | TK-SEC-20-001, TK-DB-20-002 | S | 12 |
| TK-BE-20-007 | PD1 | FR-20-007 Kiểm tra sẵn sàng trước khởi tạo | FR-20-007; US-20-007; EP-20-A; API-20-005, API-20-006 | TK-DB-20-007, TK-BE-20-008 | S | 15 |
| TK-BE-20-008 | PD1 | FR-20-008 Chạy saga khởi tạo tenant · phần 1 luồng chính | FR-20-008; US-20-008; EP-20-B; API-20-166, API-20-013; EVT-20-01, EVT-20-07, EVT-20-02, EVT-20-03 | TK-DB-20-014, TK-BE-20-016 | L | 14 |
| TK-BE-20-008-2 | PD1 | FR-20-008 Chạy saga khởi tạo tenant · phần 2 nhánh và ngoại lệ | FR-20-008; US-20-008; EP-20-B; API-20-166, API-20-013; EVT-20-01, EVT-20-07, EVT-20-02, EVT-20-03 | TK-BE-20-008 | M | 15 |
| TK-BE-20-009 | PD1 | FR-20-009 Theo dõi tiến độ saga thời gian thực | FR-20-009; US-20-009; EP-20-B; API-20-014, API-20-015, API-20-016 | TK-SEC-20-001, TK-DB-20-006 | S | 13 |
| TK-BE-20-010 | PD1 | FR-20-010 Thử lại saga từ bước lỗi | FR-20-010; US-20-010; EP-20-B; API-20-017, API-20-018, API-20-019; EVT-20-01 | TK-SEC-20-001, TK-DB-20-006 | S | 13 |
| TK-BE-20-011 | PD1 | FR-20-011 Bù trừ và hủy khởi tạo | FR-20-011; US-20-011; EP-20-B; API-20-020, API-20-021; EVT-20-04 | TK-SEC-20-001, TK-DB-20-006 | L | 13 |
| TK-BE-20-012 | PD1 | FR-20-012 Kiểm tra khói sau khởi tạo | FR-20-012; US-20-012; EP-20-B; API-20-015, API-20-022 | TK-SEC-20-001, TK-DB-20-006 | M | 13 |
| TK-BE-20-013 | PD1 | FR-20-013 Kích hoạt tenant và bàn giao cho quản trị tỉnh | FR-20-013; US-20-013; EP-20-B; API-20-023; EVT-20-03, EVT-20-04 | TK-SEC-20-001, TK-DB-20-009, TK-DB-20-014, TK-SPEC-01-002 | L | 14 |
| TK-BE-20-014 | PD1 | FR-20-014 Đo và báo thời gian khởi tạo tenant (KPI-12) cho PH-16 | FR-20-014; US-20-014; EP-20-B; API-20-024 | TK-BE-20-013, TK-SPEC-16-002 | S | 15 |
| TK-BE-20-015 | PD1 | FR-20-015 Quản lý mẫu khởi tạo có phiên bản | FR-20-015; US-20-015; EP-20-B; API-20-025, API-20-026, API-20-027, API-20-028, API-20-029, API-20-030, API-20-031, API-20-032 | TK-BE-20-033 | M | 15 |
| TK-BE-20-016 | PD1 | FR-20-016 Khởi tạo bổ sung cho tenant đang hoạt động | FR-20-016; US-20-016; EP-20-B; API-20-013, API-20-033, API-20-034; EVT-20-07 | TK-SEC-20-001, TK-DB-20-004, TK-DB-20-006 | M | 13 |
| TK-BE-20-017 | PD4 | FR-20-017 Khởi tạo tenant chế độ DEDICATED_CLUSTER | FR-20-017; US-20-017; EP-20-B; API-20-035, API-20-036, API-20-037, API-20-038 | TK-SEC-20-001, TK-DB-20-005, TK-DB-20-006 | L | 13 |
| TK-BE-20-018 | PD1 | FR-20-018 Cài đặt tỉnh do quản trị tỉnh tự quản | FR-20-018; US-20-018; EP-20-C; API-20-135, API-20-136, API-20-160; EVT-20-09 | TK-SEC-20-001, TK-DB-20-005 | M | 13 |
| TK-BE-20-019 | PD1 | FR-20-019 Cấu hình nền tảng của tenant | FR-20-019; US-20-019; EP-20-C; API-20-039, API-20-040; EVT-20-09 | TK-SEC-20-001, TK-DB-20-005, TK-SPEC-03-002 | L | 13 |
| TK-BE-20-020 | PD1 | FR-20-020 Ghi cấu hình tenant vào kho GitOps có phiên bản và áp xuống | FR-20-020; US-20-020; EP-20-C; API-20-039, API-20-040; EVT-20-09 | TK-SEC-20-001, TK-DB-20-005, TK-DB-20-014 | L | 13 |
| TK-BE-20-021 | PD1 | FR-20-021 Lịch sử, so sánh, khôi phục phiên bản cấu hình | FR-20-021; US-20-021; EP-20-C; API-20-041, API-20-042, API-20-043; EVT-20-09 | TK-SEC-20-001, TK-DB-20-005 | S | 13 |
| TK-BE-20-022 | PD1 | FR-20-022 Phát hiện lệch cấu hình và đối chiếu định kỳ | FR-20-022; US-20-022; EP-20-C; API-20-044, API-20-045, API-20-046 | TK-SEC-20-001, TK-DB-20-005, TK-SPEC-12-002 | M | 13 |
| TK-BE-20-023 | PD1 | FR-20-023 Chính sách tiếp nhận truy cập liên tenant của tỉnh | FR-20-023; US-20-023; EP-20-C; API-20-165, API-20-137, API-20-138; EVT-20-09 | TK-SEC-20-001, TK-DB-20-005, TK-SPEC-12-002 | S | 13 |
| TK-BE-20-024 | PD1 | FR-20-024 Xem nhật ký truy cập liên tenant vào tỉnh | FR-20-024; US-20-024; EP-20-C; API-20-139 | TK-SEC-20-001, TK-DB-20-005 | S | 13 |
| TK-BE-20-025 | PD4 | FR-20-025 Chuyển chế độ cách ly của tenant | FR-20-025; US-20-025; EP-20-C; API-20-047, API-20-076, API-20-077, API-20-079; EVT-20-09, EVT-20-04 | TK-SEC-20-001, TK-DB-20-009 | L | 14 |
| TK-BE-20-026 | PD1 | FR-20-026 Đặt hạn mức hợp đồng của tenant | FR-20-026; US-20-026; EP-20-D; API-20-164, API-20-048, API-20-049; EVT-20-05 | TK-SEC-20-001, TK-DB-20-007, TK-SPEC-03-002 | M | 13 |
| TK-BE-20-027 | PD1 | FR-20-027 Đổi hạn mức có duyệt và đẩy xuống nơi thực thi | FR-20-027; US-20-027; EP-20-D; API-20-164, API-20-050, API-20-051, API-20-052, API-20-053; EVT-20-05 | TK-SEC-20-001, TK-DB-20-007, TK-SPEC-03-002 | L | 13 |
| TK-BE-20-028 | PD1 | FR-20-028 Thu thập sử dụng tài nguyên theo tenant | FR-20-028; US-20-028; EP-20-D | TK-SEC-20-001, TK-DB-20-007 | S | 13 |
| TK-BE-20-029 | PD1 | FR-20-029 Cảnh báo ngưỡng hạn mức 80% và 100% | FR-20-029; US-20-029; EP-20-D; API-20-058, API-20-059; EVT-20-06 | TK-DB-20-008, TK-BE-20-028, TK-SPEC-13-002 | M | 14 |
| TK-BE-20-030 | PD1 | FR-20-030 Xem sử dụng tài nguyên của tỉnh và toàn nền tảng | FR-20-030; US-20-030; EP-20-D; API-20-056, API-20-057, API-20-140, API-20-141 | TK-SEC-20-001, TK-DB-20-007 | S | 13 |
| TK-BE-20-031 | PD1 | FR-20-031 Báo cáo sử dụng tài nguyên theo kỳ, xuất tệp | FR-20-031; US-20-031; EP-20-D; API-20-060, API-20-061, API-20-062 | TK-SEC-20-001, TK-DB-20-008 | S | 13 |
| TK-BE-20-032 | PD1 | FR-20-032 Ghi đè hạn mức tạm thời có thời hạn | FR-20-032; US-20-032; EP-20-D; API-20-048, API-20-054, API-20-055; EVT-20-05 | TK-SEC-20-001, TK-DB-20-007 | M | 13 |
| TK-BE-20-033 | PD1 | FR-20-033 Danh mục phân hệ của nền tảng và ma trận phụ thuộc | FR-20-033; US-20-033; EP-20-E; API-20-063 | TK-DB-20-004, TK-BE-20-059 | S | 14 |
| TK-BE-20-034 | PD1 | FR-20-034 Bật phân hệ cho tenant | FR-20-034; US-20-034; EP-20-E; API-20-166, API-20-064, API-20-065; EVT-20-07 | TK-SEC-20-001, TK-DB-20-004, TK-SPEC-19-002 | M | 13 |
| TK-BE-20-035 | PD1 | FR-20-035 Tắt, tạm ngừng phân hệ cho tenant | FR-20-035; US-20-035; EP-20-E; API-20-064, API-20-066, API-20-067, API-20-068; EVT-20-08, EVT-20-07 | TK-SEC-20-001, TK-DB-20-004, TK-SPEC-19-002 | M | 13 |
| TK-BE-20-036 | PD1 | FR-20-036 Cờ tính năng theo tenant | FR-20-036; US-20-036; EP-20-E; API-20-069, API-20-070; EVT-20-09 | TK-SEC-20-001, TK-DB-20-004 | S | 13 |
| TK-BE-20-037 | PD1 | FR-20-037 Cung cấp trạng thái phân hệ cho menu và giao diện | FR-20-037; US-20-037; EP-20-E; API-20-163, API-20-142 | TK-SEC-20-001, TK-DB-20-004 | S | 13 |
| TK-BE-20-038 | PD1 | FR-20-038 Tạm ngừng tenant | FR-20-038; US-20-038; EP-20-F; API-20-071, API-20-079; EVT-20-04 | TK-SEC-20-001, TK-DB-20-009, TK-SPEC-12-002 | L | 14 |
| TK-BE-20-039 | PD1 | FR-20-039 Khôi phục tenant | FR-20-039; US-20-039; EP-20-F; API-20-071, API-20-079; EVT-20-04 | TK-SEC-20-001, TK-DB-20-009, TK-SPEC-12-002 | M | 14 |
| TK-BE-20-040 | PD1 | FR-20-040 Đề nghị và duyệt chấm dứt tenant | FR-20-040; US-20-040; EP-20-F; API-20-071, API-20-073, API-20-074, API-20-075, API-20-076, API-20-077, API-20-078; EVT-20-04 | TK-SEC-20-001, TK-DB-20-009 | M | 14 |
| TK-BE-20-041 | PD1 | FR-20-041 Xuất gói bàn giao dữ liệu tenant | FR-20-041; US-20-041; EP-20-F; API-20-168, API-20-080, API-20-081, API-20-082, API-20-083, API-20-084; EVT-20-16 | TK-BE-20-040 | L | 15 |
| TK-BE-20-042 | PD1 | FR-20-042 Thực hiện chấm dứt tenant | FR-20-042; US-20-042; EP-20-F; API-20-079; EVT-20-04 | TK-SEC-20-001, TK-DB-20-009, TK-SPEC-09-002, TK-SPEC-13-002 | L | 14 |
| TK-BE-20-043 | PD1 | FR-20-043 Lịch sử vòng đời và quyết định | FR-20-043; US-20-043; EP-20-F; API-20-072, API-20-074, API-20-085 | TK-SEC-20-001, TK-DB-20-009 | S | 14 |
| TK-BE-20-044 | PD1 | FR-20-044 Thông báo thay đổi trạng thái tenant | FR-20-044; US-20-044; EP-20-F; API-20-085; EVT-20-04 | TK-SEC-20-001, TK-DB-20-009, TK-DB-20-014 | S | 14 |
| TK-BE-20-045 | PD1 | FR-20-045 Lập kế hoạch sáp nhập | FR-20-045; US-20-045; EP-20-G; API-20-086, API-20-087, API-20-088, API-20-089, API-20-090, API-20-091, API-20-092, API-20-093; EVT-20-10 | TK-DB-20-010, TK-BE-20-008, TK-SPEC-12-002 | L | 15 |
| TK-BE-20-046 | PD1 | FR-20-046 Lập bảng ánh xạ sáp nhập | FR-20-046; US-20-046; EP-20-G; API-20-094, API-20-095, API-20-096 | TK-SEC-20-001, TK-DB-20-010 | S | 14 |
| TK-BE-20-047 | PD1 | FR-20-047 Chạy thử sáp nhập | FR-20-047; US-20-047; EP-20-G; API-20-167, API-20-097 | TK-SEC-20-001, TK-DB-20-010, TK-SPEC-18-002 | S | 14 |
| TK-BE-20-048 | PD1 | FR-20-048 Điều phối chuyển dữ liệu theo phân hệ | FR-20-048; US-20-048; EP-20-G; API-20-167, API-20-088, API-20-098, API-20-099, API-20-100; EVT-20-10, EVT-20-04 | TK-SEC-20-001, TK-DB-20-010, TK-SPEC-18-002 | L | 14 |
| TK-BE-20-049 | PD1 | FR-20-049 Xử lý xung đột sáp nhập | FR-20-049; US-20-049; EP-20-G; API-20-101, API-20-102, API-20-103 | TK-SEC-20-001, TK-DB-20-010 | S | 14 |
| TK-BE-20-050 | PD1 | FR-20-050 Chuyển định danh và cấp song song thông tin xác thực HTTT | FR-20-050; US-20-050; EP-20-G; API-20-104, API-20-105; EVT-12-13 | TK-SEC-20-001, TK-DB-20-010, TK-SPEC-01-002, TK-SPEC-12-002 | S | 14 |
| TK-BE-20-051 | PD1 | FR-20-051 Chuyển tiếp lượt gọi và chuyển tenant nguồn sang MERGED | FR-20-051; US-20-051; EP-20-G; API-20-164, API-20-106; EVT-20-11, EVT-20-04 | TK-SEC-20-001, TK-DB-20-010, TK-SPEC-03-002 | L | 14 |
| TK-BE-20-052 | PD1 | FR-20-052 Kết thúc sáp nhập sau thời gian chuyển tiếp | FR-20-052; US-20-052; EP-20-G; API-20-107, API-20-108; EVT-20-12, EVT-20-04 | TK-SEC-20-001, TK-DB-20-010, TK-SPEC-13-002 | M | 14 |
| TK-BE-20-053 | PD1 | FR-20-053 Quản lý danh mục tổ chức | FR-20-053; US-20-053; EP-20-H; API-20-143, API-20-144, API-20-145, API-20-146; EVT-20-13 | TK-SEC-20-001, TK-DB-20-002 | M | 12 |
| TK-BE-20-054 | PD1 | FR-20-054 Hiệu lực, giải thể, sáp nhập tổ chức có tổ chức kế thừa | FR-20-054; US-20-054; EP-20-H; API-20-147, API-20-148, API-20-149, API-20-150, API-20-151; EVT-20-13 | TK-SEC-20-001, TK-DB-20-002, TK-SPEC-01-002 | M | 12 |
| TK-BE-20-055 | PD1 | FR-20-055 Nhập tổ chức từ Excel, CSV có xem trước và xuất | FR-20-055; US-20-055; EP-20-H; API-20-153, API-20-154, API-20-155, API-20-156; EVT-20-13 | TK-SEC-20-001, TK-DB-20-011 | M | 13 |
| TK-BE-20-056 | PD1 | FR-20-056 Đồng bộ tổ chức khi sắp xếp đơn vị hành chính | FR-20-056; US-20-056; EP-20-H; API-20-157, API-20-158; EVT-20-13 | TK-SEC-20-001, TK-DB-20-002, TK-DB-20-014, TK-SPEC-07-002 | S | 12 |
| TK-BE-20-057 | PD1 | FR-20-057 API đọc tổ chức cho phân hệ khác | FR-20-057; US-20-057; EP-20-H; API-20-169, API-20-170, API-20-171 | TK-SEC-20-001, TK-DB-20-002 | S | 12 |
| TK-BE-20-058 | PD1 | FR-20-058 Đánh dấu và tra cứu tổ chức chủ quản dữ liệu | FR-20-058; US-20-058; EP-20-H; API-20-171, API-20-152; EVT-20-13 | TK-SEC-20-001, TK-DB-20-002 | S | 12 |
| TK-BE-20-059 | PD1 | FR-20-059 Danh mục phiên bản sản phẩm | FR-20-059; US-20-059; EP-20-I; API-20-109, API-20-110, API-20-111, API-20-112, API-20-115, API-20-116 | TK-SEC-20-001, TK-DB-20-012 | S | 13 |
| TK-BE-20-060 | PD1 | FR-20-060 Kênh phát hành và đăng ký kênh của tenant | FR-20-060; US-20-060; EP-20-I; API-20-001, API-20-113, API-20-114, API-20-117; EVT-20-14 | TK-SEC-20-001, TK-DB-20-012 | S | 13 |
| TK-BE-20-061 | PD1 | FR-20-061 Lập kế hoạch nâng cấp theo sóng và cửa sổ bảo trì | FR-20-061; US-20-061; EP-20-I; API-20-118, API-20-119, API-20-120, API-20-121, API-20-160; EVT-20-15 | TK-SEC-20-001, TK-DB-20-013 | M | 14 |
| TK-BE-20-062 | PD1 | FR-20-062 Theo dõi nâng cấp, dừng sóng, quay lui | FR-20-062; US-20-062; EP-20-I; API-20-119, API-20-122, API-20-123, API-20-124, API-20-125, API-20-126, API-20-127; EVT-20-15 | TK-SEC-20-001, TK-DB-20-013 | L | 14 |
| TK-BE-20-063 | PD1 | FR-20-063 Thông báo phát hành và lịch bảo trì tới tỉnh | FR-20-063; US-20-063; EP-20-I; API-20-128; EVT-20-14 | TK-SEC-20-001, TK-DB-20-012, TK-DB-20-014 | S | 13 |
| TK-BE-20-064 | PD1 | FR-20-064 Xem phiên bản, ghi chú phát hành, lịch bảo trì của tỉnh | FR-20-064; US-20-064; EP-20-I; API-20-135, API-20-159 | TK-SEC-20-001, TK-DB-20-013 | S | 14 |
| TK-BE-20-065 | PD1 | FR-20-065 Registry tenant cho phân hệ khác | FR-20-065; US-20-065; EP-20-J; API-20-162, API-20-163 | TK-SEC-20-001, TK-DB-20-004, TK-DB-20-005 | S | 13 |
| TK-BE-20-066 | PD1 | FR-20-066 Thực thi trạng thái tenant ở data plane và control plane | FR-20-066; US-20-066; EP-20-J; API-20-163, API-20-164, API-20-142 | TK-SEC-20-001, TK-DB-20-004, TK-SPEC-03-002 | S | 13 |
| TK-BE-20-067 | PD1 | FR-20-067 Bảng điều khiển nền tảng đa tenant | FR-20-067; US-20-067; EP-20-J; API-20-129 | TK-SEC-20-001, TK-DB-20-007, TK-DB-20-008, TK-DB-20-013 | S | 14 |
| TK-BE-20-068 | PD1 | FR-20-068 Nhật ký kiểm toán thao tác PH-20 | FR-20-068; US-20-068; EP-20-J; API-20-130, API-20-161 | TK-SEC-20-001, TK-DB-20-009, TK-DB-20-014, TK-SPEC-13-002 | S | 14 |
| TK-BE-20-069 | PD1 | FR-20-069 Tham số 20.* của phân hệ | FR-20-069; US-20-069; EP-20-J; API-20-131 | TK-SEC-20-001, TK-DB-20-005, TK-DB-20-007 | S | 13 |
| TK-BE-20-070 | PD1 | FR-20-070 Điều phối kiểm thử rò rỉ chéo tenant định kỳ | FR-20-070; US-20-070; EP-20-J; API-20-132, API-20-133, API-20-134 | TK-SEC-20-001, TK-DB-20-013 | S | 14 |

: Task lane BE của PH-20

### 21.5. Giao diện màn hình (FE)

Lane FE có 23 task ở PD1; cổng kiểm chính CI-4, CI-6, CI-9. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-FE-20-00 | PD1 | Khung tính năng PH-20 trên dh-console | D03-06-PH20 (danh sách màn); D03-06-00 §2.3 | TK-SPEC-20-002, TK-FE-00-001, TK-FE-00-002, TK-FE-00-003, TK-FE-00-004, TK-FE-00-005, TK-FE-00-011, TK-FE-00-020, TK-FE-00-021, TK-FE-00-022, TK-FE-00-023, TK-FE-00-024, TK-FE-00-030, TK-FE-00-031, TK-FE-00-032, TK-FE-00-033, TK-FE-00-034, TK-FE-00-040, TK-FE-00-043, TK-FE-00-050, TK-FE-00-051, TK-FE-00-052, TK-FE-00-053, TK-FE-00-054, TK-FE-00-060, TK-FE-00-061, TK-FE-00-062, TK-FE-00-070, TK-FE-00-071, TK-FE-00-072, TK-FE-00-080, TK-FE-00-081, TK-FE-00-082, TK-FE-00-090 | S | 18 |
| TK-FE-20-01 | PD1 | UI-20-01 Danh sách tenant | UI-20-01; FR-20-002, FR-20-006 | TK-FE-20-00, TK-SPEC-20-005 | S | 19 |
| TK-FE-20-02 | PD1 | UI-20-02 Khai báo tenant (wizard 5 bước) | UI-20-02; FR-20-001, FR-20-007, FR-20-008, FR-20-017 | TK-FE-20-00, TK-SPEC-20-005, TK-DS-00-363, TK-DS-00-375 | S | 19 |
| TK-FE-20-03 | PD1 | UI-20-03 Chi tiết tenant (7 tab) | UI-20-03; FR-20-003, FR-20-004, FR-20-005, FR-20-008, FR-20-017, FR-20-019, FR-20-020, FR-20-025, FR-20-043, FR-20-060… | TK-FE-20-00, TK-SPEC-20-005, TK-DS-00-363 | M | 19 |
| TK-FE-20-04 | PD1 | UI-20-04 Tiến độ khởi tạo | UI-20-04; FR-20-007, FR-20-008, FR-20-009, FR-20-010, FR-20-011, FR-20-012, FR-20-013, FR-20-016 | TK-FE-20-00, TK-SPEC-20-005, TK-DS-00-243 | S | 19 |
| TK-FE-20-05 | PD1 | UI-20-05 Hạn mức tenant | UI-20-05; FR-20-026, FR-20-027, FR-20-032 | TK-FE-20-00, TK-SPEC-20-005, TK-DS-00-363 | S | 19 |
| TK-FE-20-06 | PD1 | UI-20-06 Sử dụng tài nguyên toàn nền tảng | UI-20-06; FR-20-028, FR-20-029, FR-20-030, FR-20-031 | TK-FE-20-00, TK-SPEC-20-005, TK-DS-00-406 | S | 19 |
| TK-FE-20-07 | PD1 | UI-20-07 Phân hệ và tính năng của tenant | UI-20-07; FR-20-033, FR-20-034, FR-20-035, FR-20-036 | TK-FE-20-00, TK-SPEC-20-005, TK-DS-00-370 | S | 19 |
| TK-FE-20-08 | PD1 | UI-20-08 Đổi trạng thái tenant | UI-20-08; FR-20-038, FR-20-039, FR-20-040, FR-20-041, FR-20-042 | TK-FE-20-00, TK-SPEC-20-005, TK-DS-00-372 | S | 19 |
| TK-FE-20-09 | PD1 | UI-20-09 Lập kế hoạch sáp nhập (wizard) | UI-20-09; FR-20-045, FR-20-046, FR-20-047 | TK-FE-20-00, TK-SPEC-20-005, TK-DS-00-363, TK-DS-00-375 | S | 19 |
| TK-FE-20-10 | PD1 | UI-20-10 Theo dõi sáp nhập | UI-20-10; FR-20-047, FR-20-048, FR-20-049, FR-20-050, FR-20-051, FR-20-052 | TK-FE-20-00, TK-SPEC-20-005 | S | 19 |
| TK-FE-20-11 | PD1 | UI-20-11 Danh sách sáp nhập | UI-20-11; FR-20-045 | TK-FE-20-00, TK-SPEC-20-005 | S | 19 |
| TK-FE-20-12 | PD1 | UI-20-12 Cài đặt tỉnh | UI-20-12; FR-20-018, FR-20-061, FR-20-063, FR-20-064 | TK-FE-20-00, TK-SPEC-20-005, TK-DS-00-203, TK-DS-00-221, TK-DS-00-241, TK-DS-00-227 | S | 19 |
| TK-FE-20-13 | PD1 | UI-20-13 Sử dụng tài nguyên của tỉnh | UI-20-13; FR-20-028, FR-20-029, FR-20-030 | TK-FE-20-00, TK-SPEC-20-005, TK-DS-00-406 | S | 19 |
| TK-FE-20-14 | PD1 | UI-20-14 Danh mục tổ chức (cây và bảng) | UI-20-14; FR-20-053, FR-20-054, FR-20-055, FR-20-056, FR-20-058 | TK-FE-20-00, TK-SPEC-20-005, TK-DS-00-408, TK-DS-00-367 | S | 19 |
| TK-FE-20-15 | PD1 | UI-20-15 Chi tiết, biểu mẫu tổ chức | UI-20-15; FR-20-053, FR-20-054, FR-20-058 | TK-FE-20-00, TK-SPEC-20-005, TK-DS-00-227 | S | 19 |
| TK-FE-20-16 | PD1 | UI-20-16 Nhập tổ chức | UI-20-16; FR-20-055 | TK-FE-20-00, TK-SPEC-20-005, TK-DS-00-375 | S | 19 |
| TK-FE-20-17 | PD1 | UI-20-17 Phiên bản và lệch cấu hình | UI-20-17; FR-20-020, FR-20-021, FR-20-022 | TK-FE-20-00, TK-SPEC-20-005, TK-DS-00-369 | S | 19 |
| TK-FE-20-18 | PD1 | UI-20-18 Phiên bản sản phẩm và kênh | UI-20-18; FR-20-059, FR-20-060 | TK-FE-20-00, TK-SPEC-20-005 | S | 19 |
| TK-FE-20-19 | PD1 | UI-20-19 Kế hoạch nâng cấp theo sóng | UI-20-19; FR-20-061, FR-20-062, FR-20-063 | TK-FE-20-00, TK-SPEC-20-005, TK-DS-00-375 | S | 19 |
| TK-FE-20-20 | PD1 | UI-20-20 Bảng điều khiển đa tenant | UI-20-20; FR-20-014, FR-20-016, FR-20-067, FR-20-070 | TK-FE-20-00, TK-SPEC-20-005, TK-DS-00-406 | S | 19 |
| TK-FE-20-21 | PD1 | UI-20-21 Mẫu khởi tạo | UI-20-21; FR-20-015, FR-20-017 | TK-FE-20-00, TK-SPEC-20-005, TK-DS-00-363 | S | 19 |
| TK-FE-20-22 | PD1 | UI-20-22 Truy cập liên tenant vào tỉnh | UI-20-22; FR-20-023, FR-20-024 | TK-FE-20-00, TK-SPEC-20-005 | S | 19 |

: Task lane FE của PH-20

### 21.6. Tích hợp giữa phân hệ và hệ ngoài (INT)

Lane INT có 12 task ở PD1, PD2, PD3, PD4, PD5, PD8; cổng kiểm chính CI-3, CI-5. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-INT-20-001 | PD2 | Tích hợp PH-20 với PH-01: FR-20-013, FR-20-050, FR-20-054 | FR-20-013; FR-20-050; FR-20-054; tham chiếu FR-01-032, FR-01-054 | TK-BE-20-013, TK-BE-01-032, TK-BE-20-050, TK-BE-01-054, TK-BE-20-054 | M | 15 |
| TK-INT-20-002 | PD2 | Tích hợp PH-20 với PH-03: FR-20-019, FR-20-027, FR-20-066 | FR-20-019; FR-20-027; FR-20-066; tham chiếu EVT-03-11, FR-03-039 | TK-BE-20-019, TK-BE-03-039, TK-BE-20-027, TK-BE-03-023, TK-BE-20-066 | M | 16 |
| TK-INT-20-003 | PD4 | Tích hợp PH-20 với PH-03: FR-20-026, FR-20-051 | FR-20-026; FR-20-051; tham chiếu EVT-03-10, FR-03-037 | TK-BE-20-026, TK-BE-03-037, TK-BE-20-051 | M | 15 |
| TK-INT-20-004 | PD3 | Tích hợp PH-20 với PH-07: FR-20-056 | FR-20-056; tham chiếu EVT-07-10 | TK-BE-20-056, TK-BE-07-016 | M | 14 |
| TK-INT-20-005 | PD4 | Tích hợp PH-20 với PH-09: FR-20-042 | FR-20-042; tham chiếu EVT-09-21, FR-09-043 | TK-BE-20-042, TK-BE-09-043 | M | 15 |
| TK-INT-20-006 | PD1 | Tích hợp PH-20 với PH-12: FR-20-001, FR-20-022, FR-20-023, FR-20-038… | FR-20-001; FR-20-022; FR-20-023; FR-20-038; FR-20-039; tham chiếu API-12-082, API-12-083, API-12-084, API-12-085, FR-12-003, FR-12-017, FR-12-027 | TK-BE-20-001-2, TK-BE-12-003, TK-BE-20-022, TK-BE-12-042, TK-BE-20-023, TK-BE-12-017, TK-BE-12-027, TK-BE-20-038, TK-BE-12-043, TK-BE-20-039 | M | 18 |
| TK-INT-20-007 | PD4 | Tích hợp PH-20 với PH-12: FR-20-045, FR-20-050 | FR-20-045; FR-20-050; tham chiếu API-12-045, API-12-046, EVT-12-13 | TK-BE-20-045, TK-BE-12-019, TK-BE-20-050 | M | 16 |
| TK-INT-20-008 | PD2 | Tích hợp PH-20 với PH-13: FR-20-029, FR-20-068 | FR-20-029; FR-20-068; tham chiếu API-13-072, EVT-13-14 | TK-BE-20-029, TK-BE-13-001, TK-BE-20-068, TK-BE-13-059 | M | 16 |
| TK-INT-20-009 | PD8 | Tích hợp PH-20 với PH-13: FR-20-042, FR-20-052 | FR-20-042; FR-20-052; tham chiếu API-13-073 | TK-BE-20-042, TK-BE-13-060, TK-BE-20-052 | M | 15 |
| TK-INT-20-010 | PD5 | Tích hợp PH-20 với PH-16: FR-20-014 | FR-20-014; tham chiếu API-16-030 | TK-BE-20-014, TK-BE-16-012 | M | 16 |
| TK-INT-20-011 | PD4 | Tích hợp PH-20 với PH-18: FR-20-047, FR-20-048 | FR-20-047; FR-20-048; tham chiếu API-18-150 | TK-BE-20-047, TK-BE-18-057, TK-BE-20-048 | M | 15 |
| TK-INT-20-012 | PD4 | Tích hợp PH-20 với PH-19: FR-20-034, FR-20-035 | FR-20-034; FR-20-035; tham chiếu FR-19-064 | TK-BE-20-034, TK-BE-19-064, TK-BE-20-035 | M | 14 |

: Task lane INT của PH-20

### 21.7. Kiểm thử và đánh giá (QA)

Lane QA có 51 task ở PD1, PD4; cổng kiểm chính CI-9, RG-2, RG-3. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-QA-20-01 | PD1 | TS-20-01 Tra cứu và xem chi tiết tenant toàn nền tảng | TS-20-01; TC-20-001…004; FR-20-002, FR-20-003, FR-20-060; UI-20-01, UI-20-03 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-002, TK-BE-20-003, TK-BE-20-060, TK-FE-20-01, TK-FE-20-03 | M | 20 |
| TK-QA-20-02 | PD1 | TS-20-02 Khai báo tenant mới và kiểm tra sẵn sàng · phần PD1 | TS-20-02; TC-20-005…012; FR-20-001, FR-20-005, FR-20-007, FR-20-020; UI-20-02, UI-20-04, UI-20-20 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-001-2, TK-BE-20-005, TK-BE-20-007, TK-BE-20-020, TK-FE-20-02, TK-FE-20-04, TK-FE-20-20 | M | 20 |
| TK-QA-20-02-2 | PD4 | TS-20-02 Khai báo tenant mới và kiểm tra sẵn sàng · phần PD4 | TS-20-02; TC-20-005…012; FR-20-017; UI-20-02, UI-20-04, UI-20-20 | TK-BE-20-017, TK-QA-20-02 | M | 21 |
| TK-QA-20-03 | PD1 | TS-20-03 Sửa hồ sơ, đầu mối, hợp đồng và bảo vệ tenant đặc biệt | TS-20-03; TC-20-013…018; FR-20-004, FR-20-005, FR-20-006; UI-20-03 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-004, TK-BE-20-005, TK-BE-20-006, TK-FE-20-03 | M | 20 |
| TK-QA-20-04 | PD1 | TS-20-04 Quản lý mẫu khởi tạo có phiên bản | TS-20-04; TC-20-019…021; FR-20-015; UI-20-21 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-015, TK-FE-20-21 | M | 20 |
| TK-QA-20-05 | PD1 | TS-20-05 Chạy saga khởi tạo tenant | TS-20-05; TC-20-022…025; FR-20-008, FR-20-009, FR-20-012, FR-20-013, FR-20-016; UI-20-02, UI-20-03, UI-20-04 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-008-2, TK-BE-20-009, TK-BE-20-012, TK-BE-20-013, TK-FE-20-02, TK-FE-20-03, TK-FE-20-04 | M | 20 |
| TK-QA-20-06 | PD1 | TS-20-06 Theo dõi saga, thử lại, bù trừ và hủy khởi tạo | TS-20-06; TC-20-026…031; FR-20-007, FR-20-009, FR-20-010, FR-20-011; UI-20-04 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-007, TK-BE-20-009, TK-BE-20-010, TK-BE-20-011, TK-FE-20-04 | M | 20 |
| TK-QA-20-07 | PD1 | TS-20-07 Kiểm tra khói, kích hoạt, bàn giao và đo thời gian khởi tạo | TS-20-07; TC-20-032…036; FR-20-002, FR-20-012, FR-20-013, FR-20-014; UI-20-04, UI-20-20 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-002, TK-BE-20-012, TK-BE-20-014, TK-FE-20-04, TK-FE-20-20 | M | 20 |
| TK-QA-20-08 | PD1 | TS-20-08 Khởi tạo bổ sung và khởi tạo cụm riêng · phần PD1 | TS-20-08; TC-20-037…040; FR-20-016; UI-20-02, UI-20-04, UI-20-20, UI-20-21 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-016, TK-FE-20-02, TK-FE-20-04, TK-FE-20-20, TK-FE-20-21 | M | 20 |
| TK-QA-20-08-2 | PD4 | TS-20-08 Khởi tạo bổ sung và khởi tạo cụm riêng · phần PD4 | TS-20-08; TC-20-037…040; FR-20-017; UI-20-02, UI-20-04, UI-20-20, UI-20-21 | TK-BE-20-017, TK-QA-20-08 | M | 21 |
| TK-QA-20-09 | PD1 | TS-20-09 Cấu hình nền tảng của tenant và ghi vào kho GitOps | TS-20-09; TC-20-041…044; FR-20-011, FR-20-019, FR-20-020, FR-20-024; UI-20-03, UI-20-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-011, TK-BE-20-019, TK-BE-20-020, TK-BE-20-024, TK-FE-20-03, TK-FE-20-17 | M | 20 |
| TK-QA-20-10 | PD1 | TS-20-10 Xem phiên bản, so sánh, khôi phục cấu hình và xử lý lệch | TS-20-10; TC-20-045…048; FR-20-010, FR-20-021, FR-20-022; UI-20-17 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-010, TK-BE-20-021, TK-BE-20-022, TK-FE-20-17 | M | 20 |
| TK-QA-20-11 | PD1 | TS-20-11 Cài đặt tỉnh, xem phiên bản và lịch bảo trì của tỉnh | TS-20-11; TC-20-049…052; FR-20-018, FR-20-064; UI-20-12 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-018, TK-BE-20-064, TK-FE-20-12 | M | 20 |
| TK-QA-20-12 | PD1 | TS-20-12 Chính sách tiếp nhận và nhật ký truy cập liên tenant | TS-20-12; TC-20-053…056; FR-20-023, FR-20-024; UI-20-22 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-023, TK-BE-20-024, TK-FE-20-22 | M | 20 |
| TK-QA-20-13 | PD4 | TS-20-13 Chuyển chế độ cách ly của tenant | TS-20-13; TC-20-057…058; FR-20-025; UI-20-03 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-025, TK-FE-20-03 | M | 20 |
| TK-QA-20-14 | PD1 | TS-20-14 Đặt, đổi hạn mức hợp đồng và ghi đè tạm thời | TS-20-14; TC-20-059…065; FR-20-026, FR-20-027, FR-20-032; UI-20-05, UI-20-08 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-026, TK-BE-20-027, TK-BE-20-032, TK-FE-20-05, TK-FE-20-08 | M | 20 |
| TK-QA-20-15 | PD1 | TS-20-15 Thu thập sử dụng tài nguyên và cảnh báo ngưỡng hạn mức | TS-20-15; TC-20-066…069; FR-20-008, FR-20-009, FR-20-028, FR-20-029; UI-20-06, UI-20-13 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-008-2, TK-BE-20-009, TK-BE-20-029, TK-FE-20-06, TK-FE-20-13 | M | 20 |
| TK-QA-20-16 | PD1 | TS-20-16 Xem sử dụng tài nguyên và lập báo cáo sử dụng | TS-20-16; TC-20-070…073; FR-20-006, FR-20-030, FR-20-031; UI-20-06, UI-20-13 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-006, TK-BE-20-030, TK-BE-20-031, TK-FE-20-06, TK-FE-20-13 | M | 20 |
| TK-QA-20-17 | PD1 | TS-20-17 Danh mục phân hệ, bật phân hệ và trạng thái cho menu | TS-20-17; TC-20-074…080; FR-20-004, FR-20-033, FR-20-034, FR-20-037, FR-20-066; UI-20-07 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-004, TK-BE-20-033, TK-BE-20-034, TK-BE-20-037, TK-BE-20-066, TK-FE-20-07 | M | 20 |
| TK-QA-20-18 | PD1 | TS-20-18 Tắt, tạm ngừng, tiếp tục phân hệ và đặt cờ tính năng | TS-20-18; TC-20-081…084; FR-20-035, FR-20-036; UI-20-07 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-035, TK-BE-20-036, TK-FE-20-07 | M | 20 |
| TK-QA-20-19 | PD1 | TS-20-19 Phân hệ đọc registry, tổ chức và thực thi trạng thái tenant | TS-20-19; TC-20-085…089; FR-20-003, FR-20-004, FR-20-013, FR-20-057, FR-20-058, FR-20-065, FR-20-066 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-003, TK-BE-20-004, TK-BE-20-013, TK-BE-20-057, TK-BE-20-058, TK-BE-20-065, TK-BE-20-066 | M | 15 |
| TK-QA-20-20 | PD1 | TS-20-20 Tạm ngừng và khôi phục tenant | TS-20-20; TC-20-090…094; FR-20-004, FR-20-038, FR-20-039, FR-20-044; UI-20-08 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-004, TK-BE-20-038, TK-BE-20-039, TK-BE-20-044, TK-FE-20-08 | M | 20 |
| TK-QA-20-21 | PD1 | TS-20-21 Đề nghị, duyệt chấm dứt tenant và xuất gói bàn giao | TS-20-21; TC-20-095…099; FR-20-040, FR-20-041, FR-20-043; UI-20-08 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-041, TK-BE-20-043, TK-FE-20-08 | M | 20 |
| TK-QA-20-22 | PD1 | TS-20-22 Thực hiện chấm dứt tenant | TS-20-22; TC-20-100…103; FR-20-042; UI-20-08 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-042, TK-FE-20-08 | M | 20 |
| TK-QA-20-23 | PD1 | TS-20-23 Lịch sử vòng đời và thông báo đổi trạng thái | TS-20-23; TC-20-104…107; FR-20-020, FR-20-043, FR-20-044; UI-20-03, UI-20-20 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-020, TK-BE-20-043, TK-BE-20-044, TK-FE-20-03, TK-FE-20-20 | M | 20 |
| TK-QA-20-24 | PD1 | TS-20-24 Lập kế hoạch và bảng ánh xạ sáp nhập | TS-20-24; TC-20-108…112; FR-20-034, FR-20-045, FR-20-046; UI-20-08, UI-20-09, UI-20-11 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-034, TK-BE-20-045, TK-BE-20-046, TK-FE-20-08, TK-FE-20-09, TK-FE-20-11 | M | 20 |
| TK-QA-20-25 | PD1 | TS-20-25 Chạy thử, gửi duyệt và duyệt kế hoạch sáp nhập | TS-20-25; TC-20-113…117; FR-20-045, FR-20-047, FR-20-048; UI-20-08, UI-20-09, UI-20-10, UI-20-11 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-045, TK-BE-20-047, TK-BE-20-048, TK-FE-20-08, TK-FE-20-09, TK-FE-20-10, TK-FE-20-11 | M | 20 |
| TK-QA-20-26 | PD1 | TS-20-26 Điều phối chuyển dữ liệu sáp nhập theo phân hệ | TS-20-26; TC-20-118…121; FR-20-014, FR-20-048, FR-20-051; UI-20-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-014, TK-BE-20-048, TK-BE-20-051, TK-FE-20-10 | M | 20 |
| TK-QA-20-27 | PD1 | TS-20-27 Xử lý xung đột sáp nhập | TS-20-27; TC-20-122…125; FR-20-048, FR-20-049; UI-20-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-048, TK-BE-20-049, TK-FE-20-10 | M | 20 |
| TK-QA-20-28 | PD1 | TS-20-28 Chuyển định danh, cấp song song thông tin xác thực và cutover | TS-20-28; TC-20-126…131; FR-20-015, FR-20-050, FR-20-051, FR-20-066; UI-20-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-015, TK-BE-20-050, TK-BE-20-051, TK-BE-20-066, TK-FE-20-10 | M | 20 |
| TK-QA-20-29 | PD1 | TS-20-29 Kết thúc sáp nhập sau thời gian chuyển tiếp | TS-20-29; TC-20-132…135; FR-20-042, FR-20-052; UI-20-10 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-042, TK-BE-20-052, TK-FE-20-10 | M | 20 |
| TK-QA-20-30 | PD1 | TS-20-30 Quản lý danh mục tổ chức, nhập, xuất và chủ quản dữ liệu | TS-20-30; TC-20-136…143; FR-20-053, FR-20-055, FR-20-058; UI-20-14, UI-20-15, UI-20-16 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-053, TK-BE-20-055, TK-BE-20-058, TK-FE-20-14, TK-FE-20-15, TK-FE-20-16 | M | 20 |
| TK-QA-20-31 | PD1 | TS-20-31 Giải thể, hợp nhất tổ chức và đồng bộ khi sắp xếp ĐVHC | TS-20-31; TC-20-144…151; FR-20-054, FR-20-056; UI-20-14, UI-20-15 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-054, TK-BE-20-056, TK-FE-20-14, TK-FE-20-15 | M | 20 |
| TK-QA-20-32 | PD1 | TS-20-32 Quản lý phiên bản sản phẩm và kênh phát hành | TS-20-32; TC-20-152…158; FR-20-059, FR-20-060; UI-20-03, UI-20-18 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-059, TK-BE-20-060, TK-FE-20-03, TK-FE-20-18 | M | 20 |
| TK-QA-20-33 | PD1 | TS-20-33 Lập kế hoạch nâng cấp theo sóng và thông báo lịch bảo trì | TS-20-33; TC-20-159…166; FR-20-061, FR-20-063, FR-20-064; UI-20-12, UI-20-19 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-061, TK-BE-20-063, TK-BE-20-064, TK-FE-20-12, TK-FE-20-19 | M | 20 |
| TK-QA-20-34 | PD1 | TS-20-34 Theo dõi nâng cấp, dừng sóng và quay lui | TS-20-34; TC-20-167…174; FR-20-016, FR-20-062; UI-20-19 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-016, TK-BE-20-062, TK-FE-20-19 | M | 20 |
| TK-QA-20-35 | PD1 | TS-20-35 Bảng điều khiển đa tenant và kiểm thử rò rỉ chéo tenant | TS-20-35; TC-20-175…180; FR-20-003, FR-20-006, FR-20-019, FR-20-067, FR-20-069, FR-20-070; UI-20-20 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-003, TK-BE-20-006, TK-BE-20-019, TK-BE-20-067, TK-BE-20-069, TK-BE-20-070, TK-FE-20-20 | M | 20 |
| TK-QA-20-36 | PD1 | TS-20-36 Tra nhật ký kiểm toán và tham số 20.* | TS-20-36; TC-20-181…185; FR-20-068, FR-20-069; UI-20-03 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-068, TK-BE-20-069, TK-FE-20-03 | M | 20 |
| TK-QA-20-37 | PD1 | TS-20-37 Cô lập tenant và rò rỉ chéo tenant theo nhóm API | TS-20-37; TC-20-186…193; FR-20-004, FR-20-019, FR-20-024, FR-20-057, FR-20-065, FR-20-066, FR-20-070 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-004, TK-BE-20-019, TK-BE-20-024, TK-BE-20-057, TK-BE-20-065, TK-BE-20-066, TK-BE-20-070 | M | 15 |
| TK-QA-20-38 | PD1 | TS-20-38 Phân quyền âm và bốn mắt · phần PD1 | TS-20-38; TC-20-194…197; FR-20-027, FR-20-040, FR-20-041, FR-20-045 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-027, TK-BE-20-041, TK-BE-20-045 | M | 16 |
| TK-QA-20-38-2 | PD4 | TS-20-38 Phân quyền âm và bốn mắt · phần PD4 | TS-20-38; TC-20-194…197; FR-20-025 | TK-BE-20-025, TK-QA-20-38 | M | 17 |
| TK-QA-20-39 | PD1 | TS-20-39 Lũy đẳng, đồng thời, định dạng lỗi và kiểm toán | TS-20-39; TC-20-198…202; FR-20-018, FR-20-020, FR-20-021, FR-20-024, FR-20-068; UI-20-15 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-018, TK-BE-20-020, TK-BE-20-021, TK-BE-20-024, TK-BE-20-068, TK-FE-20-15 | M | 20 |
| TK-QA-20-40 | PD1 | TS-20-40 Saga khởi tạo từng bước S01…S17 | TS-20-40; TC-20-203…215; FR-20-003, FR-20-007, FR-20-008, FR-20-009, FR-20-010, FR-20-011, FR-20-012, FR-20-013… | TK-QA-00-101, TK-QA-00-102, TK-BE-20-003, TK-BE-20-007, TK-BE-20-008-2, TK-BE-20-009, TK-BE-20-010, TK-BE-20-011, TK-BE-20-012, TK-BE-20-014, TK-BE-20-024, TK-BE-20-034, TK-BE-20-065 | L | 16 |
| TK-QA-20-41 | PD1 | TS-20-41 Hiệu năng và dung lượng · phần PD1 | TS-20-41; TC-20-216…223; FR-20-001, FR-20-003, FR-20-004, FR-20-005, FR-20-006, FR-20-007, FR-20-008, FR-20-009…; UI-20-01, UI-20-11, UI-20-14, UI-20-18 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-001-2, TK-BE-20-003, TK-BE-20-004, TK-BE-20-005, TK-BE-20-006, TK-BE-20-007, TK-BE-20-008-2, TK-BE-20-009, TK-BE-20-010, TK-BE-20-011, TK-BE-20-012, TK-BE-20-014, TK-BE-20-020, TK-BE-20-022, TK-BE-20-023, TK-BE-20-029, TK-BE-20-038, TK-BE-20-041, TK-BE-20-048, TK-BE-20-051, TK-BE-20-055, TK-BE-20-057, TK-BE-20-062, TK-BE-20-065, TK-BE-20-066, TK-FE-20-01, TK-FE-20-11, TK-FE-20-14, TK-FE-20-18 | M | 20 |
| TK-QA-20-41-2 | PD4 | TS-20-41 Hiệu năng và dung lượng · phần PD4 | TS-20-41; TC-20-216…223; FR-20-017; UI-20-01, UI-20-11, UI-20-14, UI-20-18 | TK-BE-20-017, TK-QA-20-41 | M | 21 |
| TK-QA-20-42 | PD1 | TS-20-42 Chịu lỗi và phục hồi · phần PD1 | TS-20-42; TC-20-224…226; FR-20-007, FR-20-008, FR-20-020, FR-20-028, FR-20-032, FR-20-044, FR-20-052 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-007, TK-BE-20-008-2, TK-BE-20-020, TK-BE-20-028, TK-BE-20-032, TK-BE-20-044, TK-BE-20-052 | M | 16 |
| TK-QA-20-42-2 | PD4 | TS-20-42 Chịu lỗi và phục hồi · phần PD4 | TS-20-42; TC-20-224…226; FR-20-017 | TK-BE-20-017, TK-QA-20-42 | M | 17 |
| TK-QA-20-43 | PD1 | TS-20-43 Giao diện: trạng thái, quyền hiển thị và WCAG 2.2 AA | TS-20-43; TC-20-227…230; FR-20-001, FR-20-007, FR-20-022; UI-20-01, UI-20-02, UI-20-03, UI-20-04, UI-20-05, UI-20-06 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-001-2, TK-BE-20-007, TK-BE-20-022, TK-FE-20-01, TK-FE-20-02, TK-FE-20-03, TK-FE-20-04, TK-FE-20-05, TK-FE-20-06, TK-FE-20-07, TK-FE-20-08, TK-FE-20-09, TK-FE-20-10, TK-FE-20-11, TK-FE-20-12, TK-FE-20-13, TK-FE-20-14, TK-FE-20-15, TK-FE-20-16, TK-FE-20-17, TK-FE-20-18, TK-FE-20-19, TK-FE-20-20, TK-FE-20-21, TK-FE-20-22 | M | 20 |
| TK-QA-20-44 | PD1 | TS-20-44 Đầu cuối: khởi tạo tỉnh, sáp nhập hai tỉnh, phát hành theo sóng | TS-20-44; TC-20-231…233; FR-20-001, FR-20-002, FR-20-003, FR-20-004, FR-20-005, FR-20-006, FR-20-007, FR-20-008…; UI-20-02, UI-20-04 | TK-QA-00-101, TK-QA-00-102, TK-BE-20-001-2, TK-BE-20-002, TK-BE-20-003, TK-BE-20-004, TK-BE-20-005, TK-BE-20-006, TK-BE-20-007, TK-BE-20-008-2, TK-BE-20-009, TK-BE-20-010, TK-BE-20-011, TK-BE-20-012, TK-BE-20-014, TK-BE-20-045, TK-BE-20-046, TK-BE-20-047, TK-BE-20-048, TK-BE-20-049, TK-BE-20-050, TK-BE-20-051, TK-BE-20-052, TK-BE-20-060, TK-BE-20-061, TK-BE-20-062, TK-BE-20-063, TK-BE-20-064, TK-FE-20-02, TK-FE-20-04 | M | 20 |
| TK-QA-20-99 | PD1 | Chuẩn bị UAT và hồi quy PH-20 | D05-02-PH20 (UAT); D05-01 RG-2 | TK-QA-20-01, TK-QA-20-02, TK-QA-20-03, TK-QA-20-04, TK-QA-20-05, TK-QA-20-06, TK-QA-20-07, TK-QA-20-08, TK-QA-20-09, TK-QA-20-10, TK-QA-20-11, TK-QA-20-12, TK-QA-20-14, TK-QA-20-15, TK-QA-20-16, TK-QA-20-17, TK-QA-20-18, TK-QA-20-19, TK-QA-20-20, TK-QA-20-21, TK-QA-20-22, TK-QA-20-23, TK-QA-20-24, TK-QA-20-25, TK-QA-20-26, TK-QA-20-27, TK-QA-20-28, TK-QA-20-29, TK-QA-20-30, TK-QA-20-31, TK-QA-20-32, TK-QA-20-33, TK-QA-20-34, TK-QA-20-35, TK-QA-20-36, TK-QA-20-37, TK-QA-20-38, TK-QA-20-39, TK-QA-20-40, TK-QA-20-41, TK-QA-20-42, TK-QA-20-43, TK-QA-20-44, TK-SEC-20-002 | S | 21 |
| TK-QA-20-98 | PD4 | Chuẩn bị UAT và hồi quy PH-20 (phần PD4) | D05-02-PH20 (UAT); D05-01 RG-2 | TK-QA-20-02-2, TK-QA-20-08-2, TK-QA-20-13, TK-QA-20-38-2, TK-QA-20-41-2, TK-QA-20-42-2, TK-SEC-20-003 | S | 22 |

: Task lane QA của PH-20

### 21.8. Vận hành, quan sát, tài liệu vận hành (OPS)

Lane OPS có 3 task ở PD1, PD4; cổng kiểm chính RG-4. Điều kiện xong chung của lane ở D04-03 mục 5.3.

| Mã | Phase | Tên | Dẫn chiếu | Phụ thuộc | Cỡ | Cấp |
|---|---|---|---|---|---|---|
| TK-OPS-20-001 | PD1 | Quan sát PH-20: metric, dashboard, cảnh báo | NFR-20; D03-09 | TK-BE-20-000, TK-OPS-00-101 | S | 10 |
| TK-OPS-20-002 | PD1 | Runbook và tham số vận hành PH-20 | D02-03-PH20 mục 8.2; D03-09 | TK-BE-20-001-2, TK-BE-20-002, TK-BE-20-003, TK-BE-20-004, TK-BE-20-005, TK-BE-20-006, TK-BE-20-007, TK-BE-20-008-2, TK-BE-20-009, TK-BE-20-010, TK-BE-20-011, TK-BE-20-012, TK-BE-20-014, TK-BE-20-018, TK-BE-20-019, TK-BE-20-020, TK-BE-20-021, TK-BE-20-022, TK-BE-20-023, TK-BE-20-024, TK-BE-20-026, TK-BE-20-027, TK-BE-20-029, TK-BE-20-030, TK-BE-20-031, TK-BE-20-032, TK-BE-20-034, TK-BE-20-035, TK-BE-20-036, TK-BE-20-037, TK-BE-20-038, TK-BE-20-039, TK-BE-20-041, TK-BE-20-042, TK-BE-20-043, TK-BE-20-044, TK-BE-20-045, TK-BE-20-046, TK-BE-20-047, TK-BE-20-048, TK-BE-20-049, TK-BE-20-050, TK-BE-20-051, TK-BE-20-052, TK-BE-20-053, TK-BE-20-054, TK-BE-20-055, TK-BE-20-056, TK-BE-20-057, TK-BE-20-058, TK-BE-20-060, TK-BE-20-061, TK-BE-20-062, TK-BE-20-063, TK-BE-20-064, TK-BE-20-065, TK-BE-20-066, TK-BE-20-067, TK-BE-20-068, TK-BE-20-069, TK-BE-20-070, TK-OPS-20-001 | S | 18 |
| TK-OPS-20-003 | PD4 | Runbook và tham số vận hành PH-20 (phần PD4) | D02-03-PH20 mục 8.2; D03-09 | TK-BE-20-017, TK-BE-20-025, TK-OPS-20-001 | S | 15 |

: Task lane OPS của PH-20

## Lịch sử phiên bản

| Phiên bản | Ngày | Người | Nội dung |
|---|---|---|---|
| 0.1 | 29/11/2026 | Nhóm viết tài liệu (Claude) | Bản đầu sinh tự động từ bộ tài liệu thiết kế |
