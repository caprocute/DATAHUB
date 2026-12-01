"""Task nền viết tay của D04-03 (phân hệ 00): PD0 nền móng, PD1 nhân nền tảng, PD6–PD7 toàn hệ.

Mỗi task: (mã, phase, tên, đầu ra kiểm chứng được, dẫn chiếu, phụ thuộc, cỡ, DU).
Mã dạng TK-{LANE}-00-1nn (số 1xx để không trùng task sinh từ FR-00-nnn).
Sửa ở đây rồi chạy lại sinh_ke_hoach.py; không sửa tay bảng sinh.
"""

T = []


def t(ma, phase, ten, dau_ra, dan_chieu, deps="", co="M", du=""):
    T.append({"ma": ma, "phase": phase, "ten": ten, "dau_ra": dau_ra, "dan_chieu": dan_chieu,
              "deps": [d.strip() for d in deps.split(",") if d.strip()], "co": co, "du": du})


# ======================================================================= PD0 · Nền móng
# --- INF: kho mã, CI, môi trường phát triển
t("TK-INF-00-101", 0, "Bố cục cây mã datahub/ cho cả 8 DU",
  "Thư mục services/{dh-connect,dh-integration,dh-runtime,dh-data,dh-platform,dh-portal,dh-payment,dh-assist}, libs/, web/, deploy/, tools/; Maven parent và BOM ghim phiên bản; npm workspaces; CODEOWNERS theo lane; README mỗi thư mục",
  "datahub/AGENTS.md §4; D04-01 §3; D04-02 §5.2, §8.2; D03-01 §4.3", "", "M")
t("TK-INF-00-102", 0, "Cổng CI-1 và CI-2 dạng workflow tái dùng theo đường dẫn",
  "Workflow build Maven (Error Prone, NullAway, Spotless), unit test, ArchUnit, Modulith verify, Squawk lint migration, opa test; chạy theo đường dẫn thay đổi; ≤ 5 phút",
  "D04-02 §6.1 CI-1, CI-2; NFR-00-054", "TK-INF-00-101", "M")
t("TK-INF-00-103", 0, "Cổng CI-3 kiểm thử tích hợp và rò rỉ tenant",
  "Failsafe + Testcontainers (postgres:18, Kafka, Keycloak, Valkey) dùng chung; kiểm tra RLS sau migration; meta-test mọi endpoint có test rò rỉ",
  "D04-02 §6.1 CI-3; D04-01 CC-TEST-01, 03; FR-00-011", "TK-INF-00-102", "M")
t("TK-INF-00-104", 0, "Cổng CI-4 độ phủ và CI-6 giao diện",
  "JaCoCo ≥ 80% (nghiệp vụ), Vitest coverage ≥ 70%, độ phủ phần thay đổi ≥ 80%; tsc, ESLint max-warnings 0, Stylelint, Prettier, build Vite, kiểm kích thước gói",
  "D04-02 §6.1 CI-4, CI-6; NFR-00-053, NFR-00-045", "TK-INF-00-102", "S")
t("TK-INF-00-105", 0, "Cổng CI-5 hợp đồng",
  "Spectral bộ luật Datahub (build/tools/spectral.yaml) + OWASP API, oasdiff chặn thay đổi phá vỡ, kiểm sinh mã khách không lệch, Apicurio tương thích BACKWARD",
  "D04-02 §6.1 CI-5; D04-01 CC-API-01…04; NFR-00-055", "TK-INF-00-101", "M")
t("TK-INF-00-106", 0, "Cổng CI-7, CI-8, CI-9",
  "Semgrep, CodeQL, Trivy fs/config/image, gitleaks toàn lịch sử (có allowlist biến test), cosign ký ảnh, SBOM CycloneDX, SLSA L2; khung E2E Playwright + axe + Lighthouse trên môi trường tạm",
  "D04-02 §6.1 CI-7…9, §10; datahub/tools/g5_bao_mat.sh", "TK-INF-00-102", "M")
t("TK-INF-00-107", 0, "Môi trường phát triển cục bộ (compose)",
  "Compose chạy được bằng một lệnh: PostgreSQL 18 (pg-core, pg-payment), Kafka KRaft, Apicurio, Keycloak, OPA, APISIX + Coraza, Valkey, OpenBao, Garage S3, Mailpit, WireMock, LGTM; dữ liệu mồi tenant T90–T99",
  "D03-09 §môi trường DEV; D04-02 §8.2; ADR-003…006, ADR-012", "TK-INF-00-101", "M")
