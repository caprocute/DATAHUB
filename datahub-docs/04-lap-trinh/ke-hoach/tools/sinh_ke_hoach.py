#!/usr/bin/env python3
"""Sinh kế hoạch phát triển theo lane D04-03 từ bộ tài liệu thiết kế.

    python3 datahub-docs/04-lap-trinh/ke-hoach/tools/sinh_ke_hoach.py          # ghi mọi đầu ra
    python3 datahub-docs/04-lap-trinh/ke-hoach/tools/sinh_ke_hoach.py --kiem   # chỉ soát và in thống kê

Nguồn đọc (không sửa): FRS 20 phân hệ và SRS (qua backlog/tools/doc_frs.py, sinh_backlog.py),
OpenAPI (x-datahub-id, x-datahub-fr), DDL và tập CSDL (bảng ↔ FR), tập màn hình (UI, CMP, PTN),
D03-05-03/04 (thành phần), D03-06-00 (mẫu màn), tập test case (TS), task nền ở task_nen.py.

Đầu ra (không sửa tay):
  * Các vùng <!-- sinh:… --> trong 04-lap-trinh/D04-03-ke-hoach-phat-trien-theo-lane.md
  * 04-lap-trinh/D04-03-01-danh-sach-task.md
  * 04-lap-trinh/ke-hoach/D04-03-task.csv, D04-03-task.xlsx

Luật sinh task và phụ thuộc ở D04-03 chương 4. Script dừng với mã lỗi 1 khi có phụ thuộc vòng,
phụ thuộc trỏ tới task không có, mã task trùng, hoặc task đứng ở phase sớm hơn phụ thuộc của nó.
"""
from __future__ import annotations

import csv
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
DOCS = HERE.parents[2]
sys.path.insert(0, str(DOCS / "02-yeu-cau" / "backlog" / "tools"))
sys.path.insert(0, str(DOCS / "build" / "tools"))
sys.path.insert(0, str(HERE))
import sinh_backlog as sb  # noqa: E402
import task_nen  # noqa: E402

MAIN = DOCS / "04-lap-trinh" / "D04-03-ke-hoach-phat-trien-theo-lane.md"
APPX = DOCS / "04-lap-trinh" / "D04-03-01-danh-sach-task.md"
OUT = DOCS / "04-lap-trinh" / "ke-hoach"

# ---------------------------------------------------------------- tham số kế hoạch
PHASES = {
    0: ("PD0", "Nền móng và khóa hợp đồng"),
    1: ("PD1", "Nhân nền tảng, định danh, tenant"),
    2: ("PD2", "MVP kết nối và tích hợp"),
    3: ("PD3", "MVP dữ liệu, sự kiện, vận hành"),
    4: ("PD4", "Đợt 2"),
    5: ("PD5", "Đợt 3"),
    6: ("PD6", "Tích hợp hệ thống, phi chức năng, ATTT, di trú"),
    7: ("PD7", "Nghiệm thu, tài liệu vận hành, bàn giao"),
    8: ("PD8", "Sau dự án"),
}
PH_PHASE = {"00": 1, "12": 1, "20": 1, "01": 2, "02": 2, "03": 2, "04": 2, "05": 2, "13": 2,
            "07": 3, "10": 3, "14": 3, "18": 3, "09": 4, "11": 4, "15": 4, "19": 4,
            "06": 5, "08": 5, "16": 5, "17": 5}
DOT_PHASE = {"Đợt 2": 4, "Đợt 3": 5, "Đợt sau": 8}
LANES = {  # mã: (tên, cổng chính)
    "SPEC": ("Đặc tả máy đọc và hợp đồng", "G1, CI-5"),
    "INF": ("Hạ tầng và DevOps", "CI-7, CI-8, RG-1"),
    "DB": ("Cơ sở dữ liệu và lớp truy cập dữ liệu", "CI-2, CI-3"),
    "SEC": ("Bảo mật và phân quyền", "CI-2, CI-7, RG-3"),
    "BE": ("Backend và API", "CI-1…CI-5"),
    "DS": ("Design system", "CI-6, CI-9"),
    "FE": ("Giao diện màn hình", "CI-4, CI-6, CI-9"),
    "INT": ("Tích hợp giữa phân hệ và hệ ngoài", "CI-3, CI-5"),
    "QA": ("Kiểm thử và đánh giá", "CI-9, RG-2, RG-3"),
    "OPS": ("Vận hành, quan sát, tài liệu vận hành", "RG-4"),
    "MIG": ("Di trú hệ cũ", "RG-5"),
}
DU = {"00": "dh-kernel", "01": "dh-connect", "02": "dh-connect", "03": "apisix, dh-connect",
      "04": "dh-integration, dh-runtime", "05": "dh-integration, dh-runtime", "06": "dh-data",
      "07": "dh-data", "08": "dh-data", "09": "dh-data", "10": "dh-integration, dh-runtime",
      "11": "dh-platform", "12": "keycloak, opa, dh-platform", "13": "dh-platform",
      "14": "dh-runtime, dh-integration", "15": "dh-portal, dh-connect", "16": "dh-platform",
      "17": "dh-assist", "18": "dh-platform", "19": "dh-payment", "20": "dh-platform"}
DU_SKELETON = {"dh-connect": "TK-BE-00-121", "dh-integration": "TK-BE-00-122", "dh-runtime": "TK-BE-00-123",
               "dh-data": "TK-BE-00-124", "dh-platform": "TK-BE-00-125", "dh-portal": "TK-BE-00-126",
               "dh-payment": "TK-BE-00-126", "dh-assist": "TK-BE-00-126", "keycloak": "TK-SEC-00-101",
               "opa": "TK-SEC-00-102", "apisix": "TK-SEC-00-104"}
EXT = [  # (regex trong khối đặc tả FR, task giả lập)
    (re.compile(r"NDXP|NDOP|Agent Node|CSDL quốc gia|Nền tảng chia sẻ", re.I), "TK-INT-00-101"),
    (re.compile(r"VNeID", re.I), "TK-INT-00-102"),
    (re.compile(r"PayGov|ngân hàng", re.I), "TK-INT-00-103"),
    (re.compile(r"SMTP|SMS|thư điện tử", re.I), "TK-INT-00-104"),
    (re.compile(r"mô hình ngôn ngữ|LLM", re.I), "TK-INT-00-105"),
    (re.compile(r"SOAP|SFTP|FTPS", re.I), "TK-INT-00-106"),
    (re.compile(r"Debezium|CDC", re.I), "TK-INT-00-107"),
]
LEGACY = {  # PH có dữ liệu hệ cũ cần di trú: nhóm LGC
    "01": "APIM (Application, Subscription)", "02": "APIM (API, Plan)", "03": "APIM gateway (plan, khóa, hạn mức)",
    "04": "Bus (agent, route, endpoint) và Productivity Tooling", "05": "Bus endpoint và kết nối",
    "07": "Danh mục dùng chung Aita", "10": "Hub Pulsar (project, topic, subscription)",
    "12": "Tài khoản và vai trò hệ cũ", "19": "PayGov (provider, service, partner, giao dịch)",
}
FE_SPLIT_LINES = 220      # màn dài hơn thì tách theo mục con, mỗi phần ≤ ngưỡng này
DB_CHUNK = 5              # số bảng tối đa của một task CSDL
INT_CHUNK = 6             # số FR bên tiêu dùng tối đa của một task tích hợp
DONE = {  # tình trạng đã biết ngày 29/11/2026; task khác là "Chưa làm"
    "TK-BE-07-010": "Đã xong: lát cắt F-07-010 (PR #39, #43, G6 đã duyệt)",
    "TK-SPEC-07-001": "Một phần: datahub/spec/PH07 đã có cho F-07-010",
    "TK-SPEC-00-101": "Một phần: công cụ chạy được cho PH-07",
    "TK-SPEC-00-103": "Một phần: quy trình đã thử ở lát cắt PH-07",
    "TK-INF-00-101": "Một phần: datahub/ có dh-data và web",
    "TK-DS-00-101": "Một phần: theme antd từ token trong @datahub/ui",
}

# ---------------------------------------------------------------- tiện ích
def codes(text: str, fam: str, width: int) -> list[str]:
    """Mở rộng 'API-10-035, 036, 040…042' thành danh sách mã đầy đủ."""
    out = []
    pat = re.compile(rf"{fam}-(\d{{2}})-(\d{{{width}}})(?!\d)((?:\s*(?:,|…|–|\.\.\.|và)\s*\d{{{width}}}(?![\d-]))*)")
    for m in pat.finditer(text or ""):
        ph, first, tail = m.group(1), m.group(2), m.group(3)
        out.append(f"{fam}-{ph}-{first}")
        prev = int(first)
        for sep, num in re.findall(rf"(,|…|–|\.\.\.|và)\s*(\d{{{width}}})", tail):
            n = int(num)
            if sep in ("…", "–", "...") and n > prev:
                out += [f"{fam}-{ph}-{i:0{width}d}" for i in range(prev + 1, n + 1)]
            else:
                out.append(f"{fam}-{ph}-{n:0{width}d}")
            prev = n
    return list(dict.fromkeys(out))


