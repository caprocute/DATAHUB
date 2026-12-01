# Khuôn đặc tả và kiểm thử

Các khuôn dưới đây dùng ví dụ PH-07 Danh mục dùng chung để cụ thể; tên lớp chỉ minh họa, khi viết mã dùng tên theo ngôn ngữ chung ở §2 trang bounded context. Mã Java theo D04-01 (Java 21, `record` cho DTO và value object, JSpecify).

## 1. Đặc tả aggregate (tầng 1)

### 1.1. Kịch bản Gherkin trong trang bounded context

```gherkin
# language: vi
@PH-07 @BR-07-002
Tính năng: Aggregate phiên bản danh mục giữ mã bản ghi duy nhất

  Kịch bản: Thêm bản ghi trùng mã khác hoa thường bị từ chối
    Biết phiên bản nháp số 3 của danh mục "DM_GIOI_TINH" có bản ghi mã "AB"
    Khi thêm bản ghi mã "ab"
    Thì lệnh bị từ chối vì trùng mã bản ghi trong phiên bản
    Và không có sự kiện miền nào được phát
```

### 1.2. Test JUnit theo mẫu Given–When–Then

Test tầng 1 không dùng Spring, không CSDL. Aggregate trả về sự kiện miền đã phát (hoặc giữ trong danh sách chờ) để test kiểm.

```java
class CatalogVersionTest {

  @Test
  void them_ban_ghi_trung_ma_khac_hoa_thuong_bi_tu_choi() {
    // Biết
    var version = CatalogVersionFixture.draft("DM_GIOI_TINH", 3).withItem("AB").build();
    // Khi
    var thrown = catchThrowable(() -> version.addItem(ItemCode.of("ab"), Map.of("ten", "Thử")));
    // Thì
    assertThat(thrown).isInstanceOf(DomainRuleViolation.class)
        .extracting("rule").isEqualTo("BR-07-002");
    assertThat(version.pendingEvents()).isEmpty();
  }
}
```

**Quy ước.** Tên test là câu tiếng Việt không dấu mô tả hành vi. Ngoại lệ nghiệp vụ mang mã BR và ánh xạ ra `ERR-{PH}-{nnn}` ở tầng ứng dụng (D04-01 CC-ERR-02). Fixture dựng aggregate bằng chuỗi sự kiện hoặc builder, không gọi repository.

## 2. Chính sách phản ứng và module (tầng 2)

```java
@ApplicationModuleTest
class TenantModuleEnabledPolicyTest {

  @Test
  void bat_mo_dun_cho_tenant_thi_chuan_bi_du_lieu_nen_mot_lan(Scenario scenario) {
    var event = TenantEvents.moduleEnabled("T90", "rdm", "ce-123");
    scenario.publish(event)
        .andWaitForStateChange(() -> seedRepository.countFor("T90"))
        .andVerify(count -> assertThat(count).isPositive());
    // phát lại cùng ce_id: không chuẩn bị lần hai (D04-01 CC-TX-07)
    scenario.publish(event).andWaitForStateChange(() -> seedRepository.countFor("T90"))
        .andVerify(count -> assertThat(count).isEqualTo(seedRepository.countFor("T90")));
  }
}
```

Sự kiện nguồn là `platform.tenant.module-enabled.v1` (EVT-20-07). Test kiểm hai điều: phản ứng đúng, và an toàn khi trùng.

## 3. Kịch bản tính năng chạy được (tầng 3)

Khuôn đầy đủ ở [K-GOI-DAC-TA](../../datahub-docs/00-chung/khuon/K-GOI-DAC-TA.md) §4 bước 6; mẫu thật [F-07-010.feature](../../datahub/spec/PH07/gherkin/F-07-010.feature). Bộ khung tối thiểu:

```gherkin
# language: vi
# Quy ước bước:
#  - "người dùng {vai} của tenant {T}": JWT hợp lệ, claim tenant={T}, quyền theo D02-08.
#  - "If-Match đúng" = ETag W/"{version}" của lần đọc gần nhất.
#  - Mọi lệnh ghi thành công để lại đúng một dòng outbox kiểm toán có action đã nêu.
@PH-07 @F-07-010
Tính năng: F-07-010 · Quản lý nhóm danh mục

  Bối cảnh:
    Biết tenant "T68" có nhóm "HANH_CHINH"
    Và tôi là người dùng "TA" của tenant "T68"

  @TC-07-019
  Kịch bản: Tạo nhóm con
    Khi tôi gọi POST "/catalog-groups" với thân:
      """
      {"code":"TC019_NHOM","name":"Nhóm thử","parentId":"<id HANH_CHINH>"}
      """
    Thì mã phản hồi là 201
    Và phản hồi có header "ETag" bằng 'W/"0"'
    Và có bản ghi kiểm toán "RDM_GROUP_CREATE" cho nhóm "TC019_NHOM"
```

## 4. Kịch bản an toàn bắt buộc