t("TK-INF-00-108", 0, "Nền K8s: Kustomize/Helm cho DU, namespace, vùng mạng",
  "Chart/kustomize base cho 8 DU và thành phần nền; namespace theo D03-09; NetworkPolicy vùng Z0–Z7 mặc định từ chối; Pod Security restricted",
  "D03-09; D03-07 SEC-10…19", "TK-INF-00-101", "L")
t("TK-INF-00-109", 0, "GitOps Argo CD, kho cấu hình và Kyverno",
  "Argo CD ApplicationSet theo môi trường; kho dh-flows-{tenant}, dh-config-{tenant} (ADR-068); Kyverno xác minh chữ ký cosign và chặn ảnh ngoài Harbor",
  "D04-02 §10; ADR-068; D03-09", "TK-INF-00-108, TK-INF-00-106", "M")
t("TK-INF-00-110", 0, "Renovate và chính sách ghim phiên bản",
  "renovate.json theo D04-02 §8.3; nhóm bản vá Spring Boot/Modulith/Camel; cấm hạ phiên bản; Harbor proxy Maven/npm tránh giới hạn tốc độ",
  "D04-02 §8; Q354", "TK-INF-00-101", "S")
# --- SPEC: công cụ gói đặc tả, đồng bộ trước khi khóa hợp đồng
t("TK-SPEC-00-101", 0, "Tổng quát hóa bộ công cụ gói đặc tả cho 20 phân hệ",
  "cat_lat_openapi.py, sinh_features.py, g1_dac_ta.py đọc goi.yaml bất kỳ PH; khuôn K-GOI-DAC-TA áp được không sửa tay; thử trên PH-07 và một PH có DDL nhiều tệp (PH-01)",
  "K-GOI-DAC-TA; datahub/spec/PH07; datahub/tools", "TK-INF-00-101", "M")
t("TK-SPEC-00-102", 0, "Cổng G1 đặc tả cho mọi spec/PHnn trong CI",
  "Workflow chạy G1 theo PH thay đổi: Spectral 0 lỗi, DDL áp được trên postgres:18, kiem_tra_ma.py sạch lỗi mới, Gherkin parse được (kiem_tra_gherkin.mjs)",
  "TU-VAN §cổng G1; build/tools/chay_ddl.py, kiem_tra_gherkin.mjs", "TK-SPEC-00-101, TK-INF-00-105", "S")
t("TK-SPEC-00-103", 0, "Harness phiên AI: khởi tạo, viết mã, đánh giá",
  "Quy trình 5 bước thành lệnh: phiên khởi tạo dựng gói, phiên viết làm một task, phiên đánh giá chạy G4 và ghi danh_gia; passes chỉ CI hoặc người lật; mẫu tien-do.md, hang-cho.md",
  "TU-VAN-phat-trien-100-AI; datahub/AGENTS.md §7; datahub/spec/PH07/so-do-lat-cat.md", "TK-SPEC-00-101", "M")
t("TK-SPEC-00-104", 0, "Dọn lỗi tài liệu còn ghi ngoại lệ trước khi khóa hợp đồng",
  "kiem_tra_ngoai_le.txt và chay_ddl_ngoai_le.txt rút về 0 hoặc mỗi dòng có lý do; OpenAPI không trùng khóa; ghi kết quả vào D00-03-01",
  "build/tools/kiem_tra_ma.py; D00-03-01", "", "M")
t("TK-SPEC-00-105", 0, "Hợp đồng dùng chung contracts/common",
  "Schema dùng chung một nơi: Problem RFC 9457 với ERR-00, phân trang page/size và cursor, tiêu đề If-Match, Idempotency-Key, X-Request-Id, ETag; CloudEvents ce_*; các OpenAPI phân hệ $ref tới đây",
  "D00-04 §4 (Lỗi REST, Lỗi nền ERR-00, Topic, CloudEvents); D04-01 CC-ERR, CC-TX", "TK-SPEC-00-104", "M")
t("TK-SPEC-00-106", 0, "Chuỗi sinh mã từ hợp đồng",
  "Sinh @datahub/api-client theo PH (openapi-typescript), sinh interface server và DTO record Java (interfaceOnly), sinh MSW handler từ ví dụ OpenAPI; CI-5 kiểm không lệch",
  "D04-01 CC-GEN-02, CC-FE-05; datahub/web/packages/api-client", "TK-SPEC-00-105", "M")

