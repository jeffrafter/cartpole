"""Build native Boundary solids and the nested hardware catalog. Dimensions in mm."""
import json
from pathlib import Path
import sys,subprocess
ROOT = Path(__file__).resolve().parents[1] / 'boundary'
OUT = ROOT / 'hardware'
parts, packages, products = {}, {}, {}
catalog = {p['sku']:p for p in json.loads((ROOT/'bom-catalog.json').read_text())['parts']}

def write(path,data):
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')

def part(key, name, tags='', geometry=None, note=''):
    assert key not in parts
    record = dict(id=key,name=name,keywords=tags.split(';') if tags else [],note=note)
    parts[key]=record
    if geometry and '--lightweight' in sys.argv:
        record['file']=key+'.bdy'
        fs=[]
        for n,(profile,depth,offset,op) in enumerate(geometry):
            suffix=f'{key}-{n}'
            sketch='sketch:'+suffix
            shape=dict(profile,id='element:'+suffix,loopId='loop:'+suffix)
            if shape['kind']=='circle': shape['edgeId']='edge:'+suffix
            else: shape['edgeIds']=[f'edge:{suffix}-{i}' for i in range(shape.get('sides',4))]
            fs.extend([dict(id=sketch,type='sketch',plane={'kind':'xy'},elements=[shape],constraints=[],patterns=[]),
                dict(id='feature:'+suffix,type='extrude',operation=op,sketchId=sketch,extent='dimension',offset=offset,length=depth,secondLength=0,taperAngle=0,secondTaperAngle=0,reversed=False)])
        if key=='rail-2040':
            step=ROOT.parent/'step'/'V-Slot 20x40x1000 Linear Rail.step'
            fs=[dict(type='imported_step',id='feature:rail-2040',name='2040 rail',sourcePath=None,contentFormat='step',content=step.read_text())]
            record['note']='Project STEP profile · verify against the supplier rail'
        snap=dict(version=4,features=fs,parameters=[],groups=[],assemblyComponents=[],assemblyPlacements=[],assemblyJoints=[])
        write(OUT/record['file'],dict(format='boundary',version=1,documentId='document:hardware:'+key,savedAt='2026-12-12T00:00:00Z',metadata={'app':'boundary','canonicalState':'loro'},snapshot=snap))
    return key

def cyl(d,h,z=0,op='add',x=0,y=0):
    return (dict(kind='circle',center=[x,y],radius=d/2),h,z,op)
def block(w,l,h,z=0,y=0):
    return (dict(kind='rectangle',p1=[-w/2,y-l/2],p2=[w/2,y+l/2]),h,z,'add')
def ring(d,b,h):
    return [cyl(d,h),cyl(b,h+1,0,'remove')]
def bundle(key,*entries):
    assert key not in packages and key not in parts
    packages[key]=[dict(ref=k,quantity=q) for k,q in entries]
    return key
def product(sku,*entries):
    assert sku in catalog and sku not in products
    products[sku]=bundle('pack-'+sku,*entries)

def once(key,*args,**kw):
    # Shared component: create on first use, reuse after.
    return key if key in parts else part(key,*args,**kw)

# Per-size counts come from the size tables in the listing photos.
# A missing count stays unknown, even when the box total is known.
product('B07YSV66Y5',(part('ruthex-m4-81','M4 × 8.1 mm · ruthex RX brass heat-set insert','heat insets;threaded insert;heatset;RX-M4x8.1',[cyl(5.4,8.1),cyl(6.3,2.85,.65),cyl(6.3,3.1,4.6),cyl(4,9,0,'remove')],'Ø6.3 × 8.1 mm envelope · illustrative relief bands, smooth nominal bore'),50))
ktehloy=[(2,2,50),(2,4,50),(2.5,2.5,40),(2.5,4,40),(3,4,40),(3,6,40),(3,8,40),(4,4,20),(4,6,20),(4,8,20),(5,6,10),(5,8,10),(5,10,10),(6,8,5),(6,10,5)]
product('B0CLKDPN65',*[(part(f'ktehloy-m{d}x{l}',f'M{d} × {l} mm · Ktehloy brass heat-set insert','heat insets;threaded insert;heatset'),q) for d,l,q in ktehloy])

# Nuts, washers and screws. One component id per finish (see FINISH in
# detailed_hardware.py); geometry follows ISO head and nut tables.
def nut(key,d,label=''):
    return once(key,f'M{d} · hex nut'+label,'fastener;mount hardware')
