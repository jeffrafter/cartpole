"""Generate a reproducible parameter sweep and a self-contained response plot."""

import argparse
import csv
import json
from pathlib import Path
import mujoco
from boundary_motor import Motors


def sweep(path, joint, count, seed):
    model = mujoco.MjModel.from_xml_path(str(path))
    sim = Motors(model, mujoco.MjData(model), path)
    nominal = sim.step_response(joint)
    config = sim.profiles[joint]
    report = []
    for n in range(seed, seed + count):
        sim.reset(n)
        result = sim.step_response(joint, seed=n)
        row = {
            "seed": n,
            **{key: sim.profiles[joint][key] for key in config["ranges"]},
            **result["metrics"],
        }
        report.append((row, result))
    destination = path.with_suffix(".sweep")
    with Path(str(destination) + ".csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=report[0][0])
        writer.writeheader()
        writer.writerows(row for row, _ in report)

    # Show first 600 ms. Metrics use the complete two second trajectory.
    def curve(result):
        return [
            [
                round(t * 1000, 3),
                round((x - result["positions"][0]) / config["stepSize"] * 100, 4),
            ]
            for t, x in zip(result["times"], result["positions"])
            if t <= 0.60001
        ][:: max(1, round(0.002 / model.opt.timestep))]

    peaks = [r["overshootPct"] for r, _ in report]
    passed = sum(p <= config["overshootPct"] for p in peaks)
    print("Overshoot within target", passed, "of", count, "max", max(peaks))
    data = dict(
        nominal=curve(nominal),
        target=config["overshootPct"],
        passed=passed,
        trials=[dict(params=row, curve=curve(response)) for row, response in report],
    )
    html = """<!doctype html><meta charset=utf-8><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Boundary · Step response</title>
<style>body{background:#101b24;color:#edf4f5;max-width:920px;margin:6vh auto;padding:0 20px;font:16px/1.5 system-ui}small,p{color:#b0c6d4}h1{font-size:32px;margin:8px 0}svg{width:100%;background:#142532;border-radius:14px}input{width:100%;accent-color:#40e2c2}button{background:#21445b;color:white;border:0;padding:10px;border-radius:7px;cursor:pointer}output{display:block;font-variant-numeric:tabular-nums;margin:10px 0}</style>
<small>BOUNDARY &nbsp; / &nbsp; MUJOCO SIMULATION</small><h1>Position step response</h1>
<p id="summary"></p><svg viewBox="0 0 780 336" role="img" aria-label="Percent of commanded step over milliseconds"></svg>
<p><span style="color:#4ae8c9">Selected trial</span> · White nominal · Blue randomized · Gold overshoot limit</p>
<label>Trial <input type=range min=0 value=0 id="trial"></label>
<button id="worst">Show largest overshoot</button><output></output>
<small>Two-second measurements. The chart shows the first 600 ms. The connected load and controller parameters determine the response. This is a simulated test, not a hardware measurement.</small>
<script>
const data=DATA, $=s=>document.querySelector(s), trials=data.trials;
$('#trial').max=trials.length-1;
$('#summary').textContent=data.passed+' of '+trials.length+' trials stayed within '+data.target+'% overshoot.';
const hi=Math.max(120,...trials.map(t=>105+t.params.overshootPct)),x=t=>56+t*1.16,y=v=>295-265*v/hi;
const line=(p,color,w,opacity=1)=>'<polyline fill="none" stroke="'+color+'" stroke-width="'+w+'" opacity="'+opacity+'" points="'+p.map(([t,v])=>x(t)+','+y(v)).join(' ')+'"/>';
let html='';
for(let v of [0,25,50,75,100])html+=line([[0,v],[600,v]],'#375060',1)+'<text x="9" y="'+(y(v)+4)+'" fill="#bbcddd" font-size="13">'+v+'%</text>';
for(let t=0;t<=600;t+=100)html+='<text x="'+x(t)+'" y="319" text-anchor="middle" fill="#bbcddd" font-size="13">'+t+' ms</text>';
html+=trials.map(t=>line(t.curve,'#6ca6ff',1,.045)).join('')+line([[0,100+data.target],[600,100+data.target]],'#f2bf69',1.4)+line(data.nominal,'white',2);
$('svg').innerHTML=html+'<g id="selected"></g>';
function render(){const r=trials[$('#trial').value];$('#selected').innerHTML=line(r.curve,'#4ae8c9',2.8);$('output').textContent=Object.entries(r.params).map(([k,v])=>k+' '+(v===null?'unresolved':Number(v.toFixed(4)))).join('  ·  ')}
$('#trial').oninput=render;$('#worst').onclick=()=>{$('#trial').value=trials.indexOf(trials.reduce((a,b)=>a.params.overshootPct>b.params.overshootPct?a:b));render()};render();
</script>"""
    Path(str(destination) + ".html").write_text(
        html.replace(
            "=DATA,",
            "=" + json.dumps(data, allow_nan=False).replace("<", "\\u003c") + ",",
        )
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "--xml",
        type=Path,
        default=Path(__file__).parent / "controllers/robstride-02.xml",
    )
    p.add_argument("--joint", default="fixture_to_load")
    p.add_argument("--count", type=int, default=256)
    p.add_argument("--seed", type=int, default=0)
    args = p.parse_args()
    if args.count < 1:
        p.error("Provide a positive trial count")
    sweep(args.xml, args.joint, args.count, args.seed)
