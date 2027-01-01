"""Turn the local records into one self-contained results explorer."""
from pathlib import Path
from statistics import median,mean,variance
import csv
import json

root = Path(__file__).resolve().parent


def load(name):
    with (root/(name+'.csv')).open(encoding='utf8') as f:
        return list(csv.DictReader(f))


def aggregate(name):
    groups = {}
    for z in load(name):
        label = z['n']+'-'+z['k']
        if name=='sensitivity': label += '-'+str(float(z['epsilon'])).removesuffix('.0')
        groups.setdefault(label,{}).setdefault(z['method'],[]).append(z)
    for ms in groups.values():
        for m,rows in ms.items():
            costs = [1e6*float(z['seconds'])/int(z['events']) for z in rows]
            events = sum(int(z['events']) for z in rows)
            p = sum(int(z['proposals']) for z in rows)
            ms[m] = [median(costs),p/events,min(costs),max(costs),len(rows)]
    return groups


data = {n:aggregate(n) for n in ['cohorts','results','sensitivity']}
cav = load('cavity')
cs = []
for m in ('direct','probe1','probe4','integrated4'):
    rows = [z for z in cav if z['method']==m]
    v = variance(float(z['estimate']) for z in rows)
    sec = mean(float(z['seconds']) for z in rows)
    cs.append([sec*1e6,v,mean(float(z['estimate']) for z in rows),sec*v])
