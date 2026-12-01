---
trang: luong/L09
ten: Dữ liệu chủ và chất lượng dữ liệu
phan_he: PH-06, PH-08, PH-07, PH-09 (cùng PH-04, PH-10, PH-14, PH-01 làm bên vào, bên ra)
nguon: D02-06 §4.4 (DFD mức 1 miền 3.0, không có mức 2 riêng), D03-02-PH06 §2.3 §5.1 §5.3 §5.6 §5.7 §8, D02-03-PH06 FR-06-010…016, 020, 021, 030, 031, 034, 047, 050, 052, D02-03-PH08 FR-08-025, FR-08-032, FR-08-035, FR-08-046, D02-03-PH09 (che, phân loại)
cap_nhat: 2026-12-01
---

# L09 · Dữ liệu chủ và chất lượng dữ liệu

> Trang điều hướng. Nguồn sự thật: D02-06 §4.4 (miền 3.0 Dữ liệu dùng chung; chưa có DFD mức 2 riêng cho luồng này nên sơ đồ dưới đây là tổng hợp từ SDD PH-06 §5.1, §5.6, §5.7), D03-02-PH06, D02-03-PH08, D02-03-PH09. Khi lệch, tài liệu gốc đúng.

## 1. Mục tiêu và phạm vi

**Kích hoạt.** Một HTTT nguồn gửi bản ghi về công dân hoặc tổ chức tới PH-06 bằng một trong ba đường: `API-06-021` (REST), `API-06-022` (nội bộ từ luồng PH-04), hoặc sự kiện qua PH-10 (FR-06-012), cộng đường tệp lô `API-06-023` và `API-06-024`. Thay đổi từ CSDL quốc gia đi vào qua PH-14 như ứng viên mức nguồn 1.

**Kết quả mong đợi.**
1. Mỗi bản ghi nguồn `(sourceCode, sourceKey, sourceVersion)` được xử lý đúng một lần (BR-06-028), chuẩn hóa, đối sánh, rồi hoặc gắn vào bản ghi vàng hiện có, hoặc tạo bản ghi vàng mới, hoặc chuyển người quản lý dữ liệu.
2. Mỗi thay đổi bản ghi vàng có ảnh chụp trước thay đổi, lineage theo từng thuộc tính và sự kiện `EVT-06-01…06` trong cùng giao dịch.
3. PH-08 đo chất lượng cả trực tuyến (cổng chặn) lẫn tăng dần theo sự kiện, và đẩy lỗi bản ghi vàng ngược về hàng đợi của PH-06.
4. Mọi lượt đọc dữ liệu chủ đã qua kiểm tra mục đích và che theo phân loại của PH-09, kèm nhật ký truy cập.

**Tác nhân.**

| Vai | Việc trong luồng |
|---|---|
| HTTT nguồn (`ROLE-PARTNER_SYSTEM` hoặc luồng PH-04) | Gửi ứng viên; token giới hạn theo nguồn đã đăng ký |
| `ROLE-DATA_STEWARD` | Nhận mục hàng đợi, quyết định khớp, không khớp (`PERM-06-steward`, `PERM-06-merge`) |
| `ROLE-DATA_APPROVER` | Duyệt bốn mắt hợp nhất rủi ro cao, bộ quy tắc, ưu tiên nguồn (`PERM-06-approve`) |
| `ROLE-DATA_OWNER` | Chủ quản dữ liệu: chấp thuận mục đích, xuất dữ liệu, xử lý lỗi và phiếu chất lượng của tổ chức mình |
| `ROLE-SECURITY_OFFICER` | Xác nhận phân loại, chính sách che ở PH-09 |
| HTTT khai thác, luồng PH-04 | Gọi `API-06-070`, `API-06-071` với mục đích khai thác |

**Bounded context tham gia.**

| Trang bc | Vai |
|---|---|
| [PH-06 Dữ liệu chủ](../01-mien/bc/PH06-du-lieu-chu.md) | Chủ luồng: ứng viên, đối sánh, hàng đợi, bản ghi vàng, sống sót, lineage, phục vụ |
| [PH-08 Chất lượng dữ liệu](../01-mien/bc/PH08-chat-luong-du-lieu.md) | Cổng chất lượng, đo tăng dần, phiếu khắc phục, điểm |
| [PH-07 Danh mục](../01-mien/bc/PH07-danh-muc.md) | Mã ĐVHC tại ngày tham chiếu, danh mục tham chiếu cho quy tắc `IN_RDM` |
| [PH-09 Quyền riêng tư](../01-mien/bc/PH09-quyen-rieng-tu.md) | Phân loại, mục đích khai thác, kế hoạch che, đồng ý |
| [PH-04 Tích hợp](../01-mien/bc/PH04-tich-hop.md), [PH-10 Sự kiện](../01-mien/bc/PH10-su-kien.md), [PH-14 Kết nối quốc gia](../01-mien/bc/PH14-ket-noi-quoc-gia.md) | Bên vào và bên ra |

