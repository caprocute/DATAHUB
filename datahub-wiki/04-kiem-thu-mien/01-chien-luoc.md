# Chiến lược kiểm thử hướng miền

Kiểm thử hướng miền nghĩa là **kiểm thử nói bằng ngôn ngữ của miền và bám theo mô hình miền**: test aggregate kiểm bất biến BR, test luồng kiểm hành trình nghiệp vụ, test hợp đồng kiểm ranh giới giữa bounded context. Trang này đặt các tầng kiểm thử của D05-01 vào khung DDD để người viết mã biết viết test gì, ở đâu, trước khi viết mã.

## 1. Năm tầng

```mermaid
flowchart TB
  T5["5 · Luồng end-to-end<br/>kịch bản trang Lnn, nhiều DU, môi trường TEST"]
  T4["4 · Hợp đồng<br/>Pact, Apicurio, Microcks"]
  T3["3 · Kịch bản tính năng<br/>Gherkin chạy được trên DU thật, Testcontainers"]
  T2["2 · Module<br/>Spring Modulith Scenario, sự kiện giữa module"]
  T1["1 · Aggregate và chính sách<br/>JUnit thuần, không Spring, không CSDL"]
  T1 --> T2 --> T3 --> T4 --> T5
```

Hình là kim tự tháp lật: tầng 1 nhiều nhất, nhanh nhất; tầng 5 ít nhất. Mỗi tầng kiểm một thứ khác nhau, không lặp lại tầng dưới.

| Tầng | Kiểm cái gì | Đặc tả nguồn | Công cụ | Ai viết | Cổng |
|---|---|---|---|---|---|
| 1 Aggregate | Bất biến `BR-*`, chuyển trạng thái, sự kiện miền phát ra, lỗi `ERR-*` | §3, §4, §7.1 trang bounded context | JUnit 5, AssertJ; mẫu Given–When–Then trên đối tượng | Lập trình viên BE, viết **trước** mã (test-first) | CI-3 |
| 2 Module | Module phát và nghe đúng sự kiện, không gọi vào `internal` của module khác | §4.3, §4.4, §5 trang bounded context | Spring Modulith `Scenario`, `ApplicationModuleTest`, ArchUnit | BE | CI-3 |
| 3 Tính năng | Một FR qua REST thật: quyền, tenant, idempotency, `If-Match`, kiểm toán, outbox | Gherkin trong `datahub/spec/PHnn/gherkin/F-nn-nnn.feature` | Cucumber JVM (`# language: vi`), REST Assured, Testcontainers PostgreSQL, Kafka | QA và BE | CI-3, CI-4 |
| 4 Hợp đồng | Ranh giới bounded context | Hợp đồng OpenAPI, AsyncAPI | Xem [Kiểm thử hợp đồng](../03-hop-dong/04-kiem-thu-hop-dong.md) | Bên cung cấp, bên dùng | CI-5 |
| 5 Luồng | Hành trình liên phân hệ, bù trừ, cách ly tenant | §6 trang luồng | Cucumber hoặc Playwright trên môi trường TEST, HTTT giả lập | QA | RG-1, RG-2 |

: Năm tầng kiểm thử hướng miền

## 2. Từ đặc tả tới test

Một quy tắc nghiệp vụ đi qua các tầng theo chuỗi sau. Ví dụ dùng BR-07-002 (mã bản ghi duy nhất trong một phiên bản, không phân biệt hoa thường).

| Bước | Ở đâu | Nội dung |
|---|---|---|
| 1 | FRS PH-07 | BR-07-002 và lý do |
| 2 | Trang [PH-07](../01-mien/bc/PH07-danh-muc.md) §3.1 | BR-07-002 thuộc aggregate phiên bản danh mục, kiểm khi thêm hoặc sửa bản ghi |
| 3 | Trang PH-07 §7.1 | Kịch bản: Biết phiên bản nháp có bản ghi `AB`; Khi thêm bản ghi `ab`; Thì từ chối với mã lỗi của trùng mã |
| 4 | Test tầng 1 | Test JUnit trên aggregate, không CSDL, chạy dưới 10 ms |
| 5 | Gherkin tầng 3 | Kịch bản qua REST, kiểm mã phản hồi, mã lỗi RFC 9457, không có dòng outbox |
| 6 | Test tầng 5 | Chỉ khi BR có hệ quả liên phân hệ (ví dụ đồng bộ danh mục quốc gia trùng mã, [L08](../02-luong/L08-dong-bo-danh-muc.md)) |

