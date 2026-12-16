"""Generate the standalone bootstrapping lesson alongside this script."""
from pathlib import Path

HTML = r"""<!doctype html>
<html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Bootstrapping the mean | Fun experiments</title>
<style>
*{box-sizing:border-box}body{margin:auto;max-width:1080px;padding:4vw 20px;background:#f5f4ee;color:#153740;font:16px/1.5 system-ui}
header,section,article{margin-bottom:18px}small{font-weight:750;letter-spacing:.12em;color:#007569}
h1{font:normal clamp(36px,5vw,62px)/1.08 Georgia;margin:12px 0}
h2,p{margin:6px 0}h2{font-size:18px}
section,article{background:white;border:1px solid #dedfd8;border-radius:16px;padding:20px}
.grid,section{display:grid;grid-template-columns:1fr 1fr;gap:16px}
section{grid-template-columns:1fr 1fr 1fr auto;align-items:center;background:#153740;color:white}
input,select,button{width:100%;font:inherit;accent-color:#76e3c8;margin-top:8px}
select,button{padding:10px;border:0;border-radius:7px;background:white;color:#153740}
button{background:#93efd2;font-weight:700;cursor:pointer}output{float:right;color:#93efd2;font-weight:bold}
svg{width:100%;display:block;margin:10px auto}strong{font-size:26px;display:block;font-variant-numeric:tabular-nums}
.stats{display:flex;gap:5%;flex-wrap:wrap;margin:16px 0;color:#007569}
.stats div:nth-child(2){color:#a3431e}
aside{border-left:4px solid #008476;background:#e4f3ed;padding:14px}
@media(max-width:760px){section,.grid{grid-template-columns:1fr}.grid{gap:0}article{padding:14px}}
</style>
<header><small>FUN EXPERIMENTS / STATISTICS</small>
<h1>How much does a mean move?</h1>
<p>Draw one sample. Reuse it to estimate how much the mean would vary across fresh samples.</p></header>
<section>
<label>Population<select id="pop"><option>Normal</option><option>Uniform</option><option>Exponential</option><option>Two groups</option></select></label>
<label>Sample size n <output id="count"></output><input type="range" id="size" min="5" max="500" step="5" value="100"></label>
<label>Resamples B <output id="boots"></output><input type="range" id="reps" min="10" max="5000" step="10" value="1000"></label>
<button id="draw">Draw new sample</button>
</section>
<div class="grid">
<article><small>01 / POPULATION</small><h2>Individual observations</h2>
<div id="population"></div><p id="description"></p></article>
<article><small>02 / ONE RANDOM SAMPLE</small><h2>What we get to observe</h2>
<div id="sample"></div><p id="summary"></p></article></div>
<article><small>03 / SAMPLING DISTRIBUTION</small>
<h2>How close are sample means to the population mean?</h2>
<p id="samplingMethod"></p>
<div class="stats"><div>Population mean μ<strong id="mu"></strong></div>
<div>Average of 2,000 means<strong id="center"></strong></div>
<div>SD of those means<strong id="spread"></strong></div></div>
<div id="sampling"></div>
<p>The solid green line marks μ. The dashed orange line marks the average of the simulated means. When the two nearly coincide, they overlap.</p>
<p id="near"></p>
<p><b>Try n = 5, 25, then 100.</b> The expected sample mean equals μ at every n. As n increases, the distribution narrows around μ because its standard deviation is σ/√n. An individual sample mean can still move farther away.</p>
</article>
<article><small>04 / BOOTSTRAP DISTRIBUTION</small>
<h2>Each entry is the mean of one resample</h2>
<p id="method"></p>
<div class="stats" aria-live="polite">
<div>Bootstrap SD<strong id="estimate"></strong></div>
<div>True standard error σ/√n<strong id="truth"></strong></div>
<div>Estimate / true value<strong id="ratio"></strong></div></div>
<div id="means"></div>
<p>The orange curve is a normal reference centered on the sample mean with width σ/√n. The dashed lines mark one theoretical standard error on either side. Small, skewed samples may look quite different.</p>
<p id="limit"></p></article>
<aside><b>Try it</b> Set n to 25, then 100. The true standard error halves. Keep n fixed and raise B from 10 to 5,000. The estimate settles down, but your original sample still matters. Draw another sample to see why.</aside>
<script>
const el=id=>document.getElementById(id);
function random(seed){
  return ()=>{
    seed=(Math.imul(1664525,seed)+1013904223)>>>0;
    return (seed+.5)/4294967296;
  };
}
const avg=a=>a.reduce((x,y)=>x+y,0)/a.length;
function sd(a, correction=1){
  const m=avg(a);
  return Math.sqrt(a.reduce((s,x)=>s+(x-m)**2,0)/(a.length-correction));
}
const fmt=x=>x.toFixed(3);
const normal=r=>Math.sqrt(-2*Math.log(r()))*Math.cos(2*Math.PI*r());
const models=[
  r=>50+10*normal(r),
  r=>50+Math.sqrt(12)*10*(r()-.5),
  r=>-10*Math.log(r()),
  r=>(r()<.5?35:65)+5*normal(r)
];
let seed=71, pool, sample;
function makePopulation(){
  const r=random(217), model=models[el('pop').selectedIndex];
  pool=Array.from({length:20000},()=>model(r));
  refresh();
}
function simulate(a,B,r,n=a.length){
  return Array.from({length:B},()=>{
    let sum=0;
    for(let j=0;j<n;j++) sum+=a[Math.floor(r()*a.length)];
    return sum/n;
  });
}
// Use probability per bin so samples of different sizes can be compared.
function histogram(id,data,lo,hi,k,color,ref){
  const bins=Array(k).fill(0), step=(hi-lo)/k;
  for(const x of data) bins[Math.max(0,Math.min(k-1,Math.floor((x-lo)/step)))]++;
  const density=x=>ref?step*Math.exp(-.5*((x-ref.m)/ref.se)**2)/(ref.se*Math.sqrt(2*Math.PI)):0;
  const peak=Math.max(Math.max(...bins)/data.length,density(ref?.m));
  const wide=ref||id==="sampling", W=wide?800:420, w=(W-60)/k, y=p=>158-145*p/peak;
  let s='<svg role="img" aria-label="'+id+' histogram, relative frequencies" viewBox="0 0 '+W+' 190">';
  bins.forEach((b,i)=>{
    const top=y(b/data.length);
    s+='<rect fill="'+color+'" x="'+(30+i*w)+'" y="'+top+'" width="'+(w-1)+'" height="'+(158-top)+'"><title>'+(id==='sampling'&&i===0?'Below '+fmt(lo+step):id==='sampling'&&i===k-1?'From '+fmt(lo+i*step)+' upward':fmt(lo+i*step)+' to '+fmt(lo+(i+1)*step))+' · '+b+' observations</title></rect>';
  });
  if(id==='sampling'){
    const mid=W/2, pos=30+(avg(data)-lo)/step*w;
    s+='<path stroke="#007569" stroke-width="4" d="M'+mid+' 6V158"/><path stroke="#c45122" stroke-width="3" stroke-dasharray="5 4" d="M'+pos+' 6V158"/>';
  }
  if(ref){
    let points=[];
    for(let i=0;i<=300;i++) points.push((30+(W-60)*i/300)+','+y(density(lo+(hi-lo)*i/300)));
    s+='<polyline fill="none" stroke="#c45122" stroke-width="3" points="'+points.join(' ')+'"/>';
    for(const x of [ref.m-ref.se,ref.m+ref.se]){
      const pos=30+(x-lo)/step*w;
      s+='<path stroke="#a3431e" stroke-width="2" stroke-dasharray="5 4" d="M'+pos+' 8V158"/>';
    }
  }
  for(let i=0;i<=4;i++) s+='<text text-anchor="middle" fill="#36535a" font-size="'+(wide?18:13)+'" x="'+(30+i*(W-60)/4)+'" y="179">'+(lo+i*(hi-lo)/4).toFixed(wide?2:1)+'</text>';
  el(id).innerHTML=s+'</svg>';
}
function refresh(){
  const n=+el('size').value,B=+el('reps').value,r=random(seed);
  sample=Array.from({length:n},()=>pool[Math.floor(r()*pool.length)]);
  const stats=simulate(sample,B,random(seed+10373));
  const sigma=sd(pool,0),se=sigma/Math.sqrt(n),m=avg(sample),est=sd(stats);
  const put=(id,value)=>el(id).textContent=value;
  put('count',n);put('boots',B);
  const lo=Math.floor(Math.min(...pool)),hi=Math.ceil(Math.max(...pool));
  histogram('population',pool,lo,hi,32,'#375979');
  histogram('sample',sample,lo,hi,32,'#008476');
  put('description','20,000 simulated values · Mean '+fmt(avg(pool))+' · Population SD σ = '+fmt(sigma));
  put('summary',n+' independent draws with replacement · Mean '+fmt(m)+' · Sample SD s = '+fmt(sd(sample)));
  put('method','Pick '+n+' values from the sample with replacement. Some appear several times, others disappear. Record the mean. Repeat for a total of '+B+' means, then calculate their standard deviation.');
  const mu=avg(pool), fresh=simulate(pool,2000,random(9187),n);
  const radius=sigma/5, close=fresh.filter(x=>Math.abs(x-mu)<=radius).length;
  put('samplingMethod','Draw 2,000 independent samples of '+n+' observations each, with replacement from the population. Plot one mean per sample. Changing B affects only the bootstrap below.');
  put('mu',fmt(mu));put('center',fmt(avg(fresh)));put('spread',fmt(sd(fresh)));
  histogram('sampling',fresh,mu-3*sigma,mu+3*sigma,161,'#375979');
  put('near',close+' of 2,000 means ('+(close/20).toFixed(1)+'%) fall within ±'+fmt(radius)+' of μ, a fixed distance of 0.2σ. The horizontal scale stays fixed as n changes. The outer bins include any values beyond the axis limits.');
  put('truth',fmt(sigma)+' / √'+n+' = '+fmt(se));put('estimate',fmt(est));put('ratio',fmt(est/se)+'×');
  const span=Math.max(4*se,...stats.map(x=>Math.abs(x-m)))*1.01;
  histogram('means',stats,m-span,m+span,41,'#008476',{m,se});
  put('limit','For this sample, as B grows the bootstrap SD approaches '+fmt(sd(sample,0)/Math.sqrt(n))+' = (s/√n) × √((n−1)/n). The sample spread only approximates the population spread, so even thousands of resamples can leave a gap.');
}
el('pop').onchange=makePopulation;
el('size').oninput=el('reps').oninput=refresh;
el('draw').onclick=()=>{seed++;refresh()};
makePopulation();
</script></html>
"""


if __name__ == "__main__":
    output = Path(__file__).with_name("index.html")
    output.write_text(HTML, encoding="utf-8")
    print(output)