**Đợt phát hành.** PH-06 và PH-07 ở đường chính; PH-09 chủ yếu Đợt 2 và PH-08 đo tăng dần Đợt 3 (FRS PH-08). Khi chưa bật PH-09, nhãn khai báo ngay trong mã (`@Classified`, `x-dh-classification`) theo D02-06 §2.3.

**NFR then chốt.** Ứng viên xử lý tự động ≥ 85% và hàng đợi thủ công ≤ 15% (NFR-06-007); hợp nhất sai ≤ 0,1%, bỏ sót ≤ 2% (NFR-06-008, NFR-06-009); gắn theo CCCD p99 ≤ 30 ms (NFR-06-002); tra theo khóa p99 ≤ 50 ms (NFR-06-001); giải quyết xác suất p95 ≤ 300 ms (NFR-06-003); 100% lượt truy cập có nhật ký (NFR-06-015); đồng bộ chiều xuống quốc gia ≤ 15 phút (NFR-06-020).

## 2. Sơ đồ trình tự

```mermaid
sequenceDiagram
    autonumber
    participant S as HTTT nguồn
    participant P6 as PH-06 ingest, match
    participant DQ as PH-08 cổng chất lượng
    participant P7 as PH-07 danh mục
    actor ST as Steward, người duyệt
    participant W as PH-06 GoldenWriter
    participant K as Kafka qua PH-10
    participant P9 as PH-09
    participant C as HTTT khai thác
    S->>P6: API-06-021 Idempotency-Key, sourceVersion
    P6->>DQ: API-08-068 checks:evaluate nếu quy tắc gate
    DQ-->>P6: PASS, WARN hoặc FAIL
    alt FAIL
        P6-->>S: ứng viên REJECTED, reject_code DQ_GATE
    else đi tiếp
        P6->>P6: ghi RECEIVED, mã hóa trường SENSITIVE
        P6-->>S: 202 candidateId
        P6->>P7: mã ĐVHC tại ngày tham chiếu
        P7-->>P6: mã hiện hành
        P6->>P6: đối sánh xác định, rồi xác suất
        alt MATCH hoặc NO_MATCH
            P6->>W: sống sót, ảnh chụp, lineage
            W->>K: EVT-06-01 hoặc EVT-06-02 qua outbox
        else POSSIBLE_MATCH
            P6->>ST: mục hàng đợi
            ST->>P6: API-06-048 decide, API-06-049 approve
            P6->>W: MERGE trong giao dịch duyệt
            W->>K: EVT-06-03
        end
    end
    K-->>DQ: EVT-06-01…04, EVT-07-05 đo INCREMENTAL
    DQ->>P6: API-06-126 from-dq, mục DQ_FINDING
    C->>P6: API-06-071 resolve, X-Purpose
    P6->>P9: mục đích và thuộc tính được phép
    P9-->>P6: kế hoạch che
    P6->>P6: ghi access_log rồi mới trả dữ liệu đã che
    P6-->>C: 200 goldenId, thuộc tính đã che
```

Sơ đồ cho thấy ứng viên được chốt `RECEIVED` trước khi xử lý, bản ghi vàng cùng ảnh chụp và outbox nằm trong một giao dịch, PH-08 vừa là cổng chặn đầu vào vừa là bên nghe sự kiện, và chiều đọc luôn qua PH-09 trước khi trả.

## 3. Các bước

