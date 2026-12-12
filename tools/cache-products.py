"""Cache public product fields via a user-selected Foundation Dev Amazon tab."""
from pathlib import Path
import json, urllib.request, sys, time, re, concurrent.futures
root=Path(__file__).resolve().parents[1]
cache=root/'boundary/.product-cache'
cache.mkdir(exist_ok=True)
expression=(root/'tools/amazon-product.js').read_text().strip().strip(';')
def read(sku):
    token=(Path.home()/'Library/Application Support/com.foundationbrowser.foundation/mcp-token').read_text().strip()
    data=json.dumps(dict(jsonrpc="2.0",id=1,method="tools/call",params=dict(name='evaluate',arguments=dict(tabId=sys.argv[1],expression=expression.replace('SKU',sku))))).encode()
    req=urllib.request.Request('http://127.0.0.1:8788/',data,headers={'Authorization':'Bearer '+token,'Content-Type':'application/json'})
    return json.loads(json.load(urllib.request.urlopen(req,timeout=20))['result']['content'][0]['text'])
def download(image):
    if not re.fullmatch('[a-zA-Z0-9+_-]{5,40}',image):return False
    dest=cache/(image+'.jpg')
    if dest.exists():return True
    try:
        with urllib.request.urlopen('https://m.media-amazon.com/images/I/'+image+'.jpg',timeout=18) as r:
            data=r.read(14000000)
        if not data.startswith(b'\xff\xd8') or not data.endswith(b'\xff\xd9'):return False
        dest.write_bytes(data)
        return True
    except OSError:return False
def save(sku,info):
    photos=[i for i in info['images'] if download(i)]
    if photos:
        info['cached']=photos
        (cache/(sku+'.json')).write_text(json.dumps(info,ensure_ascii=False))
    print(sku,len(photos),len(info['images']),flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
    for p in json.loads((root/'boundary/bom-catalog.json').read_text())['parts']:
        sku=p['sku']
        if not re.fullmatch('B[A-Z0-9]{9}',sku):continue
        target=cache/(sku+'.json')
        if target.exists() and (json.loads(target.read_text()).get("galleryVersion")==3 or sku=="B0FX9SN3NG"):
            old=json.loads(target.read_text())
            if all((cache/(i+'.jpg')).exists() for i in old['images']):continue
            pool.submit(save,sku,old)
            continue
        try:
            d=read(sku)
            if d.get('status') in [403,429,503]:print('paused',d.get('status'));break
            if d.get('id')==sku and d.get('title') and d.get('images'):
                pool.submit(save,sku,d)
            else: print('check',sku,d.get('status'),d.get('id'),flush=True)
        except Exception as e:print(sku,type(e).__name__,flush=True);break
        time.sleep(.7)