def all_refs(text: str) -> dict[str, list[str]]:
    return {"FR": codes(text, "FR", 3), "API": codes(text, "API", 3), "EVT": codes(text, "EVT", 2),
            "UI": codes(text, "UI", 2), "ERR": codes(text, "ERR", 3), "TC": codes(text, "TC", 3)}


def ph_of(code: str) -> str:
    return code.split("-")[-2] if code.count("-") >= 2 else ""


def short(code: str) -> str:
    return code


# ---------------------------------------------------------------- nạp nguồn
def load_defined():
    """Mã đã được định nghĩa ở tài liệu gốc (dùng chỉ số của kiem_tra_ma.py)."""
    import kiem_tra_ma as km
    idx = km.Index()
    defined = set()
    for code in list(idx.refs):
        fam, homes = idx.home_files(code)
        if fam and any(code in idx.defs[h] for h in homes):
            defined.add(code)
    for h, s in idx.defs.items():
        for c in s:
            fam, homes = idx.home_files(c)
            if fam and h in homes:
                defined.add(c)
    return defined


def load_openapi():
    """FR -> [(API, operationId, METHOD path)], API -> [FR]."""
    fr_api, api_fr, api_op = defaultdict(list), defaultdict(set), {}
    for f in sorted((DOCS / "03-thiet-ke" / "api").glob("ph*/openapi*.yaml")):
        try:
            doc = yaml.safe_load(f.read_text(encoding="utf-8"))
        except yaml.YAMLError as e:  # nguồn lỗi: bỏ tệp, báo
            print(f"cảnh báo: không đọc được {f.name}: {e}", file=sys.stderr)
            continue
        for path, item in (doc.get("paths") or {}).items():
            if not isinstance(item, dict):
                continue
            for method, op in item.items():
                if method not in ("get", "post", "put", "patch", "delete") or not isinstance(op, dict):
                    continue
                api = op.get("x-datahub-id")
                frs = op.get("x-datahub-fr") or []
                if isinstance(frs, str):
                    frs = re.findall(r"FR-\d{2}-\d{3}", frs)
                if not api:
                    continue
                api_op[api] = (op.get("operationId", ""), f"{method.upper()} {path}")
                for fr in frs:
                    fr_api[fr].append(api)
                    api_fr[api].add(fr)
    return fr_api, api_fr, api_op


def load_ddl():
    """PH -> danh sách khối bảng [(tệp, [bảng]), …] và FK bảng -> {bảng}."""
    out, fks = {}, {}
    for d in sorted((DOCS / "03-thiet-ke" / "csdl").glob("ph*/ddl")):
        ph = d.parent.name[2:]
        blocks, cur_file = [], None
        for f in sorted(d.glob("*.sql")):
            if "_all" in f.name or "migrate" in f.name:
                continue
            marker = f.name
            for line in f.read_text(encoding="utf-8").splitlines():
                m = re.match(r"--\s*@file\s+(\S+)", line)
                if m:
                    marker = m.group(1)
                m = re.match(r"(?i)\s*create\s+(?:unlogged\s+)?table\s+(?:if\s+not\s+exists\s+)?(?:\"?\w+\"?\.)?\"?(\w+)\"?", line)
                if m:
                    t = m.group(1)
                    if marker != cur_file or not blocks or len(blocks[-1][1]) >= DB_CHUNK:
                        blocks.append([marker, []])
                        cur_file = marker
                    if t not in blocks[-1][1]:
                        blocks[-1][1].append(t)
                    cur_t = t
                for r in re.findall(r"(?i)references\s+(?:\w+\.)?(\w+)", line):
                    if blocks and blocks[-1][1]:
                        fks.setdefault((ph, blocks[-1][1][-1]), set()).add(r)
        # gộp khối quá nhỏ (≤ 1 bảng) vào khối trước nếu cùng tệp nguồn gốc không bắt buộc
        merged = []
        for b in blocks:
            if merged and len(b[1]) <= 1 and len(merged[-1][1]) < DB_CHUNK:
                merged[-1][1] += b[1]
            else:
                merged.append(b)
        out[ph] = merged
    return out, fks


def load_table_fr():
    """(PH, bảng) -> {FR} theo mục đặc tả bảng của D03-03."""
    res = defaultdict(set)
    for f in sorted((DOCS / "03-thiet-ke" / "csdl").glob("D03-03-PH*.md")):
        ph = f.name[9:11]
        cur = None
        for line in f.read_text(encoding="utf-8").splitlines():
            if line.startswith("#"):
                m = re.search(r"`(?:\w+\.)?([a-z][a-z0-9_]+)`", line)
                cur = m.group(1) if m else None
                continue
            if cur and (line.startswith("**FR phục vụ.**") or line.startswith("**Mục đích.**")):
                for fr in codes(line, "FR", 3):
                    if ph_of(fr) == ph:
                        res[(ph, cur)].add(fr)
    return res


def sections(lines, pred, level_of):
    """Tách tệp thành các mục bắt đầu tại dòng thỏa pred; mục kết thúc ở tiêu đề cùng hoặc cao hơn cấp."""
    heads = [(i, level_of(l)) for i, l in enumerate(lines) if pred(l)]
    out = []
    for k, (i, lv) in enumerate(heads):
        j = len(lines)
        for x in range(i + 1, len(lines)):
            m = re.match(r"^(#+)\s", lines[x])
            if m and len(m.group(1)) <= lv:
                j = x
                break
        out.append((i, j))
    return out


def hlevel(line):
    m = re.match(r"^(#+)\s", line)
    return len(m.group(1)) if m else 9


def load_ui():
    """PH -> [{ui, ten, dong, phan:[(tên mục con, số dòng)], cmp:set, ptn:set, fr:set}]."""
    res = {}
    for f in sorted((DOCS / "03-thiet-ke" / "uiux").glob("D03-06-PH*.md")):
        ph = f.name[9:11]
        lines = f.read_text(encoding="utf-8").splitlines()
        pred = lambda l: bool(re.match(rf"^#{{2,3}}\s+(?:[\d.]+\s+)?(?:Đặc tả\s+)?UI-{ph}-\d{{2}}\b", l))
        seen, items = set(), []
        for i, j in sections(lines, pred, hlevel):
            m = re.match(rf"^#{{2,3}}\s+(?:[\d.]+\s+)?(?:Đặc tả\s+)?(UI-{ph}-\d{{2}})\s*[·:–-]?\s*(.*)$", lines[i])
            ui, ten = m.group(1), m.group(2).strip().strip("`")
            if ui in seen:
                continue
            seen.add(ui)
            body = "\n".join(lines[i:j])
            lv = hlevel(lines[i])
            subs = [(k, re.sub(r"^#+\s+[\d.]*\s*", "", lines[k]).strip()) for k in range(i + 1, j)
                    if hlevel(lines[k]) == lv + 1]
            parts = []
            if j - i > FE_SPLIT_LINES and subs:
                bounds = [k for k, _ in subs] + [j]
                cur, cur_len, cur_names = None, 0, []
                start = i
                for idx, (k, name) in enumerate(subs):
                    seg = bounds[idx + 1] - k
                    if cur_len and cur_len + seg > FE_SPLIT_LINES:
                        parts.append((cur_names, cur_len))
                        cur_len, cur_names = 0, []
                    cur_len += seg
                    cur_names.append(name)
                parts.append((cur_names, cur_len + (subs[0][0] - i)))
            items.append({"ui": ui, "ten": ten, "dong": j - i, "phan": parts,
                          "cmp": set(re.findall(r"CMP-(?!LAW)[A-Z][A-Za-z0-9]+", body)),
                          "ptn": set(re.findall(r"PTN-\d{2}", body)),
                          "fr": {c for c in codes(body, "FR", 3) if ph_of(c) == ph}})
        res[ph] = items
    return res


def load_cmp():
    """[(CMP, nhóm 'A' nguyên tử | 'C' phức hợp, tên mục, {CMP tham chiếu})] theo thứ tự tài liệu."""
    out = []
    for kind, name in (("A", "D03-05-03-thanh-phan-nguyen-tu.md"), ("C", "D03-05-04-thanh-phan-phuc-hop.md")):
        lines = (DOCS / "03-thiet-ke" / "uiux" / name).read_text(encoding="utf-8").splitlines()
        pred = lambda l: bool(re.match(r"^###\s+[\d.]+\s+CMP-[A-Z]", l))
        for i, j in sections(lines, pred, hlevel):
            c = re.search(r"(CMP-[A-Z][A-Za-z0-9]+)", lines[i]).group(1)
            body = "\n".join(lines[i + 1:j])
            out.append((c, kind, re.sub(r"^#+\s+[\d.]+\s*", "", lines[i]),
                        set(re.findall(r"CMP-(?!LAW)[A-Z][A-Za-z0-9]+", body)) - {c}))
    return out