| Bước | BC | Lệnh hoặc sự kiện (mã) | Dữ liệu chính | Bất biến (BR) | Lỗi và cách xử lý (ERR) |
|---|---|---|---|---|---|
| 1. Nhận ứng viên | PH-06 | `API-06-021` (REST), `API-06-022` (PH-04), FR-06-012 (sự kiện), `API-06-023` và `API-06-024` (tệp lô, xem trước) | `sourceCode`, `sourceKey`, `sourceVersion`, `attributes`, `records[]` ≤ 500 | BR-06-028 xử lý một lần, `Idempotency-Key` 24 giờ; BR-06-029 bản đến trễ không ghi đè; BR-06-009 nguồn ở cấp thuộc tính | ERR-06-014 nguồn chưa `ACTIVE`; ERR-06-015 khóa dùng lại khác nội dung; ERR-06-016 thiếu `sourceKey`; ERR-06-017 sai lược đồ; ERR-06-018 lô quá lớn; ERR-06-048 vượt tần suất |
| 2. Cổng chất lượng | PH-08 | FR-08-035, `API-08-068` `checks:evaluate` (hoặc `API-08-069` lô) khi domain có quy tắc `gate = true`; EVT-08-13 khi trả `FAIL` | Bản ghi, `caller`, `correlationId`; kết luận, mã quy tắc (không giá trị) | BR-08-016 `STRICT` chặn, `ADVISORY` không bao giờ `FAIL`; BR-08-018 `FAIL_OPEN` mặc định | `FAIL` thì ứng viên `REJECTED` `DQ_GATE` và không sinh mục hàng đợi; PH-08 chậm hoặc lỗi thì theo `onDependencyFailure` (cờ `degraded`) |
| 3. Chốt và mã hóa | PH-06 | Ghi `candidate_record` `RECEIVED` và outbox nội bộ | Trường `SENSITIVE` mã hóa envelope (khóa transit `dh-{tenant}-mdm-pii`), băm tìm kiếm HMAC | BR-06-016 thuộc tính DLCN phải có phân loại PH-09 xác nhận trước khi kích hoạt mô hình | ERR-06-010 khi kích hoạt mô hình thiếu phân loại; OpenBao lỗi thì ghi bị từ chối |
| 4. Chuẩn hóa | PH-06 → PH-07 | `RdmLookupApi` (mã ĐVHC, đệm Valkey 1 giờ), FR-06-014 và FR-06-015 | Họ tên, ngày, số định danh, địa chỉ theo mã hiện hành | BR-06-033 bản ghi vàng chỉ giữ mã ĐVHC hiện hành, mã cũ ở `legacyAdminUnitCode` và lineage | ERR-06-020 mã không có tại ngày tham chiếu (cảnh báo trên ứng viên); ERR-06-021 PH-07 không sẵn sàng thì `NORMALIZATION_PENDING`, tự thử lại mỗi 5 phút tối đa 24 giờ |
| 5. Đối sánh | PH-06 | FR-06-020 xác định theo CCCD hoặc MST, FR-06-021 xác suất (`pg_trgm`, Fellegi–Sunter) | Điểm, `MATCH`, `POSSIBLE_MATCH`, `NO_MATCH` | BR-06-001 khóa xác định ưu tiên; BR-06-006 không hợp nhất hai khóa xác định khác nhau; BR-06-015 thiếu thuộc tính không tự hợp nhất; BR-06-020 tự hợp nhất ≥ 0,90; BR-06-021 bộ quy tắc phải đạt precision ≥ 99,9% và recall ≥ 98% mới kích hoạt | ERR-06-112 `IDENTIFIER_CONFLICT` thành mục ưu tiên cao nhất; quá 800 ms thì `POSSIBLE_MATCH` lý do `TIMEOUT` |
| 6. Hàng đợi người | PH-06 | `API-06-047` claim, `API-06-048` decide, `API-06-049` approve, `API-06-109` reject | Mục hàng đợi, lý do ≥ 20 ký tự | BR-06-002 vùng xem xét luôn chuyển người; BR-06-008 lý do bắt buộc; BR-06-019 rủi ro cao cần DA; BR-06-023 máy không ghi đè quyết định người | ERR-06-027 mục đã có người nhận; ERR-06-030 mục lỗi thời; ERR-06-005 vi phạm bốn mắt; ERR-06-029 hợp nhất hai khóa khác nhau |
| 7. Bản ghi vàng | PH-06 | `GoldenWriter`: sống sót, lineage, `golden_operation`; `EVT-06-01` `{tenant}.mdm.golden.created.v1`, `EVT-06-02` updated, `EVT-06-03` merged, `EVT-06-04` split | `goldenId`, ảnh chụp trước thay đổi, nguồn theo thuộc tính | BR-06-005 ảnh chụp đầy đủ cùng giao dịch; BR-06-007 không xóa; BR-06-012 sự kiện không chứa giá trị thuộc tính; BR-06-025 thuộc tính thẩm quyền quốc gia không sửa tay | ERR-06-111 hủy giao dịch, thử lại 3 lần giãn dần rồi vào danh sách lỗi; ERR-06-031 bản ghi `LOCKED` |
| 8. Đo tăng dần | PH-08 | Nhận EVT-06-01…04, EVT-06-10, `EVT-07-03`, `EVT-07-05`, `EVT-07-10` (FR-08-025) | Lần đo `INCREMENTAL`, cửa sổ gom 15 phút, tối đa 100.000 khóa | BR-08-033 không thay ảnh chụp đầy đủ; BR-08-003 chiều hợp lệ chỉ đối chiếu PH-07; BR-08-004 không sửa dữ liệu ở nguồn, PH-06 | Sự kiện sai lược đồ: hộp nhận lỗi, cảnh báo PH-13 (ERR-08-118); vượt 100.000 khóa thì chờ lần `FULL` |
| 9. Lỗi về steward | PH-08 → PH-06 | `API-08-095` `:send-to-steward`, nội bộ `API-06-126` `from-dq` (scope `mdm:steward-intake`) | `goldenId`, `ruleCodes[]`, `suggestedAction`, `findingIds` | Mỗi `goldenId` một mục mở; điểm cơ sở 35 | BR-06-014 sửa tại nguồn, sửa tay ở bản ghi vàng chỉ tạm thời kèm yêu cầu sửa tại nguồn (`EVT-06-15`) |
| 10. Khai thác | PH-06 ← HTTT, PH-04 | `API-06-070` tra theo khóa, `API-06-071` resolve, `API-06-072` tìm kiếm | `goldenId`, điểm, thuộc tính đã che | BR-06-026 phải có mục đích đã chấp thuận; BR-06-010 không ghi được nhật ký thì không trả; BR-06-013 > 100 bản ghi khác nhau trong 10 phút cần phê duyệt riêng | ERR-06-037 thiếu mục đích; ERR-06-038 vượt ngưỡng truy cập hàng loạt; ERR-06-039 không ghi được nhật ký (503) |
| 11. Che dữ liệu | PH-09 | `API-09-227` `purpose:decide`, `API-09-228` `mask-plans:resolve`, `API-09-229` `messages:apply` (điểm thực thi) | Kế hoạch che theo chủ thể, mục đích, kênh | BR-09-021 `SENSITIVE` che mặc định; BR-09-027 không có kế hoạch thì chỉ trả `PUBLIC` kèm `X-Datahub-Masking: fallback`; BR-09-062 đệm quyết định ≤ 15 giây | PH-09 không sẵn sàng: chính sách chặt nhất, `fallback`; ERR-06-113 OpenBao lỗi thì trả dạng che |
| 12. Đồng bộ quốc gia | PH-14 → PH-06 | Sự kiện PH-14 vào `NationalChangeConsumer`; `API-06-081` chạy tay, `API-06-082` pause | Ứng viên kênh `NATIONAL_SYNC`, `national_discrepancy` | BR-06-003 quốc gia là chân lý thuộc tính thẩm quyền; BR-06-011 lệch > 5% thì tạm dừng; BR-06-032 không gọi thẳng CSDL quốc gia | `EVT-06-12` lệch mới, `EVT-06-13` đã tạm dừng; ERR-06-106 giữ hàng chờ; ERR-06-107 tự dừng |