: Chuỗi từ quy tắc nghiệp vụ tới test các tầng

**Một bất biến, một chủ test.** Bất biến kiểm ở tầng 1 thì tầng 3 chỉ kiểm nó được nối đúng ra REST (một kịch bản), không kiểm lại mọi biến thể.

## 3. Quy tắc viết đặc tả Given/When/Then

1. **Nói bằng miền, không bằng bảng.** "Biết danh mục DM_GIOI_TINH đã phát hành phiên bản 2" thay vì "Biết bảng `catalog_version` có dòng `status = PUBLISHED`".
2. **Một Khi.** Mỗi kịch bản một lệnh hoặc một sự kiện đến. Cần nhiều bước thì đó là kịch bản luồng (tầng 5).
3. **Thì kiểm kết quả quan sát được của miền:** trạng thái aggregate, sự kiện miền phát ra (mã EVT), lỗi (mã ERR), bản ghi kiểm toán. Không kiểm giá trị nội bộ.
4. **Tag truy vết:** `@PH-nn`, `@FR-…`, `@BR-…`, `@TC-…` khi ứng với test case D05-02, `@Lnn` cho kịch bản luồng.
5. **Dữ liệu giả lập**, tenant T68 cho đường chính, T90…T99 cho kiểm cách ly; không dùng tên tỉnh, không dùng dữ liệu cá nhân thật.
6. **Có kịch bản âm**: mỗi lệnh có ít nhất một kịch bản vi phạm bất biến, một thiếu quyền, một sai tenant (tầng 3).

## 4. Gherkin sẵn có và Gherkin chạy được

Bộ tài liệu đã có Gherkin cho cả 20 phân hệ ([Bản đồ kịch bản](03-ban-do-kich-ban.md)), nhưng đó là **văn xuôi có cấu trúc** sinh từ test case D05-02: bước viết tự do, nhiều lệnh trong một kịch bản, chưa có step definition. Chúng là nguồn ý, không chạy trực tiếp.

Gherkin chạy được nằm trong gói đặc tả `datahub/spec/PHnn/gherkin/F-nn-nnn.feature`, viết lại theo khuôn [K-GOI-DAC-TA](../../datahub-docs/00-chung/khuon/K-GOI-DAC-TA.md) §4 bước 6: mỗi TC một kịch bản, bước cụ thể, khối "Quy ước bước" ở đầu tệp, thêm kịch bản `@bo-sung` cho an toàn bắt buộc. Tệp mẫu đã chạy thật: [F-07-010.feature](../../datahub/spec/PH07/gherkin/F-07-010.feature), step definition ở `datahub/services/dh-data/src/test/java/` (`GroupSteps.java`, `CrossTenantLeakIT.java`, `RlsIT.java`, `GroupRulesTest.java` cho tầng 1).

## 5. Kiểm thử chính sách và saga

- **Chính sách phản ứng** (khi nghe EVT của bounded context khác thì làm gì, §4.4 trang bc): test tầng 2 phát sự kiện vào module và kiểm lệnh nội bộ được gọi, kiểm chống trùng bằng cách phát hai lần cùng `ce_id`.
- **Saga** (kết nạp HTTT, khởi tạo tenant, phát hành luồng có duyệt): test tầng 2 cho từng bước và bước bù trừ, dùng máy chủ giả cho bên kia; test tầng 5 cho một lần hỏng giữa chừng thật (§6 trang luồng).
- **Chính sách quyền OPA**: test Rego riêng (`opa test`) theo D02-08, chạy ở CI-3.

## 6. Liên hệ với kế hoạch lane

Trong D04-03, lane SPEC dựng gói đặc tả (gồm Gherkin chạy được), lane BE viết mã và test tầng 1 đến 3 của FR, lane QA viết test tầng 5 theo nhóm kịch bản TS và trang luồng, lane SEC chạy kiểm thử bảo mật. Một FR chỉ được coi là xong khi Gherkin của nó xanh và cờ `passes` trong `features.json` được người hoặc CI lật, không phải tác nhân viết mã.