def washer(key,d,kind='flat',label=''):
    return once(key,f'M{d} · {kind} washer'+label,'fastener')
def screws(d,counts,kind='socket screw',prefix='socket',label='',tags=''):
    return [(part(f'{prefix}-m{d}x{l}',f'M{d} × {l} mm · {kind}'+label,f'M{d}x{l};{tags or "hex bolt;cap screw"}'),q) for l,q in counts]
product('B0D3X5CT2J',*screws(3,[(6,35),(8,35),(10,25),(12,25),(16,25),(20,25),(25,15),(30,15)],label=' · black zinc'),
 (nut('nut-m3',3,' · black zinc'),200),(washer('washer-m3',3,label=' · black zinc'),200))
product('B0FG2D92BV',*screws(4,[(6,30),(8,25),(10,20),(12,20),(16,10),(20,10),(25,10)],label=' · 304 stainless'),
 (nut('nut-m4',4,' · 304 stainless'),130),(washer('lock-m4',4,'split lock',' · 304 stainless'),140),(washer('washer-m4',4,label=' · 304 stainless'),140))
product('B0DZHKXHL5',*screws(5,[(8,40),(10,40),(12,25)],'button head socket bolt',label=' · black'),
 (washer('washer-m5',5,label=' · black'),65),
 (part('t-nut-m5','M5 · drop-in hammer T-nut · black','t nuts;t-slot;2020;extrusion;hammer nut'),65),
 (part('t-nut-m5-slide','M5 · sliding T-nut · black','t nuts;t-slot;2020;extrusion;slide nut'),40))
product('B0CCPJTVL1',(nut('nut-m4-black',4,' · black'),125),*screws(4,[(l,25) for l in [6,10,12,16,18,20]],'countersunk Phillips screw','flat',' · black','flat head'))
product('B0DPX1WG4R',*screws(2.5,[(l,25) for l in [4,6,8,10,12,16,20,25]],label=' · 304 stainless'),
 (nut('nut-m2.5',2.5,' · 304 stainless'),180),(washer('washer-m2.5',2.5,label=' · 304 stainless'),180),(washer('lock-m2.5',2.5,'split lock',' · 304 stainless'),180))
# Cartpole NEMA.bdy links tap-M2.6 (10 mm) and socket-m4x30; keep both ids.
# No pack here supplies M4 × 30, so it stays unsourced.
part('socket-m4x30','M4 × 30 mm · socket screw · 304 stainless','M4x30;hex bolt;cap screw')
product('B08QF455PJ',*[(part('tap-M2.6' if (d,l)==('2.6',10) else f'tap-M{d}x{l}',f'M{d} × {l} mm · washer-head self-tapping screw · black','fastener;self tapping;wafer head'),100) for d,ls in [('2.3',[4,6,8,10,12]),('2.6',[4,6,8,10,12])] for l in ls])

mount=[block(50,50,3),block(50,3,42,3,-23.5),cyl(22,4,0,'remove')]
mount.extend(cyl(3.5,4,0,'remove',x,y) for x in (-15.5,15.5) for y in (-15.5,15.5))
# Onyehn photo: per bracket, 4 small M3 pan screws for the motor and
# 4 M4 pan screws with nuts for the base slots, all bright zinc.
product('B07D7P2DC3',(part('nema17-l','NEMA 17 · 42 mm motor L-bracket','Onyehn;stepper mount',mount,'Layout only · assumed envelope and holes, slots and gussets omitted'),5),
 (bundle('mount-fixings',(part('mount-m3','M3 × 6 mm · pan-head Phillips motor screw · zinc','Onyehn;fastener'),4),
   (part('mount-m4','M4 × 12 mm · pan-head Phillips screw · zinc','fastener;motor bracket'),4),(nut('nut-m4-zinc',4,' · zinc'),4)),5))
# Listing photo: two install options (long screws direct, or short screws + T-nuts).
product('B09QMGVX45',(part('ender-mount','Ender 3 · CNC aluminium Z motor mount for 2040','NEMA 17;stepper'),1),
 (part('csk-m5x25-ss','M5 × 25 mm · hex countersunk screw · stainless','fastener'),2),
 (part('csk-m5x10-ss','M5 × 10 mm · hex countersunk screw · stainless','fastener'),2),
 (part('t-nut-m5-zinc','M5 · drop-in hammer T-nut · zinc','t nuts;t-slot;2040'),2),
 (part('button-m3x6-ss','M3 × 6 mm · button head screw · stainless','fastener'),2),
 (part('socket-m3x12-ss','M3 × 12 mm · socket screw · stainless','fastener'),2))