## 4. Nhất quán, bù trừ và thời gian

**Kiểu phối hợp.** Choreography qua sự kiện cho các PH (PH-06 phát, PH-08 nghe), cộng đường đồng bộ có thời hạn cứng ở hai chặng: cổng chất lượng `API-08-068` (≤ 50 ms theo `timeoutMs` của bước PH-04) và resolve có che. Không có saga phân tán ghi dữ liệu xuyên PH, nên "bù trừ" thực hiện bằng thao tác nghiệp vụ nghịch đảo trong PH-06: tách (`API-06-059`), hoàn tác (`API-06-060`), khôi phục (`API-06-113`), mọi thao tác ghi lịch sử, không xóa (BR-06-007, BR-06-024).

**Outbox và inbox.**
- PH-06 ghi `outbox_event` cùng giao dịch với thay đổi bản ghi vàng; Debezium đẩy lên topic `{tenant}.mdm.golden.*`, khóa phân vùng theo `goldenId` (CC-TX-03).
- Mỗi consumer (PH-08 `inbox_event` EN-08-28, PH-06 `SourceEventConsumer`, `NationalChangeConsumer`) khử trùng theo `event_id` trong cùng giao dịch với tác động nghiệp vụ (ADR-042). Lỗi xử lý sự kiện: 5 lần, 1 giây nhân đôi, rồi vào `.dlq` (ERR-06-110) và sang luồng [L11](L11-xu-ly-ban-tin-loi.md).
- Idempotency hai tầng: `Idempotency-Key` ở `IdempotencyFilter` (Valkey 24 giờ, ERR-06-015), và chỉ mục duy nhất `(tenant, source, key, source_version)` làm sự thật ở CSDL (ADR-041).

