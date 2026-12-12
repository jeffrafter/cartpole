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

# A missing per-size count remains unknown, even when the box total is known.
product('B07YSV66Y5',(part('ruthex-m4-81','M4 × 8.1 mm · ruthex RX brass heat-set insert','heat insets;threaded insert;heatset;RX-M4x8.1',[cyl(5.4,8.1),cyl(6.3,2.85,.65),cyl(6.3,3.1,4.6),cyl(4,9,0,'remove')],'Ø6.3 × 8.1 mm envelope · illustrative relief bands, smooth nominal bore'),50))
groups=[]
for sizes in [(2,2.5,3),(4,5,6)]:
    refs=[]
    for d in sizes:
        refs.append((part(f'ktehloy-m{d}',f'M{d} · Ktehloy brass heat-set insert','heat insets;threaded insert;heatset',note='Measure length and outside diameter for this variant.'),None))
    groups.append((bundle('insert-sizes-'+str(sizes[0]),*refs),1))
product('B0CLKDPN65',(bundle('ktehloy-inserts',*groups),1))

# Layout proxies use explicit assumed head and washer dimensions. No threads.
for d in [2.5,3,4,5]:
    width,h={2.5:(5,2),3:(5.5,2.4),4:(7,3.2),5:(8,4)}[d]
    part(f'nut-m{d}',f'M{d} · hex nut','fastener;mount hardware',[(dict(kind='ngon',center=[0,0],radius=width/(3**0.5),sides=6),h,0,'add'),cyl(d,h+1,0,'remove')],note='Layout only · assumed flats and thickness, nominal bore.')
    if d>=4:
        part(f'washer-m{d}',f'M{d} · flat washer','fastener',ring(2*d,d+.4,1),'Approximate Ø and thickness · measure before fit checks')
for d,lengths,sku in [(3,[6,8,10,12,16,20,25,30],'B0D3X5CT2J'),(4,[6,8,10,12,16,20,25,30],'B0FG2D92BV'),(5,[8,10,12],'B0DZHKXHL5')]:
    bolts=[]
    for l in lengths:
        bolts.append((part(f'socket-m{d}x{l}',f'M{d} × {l} mm · socket screw',f'M{d}x{l};hex bolt;cap screw',
         [cyl(d,l),cyl({3:5.5,4:7,5:8.5}[d],d,l)],'Layout model · assumed head, smooth shank, no drive recess'),None))
    extras=[(f'nut-m{d}',None)] if d<5 else []
    if d>=4: extras.append((f'washer-m{d}',None))
    if d==5: extras.append((part('t-nut-m5','M5 · sliding T-nut','t nuts;t-slot;2020;extrusion', [block(10,6,2),block(6,6,2,2),cyl(5,5,0,'remove')],'Illustrative profile · confirm slot and nut dimensions'),None))
    product(sku,(bundle(f'm{d}-socket-sizes',*bolts),1),*extras)
product('B0CCPJTVL1',('nut-m4',None),*[(part(f'flat-m4x{l}',f'M4 × {l} mm · countersunk Phillips screw',f'flat head;M4x{l}',note='Confirm head diameter and angle.'),None) for l in [6,10,12,16,18,20]])
product('B0DPX1WG4R',('nut-m2.5',None),(part('socket-m2.5','M2.5 · socket screw','fastener',note='Length unknown'),None))
product('B08QF455PJ',*[(part('tap-'+d,d+' · self-tapping screw','fastener',note='Length unknown'),None) for d in ['M2.3','M2.6']])

mount=[block(50,50,3),block(50,3,42,3,-23.5),cyl(22,4,0,'remove')]
mount.extend(cyl(3.5,4,0,'remove',x,y) for x in (-15.5,15.5) for y in (-15.5,15.5))
product('B07D7P2DC3',(part('nema17-l','NEMA 17 · 42 mm motor L-bracket','Onyehn;stepper mount',mount,'Layout only · assumed envelope and holes, slots and gussets omitted'),5),
 (bundle('mount-fixings',(part('mount-m3','M3 · motor mount screw','Onyehn;fastener',note='Kit screw length and drive unknown.'),None),('nut-m3',None)),1))
product('B09QMGVX45',(part('ender-mount','Ender 3 · 2040 motor mount','NEMA 17;stepper'),None))
product('B0CCJC73D5',(part('nema23-l','NEMA 23 · steel motor bracket','stepper mount'),4))
product('B0DY7FKZSV',(part('rail-2040','2040 · 1,000 mm V-slot extrusion','Seekliny;rail;20x40',[block(20,40,1000)],'Envelope only · no slots, unsuitable for mass calculation'),4),
 (bundle('seekliny-corners',
    (part('rail-inside','Concealed L connector','Seekliny;inside corner;slot bracket'),8),
    (part('rail-angle','Gusseted corner bracket','Seekliny;right angle;2040'),8),
    (part('rail-set-screw','Socket set screw','Seekliny;grub screw'),16),
    (part('rail-button-screw','Button head socket screw','Seekliny;rail fastener'),16),
    (part('rail-t-nut','Sliding T-nut · supplied with extrusion','Seekliny;rail;t nuts;t-slot'),16),
    (part('rail-key','L-shaped hex key','Seekliny;Allen wrench'),2)),1))