def load_ptn():
    lines = (DOCS / "03-thiet-ke" / "uiux" / "D03-06-00-ia-layout-mau-man-hinh.md").read_text(encoding="utf-8").splitlines()
    out = []
    pred = lambda l: bool(re.match(r"^###\s+[\d.]+\s+PTN-\d{2}", l))
    for i, j in sections(lines, pred, hlevel):
        m = re.search(r"(PTN-\d{2})\s*·\s*(.*)$", lines[i])
        out.append((m.group(1), m.group(2).strip(), set(re.findall(r"CMP-(?!LAW)[A-Z][A-Za-z0-9]+", "\n".join(lines[i:j])))))
    return out


def load_ts():
    res = {}
    for f in sorted((DOCS / "05-kiem-thu" / "test-case").glob("D05-02-PH*.md")):
        ph = f.name[9:11]
        lines = f.read_text(encoding="utf-8").splitlines()
        pred = lambda l: bool(re.match(rf"^###\s+(?:[\d.]+\s+)?TS-{ph}-\d{{2}}\b", l))
        items, seen = [], set()
        for i, j in sections(lines, pred, hlevel):
            m = re.search(rf"(TS-{ph}-\d{{2}})\s*·?\s*(.*)$", lines[i])
            ts = m.group(1)
            if ts in seen:
                continue
            seen.add(ts)
            body = "\n".join(lines[i:j])
            tcs = re.findall(rf"TC-{ph}-\d{{3}}", body)
            items.append({"ts": ts, "ten": m.group(2).strip(), "fr": {c for c in codes(body, "FR", 3) if ph_of(c) == ph},
                          "ui": {c for c in codes(body, "UI", 2) if ph_of(c) == ph},
                          "tc": sorted(set(tcs))})
        res[ph] = items
    return res


# ---------------------------------------------------------------- dựng task
class Plan:
    def __init__(self):
        self.tasks: dict[str, dict] = {}
        self.order: list[str] = []
        self.skipped_cycle: list[tuple[str, str]] = []

    def add(self, ma, phase, lane, ph, ten, dau_ra, dan_chieu, deps, co="M", du="", **extra):
        if ma in self.tasks:
            raise SystemExit(f"LỖI: mã task trùng {ma}")
        self.tasks[ma] = {"ma": ma, "phase": phase, "lane": lane, "ph": ph, "ten": ten, "dau_ra": dau_ra,
                          "dan_chieu": dan_chieu, "deps": list(dict.fromkeys(d for d in deps if d and d != ma)),
                          "co": co, "du": du, **extra}
        self.order.append(ma)
        return self.tasks[ma]

    def reach(self, src, dst, cache=None):
        """dst có tới được từ src theo cạnh phụ thuộc không."""
        stack, seen = [src], set()
        while stack:
            x = stack.pop()
            if x == dst:
                return True
            if x in seen or x not in self.tasks:
                continue
            seen.add(x)
            stack += self.tasks[x]["deps"]
        return False