# ======================================================================= PD1 · Nhân nền tảng
# --- SEC nền
t("TK-SEC-00-101", 1, "Keycloak: realm theo tenant, client, chính sách mật khẩu và phiên",
  "Realm mẫu sinh theo tenant; client console/portal (PKCE), client máy; mật khẩu ≥ 14 ký tự, MFA, khóa phiên 15 phút, vô hiệu sau 45 ngày; claim tenant, perms",
  "ADR-006; D03-07 SEC-20…29; TCVN 14423:2026", "TK-INF-00-107", "M", "keycloak")
t("TK-SEC-00-102", 1, "OPA: khung bundle và quy ước Rego PERM-*",
  "Bundle OPA theo PH, quy ước tên gói, dữ liệu vai trò ↔ quyền từ D02-08, opa test trong CI-2, mặc định từ chối",
  "ADR-006; D02-08; D04-01 CC-SEC-08", "TK-INF-00-102", "M", "opa")
t("TK-SEC-00-103", 1, "OpenBao: khóa theo tenant, ký, mã hóa cột",
  "Đường dẫn kv/dh/{tenant}/…, transit ký và mã hóa, chính sách theo DU; thư viện khách trong nhân; xoay khóa",
  "ADR-012; D03-07 SEC-30…39; D00-04 §4 (khóa OpenBao)", "TK-INF-00-107", "M", "openbao")
t("TK-SEC-00-104", 1, "APISIX + Coraza: lớp biên ngoài và cổng trong",
  "apisix-ext (dh-edge, Z1) và apisix-int (dh-gateway, Z2); TLS, WAF CRS, giới hạn tốc độ nền, xác thực JWT ở biên; cấu hình qua GitOps",
  "ADR-005, ADR-033; D03-07 SEC-10…19", "TK-INF-00-108", "M", "apisix")
t("TK-SEC-00-105", 1, "Ma trận phân quyền thành bộ kiểm thử sinh",
  "Từ D02-08 sinh bảng vai trò × PERM × operation; sinh test thiếu quyền (CC-TEST-04) cho mọi operation có x-datahub-permission",
  "D02-08; D04-01 CC-TEST-04", "TK-SEC-00-102, TK-SPEC-00-106", "M")
t("TK-SEC-00-106", 1, "Danh mục kiểm tra review bảo mật và đa tenant vào mẫu PR",
  "Mẫu PR có danh mục D04-02 §5.4, §5.5; CODEOWNERS bắt buộc người duyệt cho IAM, RLS, hợp đồng, test, cấu hình bảo mật",
  "D04-02 §5.2, §5.4, §5.5; TU-VAN §G6", "TK-INF-00-101", "S")
# --- BE nhân dùng chung (libs/dh-kernel-*)
t("TK-BE-00-101", 1, "dh-kernel-web: lỗi RFC 9457, mã ERR, tương quan yêu cầu",
  "Một @RestControllerAdvice; ngoại lệ nghiệp vụ mang mã ERR-nn-nnn; type https://datahub.gov.vn/errors/…; X-Request-Id; phân trang page/size và cursor; ETag W/\"{version}\"",
  "D04-01 CC-ERR-01…04, CC-TX-04; D00-04 §4", "TK-SPEC-00-105, TK-INF-00-102", "M")
t("TK-BE-00-102", 1, "dh-kernel-security: JWT, ngữ cảnh tenant, kiểm quyền",
  "Resource server RS256; đọc tenant và perms từ token (không từ thân); chú thích kiểm quyền mặc định từ chối; khách OPA khi cần chính sách dữ liệu; ERR-00-401/403/003",
  "D04-01 CC-GEN-03, CC-SEC-08, CC-TX-02; FR-00-010", "TK-BE-00-101, TK-SEC-00-101, TK-SEC-00-102", "M")
t("TK-BE-00-103", 1, "dh-kernel-persistence: RLS theo giao dịch, khóa lạc quan, Liquibase",
  "set_config('app.tenant_id', …, true) đầu mỗi giao dịch kể cả pool; cột version; kiểu chuẩn T-*; runner Liquibase đọc changelog sinh từ DDL; ArchUnit cấm vai BYPASSRLS, cấm SQL ghép chuỗi",
  "D04-01 CC-TX-02, CC-SQL-11; D00-01 §5; datahub/spec/PH07/san-sang.md SS-07-07", "TK-BE-00-101", "M")