**Điểm hỏng và bù trừ.**

| Điểm hỏng | Hậu quả | Xử lý, bù trừ |
|---|---|---|
| PH-07 ngừng khi chuẩn hóa | Không chuẩn hóa được địa chỉ | Ứng viên `NORMALIZATION_PENDING`, tự chạy lại mỗi 5 phút tối đa 24 giờ; ngắt mạch Resilience4j mở sau lỗi ≥ 50% trong 20 lượt |
| PH-09 ngừng khi đọc | Không biết mục đích, kế hoạch che | Lùi về chính sách chặt nhất (`PUBLIC`) kèm `X-Datahub-Masking: fallback`; không bao giờ trả rộng hơn |
| Không ghi được `access_log` | Không có bằng chứng truy cập | Từ chối trả dữ liệu, 503 ERR-06-039 (BR-06-010); thứ tự "ghi nhật ký rồi trả" là bất biến |
| Hợp nhất sai được phát hiện sau | Hai thực thể bị gộp | Tách `API-06-059` hoặc hoàn tác `API-06-060` trong 90 ngày (`06.undo.window-days`); thao tác mới, không xóa lịch sử; sự kiện `EVT-06-04` và `EVT-06-02` cho bên dùng đo lại |
| Chờ duyệt bốn mắt, dữ liệu đổi | Mục hàng đợi lỗi thời | Mục `CANCELLED` (ERR-06-030); bản ghi `LOCKED` không nhận thao tác khác (ERR-06-031), mở khóa khi duyệt, từ chối hoặc hết hạn |
| Job lô vượt ngưỡng an toàn | Số cặp `MATCH` > 5% số bản ghi vào | Job dừng ở `AWAITING_CONFIRMATION` (ERR-06-105), DA xác nhận `API-06-106` rồi mới `APPLYING`; `backoffLimit: 0` để không áp hai lần |
| PH-08 phát hiện lỗi bản ghi vàng | Sai dữ liệu tại nguồn | Không sửa ở PH-08 (BR-08-004); mở mục `DQ_FINDING`, steward gửi yêu cầu sửa tại nguồn (`EVT-06-15`); phiếu PH-08 chỉ `VERIFIED` khi đo kiểm chứng sạch (BR-08-014) |
| Lệch quốc gia > 5% | Có thể dữ liệu quốc gia hỏng hoặc nguồn tỉnh sai | `SyncBreaker` dừng `PAUSED`, không áp lệch của lượt; DS hoặc DA điều tra rồi `API-06-118` tiếp tục |
| Phiên bản danh mục ĐVHC đổi (EVT-07-10) | Bản ghi dùng mã cũ | PH-08 đo `INCREMENTAL`; PH-06 áp lại chuẩn hóa, mã cũ giữ ở lineage |

**Thứ tự và thời gian.** Ứng viên cùng nguồn xử lý theo `sourceVersion` tăng dần (BR-06-029). Mục tiêu p95 ≤ 2 giây tới `LINKED` cho đường xác định; `?wait=true` chờ tối đa 3 giây. Lỗi mới của PH-08 xuất hiện sau khoảng 20 phút kể từ khi bản ghi vàng đổi (cửa sổ gom 15 phút). Chấp thuận mục đích có hiệu lực tại điểm thực thi sau tối đa 15 giây (sự kiện đẩy), chậm nhất 60 giây (bundle) theo BR-09-017.

**Điểm lệch giữa tài liệu gốc cần theo dõi.**
1. D02-06 §4.4 chỉ có DFD mức 1 cho miền 3.0, không có mức 2. Các chặng cụ thể của trang này dựa vào SDD PH-06 §5, đề nghị bổ sung DFD mức 2 khi D02-06 cập nhật.
2. D02-06 §4.4 viết bản ghi vàng mã hóa bằng "khóa transit `dh-{tenant}-mdm-pii`" còn BR-09-041 gọi KEK tenant là `dh-{tenant}-pii`. Hai tên khác nhau của hai lớp khóa; đội PH-06 và PH-09 cần xác nhận khi viết SEC.

## 5. Ranh giới tenant và an toàn thông tin