Mỗi operation ghi có ba kịch bản `@bo-sung` theo D04-01 CC-TEST-03 và CC-TEST-04, kể cả khi D05-02 chưa có:

```gherkin
  @bo-sung @CC-TEST-03
  Kịch bản: Không thấy và không sửa được dữ liệu tenant khác
    Biết tenant "T91" có nhóm "NHOM_T91"
    Khi tôi gọi PATCH "/catalog-groups/<id NHOM_T91>" với If-Match đúng và thân '{"name":"x"}'
    Thì mã phản hồi là 404
    Và nhóm "NHOM_T91" của tenant "T91" không đổi

  @bo-sung @CC-TEST-04
  Kịch bản: Thiếu quyền chức năng
    Biết tôi là người dùng "DS" của tenant "T68"
    Khi tôi gọi POST "/catalog-groups" với thân '{"code":"X","name":"X"}'
    Thì mã phản hồi là 403
    Và thân lỗi có code "ERR-00-403"

  @bo-sung
  Kịch bản: Thân giả mạo tenant bị từ chối
    Khi tôi gọi POST "/catalog-groups" với thân '{"code":"X","name":"X","tenantId":"T91"}'
    Thì mã phản hồi là 400 hoặc 422 theo hợp đồng
    Và không có dòng nào của tenant "T91" được tạo
```

Trả 404 (không phải 403) cho tài nguyên tenant khác để không lộ sự tồn tại; kiểm lại theo hợp đồng của phân hệ.

## 5. Kịch bản luồng (tầng 5)

```gherkin
# language: vi
@L08 @PH-07 @PH-14
Tính năng: Đồng bộ danh mục từ nguồn quốc gia

  Kịch bản: Nguồn quốc gia đổi bản ghi thì HTTT đăng ký nhận được sự kiện
    Biết danh mục "DM_DAN_TOC" của tenant "T68" đồng bộ từ nguồn quốc gia qua PH-14
    Và HTTT "HTTT_A" đăng ký nhận sự kiện danh mục
    Khi giả lập nguồn quốc gia đổi tên bản ghi "01"
    Và lượt đồng bộ chạy
    Thì danh mục có phiên bản mới chứa thay đổi
    Và HTTT "HTTT_A" nhận một sự kiện cập nhật danh mục trong 60 giây
    Và sự kiện không chứa dữ liệu bản ghi
```

Kịch bản luồng dùng giả lập cho hệ ngoài (Microcks), chạy trên môi trường TEST nhiều DU. Chi tiết mã sự kiện, API của từng bước nằm ở §3 trang luồng tương ứng.

## 6. Kỳ vọng Pact

### 6.1. HTTP (bên dùng Java)

```java
@Pact(consumer = "dh-runtime", provider = "dh-data-rdm")
RequestResponsePact traDanhMuc(PactDslWithProvider p) {
  return p.given("tenant T68 có danh mục DM_GIOI_TINH đã phát hành phiên bản 2")
      .uponReceiving("API-07 tra bản ghi danh mục theo mã")
      .path("/api/rdm/v1/catalogs/DM_GIOI_TINH/versions/current/items/1")
      .method("GET")
      .willRespondWith().status(200)
      .body(newJsonBody(b -> { b.stringType("code", "1"); b.stringType("status", "ACTIVE"); }).build())
      .toPact();
}
```

Đường dẫn và mã operation lấy từ hợp đồng thật của phân hệ; kỳ vọng chỉ chứa trường bên dùng đọc.

### 6.2. Message (sự kiện)

```java
@Pact(consumer = "dh-platform-kpi", provider = "dh-data-rdm")
MessagePact danhMucDaPhatHanh(MessagePactBuilder b) {
  return b.given("danh mục DM_GIOI_TINH vừa phát hành phiên bản 3")
      .expectsToReceive("EVT-07 danh mục đã phát hành")
      .withMetadata(Map.of("ce_type", Matchers.regexp("vn\\.datahub\\..*", "vn.datahub.rdm.catalog.published"),
                           "ce_dhtenant", "T68"))
      .withContent(newJsonBody(d -> d.stringType("catalogCode", "DM_GIOI_TINH")).build())
      .toPact();
}
```

## 7. Kiểm thử bên cung cấp so với OpenAPI (tầng 4, lớp 2)

```java
@SpringBootTest(webEnvironment = RANDOM_PORT)
@Testcontainers
class RdmOpenApiConformanceIT {
  static final OpenApiValidationFilter HOP_DONG =
      new OpenApiValidationFilter("datahub/spec/PH07/lat-cat/F-07-010.openapi.yaml");

  @Test
  void moi_phan_hoi_khop_hop_dong() {
    given().filter(HOP_DONG).auth().oauth2(token("T68", "TA"))
        .get("/api/rdm/v1/catalog-groups").then().statusCode(200);
  }
}
```

Bộ lọc làm test thất bại khi phản hồi lệch hợp đồng (trường thiếu, sai kiểu, mã trạng thái không khai báo).
