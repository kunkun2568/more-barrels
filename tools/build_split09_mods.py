# -*- coding: utf-8 -*-
"""试制09 拆分为 3 个互不重叠文件的 MOD（可同时启用；关一个就少一块）
- TDFD09_Growth   : 经验成长 (exp_levels.xml)
- TDFD09_Infantry : 部队训练 (infantry_training.xml, squad_upgrades.xml, invs.xml, locale/infantry_training.xml)
- TDFD09_Vehicle  : 载具升级卡 + 多管武器 + 武器槽放宽（其余所有表/模型/图标/localization/inventory_items/default_army/shop_presets + weapon_slots）
"""
import os, shutil, json

HERE = os.path.dirname(argv0 := __file__)
PROJ = r'E:\deepseek-workspace\项目\TDFD-终结者'
MAIN = os.path.join(PROJ, '10-新线', '试制09', 'TDFD09_Core')
OUT = os.path.join(PROJ, '10-新线', '试制09', '拆分模组')

GROWTH_FILES = ['basis/scripts/species/exp_levels.xml']
INFANTRY_FILES = ['basis/scripts/species/infantry_training.xml',
                  'basis/scripts/species/squad_upgrades.xml',
                  'basis/scripts/invs.xml',
                  'localization/cn/basis_cn/locale/infantry_training.xml',
                  'localization/en/basis_en/locale/infantry_training.xml',
                  'basis/textures/ui/pictures/inventory/td09_trn_ic_driver.dds',
                  'basis/textures/ui/pictures/inventory/td09_trn_ic_tactics.dds',
                  'basis/textures/ui/pictures/inventory/td09_trn_ic_survival.dds',
                  'basis/textures/ui/pictures/inventory/td09_trn_ic_firepower.dds',
                  'basis/textures/ui/pictures/inventory/td09_trn_ic_logistics.dds']

META = {'mod.json', 'baseline_manifest.json'}

MODS = {
    'TDFD09_Growth': dict(
        name='终结者强化09 - 经验成长',
        desc='试制09 的“经验成长”包：exp_levels 27 行改值（升级经验门槛下调等）。只动 exp_levels.xml，文件与其他两包不重叠；可单独启用。'),
    'TDFD09_Infantry': dict(
        name='终结者强化09 - 部队训练',
        desc='试制09 的“部队训练”包：单位五卡（全能驾驶/战术技能/体能生存/火力专精/后勤协同）+ 抵抗军 5 张专属后勤卡、体能强化、自动回血（invs）。只动 infantry_training / squad_upgrades / invs / locale infantry_training。'),
    'TDFD09_Vehicle': dict(
        name='终结者强化09 - 载具与武器',
        desc='试制09 的“载具升级卡 + 多管武器”包：引擎增压 I/II、弹药×3+火控、备件×3、通用复合装甲 I/II、态势感知；120 二/三/四管、三管25mm、轻/重榴弹炮三/四管、双管加特林（车载+步兵+终结者）、双管 Mk19（车载+步兵）；以及步兵武器槽放宽。'),
}

all_files = []
for r, ds, fs in os.walk(MAIN):
    for f in fs:
        rel = os.path.relpath(os.path.join(r, f), MAIN).replace('\\', '/')
        all_files.append(rel)
all_files = sorted(all_files)
payload = [x for x in all_files if x not in META]
print('main files', len(all_files), 'payload', len(payload))

# assign
assign = {}
for f in GROWTH_FILES: assign[f] = 'TDFD09_Growth'
for f in INFANTRY_FILES: assign[f] = 'TDFD09_Infantry'
rest = [x for x in payload if x not in assign]
for f in rest: assign[f] = 'TDFD09_Vehicle'
print('growth', sum(1 for v in assign.values() if v == 'TDFD09_Growth'),
      'infantry', sum(1 for v in assign.values() if v == 'TDFD09_Infantry'),
      'vehicle', sum(1 for v in assign.values() if v == 'TDFD09_Vehicle'))
for f in GROWTH_FILES + INFANTRY_FILES:
    assert f in payload, f

if os.path.exists(OUT):
    shutil.rmtree(OUT)
for mod, meta in MODS.items():
    dest = os.path.join(OUT, mod)
    for f in payload:
        if assign[f] != mod: continue
        d = os.path.join(dest, f.replace('/', os.sep)); os.makedirs(os.path.dirname(d), exist_ok=True)
        shutil.copy2(os.path.join(MAIN, f.replace('/', os.sep)), d)
    mj = {'name': meta['name'], 'description': meta['desc']}
    json.dump(mj, open(os.path.join(dest, 'mod.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print('built', dest, 'files', sum(1 for f in payload if assign[f] == mod) + 1)

# verify: union of part files == payload exactly
un = {}
for r, ds, fs in os.walk(OUT):
    for f in fs:
        rel = os.path.relpath(os.path.join(r, f), OUT).replace('\\', '/')
        parts = rel.split('/', 1); mod = parts[0]; inner = parts[1]
        if inner == 'mod.json': continue
        if inner in un: print('OVERLAP!', inner, un[inner], mod)
        un[inner] = mod
missing = set(payload) - set(un); extra = set(un) - set(payload)
print('union missing', len(missing), list(missing)[:5], 'extra', len(extra), list(extra)[:5])
print('disjoint', len(un) == len(payload))
