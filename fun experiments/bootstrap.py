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
<article><small>03 / BOOTSTRAP DISTRIBUTION</small>
<h2>How do the mean and spread change with sample size?</h2>
<p id="method"></p>
<div class="stats" aria-live="polite">
<div>Bootstrap SD<strong id="estimate"></strong></div>
<div>True standard error σ/√n<strong id="truth"></strong></div>
<div>Estimate / true value<strong id="ratio"></strong></div></div>
<label>Sample size n <b id="current"></b><input style="accent-color:#007569" type="range" id="nearSize" min="5" max="500" step="5" value="100"></label>
<div class="stats" style="margin:8px 0"><div style="color:#213867">━ Population μ <b id="mu"></b></div><div style="color:#932252">┄ Sample mean x̄ <b id="observed"></b></div><div>Absolute gap <b id="gap"></b></div></div>
<div id="means"></div>
<p>Move the slider from 5 toward 500. The blue line stays fixed. The dashed pink line tracks the mean as you add observations. It tends toward μ over many draws, though individual steps can widen the gap. The bars show the bootstrap means.</p>
<p>The orange curve is a normal reference centered on the sample mean with width σ/√n. The thin orange dashed lines mark one theoretical standard error on either side. The axis stays fixed at μ ± 2σ. End bins include values beyond the scale.</p>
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
  const wide=!!ref, W=wide?800:420, w=(W-60)/k, y=p=>158-145*p/peak;
  let s='<svg role="img" aria-label="'+id+' histogram, relative frequencies" viewBox="0 0 '+W+' 190">';
  bins.forEach((b,i)=>{
    const top=y(b/data.length);
    s+='<rect fill="'+color+'" x="'+(30+i*w)+'" y="'+top+'" width="'+(w-1)+'" height="'+(158-top)+'"><title>'+(ref&&i===0?'Below '+fmt(lo+step):ref&&i===k-1?'From '+fmt(lo+i*step)+' upward':fmt(lo+i*step)+' to '+fmt(lo+(i+1)*step))+' · '+b+' observations</title></rect>';
  });
  if(ref){
    let points=[];
    for(let i=0;i<=300;i++) points.push((30+(W-60)*i/300)+','+y(density(lo+(hi-lo)*i/300)));
    s+='<polyline fill="none" stroke="#c45122" stroke-width="3" points="'+points.join(' ')+'"/>';
    for(const x of [ref.m-ref.se,ref.m+ref.se]){
      const pos=30+(x-lo)/step*w;
      s+='<path stroke="#a3431e" stroke-width="2" stroke-dasharray="5 4" d="M'+pos+' 8V158"/>';
    }
    const px=x=>30+(x-lo)/step*w;
    s+='<path d="M'+px(ref.mu)+' 3V158" stroke="#213867" stroke-width="5"/><path d="M'+px(ref.m)+' 3V158" stroke="white" stroke-width="5" stroke-dasharray="9 5"/><path d="M'+px(ref.m)+' 3V158" stroke="#932252" stroke-width="3" stroke-dasharray="9 5"/>';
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
  const mu=avg(pool);
  el('nearSize').value=n;
  put('current',n);put('mu',fmt(mu));put('observed',fmt(m));put('gap',fmt(Math.abs(m-mu)));
  put('truth',fmt(sigma)+' / √'+n+' = '+fmt(se));put('estimate',fmt(est));put('ratio',fmt(est/se)+'×');
  const span=2*sigma;
  histogram('means',stats,mu-span,mu+span,161,'#008476',{m,se,mu});
  put('limit','For this sample, as B grows the bootstrap SD approaches '+fmt(sd(sample,0)/Math.sqrt(n))+' = (s/√n) × √((n−1)/n). The sample spread only approximates the population spread, so even thousands of resamples can leave a gap.');
}
el('pop').onchange=makePopulation;
el('nearSize').oninput=()=>{el('size').value=el('nearSize').value;refresh()};
el('size').oninput=el('reps').oninput=refresh;
el('draw').onclick=()=>{seed++;refresh()};
makePopulation();
</script></html>
"""


if __name__ == "__main__":
    output = Path(__file__).with_name("index.html")
    output.write_text(HTML, encoding="utf-8")
    print(output)