# Listing: 4 brackets and 16 M4 mounting screws.
product('B0CCJC73D5',(part('nema23-l','NEMA 23 · steel motor bracket','stepper mount'),4),('mount-m4',16))
product('B0DY7FKZSV',(part('rail-2040','2040 · 1,000 mm V-slot extrusion','Seekliny;rail;20x40',[block(20,40,1000)],'Envelope only · no slots, unsuitable for mass calculation'),4),
 (bundle('seekliny-corners',
    (part('rail-inside','Concealed L connector','Seekliny;inside corner;slot bracket'),8),
    (part('rail-angle','Gusseted corner bracket','Seekliny;right angle;2040'),8),
    (part('rail-set-screw','Socket set screw','Seekliny;grub screw'),16),
    (part('rail-button-screw','Button head socket screw','Seekliny;rail fastener'),16),
    (part('rail-t-nut','Sliding T-nut · supplied with extrusion','Seekliny;rail;t nuts;t-slot'),16),
    (part('rail-key','L-shaped hex key','Seekliny;Allen wrench'),2)),1))
product('B088B756MY',(part('17hs4401','NEMA 17 · 17HS4401 stepper motor','motor;42mm',[block(42,42,38)],'42 × 42 × 38 mm motor body only · shaft omitted'),5),
 (part('stepper-lead','Stepper lead · PH2.0 6-pin to XH2.54 4-pin, 1 m','cable;motor lead'),5))
for sku,key,name,qty,shape in [
 ('B0BNL57QGL','pivot-shaft','8 × 150 mm · shaft',2,[cyl(8,150)]),
 ('B09PKD8QZZ','608-2rs','608-2RS · bearing',20,ring(22,8,7)),
 ('B0FX9SN3NG','pole-tube','8 × 6 × 600 mm · carbon fiber tube',2,ring(8,6,600)),
 ('B0CXP6992R','short-rod','8 × 300 mm · carbon fiber rod',2,[cyl(8,300)])]:
    product(sku,(part(key,name,'pivot;8mm',shape,'Nominal envelope · verify installed dimensions'),qty))
product('B08SMFM3Z6',*[(part('gt2-'+key,'GT2 · '+name,'timing belt;drive'),qty) for key,name,qty in [('belt','6 mm belt, 5 m stock',1),('pulley','20T pulley, 5 mm bore',4),('idler','20T idler, 5 mm bore',4),('spring','torsion tensioner spring',8),('clamp','clamp',4)]])
for sku,series in [('B0893CGLP7','XT90-S'),('B0747MW9RX','MR30'),('B08H7WZJND','Molex 51005/51006')]:
    product(sku,(bundle('pair-'+sku,*[(part(sku+'-'+gender,series+' · '+gender+' connector','plug'),1) for gender in ['male','female']]),5 if series=='XT90-S' else 10))
product('B0BN6MBR7X',*[(part('wago-'+v,'WAGO 221-'+v+' · lever connector','splice'),q) for v,q in [('2401',25),('412',25),('413',25),('415',15)]])
product('B07H5G7GC6',*[(part(f'terminal-{n}',f'{n}-pin · 5 mm PCB screw terminal','connector'),qty) for n,qty in [(2,50),(3,10)]])
product('B01MQ48T2V',*[(part('header-'+g,'2.54 mm · '+g+' 40-pin breakaway header','connector;40 pin'),10) for g in ['male','female']])
product('B0C6PM9KGY',(part('dupont','Dupont · 4-pin housing','2.54 mm'),None),(part('dupont-terminal','Dupont · female crimp terminal','2.54 mm;crimp pin'),None),
 (part('jst-xh','JST XH · 4-pin housing','crimp'),None),(part('xh-terminal','JST XH · crimp terminal','crimp pin'),None))