t("TK-BE-00-104", 1, "dh-kernel-idempotency",
  "Bảng idempotency_key chuẩn theo phân hệ, bộ lọc Idempotency-Key cho lệnh tạo, ERR-00-422-IDEMPOTENCY, ERR-00-428",
  "D04-01 CC-TX-05, 06", "TK-BE-00-103", "S")
t("TK-BE-00-105", 1, "dh-kernel-messaging: outbox, inbox, CloudEvents trên Kafka",
  "Outbox giao dịch → Kafka, inbox chống trùng; CloudEvents nhị phân ce_*, ce_dhtenant; serde Apicurio; tên topic {tenant}.{miền}.{thực-thể}.{sự-kiện}.v{n}; DLQ {tenant}.ops.dlq.v1 kèm header PH-18",
  "ADR-004; D00-04 §4 (Topic, CloudEvents, DLQ); D03-01 §7.4.3", "TK-BE-00-103, TK-INF-00-107", "L")
t("TK-BE-00-106", 1, "dh-kernel-audit: ghi kiểm toán chuẩn",
  "API ghi kiểm toán một dòng lệnh; bản ghi đủ trường FR-00 nhóm kiểm toán; phát lên topic audit để PH-13 nhận; không ghi dữ liệu nhạy cảm",
  "FR-00 nhóm E; D04-01 CC-LOG-01, 04; D03-07 SEC-60…67", "TK-BE-00-105", "M")
t("TK-BE-00-107", 1, "dh-kernel-param: khách kho tham số",
  "Đọc khóa {PH}.{nhóm}.{tên} từ kho PH-18 với bộ đệm ≤ 60 giây; khi PH-18 chưa chạy dùng giá trị mặc định khai ở mục 8.2 FRS (tệp mặc định sinh)",
  "ADR-180; BR-18-006; D00-04 §3.1 (Tham số cấu hình)", "TK-BE-00-101", "S")
t("TK-BE-00-108", 1, "dh-kernel-test: bộ kiểm thử dùng chung",
  "Testcontainers base; sinh test rò rỉ chéo tenant và thiếu quyền từ OpenAPI; tenant T90–T99; tiện ích JWT thử (khóa sinh lúc chạy, không đặt tên key/token/secret)",
  "D04-01 CC-TEST-03, 04; D00-04 §3.1 (Tenant); bài học gitleaks lát cắt PH-07", "TK-BE-00-102, TK-BE-00-103, TK-SEC-00-105", "M")
t("TK-BE-00-109", 1, "dh-kernel-observability",
  "Log JSON có tenant, request-id, không ghi token; OpenTelemetry trace và metric chuẩn tên; health/readiness",
  "D04-01 CC-LOG-01…04; D03-09 (quan sát)", "TK-BE-00-101", "S")
t("TK-BE-00-110", 1, "dh-kernel-file: lưu tệp đối tượng",
  "Tải lên/xuống S3 (Garage, Ceph RGW), bucket dh-{tenant}-{mô-đun}-{mục-đích}, URL ký ngắn hạn, kiểm loại và kích thước tệp, quét mã độc qua hàng đợi",
  "D00-04 §4 (bucket); Q306, Q347", "TK-BE-00-103", "S")
t("TK-BE-00-111", 1, "Khung Camel Quarkus cho dh-runtime",
  "Template route chuẩn, error handler và DLQ theo PH-18, ngữ cảnh tenant, metric route; build JVM và native (CI-8); catalog khớp Camel Quarkus 3.33.x",
  "ADR-002, ADR-061; D03-01 §4.3 dh-runtime", "TK-BE-00-105, TK-BE-00-109", "L", "dh-runtime")
t("TK-BE-00-121", 1, "Khung DU dh-connect (PH-01, 02, 03, 15 phần máy chủ)",
  "Ứng dụng Spring Boot 4 + Modulith rỗng dùng dh-kernel-*, cấu hình bảo mật, ArchUnit, ảnh container, manifest K8s, health", "D03-01 §4.3 dh-connect", "TK-BE-00-102, TK-BE-00-103, TK-BE-00-106, TK-BE-00-109, TK-INF-00-108", "S", "dh-connect")
t("TK-BE-00-122", 1, "Khung DU dh-integration (PH-04, 05, 10, 14 control plane)",
  "Như TK-BE-00-121 cho dh-integration; khách GitOps tạo commit vào kho dh-flows (không ra lệnh trực tiếp dh-runtime)", "D03-01 §4.3 dh-integration; D04-02 tóm tắt (4)", "TK-BE-00-121, TK-INF-00-109", "S", "dh-integration")
