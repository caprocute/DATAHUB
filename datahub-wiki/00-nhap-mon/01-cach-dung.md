# Cách dùng wiki

## 1. Wiki đứng ở đâu trong bộ tài liệu

Datahub có ba lớp tài liệu, mỗi lớp một mục đích. Wiki là lớp giữa.

| Lớp | Thư mục | Viết cho | Vai trò |
|---|---|---|---|
| Thiết kế (nguồn sự thật) | `datahub-docs/` | Hội đồng thẩm định, kiến trúc sư, mọi đội | FRS, UC, SDD, CSDL, API, màn hình, test case của 20 phân hệ, cộng D00–D05 dùng chung |
| Wiki phát triển | `datahub-wiki/` | Lập trình viên, kiểm thử viên | Mô hình miền DDD, luồng liên phân hệ, hợp đồng, kiểm thử hướng miền; tự chứa, có bản chép hợp đồng và Gherkin |
| Gói đặc tả máy đọc | `datahub/spec/PHnn/` | Người và tác nhân AI viết mã | Lát cắt OpenAPI, Gherkin chạy được, kiểm DDL, quyết định sẵn sàng `SS-nn-nn` (khuôn K-GOI-DAC-TA (`datahub-docs/00-chung/khuon/K-GOI-DAC-TA.md`)) |

: Ba lớp tài liệu và vai trò của wiki

```mermaid
flowchart LR
  D["datahub-docs/<br/>thiết kế, nguồn sự thật"] -->|tóm tắt, chép hợp đồng bằng script| W["datahub-wiki/<br/>miền, luồng, hợp đồng, kiểm thử"]
  D -->|sinh, lint, cắt lát| S["datahub/spec/PHnn/<br/>gói đặc tả máy đọc"]
  W -->|định hướng| S
  S -->|tác nhân và người viết mã| C["datahub/services, datahub/web<br/>mã nguồn"]
  C -.->|chỗ lệch, quyết định SS| D
```

Hình cho thấy wiki không nằm trên đường sinh mã: gói đặc tả được sinh thẳng từ tài liệu thiết kế, còn wiki giúp người đọc hiểu đúng trước khi dựng gói và viết mã. Chỗ lệch phát hiện khi viết mã quay về tài liệu thiết kế qua đợt đồng bộ.

## 2. Ba quy tắc khi đọc và sửa wiki

1. **Không tạo mã mới.** Mọi mã (FR, BR, API, EVT, ERR, EN, ADR, SEC, PERM, TS, TC, UI, DD, TK…) phải có sẵn trong `datahub-docs/`. Script `tools/kiem_tra_wiki.py` báo "mã lạ" và CI đỏ nếu vi phạm. Cần mã mới thì thêm ở tài liệu gốc trước, theo dải trong D00-04 §3 (`datahub-docs/00-chung/D00-04-so-tra-cuu-gon.md`).
2. **Không sửa tay bản chép.** Hợp đồng OpenAPI, AsyncAPI ở `03-hop-dong/phNN/` và Gherkin ở `04-kiem-thu-mien/gherkin/phNN/` là bản chép do `tools/sinh_wiki.py` sinh từ `datahub-docs/`; muốn đổi thì sửa nguồn rồi chạy lại script. Trang viết tay không chép schema, chỉ liên kết tới bản chép. Liên kết luôn nằm trong wiki; tài liệu gốc (FRS, SDD, CSDL…) nhắc bằng đường dẫn dạng mã.
3. **Lệch thì tài liệu gốc đúng.** Mỗi trang có mục "Giả định và điểm cần đồng bộ" ghi chỗ lệch giữa các tài liệu gốc mà người viết trang phát hiện. Chỗ lệch được xử lý ở tài liệu gốc, rồi trang wiki cập nhật theo.

## 3. Đọc một trang bounded context

Trang `01-mien/bc/PHnn-*.md` theo [khuôn K-BC](../khuon/K-BC.md), chín mục cố định. Người viết mã thường đọc theo thứ tự sau:

