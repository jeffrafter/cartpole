"""Build a local item-level report from an Amazon data export."""

import csv, io, json, os, sys, zipfile
from decimal import Decimal
from html import escape
from pathlib import Path
from urllib.parse import quote

archive = Path(sys.argv[1])
catalog = {
    p["sku"]: p["name"]
    for p in json.loads(
        (Path(__file__).resolve().parents[1] / "boundary/bom-catalog.json").read_text()
    )["parts"]
}
possible = {
    "B09PYW1HC9": "38-pin breakout",
    "B07QCP2451": "ESP32S",
    "B0FVG77HZV": "1000 µF 35 V capacitor",
}
with (
    zipfile.ZipFile(archive) as z,
    z.open("Your Amazon Orders/Order History.csv") as raw,
):
    items = [
        r
        for r in csv.DictReader(io.TextIOWrapper(raw, encoding="utf-8-sig"))
        if (r["ASIN"] in catalog or r["ASIN"] in possible)
        and r["Shipment Status"].startswith("Shipped")
        and r["Currency"] == "USD"
    ]


def table(names):
    rows = []
    ids = set()
    subtotal = Decimal(0)
    for r in sorted(items, key=lambda r: r["Order Date"], reverse=True):
        sku = r["ASIN"]
        if sku not in names:
            continue
        ids.add(r["Order ID"])
        qty = int(r["Original Quantity"])
        price, tax, shipping, discount, total = [
            Decimal(r[k].strip("'"))
            for k in (
                "Unit Price",
                "Unit Price Tax",
                "Shipping Charge",
                "Total Discounts",
                "Total Amount",
            )
        ]
        if total != qty * (price + tax) + shipping + discount:
            raise ValueError("Check line total for " + sku)
        subtotal += total
        link = (
            "http://127.0.0.1:8794/shop?parts=%40amazon%2F" + quote(sku)
            if names is catalog
            else "https://www.amazon.com/dp/" + quote(sku)
        )
        rows.append(f"""<tr><td><a href="https://www.amazon.com/gp/your-account/order-details?orderID={quote(r["Order ID"])}">{escape(r["Order Date"][:10])}</a></td>
<td><a href="{link}">{escape(names[sku])}</a> · {escape(sku)}</td><td>{qty}</td><td>{price:.2f}</td><td>{tax * qty:.2f}</td><td>{shipping:.2f}</td><td>{discount:.2f}</td><td>{total:.2f}</td></tr>""")
    print(len(rows), len(ids), subtotal)
    return f"""<p>{len(ids)} orders · {len(rows)} lines · <strong>${subtotal:.2f}</strong></p>
<table><thead><tr><th>Order date</th><th>Product</th><th>Packs</th><th>Unit price</th><th>Tax</th><th>Shipping</th><th>Discount</th><th>Total</th></tr></thead><tbody>{"".join(rows)}</tbody></table>"""


page = (
    """<!doctype html><meta charset=utf-8><title>Cartpole purchases</title><style>body{font:15px system-ui;color:#243933;max-width:1200px;margin:5% auto}a{color:#11694f}table{width:100%;border-collapse:collapse;text-align:right;font-variant-numeric:tabular-nums}td,th{padding:10px;border-bottom:1px solid #ddd}td:nth-child(-n+2){text-align:left}td:first-child{white-space:nowrap}</style>
<h1>Cartpole catalog purchases</h1><p>Shipped USD purchases in the export, before refunds. Includes spare parts and full kits. Installed cost will differ. Dates open Amazon orders.</p>"""
    + table(catalog)
    + "<h2>Possible electronics matches</h2><p>Excluded from the catalog total.</p>"
    + table(possible)
)
os.umask(0o077)
with (archive.parent / "Cartpole hardware purchases.html").open(
    "x", encoding="utf-8"
) as f:
    f.write(page)
