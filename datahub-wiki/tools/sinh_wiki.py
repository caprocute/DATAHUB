#!/usr/bin/env python3
"""Sinh các trang tra cứu của wiki từ hợp đồng và tài liệu gốc trong datahub-docs/.

Trang sinh (không sửa tay, chạy lại khi hợp đồng đổi):
- 03-hop-dong/02-danh-muc-openapi.md   : mọi operation OpenAPI theo phân hệ
- 03-hop-dong/03-danh-muc-su-kien.md    : mọi kênh AsyncAPI, bên phát, bên nghe
- 04-kiem-thu-mien/03-ban-do-kich-ban.md : tệp Gherkin sẵn có theo phân hệ
- khối sinh trong 01-mien/02-ban-do-ngu-canh.md (giữa hai dấu <!-- sinh:... -->)

Dùng: python3 datahub-wiki/tools/sinh_wiki.py [--kiem]   (--kiem: chỉ báo lỗi nếu trang sinh đã cũ)
"""
import collections, filecmp, glob, os, re, shutil, sys

import yaml

GOC = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WIKI = os.path.join(GOC, 'datahub-wiki')
DOCS = os.path.join(GOC, 'datahub-docs')
API = os.path.join(DOCS, '03-thiet-ke', 'api')
PHS = [f'{n:02d}' for n in range(1, 21)]
METHODS = ('get', 'post', 'put', 'patch', 'delete')

TEN = {}
for f in glob.glob(os.path.join(DOCS, '02-yeu-cau', 'frs', 'D02-03-PH*-frs-*.md')):
    m = re.search(r'PH(\d\d)-frs-(.*)\.md$', f)
    TEN[m.group(1)] = m.group(2)


TEN_PH = {  # SAD §4.1
    '01': 'Kết nạp HTTT', '02': 'Danh mục dịch vụ', '03': 'Cổng API', '04': 'Lõi tích hợp và trình thiết kế luồng',
    '05': 'Bộ điều hợp', '06': 'Dữ liệu chủ', '07': 'Danh mục dùng chung', '08': 'Chất lượng dữ liệu',
    '09': 'Quyền riêng tư', '10': 'Sự kiện', '11': 'Quy trình liên thông', '12': 'Định danh và phân quyền',
    '13': 'Giám sát và kiểm toán', '14': 'Kết nối quốc gia', '15': 'Cổng nhà phát triển',
    '16': 'Báo cáo chỉ tiêu và sổ kiến trúc', '17': 'Trợ lý AI', '18': 'Vận hành và xử lý lỗi',
    '19': 'Thanh toán', '20': 'Quản trị tenant'}


def ten_ph(ph):
    return TEN_PH[ph]


# Bản chép trong wiki để wiki tự chứa (sinh, không sửa tay):
# - toàn bộ datahub-docs/ chép nguyên cấu trúc vào datahub-wiki/tai-lieu-goc/
# - tệp Gherkin chạy được mẫu của gói đặc tả PH-07
GUONG = os.path.join(WIKI, 'tai-lieu-goc')
BO_QUA = ('node_modules', '__pycache__')
CHEP_LE = [(os.path.join(GOC, 'datahub', 'spec', 'PH07', 'gherkin', 'F-07-010.feature'),
            os.path.join(WIKI, '04-kiem-thu-mien', 'mau', 'F-07-010.feature'))]


def cap_chep():
    """Danh sách cặp (nguồn, bản chép)."""
    cap = list(CHEP_LE)
    for d, ds, fs in os.walk(DOCS):
        ds[:] = sorted(x for x in ds if x not in BO_QUA and not x.startswith('.'))
        for f in sorted(fs):
            if f.endswith(('.pyc',)) or f.startswith('.'):
                continue
            n = os.path.join(d, f)
            cap.append((n, os.path.join(GUONG, os.path.relpath(n, DOCS))))
    return cap


def ban_sao(f):
    """Đường bản chép trong wiki của một tệp hoặc thư mục nguồn, None nếu không chép."""
    f = os.path.normpath(f)
    if f == DOCS or f.startswith(DOCS + os.sep):
        r = os.path.relpath(f, DOCS)
        if any(x in BO_QUA for x in r.split(os.sep)):
            return None
        return os.path.normpath(os.path.join(GUONG, r))
    for n, d in CHEP_LE:
        if f == os.path.normpath(n):
            return d
    return None