product('B088B756MY',(part('17hs4401','NEMA 17 · 17HS4401 stepper motor','motor;42mm',[block(42,42,38)],'42 × 42 × 38 mm motor body only · shaft omitted'),5))
for sku,key,name,qty,shape in [
 ('B0BNL57QGL','pivot-shaft','8 × 150 mm · shaft',2,[cyl(8,150)]),
 ('B09PKD8QZZ','608-2rs','608-2RS · bearing',20,ring(22,8,7)),
 ('B0FX9SN3NG','pole-tube','8 × 6 × 600 mm · carbon fiber tube',2,ring(8,6,600)),
 ('B0CXP6992R','short-rod','8 × 300 mm · carbon fiber rod',2,[cyl(8,300)])]:
    product(sku,(part(key,name,'pivot;8mm',shape,'Nominal envelope · verify installed dimensions'),qty))
product('B08SMFM3Z6',*[(part('gt2-'+key,'GT2 · '+name,'timing belt;drive'),qty) for key,name,qty in [('belt','6 mm belt, 5 m stock',1),('pulley','20T pulley, 5 mm bore',4),('idler','idler',4),('spring','tensioner spring',8),('clamp','clamp',4)]])
for sku,series in [('B0893CGLP7','XT90-S'),('B0747MW9RX','MR30'),('B08H7WZJND','Molex 51005/51006')]:
    product(sku,(bundle('pair-'+sku,*[(part(sku+'-'+gender,series+' · '+gender+' connector','plug'),1) for gender in ['male','female']]),5 if series=='XT90-S' else 10))
product('B0BN6MBR7X',*[(part('wago-'+v,'WAGO 221-'+v+' · lever connector','splice'),None) for v in ['2401','412','413','415']])
product('B07H5G7GC6',*[(part(f'terminal-{n}',f'{n}-pin · 5 mm PCB screw terminal','connector'),qty) for n,qty in [(2,50),(3,10)]])
product('B01MQ48T2V',*[(part('header-'+g,'2.54 mm · '+g+' breakaway header','connector;40 pin'),None) for g in ['male','female']])
product('B0C6PM9KGY',(part('dupont','Dupont · connector','2.54 mm'),None),(part('jst-xh','JST XH · connector','crimp'),None))
for sku,name,count in [('B07FZBZGZD','Omron SS-5GL2 · roller microswitch',5),('B0CM3C8KFT','AS5600 · magnetic encoder',4),('B07BND65C8','A4988 · StepStick driver',5),('B0B3884KGS','DRV8825 · stepper driver',5),('B08D5ZD528','ESP32 · development board',None),('B0BGHM898B','QWORK · 50 × 50 mm mini gantry with four V-wheels',2),('B08SK2LNNV','8 mm shaft collar',10),('B096F1BJ7C','¼ oz adhesive weight',720)]:
    product(sku,(part('unit-'+sku.lower(),name,';'.join(catalog[sku]['keywords'])),count))

for sku,label in [('B07XG3RM58','Black PLA'),('B0GLZ1L676','Black ABS'),('B0DPMCPTWB','Gradient PLA')]:
    product(sku,(part('filament-'+sku.lower(),label+' · 1.75 mm filament','material;filament'),1))
for sku in ['B087N4GY8Z','B0DKBG1HP1','B06XCWHY1B','B00IJFUMUQ','B07RZXSJBM','B0BG6V4HV4','B08D6D1TKH','B0BJ86D1Q3','B07HGT44XY','B01KCPL3Z8','B01MCRY7OT','B01M7NWX7A']:
    row=catalog[sku]
    label={'B087N4GY8Z':'GH to Dupont lead','B0DKBG1HP1':'JST GH-compatible housing','B06XCWHY1B':'Female spade terminal','B00IJFUMUQ':'Ideal Tan Twister splice','B07RZXSJBM':'PET braided sleeve','B0BG6V4HV4':'Heat-shrink tube','B08D6D1TKH':'Treedix 30 AWG hookup wire','B0BJ86D1Q3':'JESSINIE 30 AWG hookup wire','B07HGT44XY':'22 AWG silicone wire','B01KCPL3Z8':'18 AWG silicone wire','B01MCRY7OT':'16 AWG silicone wire','B01M7NWX7A':'16 AWG silicone wire'}[sku]
    key='wire-16' if label.startswith('16 AWG') else 'unit-'+sku.lower()
    if key not in parts: part(key,label,';'.join(row['keywords']))
    product(sku,(key,None))
assert set(products)==set(catalog)
write(OUT/'boundary-library.json',dict(name='@hardware/cartpole',version='0.1.0',components=list(parts.values())))
write(ROOT/'hardware-packages.json',dict(version=1,packages=packages,products=products))
print(len(parts),'components,',sum('file' in p for p in parts.values()),'models,',len(products),'products')
if '--lightweight' in sys.argv:
    subprocess.run(['bun',str(ROOT.parent/'tools/rail-brep.ts')],check=True)
else:
    for script in ['detailed_hardware.py','step_previews.py']:
        subprocess.run(['uv','run','--python','3.12','--with','cadquery==2.8.0',str(ROOT.parent/'tools'/script)],check=True)
subprocess.run(['bun',str(ROOT.parent/'tools/component-thumbnails.ts')],check=True)