t("TK-BE-00-123", 1, "Khung DU dh-runtime",
  "Ứng dụng Camel Quarkus rỗng dùng TK-BE-00-111, nạp route từ kho GitOps", "D03-01 §4.3 dh-runtime", "TK-BE-00-111, TK-INF-00-109", "S", "dh-runtime")
t("TK-BE-00-124", 1, "Tách nhân dùng chung khỏi dh-data",
  "Chuyển vn.datahub.data.shared.* của lát cắt PH-07 sang dh-kernel-*; dh-data chạy lại xanh G1–G5 không đổi hành vi F-07-010", "datahub/services/dh-data; datahub/spec/PH07", "TK-BE-00-108, TK-BE-00-121", "M", "dh-data")
t("TK-BE-00-125", 1, "Khung DU dh-platform (PH-11, 12, 13, 16, 18, 20)",
  "Như TK-BE-00-121 cho dh-platform", "D03-01 §4.3 dh-platform", "TK-BE-00-121", "S", "dh-platform")
t("TK-BE-00-126", 1, "Khung DU dh-portal, dh-payment, dh-assist",
  "Ba ứng dụng rỗng như TK-BE-00-121; dh-payment nối cụm pg-payment tách riêng (Q340)", "D03-01 §4.3; Q340", "TK-BE-00-121", "S", "dh-portal, dh-payment, dh-assist")
# --- DS nền
t("TK-DS-00-101", 1, "Design token thành biến CSS và theme antd v6",
  "Sinh --dh-* từ D03-05-02 (sáng, tối, tương phản cao); ConfigProvider theme; lint cấm màu và px viết cứng; chỉ tầng ngữ nghĩa", "D03-05-02; ADR-020; D04-01 CC-FE-13", "TK-INF-00-101", "M")
t("TK-DS-00-102", 1, "Vật liệu Liquid Glass",
  "Lớp kính cho điều hướng và lớp nổi, nền đặc cho nội dung dày; giảm trong suốt và giảm chuyển động theo tùy chọn hệ điều hành; đạt tương phản WCAG 2.2 AA", "D03-05-01; ADR-020", "TK-DS-00-101", "M")
t("TK-DS-00-103", 1, "Biểu tượng Lucide và gói i18n vi-VN",
  "@datahub/i18n với không gian tên theo PH, định dạng ngày giờ, số, tiền VNĐ; bọc Lucide theo CMP-Icon", "ADR-022; D04-01 CC-FE-10", "TK-DS-00-101", "S")
t("TK-DS-00-104", 1, "Storybook, kiểm thử thành phần và axe",
  "Storybook cho @datahub/ui; mỗi thành phần có story theo tám trạng thái, Vitest + Testing Library, axe 0 lỗi; chụp ảnh so sánh", "D03-05-03 §2.1; D04-01 CC-FE-11", "TK-DS-00-101, TK-INF-00-104", "S")
# --- FE nền
t("TK-FE-00-101", 1, "Khung ứng dụng dh-console",
  "Bố cục D03-06-00 §2: thanh bên kính, đầu trang, breadcrumb, cây menu theo quyền, route tiếng Việt, liên kết sâu, khóa chiều cao cuộn trong khung", "D03-06-00 §2.3, §2.4; D04-01 CC-FE-14", "TK-DS-00-102, TK-DS-00-103", "M", "dh-console")
t("TK-FE-00-102", 1, "Đăng nhập OIDC PKCE và quản lý phiên trên giao diện",
  "Token chỉ trong bộ nhớ, làm mới im lặng, đăng xuất, cảnh báo và khóa phiên 15 phút, quay về trang cũ sau đăng nhập", "FR-00 nhóm A; SEC-21; D04-01 CC-FE (không localStorage)", "TK-FE-00-101, TK-SEC-00-101", "M", "dh-console")
t("TK-FE-00-103", 1, "Lớp gọi API và hiển thị lỗi",
  "openapi-fetch + TanStack Query; tự gắn If-Match, Idempotency-Key; ánh xạ code lỗi → thông báo i18n; thử lại có giới hạn", "D04-01 CC-FE-05, 07, 08", "TK-FE-00-101, TK-SPEC-00-106", "M", "dh-console")
t("TK-FE-00-104", 1, "Ngữ cảnh tenant và quyền trên giao diện",
  "Chọn tenant cho vai cấp nền tảng, ẩn hoặc khóa hành động theo perms và allowedActions", "FR-00 nhóm B, F; D03-06-00 §3", "TK-FE-00-102", "S", "dh-console")