- **Tenant lấy từ đâu.** Từ token (kênh REST), từ điểm cuối nguồn và tiền tố topic (kênh sự kiện). PH-06 xác định nguồn từ token, không từ thân yêu cầu; tham số tenant không tồn tại trong lệnh. Mọi bảng `ph06_mdm`, `ph08_dq`, `ph09_privacy` mang `tenant_id` với RLS (BR-09-060).
- **Cách ly.** Khóa Valkey của idempotency mang `dh:{tenant}:mdm:idem:*`. Khóa mã hóa trường và băm HMAC riêng từng tenant ở OpenBao. Dấu vân tay lỗi của PH-08 là HMAC có khóa riêng tenant (BR-08-013), so sánh liên tenant chỉ ở dạng tổng hợp, nhóm ≥ 5 tenant (BR-08-030). Đối tượng tenant khác trả `404` như không tồn tại (ERR-06-001).
- **Nhóm dữ liệu (D02-06 §2.1, §4.4).** Bản ghi nguồn và bản ghi vàng là CN1 và CN2 (số định danh được nâng lên Nhạy cảm), mã hóa trường; PH-08 chỉ lưu kết quả đã che và băm có khóa, không lưu giá trị gốc (BR-08-012); danh mục PH-07 là CK; chính sách PH-09 là NB. Dữ liệu CN2 không đệm ở PH-14 (FR-14-035).
- **Biện pháp SEC.** SEC-32 che log, trace, DLQ (BR-09-025); SEC-36 khóa ký bundle OPA trong transit không xuất được (BR-09-018); SEC-37 mỗi trường DLCN đã xác nhận thuộc một hoạt động xử lý `ACTIVE` (BR-09-008). Xuất dữ liệu chủ cần DO và DA chấp thuận, tệp mã hóa, thủy vân, hạn tải 24 giờ (BR-06-027).
- **Ghi kiểm toán.** Nhật ký truy cập dữ liệu chủ giữ 12 tháng trực tuyến và 5 năm WORM (BR-06-031) qua PH-13; thao tác thủ công (khớp, hợp nhất, tách, sửa tay, hoàn tác) bắt buộc lý do ≥ 20 ký tự; thao tác đặc quyền ở PH-09 bị từ chối nếu không ghi được kiểm toán (BR-09-057).

## 6. Kịch bản chấp nhận