def dong_bo_ban_chep(kiem):
    """Chép nguồn vào wiki; --kiem: chỉ báo lệch. Trả danh sách tệp lệch."""
    cap = cap_chep()
    lech = []
    dich_hop_le = {os.path.normpath(d) for _, d in cap}
    for nguon, dich in cap:
        if not os.path.exists(dich) or not filecmp.cmp(nguon, dich, shallow=False):
            lech.append(dich)
            if not kiem:
                os.makedirs(os.path.dirname(dich), exist_ok=True)
                shutil.copyfile(nguon, dich)
    thua = [f for f in glob.glob(os.path.join(GUONG, '**', '*'), recursive=True) + glob.glob(os.path.join(WIKI, '04-kiem-thu-mien', 'mau', '*'))
            if os.path.isfile(f) and os.path.normpath(f) not in dich_hop_le]
    for f in thua:
        lech.append(f)
        if not kiem:
            os.remove(f)
    return lech


def link(tu_trang, dich):
    dich = ban_sao(dich) or dich
    return os.path.relpath(dich, os.path.dirname(tu_trang)).replace(os.sep, '/')


def o(s):
    return (s or '').replace('|', '\\|').replace('\n', ' ').strip()


def doc_hop_dong():
    hd = {ph: {'openapi': [], 'asyncapi': []} for ph in PHS}
    for f in sorted(glob.glob(os.path.join(API, 'ph*', '*api*.yaml'))):
        ph = os.path.basename(os.path.dirname(f))[2:]
        dau = open(f, encoding='utf-8').readline()
        if 'Tệp gộp' in dau:  # bản gộp sinh từ các tệp nhóm, không đếm hai lần
            continue
        d = yaml.safe_load(open(f, encoding='utf-8'))
        if 'openapi' in d:
            ops = []
            for p, m in (d.get('paths') or {}).items():
                for meth, op in (m or {}).items():
                    if meth not in METHODS or not isinstance(op, dict):
                        continue
                    ma = op.get('x-datahub-id') or ''
                    if not ma:
                        k = re.findall(r'API-\d\d-\d{3}', ' '.join(str(op.get(x, '')) for x in ('summary', 'operationId', 'description')))
                        ma = k[0] if k else ''
                    ops.append((ma, meth.upper(), p, op.get('summary') or op.get('operationId') or ''))
            hd[ph]['openapi'].append({'file': f, 'title': d['info'].get('title', ''), 'version': d.get('openapi'),
                                      'servers': [s.get('url', '') for s in d.get('servers') or []], 'ops': ops})
        elif 'asyncapi' in d:
            msgs = (d.get('components') or {}).get('messages') or {}
            kenh = []
            for cn, c in (d.get('channels') or {}).items():
                refs = re.findall(r'#/components/messages/([\w.-]+)', str(c))
                mm = [msgs.get(r) or {} for r in refs]
                nguon = ' '.join([str(c.get('title', '')), str(c.get('x-datahub-id', ''))] +
                                 [str(x.get('x-datahub-id', '')) + ' ' + str(x.get('title', '')) + ' ' + str(x.get('name', '')) for x in mm])
                evt = sorted(set(re.findall(r'EVT-\d\d-\d\d', nguon)))
                tom = next((x.get('summary') for x in mm if x.get('summary')), '') or c.get('summary') or c.get('description') or ''
                kenh.append({'addr': c.get('address') or cn, 'evt': evt, 'tom': tom})
            hd[ph]['asyncapi'].append({'file': f, 'version': d.get('asyncapi'), 'kenh': kenh})
    return hd


def tham_chieu_cheo():
    """PH c nhắc mã API/EVT của PH p trong tài liệu của c => c dùng p (c hạ nguồn của p)."""
    dung = collections.defaultdict(lambda: collections.defaultdict(set))
    for f in glob.glob(os.path.join(DOCS, '**', '*'), recursive=True):
        if not f.endswith(('.md', '.yaml', '.feature')):
            continue
        ten = os.path.basename(f)
        m = re.search(r'PH(\d\d)', ten) or re.search(r'/ph(\d\d)/', f)
        if not m or m.group(1) not in PHS:
            continue
        c = m.group(1)
        for kieu, p, so in re.findall(r'\b(API|EVT)-(\d\d)-(\d{2,3})\b', open(f, encoding='utf-8', errors='ignore').read()):
            if p != c and p in PHS:
                dung[c][p].add(f'{kieu}-{p}-{so}')
    return dung