data['survival'] = cs
page = r'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Who meets next? · Simulation pilot</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f4f3ed;color:#132f3e;font:16px/1.53 system-ui,sans-serif}
main,header div{max-width:1040px;padding:12px 32px;margin:auto}header{background:#103246;color:#fdfbf4;border-top:6px solid #efb677}
header div{padding-top:32px;padding-bottom:30px}header p{max-width:760px;color:#d8e9eb;margin-bottom:0}
h1,h2{font-family:Georgia,serif;font-weight:400;line-height:1.12;letter-spacing:-.025em}h1{font-size:clamp(37px,6vw,63px);margin:12px 0}
h2{font-size:29px;margin:0 0 12px}small,.kicker{font-weight:650;font-size:12px;letter-spacing:.12em;text-transform:uppercase}
.kicker{color:#fed098}section{padding:26px 0;border-bottom:1px solid #c2ced1}button,select{color:inherit;font:inherit;background:white;border:1px solid #b3c5c7;border-radius:5px;padding:8px 12px}
button{cursor:pointer}button[aria-pressed=true]{background:#15455d;color:white;border-color:#15455d}button:focus-visible,select:focus-visible,input:focus-visible{outline:3px solid #cb8033;outline-offset:3px}
.flex{display:flex;flex-wrap:wrap;gap:9px;align-items:end}.controls{margin:20px 0;gap:18px}label{font-size:14px;font-weight:650}select{display:block;margin-top:5px}
.panel{background:#fffefa;padding:22px 24px;margin:20px 0;border:1px solid #d8dedb;border-radius:10px}
.barline{display:grid;grid-template-columns:180px minmax(25px,1fr) 100px;align-items:center;gap:14px;margin:17px 0;font-size:15px}
.track{background:#e9eeeb;height:22px;position:relative;border-radius:3px}.bar{height:100%;border-radius:3px;background:#7292a3;min-width:1px}.best{background:#007968}
.num,output{font-variant-numeric:tabular-nums;text-align:right}.num{font-weight:650}.big{font:40px Georgia;color:#00695c}
.muted{font-size:14px;color:#485f6c}.out{font-weight:600;color:#006959;line-height:1.45;margin-bottom:0}a{color:#065c71}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:30px}input{accent-color:#007968;width:100%;display:block;margin:12px 0}
table{border-collapse:collapse;width:100%;font-size:15px}td,th{padding:10px 12px;border-bottom:1px solid #d8dedb;text-align:right;font-variant-numeric:tabular-nums}
th:first-child,td:first-child{text-align:left;padding-left:0}th{font-size:13px}footer{margin:26px 0 42px}#controlText{min-height:2em}
@media(max-width:670px){main,header div{padding-left:17px;padding-right:17px}.panel{padding:15px}.grid{grid-template-columns:1fr;gap:10px}
.barline{grid-template-columns:minmax(30px,1fr) 83px;gap:6px}.barline span:first-child{grid-column:1/3}td,th{padding:7px;font-size:13px}button{font-size:14px}}
</style></head><body>
<header><div><span class="kicker">Grand Tensor Theory &nbsp; / &nbsp; Research pilot</span>
<h1>Who meets next?</h1><p>Compare ways of sampling group meetings when every participant has a clock that resets after a meeting. An eight-person meeting can be proposed without listing all possible groups.</p></div></header>
<main>
<section><h2>How much work does a meeting cost?</h2>
<div id="tabs" class="flex"><button data-s="cohorts">Stronger comparators</button><button data-s="results">Initial experiment</button><button data-s="sensitivity">Window sensitivity</button></div>
<div class="flex controls"><label>Participants and group size<select id="pool"></select></label>
<label id="size" hidden>Window multiplier<select id="width"><option>0.5</option><option>1</option><option>2</option><option selected>4</option><option>8</option><option>16</option></select></label>
<label>Measure<select id="metric"><option value="0">Microseconds per meeting</option><option value="1">Proposals per meeting</option></select></label></div>
<div class="panel" aria-live="polite"><small id="headline"></small><div id="bars"></div><div id="readout" class="out"></div><p class="muted" id="controlText"></p></div>
<p class="muted" id="desc"></p>
<p class="muted">All bars start at zero. Green marks the lowest value. Each experiment used its own seeds. Timings include setup and candidate processing. These are local Python implementations on one computer. No published package was timed.</p>
</section>
<section><h2>When do duplicates dominate?</h2>
<p>Suppose all active participants are equally available and all others have zero weight. Draw people independently. A meeting requires distinct participants. This calculation isolates the cost of repeated names.</p>
<div class="grid panel"><div><label>Group size &nbsp; <output id="ko"></output><input type="range" min="2" max="16" value="8" id="k"></label>
<label>Active people &nbsp; <output id="so"></output><input type="range" min="8" max="512" value="8" id="s"></label>
<div class="flex"><button id="rare">Just enough people</button><button id="many">512 active</button></div></div>
<div aria-live="polite"><small>Expected attempts per valid group</small><div id="attempts" class="big"></div><p id="chance"></p>
<span class="muted">The probability of a valid draw is the product of 1 − j / s for j from 0 to k − 1. An exact weighted-subset sampler can remove this cost.</span></div></div></section>
<section><h2>Can we estimate a person's rhythm more efficiently?</h2>
<p>For 24 participants meeting in triples, estimate the chance that a particular person has no further meeting by time one. A direct run stops at the first such meeting. The other methods suppress that person and probe their changing opportunity to meet.</p>
<div style="overflow-x:auto"><table><thead><tr><th>Method</th><th>Survival</th><th>μs per run</th><th>Variance</th><th>Efficiency</th></tr></thead><tbody id="cavity"></tbody></table></div>
<p class="muted">4,000 trials per method, one fixed starting configuration. Efficiency divides the direct estimator's variance × mean elapsed time by the same quantity for each method. A slower individual run can need fewer repetitions for comparable precision.</p></section>
<footer class="muted"><a href="../paper/main.pdf">GTT-REN-015</a> · <a href="../research-archive/research-brief.md">Research assessment</a> &nbsp; · &nbsp; <a href="README.md">Reproduction guide</a> &nbsp; · &nbsp; <a href="https://github.com/AI-MathPhys/grand-tensor-theory/tree/main/papers/REN-renewal-dynamics/REN-014-individual-rhythms">REN-014 manuscript</a></footer>
</main>
<script>
const data=__DATA__,by=id=>document.getElementById(id),names={global:'Global scalar cap',window_max:'Rolling scalar cap',window_product:'Full weighted table',budget_product:'Strict weighted table',cohort:'Fixed cohorts',capped:'Budgeted cohorts',dp:'Exact distinct table'};
let view='cohorts';
const fmt=(x,d=2)=>x.toLocaleString('en-US',{minimumFractionDigits:d,maximumFractionDigits:d});
function draw(){
const idx=+by('metric').value,key=by('pool').value+(view==='sensitivity'?'-'+by('width').value:'');
const items=Object.entries(data[view][key]).sort((a,b)=>a[1][idx]-b[1][idx]);
const low=items[0][1][idx],high=items[items.length-1][1][idx];
by('headline').textContent=idx?'Candidates divided by accepted events':'Median elapsed time per accepted meeting (μs)';
by('bars').innerHTML=items.map(([m,v],i)=>'<div class="barline"><span>'+names[m]+'</span><div class="track"><div class="bar '+(i?'':'best')+'" style="width:'+100*v[idx]/high+'%"></div></div><span class="num">'+fmt(v[idx],idx?3:2)+'</span></div>').join('');
by('readout').textContent=names[items[0][0]]+' had the lowest '+(idx?'proposal count per meeting.':'median time per meeting.');
const v=items[0][1];
by('controlText').textContent=idx?'Proposals include rejected and repeated-name attempts. Lower counts can come with more table maintenance.':'Across '+v[4]+' runs the fastest method ranged from '+fmt(v[2])+' to '+fmt(v[3])+' μs per accepted meeting.';
}
function switchTo(which){
view=which;
document.querySelectorAll('[data-s]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.s===view));
const keys=[...new Set(Object.keys(data[view]).map(k=>k.split('-').slice(0,2).join('-')))];
by('pool').innerHTML=keys.map(k=>'<option value="'+k+'">'+fmt(+k.split('-')[0],0)+' people · groups of '+k.split('-')[1]+'</option>').join('');
by('pool').value=view==='cohorts'?'8192-8':'512-8';
by('size').hidden=view!=='sensitivity';
by('desc').textContent={cohorts:'Full tables track one weight per person. Cohorts share bounds for people with similar last-meeting times. The budgeted version refreshes when too much has changed. The distinct table rules out duplicates. Only measured configurations appear.',results:'Global and rolling caps propose groups uniformly. Weighted methods favor more available people. The strict version spends more time refreshing those weights.',sensitivity:'The width multiplier sets the time between refreshes, divided by 4.5 times group size. A wide interval cuts refresh work but increases rejections. Five trials per setting.'}[view];
draw();
}
function collision(){
const k=+by('k').value;by('s').min=k;const s=Math.max(k,+by('s').value);by('s').value=s;
by('ko').value=k;by('so').value=s;let p=1;for(let j=1;j<k;j++)p*=1-j/s;
by('attempts').textContent=fmt(1/p,3);by('chance').textContent=fmt(100*p,p<.001?5:2)+'% of independent draws contain no repeats.';
}
document.querySelectorAll('[data-s]').forEach(b=>b.onclick=()=>switchTo(b.dataset.s));
for(const id of ['pool','width','metric'])by(id).onchange=draw;
for(const id of ['s','k'])by(id).oninput=collision;
by('rare').onclick=()=>{by('s').value=by('k').value;collision()};
by('many').onclick=()=>{by('s').value=512;collision()};
by('cavity').innerHTML=data.survival.map((v,j)=>'<tr><td>'+['Direct','Probes ×1','Probes ×4','Partner average ×4'][j]+'</td><td>'+fmt(v[2],4)+'</td><td>'+fmt(v[0])+'</td><td>'+fmt(v[1],4)+'</td><td>'+fmt(data.survival[0][3]/v[3])+'×</td></tr>').join('');
switchTo(view);collision();
</script></body></html>'''
(root/'explorer.html').write_text(page.replace('__DATA__',json.dumps(data)),encoding='utf8',newline='\n')
