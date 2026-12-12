"""Join Amazon CSV exports locally. Never assign a mixed order total to a product."""
from pathlib import Path
from decimal import Decimal
import csv, json, argparse, os, html

def report(folder):
    products = json.loads((Path(__file__).resolve().parents[1]/'boundary/bom-catalog.json').read_text())['parts']
    names = {p['sku']: p['name'] for p in products}
    def read(name):
        with (folder/name).open(encoding='utf-8-sig') as f:
            return list(csv.DictReader(f))
    grouped = {}
    for item in read('Items.csv'):
        grouped.setdefault(item['Amazon order ID'], set()).add(item['ASIN'])
    result = []
    seen = set()
    for row in read('Orders.csv'):
        key = row['Amazon order ID']
        if key in seen or row['Note'].lower().startswith('cancel'):
            continue
        seen.add(key)
        ids = grouped.get(key, set())
        matched = sorted(ids.intersection(names))
        if not matched:
            continue
        total = row['Total (USD)']
        result.append((row['Order date'], key, total, len(ids)==len(matched), matched))
    esc = html.escape
    body = []
    for date, key, total, only, matches in result:
        links = ''.join(f'<div><a href="http://127.0.0.1:8794/shop?parts=%40amazon%2F{sku}">{esc(names[sku])}</a> · <a href="https://www.amazon.com/dp/{sku}">{sku}</a></div>' for sku in matches)
        body.append(f'<tr><td>{esc(date)}<br><a href="https://www.amazon.com/gp/your-account/order-details?orderID={esc(key)}">{esc(key)}</a></td><td>{links}</td><td>{("$"+esc(total)) if total else "—"}</td><td>{"Catalog only" if only else "Mixed"}</td></tr>')
    subtotal = sum(Decimal(r[2]) for r in result if r[3] and r[2])
    print(len(result),'orders,',len({s for r in result for s in r[4]}),'products,',sum(r[3] for r in result),'catalog-only orders')
    return f"""<!doctype html><meta charset="UTF-8"><meta name="referrer" content="no-referrer"><title>Hardware orders</title>
<style>body{{font:15px/1.55 system-ui;max-width:1100px;margin:3em auto;color:#24363b;padding:1em}}table{{border-collapse:collapse;width:100%}}td,th{{text-align:left;vertical-align:top;padding:.9em;border-bottom:1px solid #ddd}}td:first-child{{white-space:nowrap}}a{{color:#146c65}}input{{padding:.7em;width:90%;font:inherit}}</style>
<h1>Hardware orders</h1><p>{len(result)} matching orders · <b>${subtotal:,.2f}</b> across catalog-only orders in this export.</p>
<p>Order totals include the entire basket. Mixed baskets, including unrelated purchases, are excluded from the subtotal. This includes alternative hardware and materials. Refunds and individual line prices are unavailable. Filtering leaves the subtotal unchanged.</p>
<p>Product names open the local shop. ASINs and order numbers open Amazon.</p>
<input type="search" placeholder="Filter by product, ASIN or order" oninput="for(const r of document.querySelectorAll('tbody tr'))r.hidden=!r.textContent.toLowerCase().includes(this.value.toLowerCase())">
<table><thead><tr><th>Order</th><th>Catalog matches</th><th>Order total</th><th>Basket</th></tr></thead><tbody>{''.join(body)}</tbody></table>"""

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('folder',type=Path)
    folder = parser.parse_args().folder
    os.umask(0o077)
    with (folder/'Hardware orders.html').open('x',encoding='utf-8') as f:
        f.write(report(folder))