def build():
    defined = load_defined()
    data, stories = sb.load()
    fr_api, api_fr, api_op = load_openapi()
    ddl, fks = load_ddl()
    table_fr = load_table_fr()
    uis = load_ui()
    cmps = load_cmp()
    ptns = load_ptn()
    tss = load_ts()
    story_of = {s["fr"]: s for s in stories}
    for items in tss.values():  # chỉ giữ mã có thật (mở rộng dạng rút gọn có thể sinh số lạ)
        for it in items:
            it["fr"] = {x for x in it["fr"] if x in story_of}
            it["ui"] = {x for x in it["ui"] if x in defined}
    for items in uis.values():
        for it in items:
            it["fr"] = {x for x in it["fr"] if x in story_of}
    for k in list(table_fr):
        table_fr[k] = {x for x in table_fr[k] if x in story_of}
    evt_prod = {}
    for s in stories:
        for e in codes(s["f"].get("Sự kiện phát ra", ""), "EVT", 2):
            if ph_of(e) == s["ph"]:
                evt_prod.setdefault(e, s["fr"])

    P = Plan()
    for x in task_nen.T:
        lane, ph = x["ma"].split("-")[1], "00"
        P.add(x["ma"], x["phase"], lane, ph, x["ten"], x["dau_ra"], x["dan_chieu"], x["deps"], x["co"], x["du"])

    # ---- DS: thành phần và mẫu màn
    cmp_task = {}
    na = nc = 0
    for c, kind, title, _ in cmps:
        if kind == "A":
            na += 1
            cmp_task[c] = f"TK-DS-00-{200 + na}"
        else:
            nc += 1
            cmp_task[c] = f"TK-DS-00-{300 + nc}"
    pos = {c: k for k, (c, _, _, _) in enumerate(cmps)}
    for c, kind, title, refs in cmps:
        deps = ["TK-DS-00-102", "TK-DS-00-103", "TK-DS-00-104"]
        for r in sorted(refs):
            if r in cmp_task and (cmps[pos[r]][1] == "A" and kind == "C" or pos[r] < pos[c]):
                deps.append(cmp_task[r])
        src = "D03-05-03" if kind == "A" else "D03-05-04"
        P.add(cmp_task[c], 1, "DS", "00", f"Thành phần {c}",
              f"{c} trong @datahub/ui đúng API, biến thể, tám trạng thái, token; story, test, axe 0 lỗi",
              f"{src} mục {title.split(' ')[0] if title else ''} {c}".strip(), deps,
              "M" if kind == "C" else "S", "@datahub/ui", refs_cmp=[c])
    ptn_task = {}
    for k, (p, title, refs) in enumerate(ptns, 1):
        ptn_task[p] = f"TK-DS-00-{400 + k}"
        deps = ["TK-FE-00-101"] + [cmp_task[r] for r in sorted(refs) if r in cmp_task]
        P.add(ptn_task[p], 1, "DS", "00", f"Mẫu màn {p} {title}",
              f"Khung trang dùng lại cho {p}: bố cục, trạng thái chuẩn (đang tải, rỗng, lỗi, không quyền), hành vi URL, khóa chiều cao; trang mẫu trong Storybook",
              f"D03-06-00 §4 {p}", deps, "M", "@datahub/ui")

    # ---- task sinh theo FR-00 (nhân dùng chung)
    kernel_be = ["TK-BE-00-106", "TK-BE-00-104", "TK-BE-00-107", "TK-BE-00-108", "TK-BE-00-109", "TK-BE-00-110"]
    for s in stories:
        if s["ph"] != "00":
            continue
        f = s["f"]
        num = s["fr"][-3:]
        mh = f.get("Màn hình, API", "")
        ext = [t for r, t in EXT if r.search(" ".join(f.values()))]
        P.add(f"TK-BE-00-{num}", 1, "BE", "00", f"{s['fr']} {s['title']} (phía máy chủ, thư viện nhân)",
              "Hành vi FR-00 hiện thực một lần trong dh-kernel-* để mọi DU dùng lại; test theo Gherkin của story; không phân hệ nào tự làm lại",
              f"{s['fr']}; {s['us']}; {s['epic']}", kernel_be + ext, "S" if s["pts"] <= 2 else "M" if s["pts"] <= 3 else "L",
              "dh-kernel", fr=[s["fr"]], us=[s["us"]], wave=s["wave"], prio=s["prio"])
        if re.search(r"PTN-|CMP-|màn|giao diện|hộp thoại|UI-|trang", mh, re.I):
            deps = ["TK-FE-00-103", "TK-FE-00-104", f"TK-BE-00-{num}"]
            deps += [ptn_task[p] for p in re.findall(r"PTN-\d{2}", mh) if p in ptn_task]
            deps += [cmp_task[c] for c in re.findall(r"CMP-[A-Z][A-Za-z0-9]+", mh) if c in cmp_task]
            P.add(f"TK-FE-00-{num}", 1, "FE", "00", f"{s['fr']} {s['title']} (phía giao diện)",
                  "Hành vi dùng chung trong khung dh-console hoặc @datahub/ui, không lặp ở màn phân hệ; test Vitest và E2E mẫu",
                  f"{s['fr']}; {s['us']}; {mh[:160]}", deps, "S" if s["pts"] <= 2 else "M", "dh-console",
                  fr=[s["fr"]], us=[s["us"]], wave=s["wave"], prio=s["prio"])
    fr00_be = [f"TK-BE-00-{s['fr'][-3:]}" for s in stories if s["ph"] == "00"]
    fr00_fe = [m for m in P.order if m.startswith("TK-FE-00-0")]

    # ---- theo phân hệ
    pair_refs = defaultdict(lambda: defaultdict(set))  # (ph tiêu dùng, ph cung cấp) -> FR tiêu dùng -> {mã tham chiếu}
    FRP = {s["fr"]: max(PH_PHASE[s["ph"]], DOT_PHASE.get(s["dot"], 0)) for s in stories}
    P.lech_dot = []  # (FR, FR tiền điều kiện ở đợt sau): cạnh bị bỏ, ghi vào câu hỏi mở
    P.FRP = FRP
    for ph in sorted(PH_PHASE):
        if ph == "00":
            continue
        base = PH_PHASE[ph]
        prep = 0 if base <= 2 else base - 1
        du = DU[ph]
        sk = [DU_SKELETON[d.strip()] for d in du.split(",") if d.strip() in DU_SKELETON]
        name = data[ph]["name"]
        ph_title = sb.ph_title(name) if name else f"PH-{ph}"
        pslug = f"PH{ph}"
        frs_of_ph = [s for s in stories if s["ph"] == ph]
        # SPEC
        P.add(f"TK-SPEC-{ph}-001", 0, "SPEC", ph, f"Gói đặc tả PH-{ph}: goi.yaml, tóm tắt, AGENTS.md phân hệ",
              f"datahub/spec/{pslug}/ có goi.yaml trỏ đúng nguồn, tom-tat.md ≤ 300 dòng, AGENTS.md ≤ 150 dòng; G1 đọc được",
              f"K-GOI-DAC-TA; D02-03-{pslug}; D03-02-{pslug}", ["TK-SPEC-00-101", "TK-SPEC-00-104"], "S", du)
        P.add(f"TK-SPEC-{ph}-002", 0, "SPEC", ph, f"Khóa hợp đồng PH-{ph}: OpenAPI và AsyncAPI sạch lint",
              "Spectral 0 lỗi, $ref tới contracts/common, x-datahub-id/fr/permission đủ mọi operation, ví dụ cho mọi phản hồi; oasdiff lấy làm mốc; sửa vào nguồn datahub-docs (không vá riêng)",
              f"D03-04-{pslug}; 03-thiet-ke/api/ph{ph}/", [f"TK-SPEC-{ph}-001", "TK-SPEC-00-105", "TK-SPEC-00-102"], "M", du)
        P.add(f"TK-SPEC-{ph}-003", prep, "SPEC", ph, f"DDL PH-{ph} chạy được và changelog Liquibase",
              "DDL áp sạch trên postgres:18, test cách ly tenant xanh, changelog sinh từ dấu @changeset; ghi lệch vào san-sang",
              f"D03-03-{pslug}; 03-thiet-ke/csdl/ph{ph}/", [f"TK-SPEC-{ph}-001", "TK-SPEC-00-102"], "S", du)
        P.add(f"TK-SPEC-{ph}-004", prep, "SPEC", ph, f"features.json và Gherkin chạy được PH-{ph}",
              f"Mỗi FR một mục features.json (api, bảng, ui, lỗi, tc, cỡ); Gherkin us-{ph}.feature và TC thành kịch bản chạy được, passes = false",
              f"D02-05 backlog/gherkin/us-{ph}.feature; D05-02-{pslug}", [f"TK-SPEC-{ph}-002", f"TK-SPEC-{ph}-003"], "M", du)
        P.add(f"TK-SPEC-{ph}-005", prep, "SPEC", ph, f"Quyết định sẵn sàng PH-{ph} (san-sang.md)",
              f"Mọi câu hỏi mở Q{ph}-nn chặn viết mã được chốt thành SS-{ph}-nn (giả định có cơ sở nếu thiếu dữ liệu); không còn mục mơ hồ trong lát cắt",
              f"Câu hỏi mở các tập {pslug}; datahub/spec/PH07/san-sang.md (mẫu)", [f"TK-SPEC-{ph}-004"], "S", du)
        # SEC chính sách
        P.add(f"TK-SEC-{ph}-001", base, "SEC", ph, f"Chính sách quyền PH-{ph}: vai trò Keycloak, Rego PERM-{ph}-*",
              f"Vai trò và quyền PERM-{ph}-* theo D02-08 nạp vào Keycloak và bundle OPA; opa test phủ mọi quyền; test thiếu quyền sinh cho mọi operation",
              f"D02-08 (PH-{ph}); D03-07", ["TK-SEC-00-105", f"TK-SPEC-{ph}-002"], "S", du)
        # BE khung module
        P.add(f"TK-BE-{ph}-000", base, "BE", ph, f"Khung mô-đun PH-{ph} trong {du}",
              f"Mô-đun Modulith {ph_title} (api, events, internal), ErrorAdvice mã ERR-{ph}, cấu hình tham số {ph}.*, ArchUnit ranh giới; build xanh",
              f"D03-02-{pslug}; D04-01 §3.2", sk + [f"TK-SPEC-{ph}-005"] + fr00_be, "S", du)
        # DB
        blocks = ddl.get(ph, [])
        P.add(f"TK-DB-{ph}-001", base, "DB", ph, f"Khung schema PH-{ph}: vai, schema, hàm dùng chung, RLS phiên",
              f"Changeset bootstrap (vai ph{ph}_owner, ph{ph}_app, ph{ph}_ro…), schema, hàm trigger, set_config phiên; chạy trong Testcontainers",
              f"D03-03-{pslug} chương 1, 4", [f"TK-SPEC-{ph}-003", "TK-BE-00-103", f"TK-BE-{ph}-000"], "S", du)
        tbl_task = {}
        for k, (src, tbls) in enumerate(blocks, 2):
            ma = f"TK-DB-{ph}-{k:03d}"
            for t in tbls:
                tbl_task[t] = ma
            frs = sorted(set().union(*[table_fr.get((ph, t), set()) for t in tbls]))
            deps = [f"TK-DB-{ph}-001"]
            for t in tbls:
                for r in fks.get((ph, t), ()):
                    if r in tbl_task and tbl_task[r] != ma:
                        deps.append(tbl_task[r])
            P.add(ma, base, "DB", ph, f"Bảng {', '.join(tbls)}",
                  "Changeset Liquibase lấy nguyên từ DDL; entity JPA, repository, ánh xạ kiểu chuẩn; test RLS (đọc, ghi chéo tenant bị chặn) và ràng buộc",
                  f"D03-03-{pslug} (bảng {', '.join(tbls[:3])}{'…' if len(tbls) > 3 else ''}); tệp {src}" + (f"; phục vụ {frs[0]}{'…' if len(frs) > 1 else ''}" if frs else ""),
                  deps, "M" if len(tbls) > 3 else "S", du, tables=tbls, fr=frs)
        db_all = [f"TK-DB-{ph}-{k:03d}" for k in range(1, len(blocks) + 2)]
        P.add(f"TK-DB-{ph}-090", base, "DB", ph, f"Dữ liệu khởi tạo, quyền vai CSDL, kiểm cách ly toàn schema PH-{ph}",
              "Seed, GRANT theo vai, bài kiểm cách ly của tập CSDL chạy xanh trong CI-3",
              f"D03-03-{pslug} chương 4, 5; 03-thiet-ke/csdl/ph{ph}/test", db_all, "S", du)
        fr_db = defaultdict(set)
        for (p, t), frs in table_fr.items():
            if p == ph and t in tbl_task:
                for fr in frs:
                    fr_db[fr].add(tbl_task[t])
        # BE theo FR
        for s in frs_of_ph:
            f = s["f"]
            num = s["fr"][-3:]
            phase = DOT_PHASE.get(s["dot"], 0)
            phase = max(base, phase)
            body = " ".join(f.values())
            refs = all_refs(body)
            mh_refs = all_refs(f.get("Màn hình, API", ""))
            apis = list(dict.fromkeys(fr_api.get(s["fr"], []) + [a for a in mh_refs["API"] if ph_of(a) == ph]))
            apis = [a for a in apis if a in defined]
            ui = [u for u in mh_refs["UI"] if ph_of(u) == ph and u in defined]
            errs = [e for e in refs["ERR"] if ph_of(e) == ph and e in defined]
            evts = [e for e in codes(f.get("Sự kiện phát ra", ""), "EVT", 2) if e in defined]
            deps = [f"TK-BE-{ph}-000", f"TK-SEC-{ph}-001"]
            deps += sorted(fr_db.get(s["fr"], {f"TK-DB-{ph}-001"}))
            same = [c for c in codes(f.get("Tiền điều kiện", "") + " " + f.get("Kích hoạt", ""), "FR", 3)
                    if ph_of(c) == ph and c != s["fr"] and c in story_of]
            for c in [c for c in same if FRP[c] > FRP[s["fr"]]]:
                P.lech_dot.append((s["fr"], c))
            same = [c for c in same if FRP[c] <= FRP[s["fr"]]]
            deps += [f"TK-BE-{ph}-{c[-3:]}" for c in same]  # lọc vòng sau
            cross = set()
            for fam in ("API", "EVT", "FR", "UI"):
                for c in refs[fam]:
                    q = ph_of(c)
                    if q not in (ph, "00") and q in PH_PHASE and c in defined:
                        cross.add(q)
                        pair_refs[(ph, q)][s["fr"]].add(c)
            deps += [f"TK-SPEC-{q}-002" for q in sorted(cross)]
            deps += [t for r, t in EXT if r.search(body)]
            if ph in ("04", "05", "14", "10") and re.search(r"runtime|route|Camel|luồng chạy|dh-runtime", body, re.I):
                deps.append("TK-BE-00-111")
            dc = "; ".join(x for x in [s["fr"], s["us"], s["epic"], ", ".join(apis[:8]) + ("…" if len(apis) > 8 else ""),
                                       ", ".join(evts)] if x)
            out = (f"API và nghiệp vụ đúng lát cắt hợp đồng; test trước theo Gherkin {s['us']} và TC; test rò rỉ tenant và thiếu quyền mọi API; "
                   f"kiểm toán, sự kiện, mã lỗi đúng FRS")
            extra = dict(fr=[s["fr"]], us=[s["us"]], api=apis, ui=ui, err=errs, evt=evts, wave=s["wave"],
                         prio=s["prio"], pts=s["pts"], epic=s["epic"])
            if s["pts"] >= 8:
                P.add(f"TK-BE-{ph}-{num}", phase, "BE", ph, f"{s['fr']} {s['title']} · phần 1 luồng chính",
                      "Luồng xử lý chính, đầu vào, đầu ra, kiểm tra quyền và tenant; " + out, dc, deps, "L", du, **extra)
                P.add(f"TK-BE-{ph}-{num}-2", phase, "BE", ph, f"{s['fr']} {s['title']} · phần 2 nhánh và ngoại lệ",
                      "Luồng thay thế, luồng ngoại lệ, sự kiện phát ra, kiểm toán, quy tắc nghiệp vụ còn lại; " + out, dc,
                      [f"TK-BE-{ph}-{num}"], "M", du, **extra)
            else:
                P.add(f"TK-BE-{ph}-{num}", phase, "BE", ph, s["fr"] + " " + s["title"], out, dc, deps,
                      "S" if s["pts"] <= 2 else "M" if s["pts"] <= 3 else "L", du, **extra)
        # FE
        fe_shell = "TK-FE-00-105" if ph == "15" else "TK-FE-00-101"
        app = "dh-portal" if ph == "15" else "dh-console"
        P.add(f"TK-FE-{ph}-00", base, "FE", ph, f"Khung tính năng PH-{ph} trên {app}",
              f"Route và menu PH-{ph} theo D03-06-00 §2.3, api-client và MSW handler sinh từ hợp đồng, không gian tên i18n, cờ quyền",
              f"D03-06-{pslug} (danh sách màn); D03-06-00 §2.3", [fe_shell, "TK-FE-00-103", "TK-FE-00-104", f"TK-SPEC-{ph}-002"] + fr00_fe, "S", app)
        ui_fr = defaultdict(set)
        for s in frs_of_ph:
            for u in all_refs(s["f"].get("Màn hình, API", ""))["UI"]:
                ui_fr[u].add(s["fr"])
        ui_task = defaultdict(list)
        for it in uis.get(ph, []):
            u = it["ui"]
            frs = sorted(ui_fr.get(u, set()) | it["fr"])
            phases = [max(base, DOT_PHASE.get(story_of[x]["dot"], 0)) for x in ui_fr.get(u, set()) if x in story_of]
            phase = min(phases) if phases else base
            deps = [f"TK-FE-{ph}-00", f"TK-SPEC-{ph}-005"]
            deps += [ptn_task[p] for p in sorted(it["ptn"]) if p in ptn_task]
            deps += [cmp_task[c] for c in sorted(it["cmp"]) if c in cmp_task]
            num = u[-2:]
            dc = f"{u}; " + ", ".join(frs[:10]) + ("…" if len(frs) > 10 else "")
            out = (f"Màn {u} đúng đặc tả D03-06-{pslug}: bố cục, trường, trạng thái, thông báo theo mã lỗi, quyền; gọi API qua client sinh, chạy với MSW; "
                   f"Vitest, axe 0 lỗi, khớp hi-fi")
            ui_api = sorted({a for x in ui_fr.get(u, ()) for a in fr_api.get(x, []) if a in defined and ph_of(a) == ph})
            extra = dict(ui=[u], fr=frs, api=ui_api, refs_cmp=sorted(it["cmp"]), ptn=sorted(it["ptn"]))
            if it["phan"]:
                prev = None
                for k, (names, n) in enumerate(it["phan"], 1):
                    ma = f"TK-FE-{ph}-{num}" if k == 1 else f"TK-FE-{ph}-{num}-{k}"
                    nm = "; ".join(x[:60] for x in names[:4]) + ("…" if len(names) > 4 else "")
                    P.add(ma, phase, "FE", ph, f"{u} {it['ten']} · phần {k}/{len(it['phan'])}: {nm}",
                          out if k == 1 else f"Phần {k} của màn {u} theo các mục: {nm}; giữ nguyên khung phần 1",
                          dc + f"; D03-06-{pslug} mục {u}", deps if k == 1 else [prev], "M" if n < 300 else "L", app, **extra)
                    ui_task[u].append(ma)
                    prev = ma
            else:
                ma = f"TK-FE-{ph}-{num}"
                P.add(ma, phase, "FE", ph, f"{u} {it['ten']}", out, dc, deps,
                      "S" if it["dong"] < 120 else "M" if it["dong"] < 260 else "L", app, **extra)
                ui_task[u].append(ma)
        # QA theo TS
        be_of = {s["fr"]: [m for m in (f"TK-BE-{ph}-{s['fr'][-3:]}-2", f"TK-BE-{ph}-{s['fr'][-3:]}") if m in P.tasks][0]
                 for s in frs_of_ph}
        fr_phase = {s["fr"]: max(base, DOT_PHASE.get(s["dot"], 0)) for s in frs_of_ph}
        fe_phase = {m: P.tasks[m]["phase"] for m in P.order if m.startswith(f"TK-FE-{ph}-")}
        qa_by_phase = defaultdict(list)
        for it in tss.get(ph, []):
            groups = defaultdict(set)
            for x in it["fr"]:
                groups[fr_phase.get(x, base)].add(x)
            if not groups:
                groups[base] = set()
            tcs = it["tc"]
            tcr = f"{tcs[0]}…{tcs[-1][-3:]}" if len(tcs) > 1 else (tcs[0] if tcs else "")
            for k, phs in enumerate(sorted(groups), 1):
                frs = groups[phs]
                deps = ["TK-QA-00-101", "TK-QA-00-102"]
                deps += [be_of[x] for x in sorted(frs) if x in be_of]
                deps += [ui_task[u][-1] for u in sorted(it["ui"]) if u in ui_task
                         and fe_phase.get(ui_task[u][-1], base) <= phs]
                if len(deps) == 2:
                    deps.append(f"TK-BE-{ph}-000")
                ma = f"TK-QA-{ph}-{it['ts'][-2:]}" + ("" if k == 1 else f"-{k}")
                sfx = "" if len(groups) == 1 else (f" · phần {pd(phs)}")
                P.add(ma, phs, "QA", ph, f"{it['ts']} {it['ten']}{sfx}",
                      (f"Tự động hóa {len(tcs)} ca của kịch bản (Cucumber, Playwright khi có màn), chạy trên môi trường tạm với backend thật; phiên đánh giá đối chiếu FR và ghi danh_gia, đề nghị lật passes"
                       if k == 1 else f"Bổ sung các ca của kịch bản phủ FR thuộc {pd(phs)}; giữ nguyên phần đã tự động hóa"),
                      "; ".join(x for x in [it["ts"], tcr, ", ".join(sorted(frs)[:8]) + ("…" if len(frs) > 8 else ""),
                                            ", ".join(sorted(it["ui"])[:6])] if x),
                      deps + ([f"TK-QA-{ph}-{it['ts'][-2:]}"] if k > 1 else []),
                      "M" if len(tcs) <= 10 else "L", du, fr=sorted(frs), ui=sorted(it["ui"]), tc=tcs, ts=[it["ts"]])
                qa_by_phase[phs].append(ma)
        # Task gom theo phase: kiểm thử bảo mật, runbook, chuẩn bị UAT. Phase sau của cùng PH có mã kế tiếp.
        P.add(f"TK-OPS-{ph}-001", base, "OPS", ph, f"Quan sát PH-{ph}: metric, dashboard, cảnh báo",
              f"Metric nghiệp vụ và kỹ thuật theo NFR-{ph}, dashboard Grafana, luật cảnh báo, liên kết log–trace",
              f"NFR-{ph}; D03-09", [f"TK-BE-{ph}-000", "TK-OPS-00-101"], "S", du)
        be_by_phase, fe_by_phase = defaultdict(list), defaultdict(list)
        for m in P.order:
            t = P.tasks[m]
            if t["ph"] == ph and t["lane"] == "BE":
                be_by_phase[fr_phase.get((t.get("fr") or [""])[0], base)].append(m)
            if t["ph"] == ph and t["lane"] == "FE":
                fe_by_phase[t["phase"]].append(m)
        for k, phs in enumerate(sorted(set(be_by_phase) | set(fe_by_phase) | set(qa_by_phase))):
            sfx = "" if k == 0 else f" (phần {pd(phs)})"
            P.add(f"TK-SEC-{ph}-{2 + k:03d}", phs, "SEC", ph, f"Kiểm thử bảo mật PH-{ph}{sfx}",
                  "ASVS 5.0 L2 theo D05-01 cho API và màn của phần này; DAST ZAP theo OpenAPI; xác nhận 100% operation có test rò rỉ tenant và thiếu quyền; không lỗi mức cao",
                  f"D05-01; D05-02-{pslug} (ca bảo mật); D03-07", be_by_phase[phs] + fe_by_phase[phs], "M", du)
            P.add(f"TK-OPS-{ph}-{2 + k:03d}", phs, "OPS", ph, f"Runbook và tham số vận hành PH-{ph}{sfx}",
                  f"Runbook sự cố thường gặp theo ERR-{ph}, danh sách tham số {ph}.* và giá trị mặc định, sao lưu khôi phục dữ liệu PH (đầu vào D06-03)",
                  f"D02-03-{pslug} mục 8.2; D03-09", be_by_phase[phs] + [f"TK-OPS-{ph}-001"], "S", du)
            P.add(f"TK-QA-{ph}-{99 - k}", phs, "QA", ph, f"Chuẩn bị UAT và hồi quy PH-{ph}{sfx}",
                  "Kịch bản UAT-nn của tập test case có dữ liệu, vai trò, môi trường; bộ hồi quy PH vào RG-2",
                  f"D05-02-{pslug} (UAT); D05-01 RG-2", qa_by_phase[phs] + [f"TK-SEC-{ph}-{2 + k:03d}"], "S", du)
        if ph in LEGACY:
            P.add(f"TK-MIG-{ph}-001", max(base, 3), "MIG", ph, f"Di trú dữ liệu hệ cũ sang PH-{ph}: {LEGACY[ph]}",
                  "Ánh xạ hệ cũ → bảng mới theo D03-03, script di trú chạy lại an toàn, đối soát số lượng và mẫu, chạy trên dữ liệu giả lập hệ cũ",
                  f"D03-03-{pslug} (ánh xạ hệ cũ); D00-03 (LGC)", ["TK-MIG-00-101", f"TK-DB-{ph}-090"], "M", du)

    # ---- INT giữa phân hệ
    nint = defaultdict(int)
    def producers(c):
        if c.startswith("API-"):
            return sorted(api_fr.get(c, ()))
        if c.startswith("EVT-"):
            return [evt_prod[c]] if c in evt_prod else []
        if c.startswith("FR-"):
            return [c]
        return []
    for (ph, q), frmap in sorted(pair_refs.items()):
        need = defaultdict(list)
        for fr, rs in sorted(frmap.items()):
            ps = [FRP.get(pf, 0) for c in rs for pf in producers(c)]
            need[max([FRP.get(fr, 0)] + ps)].append((fr, rs))
        chunks = []
        for n in sorted(need):
            items = need[n]
            chunks += [items[k:k + INT_CHUNK] for k in range(0, len(items), INT_CHUNK)]
        for chunk in chunks:
            nint[ph] += 1
            ma = f"TK-INT-{ph}-{nint[ph]:03d}"
            deps, refs = [], set()
            for fr, rs in chunk:
                m2 = f"TK-BE-{ph}-{fr[-3:]}-2"
                deps.append(m2 if m2 in P.tasks else f"TK-BE-{ph}-{fr[-3:]}")
                refs |= rs
                for c in rs:
                    for pf in producers(c):
                        mm = f"TK-BE-{q}-{pf[-3:]}"
                        if mm in P.tasks:
                            deps.append(mm)
            if not any(d.startswith(f"TK-BE-{q}-") for d in deps):
                deps.append(f"TK-BE-{q}-000")
            frs = [fr for fr, _ in chunk]
            P.add(ma, 0, "INT", ph, f"Tích hợp PH-{ph} với PH-{q}: {', '.join(frs[:4])}{'…' if len(frs) > 4 else ''}",
                  f"Thay mock bằng gọi thật hoặc nghe sự kiện thật giữa hai phân hệ; kiểm thử hợp đồng hai phía (nhà cung cấp và tiêu dùng); kịch bản đầu cuối cho các mã tham chiếu",
                  f"{'; '.join(frs)}; tham chiếu {', '.join(sorted(refs)[:8])}{'…' if len(refs) > 8 else ''}",
                  deps, "M", DU[ph], fr=frs, pair=q)
    return P, {"stories": stories, "uis": uis, "tss": tss, "cmps": cmps, "ptns": ptns, "ddl": ddl}