t("TK-FE-00-105", 1, "Khung ứng dụng dh-portal (cổng nhà phát triển)",
  "Ứng dụng riêng dùng chung @datahub/ui, i18n, api-client; bố cục PTN-14; truy cập ẩn danh có giới hạn", "D03-06-00 §4.17 PTN-14; D03-01 §4.3 dh-portal", "TK-FE-00-101", "S", "dh-portal")
# --- QA nền
t("TK-QA-00-101", 1, "Khung E2E Playwright và dữ liệu kiểm thử",
  "Dự án Playwright dùng chung, đăng nhập theo vai bằng tài khoản mồi, dựng và dọn tenant T90–T99, axe trên mọi màn chạm tới", "D05-01; D04-02 CI-9", "TK-INF-00-106, TK-FE-00-102", "M")
t("TK-QA-00-102", 1, "Bước Cucumber dùng chung tiếng Việt",
  "Cucumber-JVM 7 # language: vi; thư viện bước chung cho FR-00 (đăng nhập, danh sách, lỗi, kiểm toán); chạy được Gherkin us-*.feature của D02-05", "D02-05 backlog/gherkin; datahub/AGENTS.md §3", "TK-BE-00-108", "M")
t("TK-QA-00-103", 1, "Khung kiểm thử hiệu năng k6",
  "Kịch bản k6 mẫu, tenant tổng hợp T01–T34 (testTenant = true), xuất số đo về Grafana", "NFR-20-005; D05-01 (hiệu năng)", "TK-INF-00-107", "S")
# --- INT nền: giả lập hệ ngoài
t("TK-INT-00-101", 1, "Giả lập Nền tảng chia sẻ dữ liệu quốc gia (NDXP, Agent Node) và CSDL quốc gia",
  "WireMock/ứng dụng giả có kịch bản thành công, chậm, lỗi, chữ ký sai; hợp đồng theo NĐ 278/2025", "PH-14; NĐ 278/2025", "TK-INF-00-107", "M")
t("TK-INT-00-102", 1, "Giả lập VNeID", "OIDC giả lập VNeID cho đăng nhập công dân/cán bộ khi FR cần", "PH-12; PH-15", "TK-INF-00-107", "S")
t("TK-INT-00-103", 1, "Giả lập PayGov và ngân hàng",
  "Giả lập cổng thanh toán và đối tác: tạo giao dịch, callback ký số, đối soát tệp", "PH-19; LGC-PAY", "TK-INF-00-107", "M")
t("TK-INT-00-104", 1, "Giả lập thư điện tử và SMS", "Mailpit, SMS giả có API tra hộp thư cho kiểm thử", "FR-00 nhóm G", "TK-INF-00-107", "S")
t("TK-INT-00-105", 1, "Giả lập mô hình ngôn ngữ", "Máy chủ LLM giả trả lời xác định theo kịch bản, đo token, mô phỏng lỗi và chậm", "PH-17", "TK-INF-00-107", "S")
t("TK-INT-00-106", 1, "HTTT giả nhiều giao thức",
  "HTTT giả REST, SOAP, SFTP, FTPS, CSDL nguồn để kiểm thử bộ điều hợp và luồng", "PH-04, PH-05", "TK-INF-00-107", "M")
t("TK-INT-00-107", 1, "Nguồn CDC Debezium mẫu", "PostgreSQL nguồn + Debezium Connect phát thay đổi vào Kafka", "PH-05, PH-10", "TK-INF-00-107", "S")
# --- OPS nền
t("TK-OPS-00-101", 1, "Ngăn quan sát LGTM",
  "OTel Collector, Loki, Grafana, Tempo, Mimir; dashboard nền theo DU; cảnh báo nền (CPU, bộ nhớ, lỗi 5xx, độ trễ, Kafka lag)", "D03-09 (quan sát); PH-13", "TK-INF-00-108", "M")
t("TK-OPS-00-102", 1, "Sao lưu, khôi phục và WORM",
  "pgBackRest cho pg-core, pg-payment; bucket WORM Ceph RGW tách khỏi sao lưu; kiểm khôi phục tự động hằng tuần trên TEST", "ADR-034; Q306, Q341, Q347; D03-09", "TK-INF-00-108", "M")
t("TK-INF-00-111", 1, "Môi trường DEV và TEST dùng chung",
  "Cụm DEV, TEST theo HT-A thu nhỏ; triển khai tự động từ main qua Argo CD; kiểm thử khói sau triển khai (RG-1)", "D03-09; D05-01 RG-1", "TK-INF-00-109, TK-OPS-00-101", "M")