heatsink=lambda: once('stepstick-heatsink','StepStick · 9 × 9 × 5 mm aluminium heatsink','heat sink;A4988;DRV8825')
for sku,name,count in [('B07FZBZGZD','Omron SS-5GL2 · roller microswitch',5),('B0CM3C8KFT','AS5600 · magnetic encoder',4),('B07BND65C8','A4988 · StepStick driver',5),('B0B3884KGS','DRV8825 · stepper driver',5),('B08D5ZD528','ESP32 · DevKit V1 30-pin development board',3),('B0BGHM898B','QWORK · 50 × 50 mm mini gantry with four V-wheels',2),('B08SK2LNNV','8 mm shaft collar',10),('B096F1BJ7C','¼ oz adhesive weight',720)]:
    extras=[]
    if sku=='B0CM3C8KFT':
        extras=[(part('encoder-magnet','AS5600 · 5 × 2 mm diametric magnet','rotary;magnet;encoder'),4),(once('header-m7','2.54 mm · 7-pin male header','connector'),4)]
    if sku in ('B07BND65C8','B0B3884KGS'):
        extras=[(heatsink(),5)]
    product(sku,(part('unit-'+sku.lower(),name,';'.join(catalog[sku]['keywords'])),count),*extras)

for sku,label in [('B07XG3RM58','Black PLA'),('B0GLZ1L676','Black ABS'),('B0DPMCPTWB','Gradient PLA')]:
    product(sku,(part('filament-'+sku.lower(),label+' · 1.75 mm filament','material;filament'),1))
for sku in ['B06XCWHY1B','B00IJFUMUQ','B07RZXSJBM','B0BG6V4HV4','B08D6D1TKH','B0BJ86D1Q3','B07HGT44XY','B01KCPL3Z8','B01MCRY7OT','B01M7NWX7A']:
    row=catalog[sku]
    label={'B06XCWHY1B':'Female spade terminal · 6.35 mm, 16-14 AWG','B00IJFUMUQ':'Ideal Tan Twister splice','B07RZXSJBM':'PET braided sleeve','B0BG6V4HV4':'Heat-shrink tube assortment','B08D6D1TKH':'Treedix 30 AWG hookup wire · 6 colours','B0BJ86D1Q3':'JESSINIE 30 AWG wire-wrap wire · 8 colours','B07HGT44XY':'22 AWG silicone wire · red and black','B01KCPL3Z8':'18 AWG silicone wire · red and black','B01MCRY7OT':'16 AWG silicone wire · red and black','B01M7NWX7A':'16 AWG silicone wire · 10 colours'}[sku]
    key={'B01MCRY7OT':'wire-16','B01M7NWX7A':'wire-16-kit'}.get(sku,'unit-'+sku.lower())
    part(key,label,';'.join(row['keywords']))
    product(sku,(key,100 if sku=='B00IJFUMUQ' else None))
# GH1.25 kit photo: 2-6P 30 each, 7-8P 25, 9-10P 20, 250 crimp terminals.
gh=lambda n: once(f'gh{n}',f'JST GH-compatible · {n}-pin housing','GH1.25;connector')
product('B0DKBG1HP1',*[(gh(n),q) for n,q in [(2,30),(3,30),(4,30),(5,30),(6,30),(7,25),(8,25),(9,20),(10,20)]],
 (once('gh-terminal','JST GH-compatible · crimp terminal','GH1.25;crimp pin'),250))
# Listing: 180 pre-crimped leads (6 colours × 30), GH 2-6P and Dupont housings.
product('B087N4GY8Z',(part('unit-b087n4gy8z','GH1.25 to Dupont pre-crimped lead · 20 cm','pixhawk;cable'),180),*[(gh(n),None) for n in range(2,7)])
assert set(products)==set(catalog)
for row in json.loads((ROOT/'shop-orders.json').read_text()):
    if 'model' not in row: continue
    sku=row['sku']
    catalog[sku]=row
    entries=[]
    for item in [row, *row.get('extraModels', [])]:
        key=once(item['model'],item.get('componentName',item['name'].split(' · ')[0]),';'.join(item['keywords']))
        entries.append((key,item['perPack']))
    product(sku,*entries)
write(OUT/'boundary-library.json',dict(name='@hardware/cartpole',version='0.1.0',components=list(parts.values())))
write(ROOT/'hardware-packages.json',dict(version=1,packages=packages,products=products))
print(len(parts),'components,',sum('file' in p for p in parts.values()),'models,',len(products),'products')
if '--lightweight' in sys.argv:
    subprocess.run(['bun',str(ROOT.parent/'tools/rail-brep.ts')],check=True)
else:
    for script in ['detailed_hardware.py','step_previews.py']:
        subprocess.run(['uv','run','--python','3.12','--with','cadquery==2.8.0',str(ROOT.parent/'tools'/script)],check=True)
subprocess.run(['bun',str(ROOT.parent/'tools/component-thumbnails.ts')],check=True)