# ---------------------------------------------------------------- hậu xử lý: vòng, phase, rút gọn, cấp
def finalize(P: Plan):
    errors = []
    # phụ thuộc không tồn tại
    for t in P.tasks.values():
        bad = [d for d in t["deps"] if d not in P.tasks]
        if bad:
            errors.append(f"{t['ma']}: phụ thuộc không có {bad}")
            t["deps"] = [d for d in t["deps"] if d in P.tasks]
    # gỡ cạnh tạo vòng (chỉ cạnh FR cùng phân hệ có thể tạo vòng): duyệt theo thứ tự thêm
    for ma in P.order:
        t = P.tasks[ma]
        keep = []
        for d in t["deps"]:
            if P.reach(d, ma):
                P.skipped_cycle.append((ma, d))
            else:
                keep.append(d)
        t["deps"] = keep
    # kiểm vòng còn lại bằng sắp xếp tô pô
    indeg = {m: 0 for m in P.tasks}
    rev = defaultdict(list)
    for m, t in P.tasks.items():
        for d in t["deps"]:
            indeg[m] += 1
            rev[d].append(m)
    q = [m for m, v in indeg.items() if v == 0]
    topo = []
    while q:
        x = q.pop()
        topo.append(x)
        for y in rev[x]:
            indeg[y] -= 1
            if indeg[y] == 0:
                q.append(y)
    if len(topo) != len(P.tasks):
        errors.append(f"còn vòng phụ thuộc: {len(P.tasks) - len(topo)} task")
        return errors, topo
    # phase = max(phase gán, phase phụ thuộc); INT phase 0 nghĩa là tự tính
    for m in topo:
        t = P.tasks[m]
        dp = max((P.tasks[d]["phase"] for d in t["deps"]), default=0)
        if t["phase"] < dp:
            if t["lane"] in ("INT", "QA", "SEC", "OPS", "MIG", "FE", "BE", "DB") and t["ph"] != "00":
                t["phase"] = dp
            else:
                errors.append(f"{m}: phase PD{t['phase']} sớm hơn phụ thuộc (PD{dp})")
    # rút gọn bắc cầu
    anc = {}
    for m in topo:
        s = set()
        for d in P.tasks[m]["deps"]:
            s.add(d)
            s |= anc[d]
        anc[m] = s
    for m in topo:
        t = P.tasks[m]
        full = t["deps"]
        red = [d for d in full if not any(d in anc[o] for o in full if o != d)]
        t["deps_full"] = full
        t["deps"] = red
    # cấp song song: độ dài đường dài nhất từ gốc
    for m in topo:
        t = P.tasks[m]
        t["cap"] = 1 + max((P.tasks[d]["cap"] for d in t["deps"]), default=0)
    # cấp trong phase
    for m in topo:
        t = P.tasks[m]
        t["cap_phase"] = 1 + max((P.tasks[d]["cap_phase"] for d in t["deps"] if P.tasks[d]["phase"] == t["phase"]), default=0)
    # số task chờ (phụ thuộc ngược trực tiếp)
    blocks = defaultdict(int)
    for t in P.tasks.values():
        for d in t["deps"]:
            blocks[d] += 1
    for m, t in P.tasks.items():
        t["mo_khoa"] = blocks[m]
    return errors, topo


