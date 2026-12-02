#!/usr/bin/env python3
"""规则库自检：可解析性 + 关键字段 + 重复 key。"""
import sys, glob, yaml

REQUIRED = {
    'formats_core.yaml': ('formats',),
    'formats_full_clean.yaml': ('formats',),
}

def main():
    files = sorted(glob.glob('rules/*.yaml'))
    fail = 0
    for f in files:
        try:
            d = yaml.safe_load(open(f, encoding='utf-8'))
        except Exception as e:
            print(f'FAIL {f}: 解析失败 {str(e)[:120]}')
            fail += 1
            continue
        if not isinstance(d, dict):
            print(f'FAIL {f}: 顶层不是映射')
            fail += 1
            continue
        for k in REQUIRED.get(f.split('/')[-1], ()):
            if k not in d:
                print(f'FAIL {f}: 缺少顶层键 {k}')
                fail += 1
        keys = []
        for v in d.values():
            if isinstance(v, list):
                keys += [x.get('key') for x in v if isinstance(x, dict) and x.get('key')]
        dup = {k for k in keys if keys.count(k) > 1}
        if dup:
            print(f'WARN {f}: 重复 key {len(dup)} 个，例如 {list(dup)[:3]}')
        print(f'OK   {f}')
    print(f'\n{len(files)} 个文件，失败 {fail} 个')
    return 1 if fail else 0

if __name__ == '__main__':
    sys.exit(main())