# ======================================================================= PD6 · Tích hợp hệ thống, phi chức năng, ATTT, di trú
t("TK-INF-00-112", 6, "Môi trường STAGING, PERF, PROD và DR tỉnh thí điểm",
  "Hai site active–standby theo ADR-034, quy mô QM-VUA; sao chép PostgreSQL, Kafka MirrorMaker, Ceph đa site; cấu hình bằng GitOps", "D03-09; ADR-034; D05-01 RG-3", "TK-INF-00-111", "L")
t("TK-QA-00-110", 6, "Kiểm thử tích hợp hệ thống ba luồng chính",
  "Tự động hóa ba luồng SAD §7.4 (HTTT gọi API qua APISIX, phát hành luồng, phát và nhận sự kiện) trên STAGING với mọi PH MVP", "D03-01 §7.4; D05-01 RG-2, RG-3", "TK-INF-00-112, TK-QA-01-99, TK-QA-02-99, TK-QA-03-99, TK-QA-04-99, TK-QA-05-99, TK-QA-07-99, TK-QA-10-99, TK-QA-12-99, TK-QA-13-99, TK-QA-14-99, TK-QA-18-99, TK-QA-20-99", "L")
t("TK-QA-00-111", 6, "Kiểm thử hiệu năng toàn hệ",
  "k6 theo NFR-00 và NFR từng PH ở quy mô QM-VUA (GĐ-01…07), 34 tenant tổng hợp; báo cáo điểm nghẽn", "NFR-00; NFR-20-005; D02-01 GĐ-01…07", "TK-QA-00-110, TK-QA-00-103", "L")
t("TK-SEC-00-110", 6, "Kiểm thử xâm nhập độc lập",
  "Pentest hộp xám API, giao diện, biên, đa tenant; khắc phục lỗi mức cao trước RG-4", "D03-07; D05-01", "TK-QA-00-110, TK-SEC-01-002, TK-SEC-02-002, TK-SEC-03-002, TK-SEC-04-002, TK-SEC-05-002, TK-SEC-06-002, TK-SEC-07-002, TK-SEC-08-002, TK-SEC-09-002, TK-SEC-10-002, TK-SEC-11-002, TK-SEC-12-002, TK-SEC-13-002, TK-SEC-14-002, TK-SEC-15-002, TK-SEC-16-002, TK-SEC-17-002, TK-SEC-18-002, TK-SEC-19-002, TK-SEC-20-002", "L")
t("TK-SEC-00-111", 6, "Bằng chứng hồ sơ cấp độ 3",
  "Đối chiếu 18 nhóm TCVN 14423:2026 cấp 3 với biện pháp đã chạy; thu bằng chứng (cấu hình, log, kết quả test) cho hồ sơ D03-08", "D03-08; D03-07 SEC-01…99; ADR-030", "TK-SEC-00-110", "M")
t("TK-SEC-00-112", 6, "Bằng chứng đánh giá tác động dữ liệu cá nhân",
  "Hồ sơ DPIA theo NĐ 356/2025 lấy số liệu thật từ PH-09 (phân loại, mục đích, lưu giữ)", "PH-09; Luật BVDLCN 91/2025", "TK-SEC-00-110", "M")
t("TK-OPS-00-110", 6, "Diễn tập DR và khôi phục tenant",
  "Chuyển site, đo RPO/RTO theo TPH, khôi phục một tenant từ sao lưu; biên bản diễn tập", "ADR-034; D03-09 TPH-n", "TK-INF-00-112, TK-OPS-00-102", "M")
t("TK-MIG-00-101", 3, "Khung di trú dữ liệu hệ cũ",
  "Công cụ trích từ LGSP cũ (Bus, Hub, APIM, Aita, PayGov), nạp vào schema mới qua API hoặc vai ph{nn}_migrate, chạy lại an toàn, đối soát số lượng và tổng kiểm", "D01-02 (strangler); D03-03 mục ánh xạ hệ cũ; D05-01 RG-5", "TK-BE-00-103, TK-INF-00-111", "M")
t("TK-MIG-00-102", 6, "Định tuyến song song hệ cũ và hệ mới (strangler)",
  "Tuyến APISIX chuyển dần theo nhóm dịch vụ, có cờ quay lui; đối chiếu kết quả hai hệ trên lưu lượng thật có che dữ liệu", "D01-02 (cắt chuyển); ADR-005", "TK-SEC-00-104, TK-INF-00-112", "M")
