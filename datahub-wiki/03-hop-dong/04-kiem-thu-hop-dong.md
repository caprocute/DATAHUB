# Kiểm thử hợp đồng

Kiểm thử hợp đồng bảo đảm bên cung cấp và bên dùng một API, một sự kiện luôn khớp nhau, để các DU, giao diện, HTTT và adapter tiến hóa độc lập mà không vỡ nhau (NFR-00-055). Chiến lược đã chốt ở D05-01 (mục kiểm thử hợp đồng) và D04-02 (cổng CI-5, QT-CT-03); trang này gom lại thành việc cụ thể cho từng đội.

## 1. Bốn lớp kiểm

```mermaid
flowchart TB
  L1["Lớp 1 · Tĩnh<br/>Spectral, oasdiff, Apicurio"] --> L2["Lớp 2 · Bên cung cấp khớp hợp đồng<br/>kiểm phản hồi thật với OpenAPI, bản tin với schema"]
  L2 --> L3["Lớp 3 · Bên dùng dẫn dắt<br/>Pact HTTP, Pact message, Pact Broker can-i-deploy"]
  L3 --> L4["Lớp 4 · Hệ ngoài<br/>Microcks, WireMock sinh từ đặc tả bên ngoài, kiểm định kỳ môi trường thử thật"]
```

Hình đọc từ trên xuống: lớp dưới chỉ có nghĩa khi lớp trên đã xanh. Lớp 1 và 2 bắt buộc với mọi hợp đồng; lớp 3 cho cặp nội bộ rủi ro cao; lớp 4 cho hợp đồng mà Datahub là bên dùng của hệ ngoài.

| Lớp | Công cụ | Chạy ở | Chặn |
|---|---|---|---|
| 1 Tĩnh | Spectral (bộ luật Datahub và OWASP API), oasdiff so với bản đã phát hành, Apicurio kiểm tương thích schema | CI-5, mọi PR đụng hợp đồng | Merge |
| 2 Bên cung cấp | Bộ kiểm hợp lệ OpenAPI gắn REST Assured trên `@SpringBootTest` + Testcontainers; bên phát kiểm bản tin hợp lệ schema và đủ `ce_dhtenant`, `traceparent` | CI-3, CI-5 | Merge |
| 3 Bên dùng | Pact (JVM cho DU, JS cho `dh-console`), Pact Broker, `can-i-deploy` | CI-5, trước triển khai | Merge, triển khai |
| 4 Hệ ngoài | Microcks nạp OpenAPI, WSDL của NDXP, PayGov, VNeID; WireMock cho kịch bản lỗi | CI, kiểm định kỳ | Phát hành |

: Bốn lớp kiểm thử hợp đồng, công cụ và cổng chặn

## 2. Cặp Pact bắt buộc

D05-01 nêu các cặp nội bộ rủi ro cao phải có Pact. Bảng dưới mở rộng theo bản đồ ngữ cảnh: cặp Customer–Supplier và cặp có saga. Cột "Bên giữ kỳ vọng" là bên dùng; bên cung cấp chạy kiểm chứng trong CI của mình.

| Bên dùng | Bên cung cấp | Hợp đồng | Kiểu Pact | Căn cứ |
|---|---|---|---|---|
| `dh-console` (giao diện từng phân hệ) | Từng DU | OpenAPI của phân hệ | HTTP | D05-01 |
| `dh-integration` (PH-04) | `dh-connect` (PH-01, PH-02) | `openapi-onboarding.yaml`, `openapi-catalog.yaml` | HTTP | D05-01 |
| `dh-runtime` (luồng Camel) | PH-07 | `openapi-rdm.yaml` | HTTP | D05-01 |
| `dh-payment` (PH-19) | PH-13 | Sự kiện kiểm toán | Message | D05-01 |
| PH-01 (saga kết nạp) | PH-12, PH-03 | `openapi-iam.yaml`, `openapi-gateway.yaml` | HTTP | Bản đồ ngữ cảnh, [L02](../02-luong/L02-ket-nap-httt.md) |
| PH-03 | PH-02 | Sự kiện công bố API, gói, đăng ký | Message | [L03](../02-luong/L03-cong-bo-va-dang-ky-api.md) |
| PH-02, PH-03, PH-04, PH-05, PH-10 | PH-01 | EVT-01-03, EVT-01-04 | Message | Bản đồ ngữ cảnh |
| Mọi phân hệ | PH-20 | `platform.tenant.created.v1`, EVT-20-07 | Message | [L01](../02-luong/L01-khoi-tao-tenant.md) |
| PH-04 | PH-18 | Bộ header DLQ `{tenant}.ops.dlq.v1` | Message | [L11](../02-luong/L11-xu-ly-ban-tin-loi.md) |
| PH-07 | PH-14 | `openapi-national.yaml` (danh mục quốc gia) | HTTP | [L08](../02-luong/L08-dong-bo-danh-muc.md) |

: Cặp kiểm thử hợp đồng do bên dùng dẫn dắt

**Quy tắc viết kỳ vọng Pact.**

1. Kỳ vọng chỉ chứa trường bên dùng thật sự đọc, không chép cả schema, để bên cung cấp được thêm trường thoải mái.
2. Trạng thái cung cấp (provider state) đặt theo ngôn ngữ miền: "tenant T68 có danh mục DM_GIOI_TINH đã phát hành phiên bản 2", không theo bảng CSDL.
3. Mỗi kỳ vọng ghi tag mã `API-*` hoặc `EVT-*` để truy vết.
4. Kỳ vọng sự kiện kiểm header CloudEvents (`ce_type`, `ce_dhtenant`, `ce_id`) và khóa bản tin.

## 3. Kiểm cách ly tenant trong hợp đồng

Mỗi API có ít nhất một kiểm thử rò rỉ chéo tenant (D04-01 CC-TEST-03) và một kiểm thử phân quyền âm tính (CC-TEST-04). Hai loại này không phải Pact mà là kiểm thử bên cung cấp ở lớp 2, dùng tenant kiểm thử T90…T99. Mẫu ở [Khuôn đặc tả](../04-kiem-thu-mien/02-khuon-mau.md#4-kịch-bản-an-toàn-bắt-buộc).

## 4. Ai làm gì

| Vai | Việc |
|---|---|
| Nhóm sở hữu hợp đồng (bên cung cấp) | Duy trì OpenAPI, AsyncAPI; chạy lớp 1, 2; chạy kiểm chứng Pact; không phá vỡ khi chưa có `/v2` |
| Bên dùng | Viết kỳ vọng Pact; dùng kiểu và máy chủ giả sinh từ hợp đồng (Prism hoặc MSW) khi bên cung cấp chưa xong |
| Trưởng nhóm kỹ thuật | Duyệt PR `contract-change` |
| QA | Giữ Microcks, WireMock cho hệ ngoài; chạy kiểm định kỳ với môi trường thử thật |

: Phân công kiểm thử hợp đồng