| Bước | Mục | Để làm gì |
|---|---|---|
| 1 | §2 Ngôn ngữ chung | Đặt tên lớp, bảng, trường, biến đúng từ của miền |
| 2 | §3 Mô hình miền | Biết aggregate nào là đơn vị nhất quán, bất biến nào phải kiểm trong aggregate |
| 3 | §4 Hành vi | Lệnh nào đổi trạng thái gì, phát sự kiện gì, lỗi gì |
| 4 | §5 Quan hệ ngữ cảnh | Gọi ai, nghe ai, ai dựa vào mình; đặt lớp chống hỏng (ACL) ở đâu |
| 5 | §7 Kiểm thử hướng miền | Viết test aggregate và test hợp đồng trước khi viết mã |
| 6 | §8 Bắt đầu phát triển | Module, ADR, task `TK-*` đầu tiên |

: Thứ tự đọc một trang bounded context khi bắt đầu viết mã

## 4. Đọc một trang luồng

Trang `02-luong/Lnn-*.md` theo [khuôn K-LUONG](../khuon/K-LUONG.md). Sơ đồ trình tự là "hợp đồng hành vi" giữa các đội: nếu mã thật đi khác sơ đồ (thêm bước gọi đồng bộ, đổi thứ tự sự kiện, bỏ bước bù trừ) thì phải sửa thiết kế trước, không sửa ngầm trong mã. Kịch bản chấp nhận ở §6 của trang luồng là nguồn cho kiểm thử E2E của lane QA (D04-03).

## 5. Thuật ngữ DDD dùng trong wiki

| Thuật ngữ | Nghĩa trong wiki Datahub |
|---|---|
| Miền con (subdomain) | Một vùng nghiệp vụ. Lõi: tạo khác biệt cho LGSP (kết nối, tích hợp, danh mục, sự kiện, kết nối quốc gia). Hỗ trợ: cần cho lõi nhưng không khác biệt. Chung: mua hoặc dùng sản phẩm sẵn (Keycloak, OPA, bộ LGTM) |
| Bounded context | Ranh giới trong đó một mô hình và một ngôn ngữ có nghĩa nhất quán. Ở Datahub mỗi phân hệ là một bounded context, hiện thực bằng một module Spring Modulith (hoặc dự án Camel Quarkus) có schema riêng `ph{nn}_*` |
| Ngôn ngữ chung (ubiquitous language) | Từ mà nghiệp vụ, tài liệu và mã cùng dùng. Tiếng Việt trong tài liệu và giao diện, tiếng Anh trong mã; bảng §2 mỗi trang bc ghi cặp tương ứng |
| Aggregate | Cụm thực thể thay đổi cùng nhau trong một giao dịch, có một gốc. Mọi bất biến (BR) của cụm được kiểm trong gốc; aggregate khác chỉ tham chiếu bằng ID. Khóa lạc quan bằng cột `version` và header `If-Match` (D04-01 CC-TX-04) |
| Sự kiện miền | Điều đã xảy ra trong aggregate, ghi vào `outbox` cùng giao dịch (DD-11) rồi Debezium đưa lên Kafka. Mã `EVT-{PH}-nn`, hợp đồng AsyncAPI |
| Context map | Quan hệ giữa các bounded context: thượng nguồn hay hạ nguồn và kiểu quan hệ (Open Host Service, Published Language, Customer–Supplier, Conformist, Anticorruption Layer, Shared Kernel) |
| Shared kernel | Ở Datahub là các thực thể dùng chung DD-01…DD-14 trong D02-07 (`datahub-docs/02-yeu-cau/D02-07-tu-dien-du-lieu.md`) và nhân `dh-kernel-*` (tenant, kiểm toán, lỗi, outbox) |

: Thuật ngữ Domain-Driven Design và cách hiểu trong Datahub

## 6. Sửa wiki

- Sửa trang viết tay (README, nhập môn, bc, luồng, nguyên tắc) như tài liệu thường, theo khuôn.
- Không sửa tay trang sinh: [danh mục OpenAPI](../03-hop-dong/02-danh-muc-openapi.md), [danh mục sự kiện](../03-hop-dong/03-danh-muc-su-kien.md), [bản đồ kịch bản](../04-kiem-thu-mien/03-ban-do-kich-ban.md) và khối sinh trong [bản đồ ngữ cảnh](../01-mien/02-ban-do-ngu-canh.md). Chạy `python3 datahub-wiki/tools/sinh_wiki.py`.
- Trước khi mở PR: `python3 datahub-wiki/tools/kiem_tra_wiki.py` phải báo 0 lỗi.