t("TK-MIG-00-103", 6, "Diễn tập di trú hai lần tại tỉnh thí điểm",
  "Chạy toàn bộ TK-MIG-* trên STAGING hai lần, báo cáo đối chiếu 100% khớp hoặc sai khác có giải trình (điều kiện RG-5)", "D05-01 RG-5", "TK-MIG-00-102, TK-MIG-01-001, TK-MIG-02-001, TK-MIG-03-001, TK-MIG-04-001, TK-MIG-05-001, TK-MIG-07-001, TK-MIG-10-001, TK-MIG-12-001, TK-MIG-19-001", "M")

# ======================================================================= PD7 · Nghiệm thu, tài liệu vận hành, bàn giao
t("TK-QA-00-120", 7, "Viết D05-03 Kế hoạch kiểm thử hiệu năng", "Tài liệu theo dàn ý, lấy số đo thật từ TK-QA-00-111", "Dàn ý D05-03; quy tắc viết sau khi có mã", "TK-QA-00-111", "M")
t("TK-QA-00-121", 7, "Viết D05-04 Kế hoạch kiểm thử bảo mật", "Tài liệu theo dàn ý, lấy kết quả pentest và CI-7…9", "Dàn ý D05-04", "TK-SEC-00-110", "M")
t("TK-QA-00-122", 7, "Viết D05-05 Kế hoạch UAT", "Gom UAT-nn của 20 tập D05-02, lịch, vai trò, biên bản mẫu", "D05-02 (UAT-nn); D05-01 RG-4", "TK-QA-00-110", "M")
t("TK-QA-00-123", 7, "Chạy UAT tại tỉnh thí điểm", "Biên bản UAT ký theo D05-05; 0 lỗi S1, S2 còn mở (RG-4)", "D05-01 RG-4", "TK-QA-00-122, TK-OPS-00-110", "L")
t("TK-OPS-00-120", 7, "Viết D06-01 Kế hoạch di trú và cắt chuyển", "Lấy kết quả diễn tập TK-MIG-00-103", "Dàn ý D06-01", "TK-MIG-00-103", "M")
t("TK-OPS-00-121", 7, "Viết D06-02 Hướng dẫn cài đặt", "Từ manifest, GitOps và môi trường thật; cài lại được trên cụm trắng", "Dàn ý D06-02", "TK-INF-00-112", "M")
t("TK-OPS-00-122", 7, "Viết D06-03 Hướng dẫn vận hành", "Gom runbook TK-OPS-{PH}-002 của 20 phân hệ, dashboard, cảnh báo, sao lưu, DR", "Dàn ý D06-03", "TK-OPS-00-110", "M")
t("TK-OPS-00-123", 7, "Viết D06-04 Hướng dẫn sử dụng", "Theo màn hình đã chạy, ảnh chụp thật từ E2E", "Dàn ý D06-04", "TK-QA-00-110", "L")
t("TK-OPS-00-124", 7, "Viết D06-05 Tài liệu đào tạo", "Giáo trình theo vai trò D02-08, bài thực hành trên tenant đào tạo", "Dàn ý D06-05", "TK-OPS-00-123", "M")
for k, (nhom, phs) in enumerate([("Bus và Productivity Tooling", "04, 05"), ("Hub Pulsar", "10"),
                                  ("API Management", "01, 02, 03"), ("Danh mục dùng chung Aita", "07"),
                                  ("Thanh toán PayGov", "19")], 110):
    t(f"TK-MIG-00-{k}", 7, f"Cắt chuyển khối {nhom} khỏi hệ cũ",
      "Chuyển toàn bộ lưu lượng nhóm sang Datahub theo kế hoạch D06-01, theo dõi 14 ngày, tắt thành phần hệ cũ tương ứng, biên bản cắt chuyển (RG-5)",
      f"D05-01 RG-5; D01-02 (cắt chuyển); PH-{phs}",
      "TK-QA-00-123, TK-OPS-00-120, " + ", ".join(f"TK-MIG-{p.strip()}-001" for p in phs.split(",")), "M")
t("TK-INF-00-130", 7, "Bàn giao mã nguồn sang GitLab on-prem",
  "Chuyển kho, CI tương đương (GitLab CI), Harbor, tài liệu build; kiểm build lại từ đầu trên hạ tầng chủ đầu tư", "Q353; D04-02", "TK-OPS-00-121", "M")