def ben_nghe_khai_bao():
    """Cột "bên tiêu thụ / bên nghe / bên nhận" trong bảng sự kiện của D03-04."""
    kq = collections.defaultdict(set)
    for f in glob.glob(os.path.join(API, 'D03-04-PH*.md')):
        cot = None
        for dong in open(f, encoding='utf-8').read().splitlines():
            if dong.startswith('|') and not dong.startswith('|---'):
                o_ = [x.strip() for x in dong.strip('|').split('|')]
                if any(re.search(r'tiêu thụ|bên nghe|bên nhận|consumer', x, re.I) for x in o_) and not re.match(r'`?EVT-', o_[0]):
                    cot = next(i for i, x in enumerate(o_) if re.search(r'tiêu thụ|bên nghe|bên nhận|consumer', x, re.I))
                    continue
                m = re.match(r'`?(EVT-\d\d-\d\d)', o_[0])
                if m and cot is not None and cot < len(o_):
                    kq[m.group(1)].update(re.findall(r'PH-(\d\d)', o_[cot]))
            elif not dong.startswith('|'):
                cot = None if dong.strip() else cot
    return kq


DAU = ('> Trang **sinh tự động** bằng `datahub-wiki/tools/sinh_wiki.py` từ hợp đồng trong `datahub-docs/03-thiet-ke/api/`. '
       'Không sửa tay; sửa hợp đồng gốc rồi chạy lại script.\n')