# ---------------------------------------------------------------- ghi đầu ra
def pd(n):
    return PHASES[n][0]


def md_table(head, rows, caption):
    out = ["| " + " | ".join(head) + " |", "|" + "|".join("---" for _ in head) + "|"]
    for r in rows:
        out.append("| " + " | ".join(str(c).replace("|", "\\|").replace("\n", " ") for c in r) + " |")
    out += ["", f": {caption}", ""]
    return out


def region(text, name, body):
    a, b = f"<!-- sinh:{name} -->", f"<!-- /sinh:{name} -->"
    if a not in text:
        raise SystemExit(f"thiếu vùng {a} trong {MAIN.name}")
    pre, rest = text.split(a, 1)
    _, post = rest.split(b, 1)
    return pre + a + "\n" + "\n".join(body).rstrip() + "\n" + b + post


def stats(P):
    by = defaultdict(Counter)
    for t in P.tasks.values():
        by[t["phase"]][t["lane"]] += 1
    return by


def critical_path(P, topo):
    best = {}
    for m in topo:
        t = P.tasks[m]
        prev = max(t["deps"], key=lambda d: best[d][0], default=None)
        best[m] = ((best[prev][0] if prev else 0) + 1, prev)
    end = max(best, key=lambda m: best[m][0])
    path = []
    while end:
        path.append(end)
        end = best[end][1]
    return list(reversed(path))


