"""Static whitelist checks for 试制09 (official-original rebuild).
Checks the six whitelist items and their row references, locale, Founders inventory.
Also reports which baseline-sourced files changed from the official manifest.
"""
import os, sys, json, collections, tomllib
sys.path.insert(0, r'E:\deepseek-workspace\项目\TDFD-终结者\02-构建脚本')
import modlib as ml

ROOT = r'E:\deepseek-workspace\项目\TDFD-终结者\10-新线\试制09\TDFD09_Core'
SP = os.path.join(ROOT, 'basis', 'scripts', 'species')
INV = os.path.join(SP, 'inventory_items.xml')
LC = os.path.join(ROOT, 'localization', 'cn', 'basis_cn', 'locale', 'inventory_items.xml')
ARMY = os.path.join(ROOT, 'basis', 'scripts', 'default_army.toml')
MAN = os.path.join(ROOT, 'baseline_manifest.json')

NEW_ITEMS = [
    'td09_engine_boost1_item', 'td09_engine_boost2_item',
    'td09_ammo_x3_item', 'td09_spares_x3_item', 'td09_situational_card_item',
    'td09_composite_armor_1_item', 'td09_composite_armor_2_item',
    'td09_twin_minigun_item',
    'td09_twin_gl_mk19_item',
    'td09_bradley_triple25_item',
    'td09_light_howitzer_triple_item', 'td09_light_howitzer_quad_item',
    'td09_heavy_howitzer_triple_item', 'td09_heavy_howitzer_quad_item',
    'fnd_abrams_twin120_item', 'fnd_abrams_triple120_item', 'fnd_abrams_quad120_item',
]
REFS = ['tank_gun_upgrades', 'car_gun_upgrades', 'tank_engine_upgrades', 'car_engine_upgrades', 'tank_armor_upgrades']
TFILE = {
    'tank_gun_upgrades': 'tank_gun_upgrades.xml',
    'car_gun_upgrades': 'car_gun_upgrades.xml',
    'tank_engine_upgrades': 'tank_engine_upgrades.xml',
    'car_engine_upgrades': 'car_engine_upgrades.xml',
    'tank_armor_upgrades': 'tank_armor_upgrades.xml',
}


def table_names(fn):
    t = open(os.path.join(SP, fn), encoding='utf-8').read()
    _, rs = ml.parse_table(t)
    return [d.get(0) for _, d in rs if d.get(0)]


def main():
    errs = []
    h, rs = ml.parse_table(open(INV, encoding='utf-8').read())
    hd = {h.get(i): i for i in h if i is not None}
    dct = {d.get(0): d for _, d in rs if d.get(0)}
    for n, c in collections.Counter([d.get(0) for _, d in rs if d.get(0)]).items():
        if c > 1:
            errs.append('duplicate inventory %s x%d' % (n, c))

    for n in NEW_ITEMS:
        d = dct.get(n)
        if not d:
            errs.append('missing item ' + n)
            continue
        for f in REFS:
            if f not in hd:
                continue
            v = (d.get(hd[f]) or '').strip()
            if not v:
                continue
            tn = set(table_names(TFILE[f]))
            for ref in [x.strip() for x in v.split(',') if x.strip()]:
                if ref not in tn:
                    errs.append('%s.%s missing row %s' % (n, f, ref))

    lc = open(LC, encoding='utf-8').read()
    for n in NEW_ITEMS:
        if n not in lc:
            errs.append('missing locale ' + n)

    a = tomllib.loads(open(ARMY, encoding='utf-8').read())
    inv0 = set(a.get('founders', {}).get('inventory', []))
    for n in NEW_ITEMS:
        if n not in inv0:
            errs.append('not in founders.inventory ' + n)

    changed = []
    if os.path.exists(MAN):
        man = json.load(open(MAN, encoding='utf-8'))
        for rel, m in man.items():
            p = os.path.join(ROOT, rel.replace('/', os.sep)) if rel.startswith('localization') else os.path.join(ROOT, 'basis', rel.replace('/', os.sep))
            if not os.path.exists(p):
                errs.append('baseline file missing ' + rel)
                continue
            import hashlib
            hh = hashlib.sha256(open(p, 'rb').read()).hexdigest()
            if hh != m['sha256']:
                changed.append(rel)

    print('verify09: items=%d errors=%d baseline_changed_files=%d' % (len(NEW_ITEMS), len(errs), len(changed)))
    for x in changed:
        print('  changed:', x)
    for e in errs[:50]:
        print('  ERR', e)
    return 0 if not errs else 1


if __name__ == '__main__':
    raise SystemExit(main())