```gherkin
@L09 @FR-06-010 @FR-06-020 @BR-06-028
Kịch bản: Ứng viên có CCCD hợp lệ gắn vào bản ghi vàng hiện có và PH-08 đo lại
  Điều kiện tenant "T68" có bản ghi vàng CITIZEN "G-100" mang CCCD hợp lệ
  Và HTTT "HT-HOTICH" là nguồn ACTIVE của domain CITIZEN
  Khi HT-HOTICH gọi API-06-021 với Idempotency-Key mới, cùng CCCD, sourceVersion 3
  Thì phản hồi 202 kèm candidateId và ứng viên chuyển RECEIVED rồi LINKED
  Và sự kiện EVT-06-02 xuất hiện trên topic "t68.mdm.golden.updated.v1" với goldenId "G-100"
  Và sự kiện không chứa giá trị thuộc tính, chỉ tên thuộc tính đổi và nguồn gây đổi (BR-06-012)
  Và PH-08 tạo lần đo INCREMENTAL cho đối tượng trỏ domain này trong cửa sổ 15 phút

@L09 @FR-06-016 @BR-06-029
Kịch bản: Gửi trùng và bản đến trễ không ghi đè
  Điều kiện nguồn "HT-HOTICH" đã gửi sourceKey "K1" ở sourceVersion 5
  Khi nguồn gửi lại cùng Idempotency-Key và cùng nội dung
  Thì nhận lại đúng kết quả cũ, không tạo thêm ứng viên
  Khi nguồn gửi sourceKey "K1" sourceVersion 4 với giá trị khác
  Thì giá trị của phiên bản 5 không bị ghi đè
  Khi nguồn dùng lại Idempotency-Key cũ với nội dung khác
  Thì nhận ERR-06-015

@L09 @FR-06-021 @BR-06-002 @BR-06-019
Kịch bản: Cặp vùng xem xét chuyển người và hợp nhất rủi ro cao cần bốn mắt
  Điều kiện hai ứng viên có điểm 0,82, thấp hơn ngưỡng tự hợp nhất 0,90
  Thì hệ thống tạo mục hàng đợi POSSIBLE_MATCH và không tự hợp nhất
  Khi steward "A" quyết định MATCH với lý do 25 ký tự, hợp nhất hai bản ghi vàng đều có từ 3 liên kết
  Thì thao tác PENDING_APPROVAL, hai bản ghi chuyển LOCKED, phản hồi 202 operationId
  Khi chính "A" gọi API-06-049 approve
  Thì nhận ERR-06-005
  Khi người duyệt "B" khác "A" gọi approve
  Thì thao tác APPLIED, một bản ghi MERGED, và EVT-06-03 được phát với survivorId

@L09 @FR-06-039 @BR-06-024 @BR-06-007
Kịch bản: Hợp nhất sai được hoàn tác, lịch sử không mất
  Điều kiện bản ghi vàng "G-7" đã MERGED vào "G-9" cách đây 10 ngày do nhầm
  Khi steward gọi API-06-060 undo với lý do hợp lệ
  Thì "G-7" trở lại ACTIVE, xref được chuyển về đúng bản ghi, và phát EVT-06-04
  Và golden_operation cũ vẫn còn với trạng thái UNDONE, không có bản ghi nào bị xóa
  Và PH-08 đo lại và lỗi trùng trước đó được RESOLVED chỉ khi bản ghi không còn thấy trong lần đo có phủ quy tắc (BR-08-034)
  Khi một yêu cầu hoàn tác khác đến sau 100 ngày
  Thì nhận ERR-06-034 và phải qua người duyệt

@L09 @FR-06-010 @BR-08-016
Kịch bản: Cổng chất lượng chặn ứng viên sai định dạng số định danh
  Điều kiện domain CITIZEN có quy tắc VALIDITY gate bật ở chế độ STRICT với mức CRITICAL
  Khi nguồn gửi bản ghi có CCCD sai kiểm tra
  Thì ứng viên REJECTED với reject_code DQ_GATE, reject_detail chỉ chứa mã quy tắc, không chứa giá trị CCCD
  Và không có mục hàng đợi nào được tạo
  Và EVT-08-13 được phát
  Khi PH-08 không phản hồi trong thời gian chờ và đối tượng đặt FAIL_OPEN
  Thì ứng viên đi tiếp kèm cờ degraded và PH-08 ghi nhận lượt không đo được

@L09 @FR-06-021 @FR-06-015 @BR-06-033
Kịch bản: PH-07 ngừng giữa chừng, ứng viên chờ chuẩn hóa rồi tự phục hồi
  Điều kiện PH-07 không trả lời, ngắt mạch mở sau nhiều lỗi
  Khi nguồn gửi ứng viên có địa chỉ theo mã xã cũ
  Thì ứng viên NORMALIZATION_PENDING với ERR-06-021 và nguồn vẫn nhận 202
  Khi PH-07 phục hồi và 5 phút trôi qua
  Thì ứng viên được chuẩn hóa lại với mã ĐVHC hiện hành, mã cũ ở legacyAdminUnitCode
  Và quá 24 giờ chưa chuẩn hóa được thì chuyển cảnh báo vận hành, không mất ứng viên

@L09 @FR-06-052 @BR-06-010 @BR-09-027
Kịch bản: Khai thác bị che theo mục đích và từ chối khi không ghi được nhật ký
  Điều kiện HTTT "HT-KHAC" có chấp thuận mục đích "ho-so-dat-dai" chỉ cho họ tên và địa chỉ
  Khi HT-KHAC gọi API-06-071 resolve với X-Purpose đó
  Thì kết quả chỉ gồm thuộc tính trong phạm vi chấp thuận, số định danh bị che
  Và access_log được ghi trước khi trả
  Khi PH-09 không phản hồi
  Thì kết quả chỉ gồm trường PUBLIC kèm tiêu đề X-Datahub-Masking: fallback
  Khi bảng access_log không ghi được
  Thì nhận ERR-06-039 và không có dữ liệu nào được trả

@L09 @BR-06-026 @BR-06-032 @BR-09-060 @BR-08-030
Kịch bản: Cách ly tenant trên dữ liệu chủ, chất lượng và che
  Điều kiện tenant "T68" có bản ghi vàng "G-100" và tenant "T91" có token hợp lệ cho domain CITIZEN
  Khi người dùng T91 gọi API-06-070 với goldenId "G-100"
  Thì nhận ERR-06-001 như đối tượng không tồn tại
  Khi nguồn của T91 gửi ứng viên trùng CCCD với G-100
  Thì ứng viên chỉ đối sánh trong dữ liệu T91, không gắn vào G-100, không lộ T68 có CCCD đó
  Và khóa HMAC băm CCCD của T91 khác khóa của T68 nên băm hai tenant khác nhau
  Và PH-08 của T91 không thấy lỗi, sự kiện hay điểm của T68
```