def write_main(P, topo, ctx):
    text = MAIN.read_text(encoding="utf-8")
    by = stats(P)
    lanes = list(LANES)
    # bảng phase × lane
    rows = []
    for n in sorted(by):
        c = by[n]
        rows.append([f"{pd(n)} {PHASES[n][1]}"] + [c.get(l, "") or "" for l in lanes] + [sum(c.values())])
    tot = Counter()
    for c in by.values():
        tot.update(c)
    rows.append(["**Tổng**"] + [f"**{tot.get(l, 0)}**" for l in lanes] + [f"**{sum(tot.values())}**"])
    body = md_table(["Phase"] + lanes + ["Tổng"], rows, "Số task theo phase và lane (sinh tự động)")
    text = region(text, "phase-lane", body)
    # bảng PH × lane
    byph = defaultdict(Counter)
    for t in P.tasks.values():
        byph[t["ph"]][t["lane"]] += 1
    rows = []
    for ph in sorted(byph):
        c = byph[ph]
        phase = PH_PHASE.get(ph, 1)
        rows.append([f"PH-{ph}" if ph != "00" else "Nền (00)", pd(phase) if ph != "00" else "PD0, PD1, PD6, PD7"]
                    + [c.get(l, "") or "" for l in lanes] + [sum(c.values())])
    text = region(text, "ph-lane", md_table(["Phân hệ", "Phase chính"] + lanes + ["Tổng"], rows,
                                            "Số task theo phân hệ và lane (sinh tự động)"))
    # độ rộng song song mỗi phase
    rows = []
    for n in sorted(by):
        ts = [t for t in P.tasks.values() if t["phase"] == n]
        caps = Counter(t["cap_phase"] for t in ts)
        rows.append([f"{pd(n)}", len(ts), max(caps), max(caps.values()), round(len(ts) / max(caps), 1),
                     Counter(t["co"] for t in ts).most_common(1)[0][0]])
    text = region(text, "song-song", md_table(
        ["Phase", "Số task", "Số cấp tuần tự trong phase", "Số task nhiều nhất ở một cấp", "Bề rộng trung bình", "Cỡ phổ biến"],
        rows, "Độ sâu và bề rộng song song của từng phase (sinh tự động)"))
    # đường găng
    cp = critical_path(P, topo)
    rows = [[k, m, pd(P.tasks[m]["phase"]), P.tasks[m]["lane"], P.tasks[m]["ten"][:110]] for k, m in enumerate(cp, 1)]
    text = region(text, "duong-gang", md_table(["Bước", "Task", "Phase", "Lane", "Tên"], rows,
                                               f"Chuỗi phụ thuộc dài nhất toàn kế hoạch: {len(cp)} task nối tiếp (sinh tự động)"))
    # task nền PD0
    for n, key in ((0, "nen-pd0"), (1, "nen-pd1"), (6, "nen-pd6"), (7, "nen-pd7")):
        rows = [[t["ma"], t["lane"], t["ten"], t["dau_ra"], ", ".join(t["deps"]) or "—"]
                for t in (P.tasks[m] for m in P.order) if t["ph"] == "00" and t["phase"] == n
                and not re.match(r"TK-(DS-00-[234]\d\d|BE-00-0\d\d|FE-00-0\d\d)$", t["ma"])]
        text = region(text, key, md_table(["Mã", "Lane", "Tên", "Đầu ra kiểm chứng được", "Phụ thuộc"], rows,
                                          f"Task nền viết tay của {pd(n)}"))
    # thống kê sinh
    cyc = len(P.skipped_cycle)
    n_dep = sum(len(t["deps"]) for t in P.tasks.values())
    n_full = sum(len(t["deps_full"]) for t in P.tasks.values())
    body = md_table(["Chỉ số", "Giá trị"], [
        ["Tổng số task", len(P.tasks)],
        ["Task sinh từ FR (BE)", sum(1 for t in P.tasks.values() if t["lane"] == "BE" and t.get("fr") and t["ph"] != "00")],
        ["Task màn hình (FE)", sum(1 for t in P.tasks.values() if t["lane"] == "FE" and t.get("ui"))],
        ["Task kịch bản kiểm thử (QA theo TS)", sum(1 for t in P.tasks.values() if t["lane"] == "QA" and t.get("ts"))],
        ["Task tích hợp giữa phân hệ (INT)", sum(1 for t in P.tasks.values() if t["lane"] == "INT" and t["ph"] != "00")],
        ["Cạnh phụ thuộc trước khi rút gọn bắc cầu", n_full],
        ["Cạnh phụ thuộc giữ lại trong bảng", n_dep],
        ["Cạnh FR cùng phân hệ bị gỡ vì tạo vòng", cyc],
        ["Chuỗi phụ thuộc dài nhất", f"{len(cp)} task"],
    ], "Thống kê lần sinh gần nhất")
    text = region(text, "thong-ke", body)
    # con số chính
    nhand = sum(1 for t in P.tasks.values() if re.match(r"TK-[A-Z]+-00-1\d\d$", t["ma"]))
    body = md_table(["Chỉ số", "Giá trị"], [
        ["Phase", "9 (PD0 đến PD8)"],
        ["Lane chạy song song", len(LANES)],
        ["Tổng số task", len(P.tasks)],
        ["Task nền viết tay", nhand],
        ["Task sinh từ thiết kế", len(P.tasks) - nhand],
        ["Phân hệ", 20],
        ["Chuỗi phụ thuộc dài nhất", f"{len(cp)} task"],
        ["Số task nhiều nhất chạy được cùng lúc (một cấp trong một phase)",
         max(Counter((t["phase"], t["cap_phase"]) for t in P.tasks.values()).values())],
    ], "Con số chính của kế hoạch phát triển (sinh tự động)")
    text = region(text, "con-so", body)
    rows = [[a, b] for a, b in P.skipped_cycle] or [["Không có", ""]]
    text = region(text, "vong", md_table(["Task giữ", "Phụ thuộc bị bỏ"], rows, "Cạnh phụ thuộc bị gỡ vì tạo vòng (sinh tự động)"))
    rows = [[k, a, b, pd(P.FRP[a]), pd(P.FRP[b])] for k, (a, b) in enumerate(P.lech_dot, 1)] or [["—", "Không có", "", "", ""]]
    text = region(text, "lech-dot", md_table(["TT", "FR", "FR tiền điều kiện ở đợt sau", "Phase của FR", "Phase của FR tiền điều kiện"],
                                             rows, "FR nhắc FR ở đợt sau làm tiền điều kiện (sinh tự động)"))
    MAIN.write_text(text, encoding="utf-8")


def ref_cell(t):
    return t["dan_chieu"]