def trang_openapi(hd):
    p = os.path.join(WIKI, '03-hop-dong', '02-danh-muc-openapi.md')
    tong = sum(len(x['ops']) for ph in PHS for x in hd[ph]['openapi'])
    L = ['# Danh mục hợp đồng OpenAPI', '', DAU,
         f'Toàn hệ có **{tong} operation** trong {sum(len(hd[ph]["openapi"]) for ph in PHS)} tệp OpenAPI của 20 phân hệ. '
         'Bảng tổng ở mục 1; danh sách operation từng phân hệ ở mục 2, mở bằng nút tam giác. '
         'Nguyên tắc chung của hợp đồng ở [Nguyên tắc hợp đồng](01-nguyen-tac.md).', '',
         '## 1. Tổng hợp theo phân hệ', '',
         '| PH | Tệp | Đường gốc | GET | POST | PUT | PATCH | DELETE | Cộng |', '|---|---|---|---|---|---|---|---|---|']
    for ph in PHS:
        for x in hd[ph]['openapi']:
            c = collections.Counter(m for _, m, _, _ in x['ops'])
            sv = ', '.join(dict.fromkeys(f'`{re.sub(r"^https?://[^/]+", "", s) or "/"}`' for s in x['servers']))
            L.append(f'| [PH-{ph}](../01-mien/bc/PH{ph}-{TEN[ph]}.md) | [{os.path.basename(x["file"])}]({link(p, x["file"])}) | {sv} | '
                     + ' | '.join(str(c.get(m, 0)) for m in ('GET', 'POST', 'PUT', 'PATCH', 'DELETE')) + f' | {len(x["ops"])} |')
    L.append('')
    L.append(': Số operation theo phân hệ, tệp và phương thức HTTP')
    L += ['', '## 2. Operation theo phân hệ', '']
    for ph in PHS:
        L += [f'### PH-{ph} · {ten_ph(ph)}', '']
        for x in hd[ph]['openapi']:
            L += [f'<details><summary>{os.path.basename(x["file"])} · {len(x["ops"])} operation</summary>', '',
                  '| Mã | Phương thức | Đường dẫn | Tóm tắt |', '|---|---|---|---|']
            for ma, m, pa, t in sorted(x['ops'], key=lambda r: (r[0] or 'ZZZ', r[2])):
                L.append(f'| {ma or "—"} | {m} | `{o(pa)}` | {o(t)[:110]} |')
            L += ['', '</details>', '']
    open(p, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    return p


def trang_su_kien(hd, dung, khai):
    p = os.path.join(WIKI, '03-hop-dong', '03-danh-muc-su-kien.md')
    nhac = collections.defaultdict(set)
    for c, d in dung.items():
        for ph, ma in d.items():
            for x in ma:
                if x.startswith('EVT'):
                    nhac[x].add(c)
    tong = sum(len(a['kenh']) for ph in PHS for a in hd[ph]['asyncapi'])
    L = ['# Danh mục sự kiện (AsyncAPI)', '', DAU,
         f'Toàn hệ có **{tong} kênh** sự kiện. Cột "Bên nghe khai báo" lấy từ bảng sự kiện của D03-04 phân hệ phát; '
         'cột "Bên nhắc tới" là phân hệ có tài liệu nhắc mã sự kiện đó (dấu hiệu phụ thuộc, cần đối chiếu trước khi viết consumer). '
         'Quy ước topic, CloudEvents, outbox, tương thích ở [Nguyên tắc hợp đồng](01-nguyen-tac.md#3-hợp-đồng-sự-kiện).', '']
    for ph in PHS:
        for a in hd[ph]['asyncapi']:
            L += [f'## PH-{ph} · {ten_ph(ph)}', '', f'Tệp: [{os.path.basename(a["file"])}]({link(p, a["file"])}) (AsyncAPI {a["version"]}).', '',
                  '| Mã | Topic | Tóm tắt | Bên nghe khai báo | Bên nhắc tới |', '|---|---|---|---|---|']
            for k in a['kenh']:
                kb = sorted({x for e in k['evt'] for x in khai.get(e, set())} - {ph})
                nt = sorted({x for e in k['evt'] for x in nhac.get(e, set())} - {ph})
                L.append(f'| {", ".join(k["evt"]) or "—"} | `{o(k["addr"])}` | {o(k["tom"])[:100]} | '
                         f'{", ".join("PH-" + x for x in kb) or "—"} | {", ".join("PH-" + x for x in nt) or "—"} |')
            L += ['', f': Kênh sự kiện của PH-{ph}', '']
    open(p, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    return p


def trang_kich_ban():
    p = os.path.join(WIKI, '04-kiem-thu-mien', '03-ban-do-kich-ban.md')
    L = ['# Bản đồ kịch bản kiểm thử sẵn có', '',
         '> Trang **sinh tự động** bằng `datahub-wiki/tools/sinh_wiki.py` từ `datahub-docs/05-kiem-thu/`. Không sửa tay.', '',
         'Mỗi phân hệ đã có bộ test case D05-02 và tệp Gherkin sinh từ đó (một tệp một nhóm kịch bản TS). '
         'Các tệp này là **văn xuôi có cấu trúc**, chưa chạy được bằng Cucumber; '
         '[Chiến lược kiểm thử hướng miền](01-chien-luoc.md) nói cách chuyển chúng thành đặc tả chạy được.', '',
         '| PH | Tài liệu test case | Thư mục Gherkin | Số tệp | Số kịch bản |', '|---|---|---|---|---|']
    chi_tiet = []
    for ph in PHS:
        tc = glob.glob(os.path.join(DOCS, '05-kiem-thu', 'test-case', f'D05-02-PH{ph}-*.md')) + \
             glob.glob(os.path.join(DOCS, '05-kiem-thu', f'D05-02-PH{ph}-*.md'))
        thu_muc = os.path.join(DOCS, '05-kiem-thu', 'test-case', f'ph{ph}', 'gherkin')
        fs = sorted(glob.glob(os.path.join(thu_muc, '*.feature')))
        so_kb = 0
        dong = []
        for f in fs:
            t = open(f, encoding='utf-8').read()
            n = len(re.findall(r'^\s*(?:Kịch bản|Scenario)', t, re.M))
            so_kb += n
            ten = re.search(r'^(?:Tính năng|Feature):\s*(.*)$', t, re.M)
            dong.append(f'| [{os.path.basename(f)}]({link(p, f)}) | {o(ten.group(1) if ten else "")[:110]} | {n} |')
        tcl = f'[{os.path.basename(tc[0])}]({link(p, tc[0])})' if tc else '—'
        gl = f'[ph{ph}/gherkin]({link(p, thu_muc)})' if fs else '—'
        L.append(f'| [PH-{ph}](../01-mien/bc/PH{ph}-{TEN[ph]}.md) | {tcl} | {gl} | {len(fs)} | {so_kb} |')
        chi_tiet += [f'### PH-{ph} · {ten_ph(ph)}', '', '<details><summary>Danh sách tệp</summary>', '',
                     '| Tệp | Tính năng | Kịch bản |', '|---|---|---|'] + dong + ['', '</details>', '']
    L += ['', ': Test case và Gherkin sẵn có theo phân hệ', '', '## Chi tiết theo phân hệ', ''] + chi_tiet
    open(p, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    return p


def khoi_ban_do(dung):
    p = os.path.join(WIKI, '01-mien', '02-ban-do-ngu-canh.md')
    if not os.path.exists(p):
        return None
    L = ['```mermaid', 'flowchart LR']
    nhom = {'1.0 Kết nối và API': ['01', '02', '03', '15'], '2.0 Tích hợp và sự kiện': ['04', '05', '10', '14'],
            '3.0 Dữ liệu dùng chung': ['06', '07', '08', '09'], '4.0 Nền tảng và vận hành': ['11', '12', '13', '16', '18', '20'],
            '5.0 Thanh toán': ['19'], '6.0 Trợ lý AI': ['17']}
    for i, (t, ds) in enumerate(nhom.items()):
        L.append(f'  subgraph G{i}["{t}"]')
        L += [f'    P{ph}["PH-{ph}"]' for ph in ds]
        L.append('  end')
    canh = []
    for c in sorted(dung):
        for ph in sorted(dung[c]):
            n = len(dung[c][ph])
            if n >= 2:
                canh.append((ph, c, n))
                L.append(f'  P{ph} -->|{n}| P{c}')
    L.append('```')
    bang = ['', '| Thượng nguồn | Hạ nguồn | Số mã API, EVT được nhắc | Ví dụ |', '|---|---|---|---|']
    for ph, c, n in sorted(canh, key=lambda x: (-x[2], x[0])):
        vd = ', '.join(sorted(dung[c][ph])[:4])
        bang.append(f'| PH-{ph} | PH-{c} | {n} | {vd} |')
    bang += ['', ': Cạnh phụ thuộc phát hiện bằng script (hạ nguồn nhắc mã của thượng nguồn, từ hai mã trở lên)']
    khoi = '\n'.join(L + bang)
    t = open(p, encoding='utf-8').read()
    t2 = re.sub(r'(<!-- sinh:ban-do:bat-dau[^>]*-->\n).*?(<!-- sinh:ban-do:ket-thuc -->)', lambda m: m.group(1) + khoi + '\n' + m.group(2), t, flags=re.S)
    open(p, 'w', encoding='utf-8').write(t2)
    return p


def main():
    kiem = '--kiem' in sys.argv
    cu = {}
    if kiem:
        for f in glob.glob(os.path.join(WIKI, '**', '*.md'), recursive=True):
            cu[f] = open(f, encoding='utf-8').read()
    lech = dong_bo_ban_chep(kiem)
    hd = doc_hop_dong()
    dung = tham_chieu_cheo()
    ra = [trang_openapi(hd), trang_su_kien(hd, dung, ben_nghe_khai_bao()), trang_kich_ban(), khoi_ban_do(dung)]
    ra = [x for x in ra if x]
    if kiem:
        cu_doi = [os.path.relpath(f, GOC) for f in ra if cu.get(f) != open(f, encoding='utf-8').read()]
        cu_doi += [os.path.relpath(f, GOC) for f in lech]
        if cu_doi:
            print('Trang sinh đã cũ, chạy: python3 datahub-wiki/tools/sinh_wiki.py')
            print('\n'.join('  ' + x for x in cu_doi))
            sys.exit(1)
    print('Đã sinh: ' + ', '.join(os.path.relpath(f, GOC) for f in ra) + f'; chép {len(lech)} tệp tài liệu gốc')


if __name__ == '__main__':
    main()