## 7. Kiểm thử hợp đồng của luồng

| Cặp (bên dùng → bên cung cấp) | Hợp đồng (tệp, mã) | Công cụ | Ai giữ |
|---|---|---|---|
| HTTT nguồn, PH-04 → PH-06 | `openapi-mdm.yaml`: `API-06-021`, `API-06-022`, `API-06-071` | Spectral, oasdiff; Pact cho cặp PH-04 → PH-06 (rủi ro cao) | Đội PH-06 giữ hợp đồng, đội PH-04 giữ pact bên dùng |
| PH-06 → PH-08 (cổng chất lượng) | `openapi-dq.yaml`: `API-08-068`, `API-08-069` | Pact và Pact Broker `can-i-deploy` | Đội PH-08 |
| PH-08 → PH-06 (nội bộ) | `API-06-126`, scope `mdm:steward-intake` | Pact | Đội PH-06 |
| PH-06 → PH-07 | `RdmLookupApi` (module cùng DU), `API-07-043` tra lô | Spring Modulith test, ArchUnit | Đội PH-06 và PH-07 |
| PH-06 → PH-09 | `PrivacyPolicyApi`: `API-09-227`, `API-09-228`, `API-09-229` (điểm thực thi) | Pact, WireMock khi PH-09 chưa sẵn sàng | Đội PH-09 |
| PH-08, PH-06 ← Kafka | `asyncapi-mdm.yaml` (EVT-06-01…15), `asyncapi-rdm.yaml` (EVT-07-03, 05, 10), `asyncapi-dq.yaml` (EVT-08-01…14) | Apicurio BACKWARD, Pact bản tin | Chủ topic phát giữ lược đồ |
| PH-06 ← PH-14 (quốc gia) | `asyncapi-national.yaml` (thay đổi dân cư, ĐKDN) | Microcks giả lập quốc gia, Testcontainers Kafka | Đội PH-14 |
| Ranh giới module | PH-06, PH-08, PH-09 không đọc bảng của nhau (SAD §7.3); PH-08 đọc bản ghi vàng qua PH-06 (BR-08-005) | ArchUnit, Spring Modulith, kiểm thử RLS với T90…T99 | Từng đội |

Tập nhãn kiểm chứng ≥ 1.000 cặp (precision ≥ 99,9%, recall ≥ 98%, BR-06-021) là cổng kích hoạt bộ quy tắc, không phải kiểm thử hợp đồng nhưng thuộc lane QA của PH-06. Cổng CI-1…9 (D04-02) và RG-1…5 (D05-01) áp dụng như mọi luồng.

## 8. Nguồn và trang liên quan

- [D02-06 §4.4](../../datahub-docs/02-yeu-cau/D02-06-dfd-phan-loai-du-lieu.md) DFD mức 1 miền 3.0, §2.3 quy tắc gán nhóm
- [D03-02-PH06 SDD](../../datahub-docs/03-thiet-ke/sdd/D03-02-PH06-sdd-du-lieu-chu.md) §2.3, §5.1, §5.3, §5.6, §5.7, §8
- [D02-03-PH06 FRS](../../datahub-docs/02-yeu-cau/frs/D02-03-PH06-frs-du-lieu-chu.md), [D02-03-PH08 FRS](../../datahub-docs/02-yeu-cau/frs/D02-03-PH08-frs-chat-luong-du-lieu.md), [D02-03-PH09 FRS](../../datahub-docs/02-yeu-cau/frs/D02-03-PH09-frs-quyen-rieng-tu.md)
- Trang bc: [PH-06](../01-mien/bc/PH06-du-lieu-chu.md), [PH-07](../01-mien/bc/PH07-danh-muc.md), [PH-08](../01-mien/bc/PH08-chat-luong-du-lieu.md), [PH-09](../01-mien/bc/PH09-quyen-rieng-tu.md)
- Luồng liên quan: [L08 Đồng bộ danh mục](L08-dong-bo-danh-muc.md), [L11 Xử lý bản tin lỗi](L11-xu-ly-ban-tin-loi.md), [L12 Yêu cầu chủ thể dữ liệu](L12-yeu-cau-chu-the-du-lieu.md), [L14 Báo cáo chỉ tiêu](L14-bao-cao-chi-tieu.md)
- [Bản đồ ngữ cảnh](../01-mien/02-ban-do-ngu-canh.md), [Nguyên tắc hợp đồng](../03-hop-dong/01-nguyen-tac.md), [Chiến lược kiểm thử](../04-kiem-thu-mien/01-chien-luoc.md)
