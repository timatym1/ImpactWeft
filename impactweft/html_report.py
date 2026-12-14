"""Self-contained HTML/SVG dependency impact viewer."""
import html
import json
from pathlib import Path


def render_html(report: dict) -> str:
    impact = report.get("change_impact") or {}
    nodes = [{"id": path, "depth": 0, "kind": "changed"} for path in impact.get("changed_files", [])]
    for proof in impact.get("impact_evidence", []):
        nodes.append({"id": proof["file"], "depth": proof["depth"], "kind": "dependent"})
    edges = []
    for proof in impact.get("impact_evidence", []):
        for edge in proof.get("chain", []):
            edges.append([edge["target"], edge["source"]])
    payload = json.dumps({"nodes": nodes, "edges": edges}, ensure_ascii=True).replace("</", "<\\/")
    title = html.escape(report.get("repository", "ImpactWeft"))
    page = """<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ImpactWeft</title>
<style>
:root{color-scheme:dark;font:15px system-ui;background:#10151f;color:#e8edf5}
body{margin:0;padding:28px}h1{margin:0 0 6px}.muted{color:#a8b3c7}
#graph{width:100%;min-height:420px;border:1px solid #344054;border-radius:14px;background:#151d2b;margin-top:20px}
.node rect{rx:8;stroke-width:1.5}.node text{fill:#f8fafc;font-size:12px}
.changed rect{fill:#7f1d1d;stroke:#f87171}.dependent rect{fill:#1e3a5f;stroke:#60a5fa}
.edge{stroke:#8492a6;stroke-width:1.5;fill:none}#details{padding:14px;background:#1b2636;border-radius:10px;white-space:pre-wrap}
button{background:#26364b;color:#fff;border:1px solid #52647d;padding:8px 12px;border-radius:8px;cursor:pointer}
@media(max-width:600px){body{padding:16px}#graph{min-height:360px}}
</style>
<h1>ImpactWeft</h1><p class="muted">Static import impact · __TITLE__ · __COUNT__ nodes</p>
<button id="fit" type="button">Reset layout</button><p id="details">Select a file to inspect its impact depth.</p>
<svg id="graph" role="img" aria-label="Dependency impact graph"></svg>
<script>
const data=__DATA__,svg=document.getElementById('graph'),ns='http://www.w3.org/2000/svg';
function el(tag,attrs,parent){const n=document.createElementNS(ns,tag);Object.entries(attrs).forEach(([k,v])=>n.setAttribute(k,v));(parent||svg).appendChild(n);return n}
function draw(){
 svg.replaceChildren();const w=Math.max(svg.clientWidth,700),row=72,left=24;
 const maxDepth=Math.max(1,...data.nodes.map(n=>n.depth));
 svg.setAttribute('viewBox','0 0 '+w+' '+Math.max(300,data.nodes.length*row+40));
 const pos=new Map();
 data.nodes.forEach((n,i)=>pos.set(n.id,{x:left+n.depth*Math.max(210,(w-260)/(maxDepth+1)),y:30+i*row}));
 data.edges.forEach(pair=>{const p=pos.get(pair[0]),q=pos.get(pair[1]);if(p&&q)el('path',{d:'M '+(p.x+190)+' '+(p.y+20)+' C '+(p.x+220)+' '+(p.y+20)+', '+(q.x-30)+' '+(q.y+20)+', '+q.x+' '+(q.y+20),class:'edge'})});
 data.nodes.forEach(n=>{
  const p=pos.get(n.id),g=el('g',{class:'node '+n.kind,transform:'translate('+p.x+','+p.y+')',tabindex:'0',role:'button','aria-label':n.id});
  el('rect',{width:190,height:42},g);
  const t=el('text',{x:10,y:25},g);t.textContent=n.id.length>26?'…'+n.id.slice(-23):n.id;
  const show=()=>{document.getElementById('details').textContent=n.id+String.fromCharCode(10)+'Depth: '+n.depth+String.fromCharCode(10)+'Type: '+n.kind};
  g.addEventListener('click',show);
  g.addEventListener('keydown',event=>{if(event.key==='Enter'||event.key===' '){event.preventDefault();show()}});
 });
}
document.getElementById('fit').addEventListener('click',draw);draw();
</script></html>"""
    return page.replace("__TITLE__", title).replace("__COUNT__", str(len(nodes))).replace("__DATA__", payload)


def write_html(report: dict, destination: Path) -> Path:
    destination = destination.expanduser()
    if destination.suffix.lower() != ".html":
        destination = destination / "impactweft-impact.html"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(render_html(report), encoding="utf-8")
    return destination