def write_appx(P, topo):
    lines = [
        "---",
        "ma_tai_lieu: D04-03-01",
        "ten: Danh sách task phát triển theo phân hệ và lane",
        "phien_ban: 0.1",
        "ngay: 2026-11-29",
        "trang_thai: Dự thảo",
        "nguoi_doc: Trưởng nhóm kỹ thuật, kỹ sư, người điều phối phiên AI, kiểm thử viên",
        "mo_ta: Phụ lục của D04-03 liệt kê từng task phát triển với dẫn chiếu, phụ thuộc, phase và cỡ, sinh tự động từ bộ tài liệu thiết kế.",
        "tai_lieu_lien_quan: D04-03 Kế hoạch phát triển theo lane; D02-05 Backlog; D04-02 Quy trình kỹ thuật",
        "---",
        "",
        "# D04-03-01 · Danh sách task phát triển theo phân hệ và lane",
        "",
        "## Tóm tắt cho hội đồng thẩm định",
        "",
        f"**Mục tiêu.** Liệt kê đủ {len(P.tasks)} task phát triển của Datahub, mỗi task vừa một phiên làm việc (người hoặc AI) với ngữ cảnh nhỏ, có dẫn chiếu tới yêu cầu và thiết kế, có cột phụ thuộc để làm đúng thứ tự và không phải làm lại.",
        "",
        "**Phạm vi.** Toàn bộ 20 phân hệ và phần nền dùng chung, chia theo chín phase PD0…PD8 và mười một lane. Cách đặt mã, luật sinh phụ thuộc và cách dùng ở D04-03.",
        "",
        "**Căn cứ.** FRS 20 phân hệ và SRS (FR-00), D02-05 backlog, OpenAPI và DDL của các tập thiết kế, tập màn hình D03-06, tập test case D05-02, quy trình kỹ thuật D04-02.",
        "",
        "**Những điểm hội đồng cần lưu ý.** (1) Phụ lục sinh tự động bằng `04-lap-trinh/ke-hoach/tools/sinh_ke_hoach.py`; khi tài liệu thiết kế đổi thì chạy lại, không sửa tay. (2) Cột Phụ thuộc đã rút gọn bắc cầu: chỉ ghi phụ thuộc trực tiếp không suy ra được từ phụ thuộc khác; danh sách đầy đủ ở cột `phu_thuoc_day_du` của tệp CSV. (3) Bảng tính `ke-hoach/D04-03-task.xlsx` và `ke-hoach/D04-03-task.csv` chứa cùng dữ liệu để nạp công cụ quản lý.",
        "",
        "## Giới thiệu tài liệu",
        "",
        "### Mục đích",
        "",
        "Cho người điều phối chọn task kế tiếp và cho phiên làm việc biết đọc gì, làm gì, xong khi nào.",
        "",
        "### Phạm vi",
        "",
        "Mọi task của D04-03, nhóm theo phân hệ (chương 1 là phần nền dùng chung), trong mỗi phân hệ nhóm theo lane.",
        "",
        "### Người đọc",
        "",
        "Trưởng nhóm kỹ thuật, kỹ sư, người điều phối phiên AI, kiểm thử viên; hội đồng thẩm định chỉ cần phần Tóm tắt.",
        "",
        "### Thuật ngữ và chữ viết tắt",
        "",
        "Theo D04-03 mục Thuật ngữ: task, lane, phase, cấp, cỡ S/M/L, mở khóa.",
        "",
        "### Tài liệu tham chiếu",
        "",
        "D04-03 (luật sinh, mã task), D02-05 (story, epic, wave), D04-02 (cổng CI), D05-01 (cổng RG).",
        "",
        "### Cấu trúc tài liệu",
        "",
        "Chương 1 là task nền (mã `TK-*-00-*`), chương 2 đến 21 là PH-01 đến PH-20. Mỗi bảng có các cột: Mã, Phase, Tên, Dẫn chiếu, Phụ thuộc (trực tiếp), Cỡ, Cấp (vị trí trên chuỗi phụ thuộc toàn kế hoạch).",
        "",
    ]
    order_lane = list(LANES)
    chapter = 0
    for ph in ["00"] + sorted(p for p in PH_PHASE if p != "00"):
        chapter += 1
        ts = [P.tasks[m] for m in P.order if P.tasks[m]["ph"] == ph]
        if not ts:
            continue
        title = "Phần nền dùng chung" if ph == "00" else f"PH-{ph} · {ts[0]['du']}"
        if ph != "00":
            nm = next((t["ten"] for t in ts if t["ma"] == f"TK-BE-{ph}-000"), "")
            m = re.search(r"Khung mô-đun PH-\d\d trong (.*)$", nm)
        lines += [f"## {chapter}. {title}", ""]
        if ph == "00":
            lines += ["Phần nền gồm task viết tay (số 1xx) và task sinh: thành phần design system (`TK-DS-00-2nn` nguyên tử, `3nn` phức hợp), mẫu màn (`4nn`), và hành vi dùng chung FR-00 (`TK-BE-00-0nn`, `TK-FE-00-0nn`, số theo FR-00).", ""]
        else:
            c = Counter(t["lane"] for t in ts)
            lines += [f"Phân hệ có {len(ts)} task, phase chính {pd(PH_PHASE[ph])}; theo lane: " +
                      ", ".join(f"{l} {c[l]}" for l in order_lane if c.get(l)) + ".", ""]
        sec = 0
        for lane in order_lane:
            lt = [t for t in ts if t["lane"] == lane]
            if not lt:
                continue
            sec += 1
            lines += [f"### {chapter}.{sec}. {LANES[lane][0]} ({lane})", ""]
            phs = sorted({t["phase"] for t in lt})
            lines += [f"Lane {lane} có {len(lt)} task ở {', '.join(pd(n) for n in phs)}; cổng kiểm chính {LANES[lane][1]}. "
                      f"Điều kiện xong chung của lane ở D04-03 mục 5.3.", ""]
            rows = [[t["ma"], pd(t["phase"]), t["ten"], ref_cell(t), ", ".join(t["deps"]) or "—", t["co"], t["cap"]] for t in lt]
            lines += md_table(["Mã", "Phase", "Tên", "Dẫn chiếu", "Phụ thuộc", "Cỡ", "Cấp"], rows,
                              f"Task lane {lane} của {'phần nền' if ph == '00' else 'PH-' + ph}")
    lines += ["## Lịch sử phiên bản", "",
              "| Phiên bản | Ngày | Người | Nội dung |", "|---|---|---|---|",
              "| 0.1 | 29/11/2026 | Nhóm viết tài liệu (Claude) | Bản đầu sinh tự động từ bộ tài liệu thiết kế |", ""]
    APPX.write_text("\n".join(lines), encoding="utf-8")


COLS = ["ma", "phase", "ten_phase", "lane", "ten_lane", "phan_he", "du", "ten", "dau_ra", "dan_chieu",
        "phu_thuoc", "phu_thuoc_day_du", "so_phu_thuoc", "mo_khoa", "co", "cap", "cap_trong_phase",
        "fr", "us", "api", "ui", "evt", "err", "ts", "tc", "bang", "epic", "wave", "uu_tien", "cong", "trang_thai"]


def rows_out(P, topo):
    for m in topo_sorted(P, topo):
        t = P.tasks[m]
        yield {
            "ma": t["ma"], "phase": pd(t["phase"]), "ten_phase": PHASES[t["phase"]][1], "lane": t["lane"],
            "ten_lane": LANES[t["lane"]][0], "phan_he": "" if t["ph"] == "00" else f"PH-{t['ph']}", "du": t["du"],
            "ten": t["ten"], "dau_ra": t["dau_ra"], "dan_chieu": t["dan_chieu"],
            "phu_thuoc": ", ".join(t["deps"]), "phu_thuoc_day_du": ", ".join(t["deps_full"]),
            "so_phu_thuoc": len(t["deps_full"]), "mo_khoa": t["mo_khoa"], "co": t["co"], "cap": t["cap"],
            "cap_trong_phase": t["cap_phase"],
            "fr": ", ".join(t.get("fr", [])), "us": ", ".join(t.get("us", [])), "api": ", ".join(t.get("api", [])),
            "ui": ", ".join(t.get("ui", [])), "evt": ", ".join(t.get("evt", [])), "err": ", ".join(t.get("err", [])),
            "ts": ", ".join(t.get("ts", [])), "tc": ", ".join(t.get("tc", [])), "bang": ", ".join(t.get("tables", [])),
            "epic": t.get("epic", ""), "wave": t.get("wave", ""), "uu_tien": t.get("prio", ""), "cong": LANES[t["lane"]][1],
            "trang_thai": DONE.get(t["ma"], "Chưa làm"),
        }


def topo_sorted(P, topo):
    """Thứ tự ổn định: phase, cấp, lane, mã."""
    lane_rank = {l: k for k, l in enumerate(LANES)}
    return sorted(P.tasks, key=lambda m: (P.tasks[m]["phase"], P.tasks[m]["cap"], lane_rank[P.tasks[m]["lane"]], m))


def write_csv_xlsx(P, topo):
    OUT.mkdir(parents=True, exist_ok=True)
    rows = list(rows_out(P, topo))
    with open(OUT / "D04-03-task.csv", "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.DictWriter(fh, fieldnames=COLS)
        w.writeheader()
        w.writerows(rows)
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter
    wb = Workbook()
    ws = wb.active
    ws.title = "Task"
    ws.append(COLS)
    for r in rows:
        ws.append([r[c] for c in COLS])
    hdr = PatternFill("solid", fgColor="1F3A5F")
    for c in ws[1]:
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = hdr
        c.alignment = Alignment(vertical="center", wrap_text=True)
    widths = {"ma": 18, "phase": 6, "ten_phase": 22, "lane": 6, "ten_lane": 22, "phan_he": 8, "du": 16, "ten": 60,
              "dau_ra": 60, "dan_chieu": 50, "phu_thuoc": 40, "phu_thuoc_day_du": 40}
    for k, c in enumerate(COLS, 1):
        ws.column_dimensions[get_column_letter(k)].width = widths.get(c, 12)
    ws.freeze_panes = "C2"
    ws.auto_filter.ref = ws.dimensions
    # trang tổng hợp
    s = wb.create_sheet("Phase x Lane")
    by = stats(P)
    s.append(["Phase", "Tên phase"] + list(LANES) + ["Tổng"])
    for n in sorted(by):
        s.append([pd(n), PHASES[n][1]] + [by[n].get(l, 0) for l in LANES] + [sum(by[n].values())])
    s2 = wb.create_sheet("Lane")
    s2.append(["Lane", "Tên", "Cổng chính"])
    for l, (nm, g) in LANES.items():
        s2.append([l, nm, g])
    s3 = wb.create_sheet("Phase")
    s3.append(["Phase", "Tên"])
    for n, (c, nm) in PHASES.items():
        s3.append([c, nm])
    for sh in (s, s2, s3):
        for c in sh[1]:
            c.font = Font(bold=True, color="FFFFFF")
            c.fill = hdr
    wb.save(OUT / "D04-03-task.xlsx")


def main():
    P, ctx = build()
    errors, topo = finalize(P)
    by = stats(P)
    print("task:", len(P.tasks))
    for n in sorted(by):
        print(f"  {pd(n)}: {sum(by[n].values())}", dict(by[n]))
    print("cạnh vòng bị gỡ:", len(P.skipped_cycle), P.skipped_cycle[:5])
    if errors:
        print("LỖI:")
        for e in errors[:40]:
            print("  ", e)
        return 1
    if "--kiem" in sys.argv:
        return 0
    write_main(P, topo, ctx)
    write_appx(P, topo)
    write_csv_xlsx(P, topo)
    print("đã ghi", MAIN.name, APPX.name, "ke-hoach/D04-03-task.csv, .xlsx")
    return 0


if __name__ == "__main__":
    sys.exit(main())
