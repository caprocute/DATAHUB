#!/usr/bin/env python3
"""Soát wiki phát triển Datahub.

Ba kiểm tra, chạy trong CI khi datahub-wiki/ đổi:
1. Mã lạ: mọi mã truy vết (FR, API, EVT, BR, EN, ADR, SEC, PERM, TS, TC, UI, ERR, DD...) nhắc trong wiki
   phải xuất hiện ở datahub-docs/ (wiki không tạo mã mới).
2. Liên kết: không trỏ ra ngoài datahub-wiki/ (wiki tự chứa), không tới tệp không có, neo khớp tiêu đề Markdown.
3. Sơ đồ: thông điệp sequence Mermaid không chứa dấu ';' (quy ước D00-04 §4).

Dùng: python3 datahub-wiki/tools/kiem_tra_wiki.py [--chi-tiet]
"""
import os, re, sys, unicodedata

GOC = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WIKI = os.path.join(GOC, 'datahub-wiki')
DOCS = os.path.join(GOC, 'datahub-docs')

HO_MA = r'(?:FR|NFR|BR|UC|US|API|EVT|ERR|EN|DD|UI|TS|TC|ADR|SEC|PERM|ROLE|PTN|THR|AS|DF|DS|EP|RG|LGC-[A-Z]+|CMP-LAW|REQ|TK-[A-Z]+)'
RE_MA = re.compile(r'(?<![\w-])(' + HO_MA + r'-(?:\d{2}-\d{2,3}|\d{2,3}|[A-Z0-9]{2,}(?:-\d{2,3})?))(?![\w-])')
RE_LINK = re.compile(r'\[[^\]]*\]\(([^)\s]+)\)')


def doc_tep(goc, duoi):
    for d, _, fs in os.walk(goc):
        if '/node_modules' in d or '/.git' in d:
            continue
        for f in fs:
            if f.endswith(duoi):
                yield os.path.join(d, f)


def neo(tieu_de):
    """Neo kiểu GitHub: chữ thường, bỏ ký tự đặc biệt, khoảng trắng thành '-'."""
    s = tieu_de.strip().lower()
    s = re.sub(r'`', '', s)
    s = ''.join(c for c in s if c.isalnum() or c in ' -_' or unicodedata.category(c).startswith('M'))
    return s.replace(' ', '-')


def main():
    chi_tiet = '--chi-tiet' in sys.argv
    ma_docs = set()
    for f in doc_tep(DOCS, ('.md', '.yaml', '.yml', '.feature', '.csv')):
        ma_docs.update(RE_MA.findall(open(f, encoding='utf-8', errors='ignore').read()))
    loi = []
    # tai-lieu-goc/ là bản chép datahub-docs/ (sinh_wiki.py), đã được kiem_tra_ma.py soát ở nguồn
    tep_wiki = sorted(f for f in doc_tep(WIKI, '.md') if os.sep + 'tai-lieu-goc' + os.sep not in f)
    neo_cua = {}
    for f in tep_wiki:
        t = open(f, encoding='utf-8').read()
        ds = [neo(h) for h in re.findall(r'^#{1,6} (.+)$', re.sub(r'```.*?```', '', t, flags=re.S), re.M)]
        neo_cua[os.path.normpath(f)] = set(ds)
    for f in doc_tep(os.path.join(WIKI, 'tai-lieu-goc'), '.md'):
        t = open(f, encoding='utf-8').read()
        neo_cua[os.path.normpath(f)] = {neo(h) for h in re.findall(r'^#{1,6} (.+)$', re.sub(r'```.*?```', '', t, flags=re.S), re.M)}
    so_ma = 0
    for f in tep_wiki:
        rel = os.path.relpath(f, GOC)
        t = open(f, encoding='utf-8').read()
        trong_khoi = False
        for i, dong in enumerate(t.splitlines(), 1):
            if dong.lstrip().startswith('```'):
                trong_khoi = not trong_khoi
            for m in RE_MA.findall(dong):
                so_ma += 1
                if m not in ma_docs:
                    loi.append(f'{rel}:{i}: mã lạ {m} (không có trong datahub-docs/)')
            for url in ([] if trong_khoi else RE_LINK.findall(dong)):
                if re.match(r'^[a-z]+:', url) or url.startswith('#') and not url[1:]:
                    continue
                duong, _, n = url.partition('#')
                dich = os.path.normpath(os.path.join(os.path.dirname(f), duong)) if duong else os.path.normpath(f)
                if not (dich == WIKI or dich.startswith(WIKI + os.sep)):
                    loi.append(f'{rel}:{i}: liên kết ra ngoài wiki {url} (wiki phải tự chứa; ghi đường dẫn dạng `mã` hoặc chép qua sinh_wiki.py)')
                elif not os.path.exists(dich):
                    loi.append(f'{rel}:{i}: liên kết hỏng {url}')
                elif n and dich.endswith('.md') and dich in neo_cua and n not in neo_cua[dich]:
                    loi.append(f'{rel}:{i}: neo không có {url}')
        for khoi in re.findall(r'```mermaid\n(sequenceDiagram.*?)```', t, re.S):
            for d in khoi.splitlines():
                if re.search(r'->>?|-->>?|-x|-\)', d) and ':' in d and ';' in d.split(':', 1)[1]:
                    loi.append(f'{rel}: sequence có dấu ";" trong thông điệp: {d.strip()[:80]}')
    print(f'Soát {len(tep_wiki)} trang, {so_ma} lần nhắc mã, {len(loi)} lỗi.')
    for l in loi if chi_tiet or len(loi) <= 200 else loi[:200]:
        print('  ' + l)
    sys.exit(1 if loi else 0)


if __name__ == '__main__':
    main()
