<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>About me · Premkumar Vemula</title>
<style>
*{box-sizing:border-box}
body{margin:auto;width:min(1100px,89%);background:#faf6eb;color:#143b38;font:17px/1.6 system-ui,sans-serif}
a{color:inherit;text-underline-offset:5px}
a:hover,summary:hover{color:#af421e}
nav,footer,.controls{display:flex;align-items:center;gap:1.4rem;font-weight:600;font-size:.9rem}
nav,footer{padding:24px 0;border-bottom:1px solid #b8c6b9}
nav a:first-child,footer a:first-child{margin-right:auto}
nav a{text-decoration:none}
header,section{display:grid;align-items:center;grid-template-columns:1.25fr 1fr;gap:7%;padding:70px 0}
small{font:bold .78rem monospace;text-transform:uppercase;letter-spacing:.13em;color:#a54020}
h1,h2,blockquote{font:normal clamp(4rem,8.1vw,6.7rem)/.95 Georgia,serif;letter-spacing:-.065em;margin:22px 0}
h1 i{color:#bd5027}
blockquote{font-size:clamp(1.4rem,2.5vw,2rem);line-height:1.23;letter-spacing:-.035em;font-style:italic;margin:30px 0}
p{max-width:51ch}
figure{margin:0 auto;width:90%;max-width:380px;background:white;padding:12px;transform:rotate(3deg);box-shadow:0 14px 38px #26382622;position:relative}
figure:before{content:"";position:absolute;width:32%;height:33px;top:-15px;left:34%;background:#f1cb72bc;transform:rotate(-8deg)}
figure img{width:100%;aspect-ratio:4/5;object-fit:cover;display:block}
figcaption{font:italic 1.2rem Georgia;text-align:center;padding:15px 0 5px}
.controls{justify-content:center;margin-top:32px;gap:22px}
button{background:transparent;color:inherit;border:1px solid;border-radius:50%;width:46px;height:46px;font-size:22px;cursor:pointer}
button:hover{background:#143b38;color:white}
article{padding:clamp(26px,5vw,64px);background:#103e3d;color:#faf6eb;border-radius:6px}
article small{color:#ffbe88}
h2{font-size:clamp(2.5rem,5vw,4.5rem);letter-spacing:-.05em;line-height:1.05}
article p{max-width:66ch}
article a:hover{color:#ffbe88}
section{grid-template-columns:2fr 3fr;align-items:start}
details{border-top:1px solid #b8c6b9;padding:18px 0}
summary{cursor:pointer;font:1.55rem Georgia}
footer{border-top:1px solid #b8c6b9}
footer img{width:42px;height:42px;border-radius:50%;vertical-align:middle;margin-right:8px}
@media(max-width:800px){header,section{grid-template-columns:1fr;gap:40px;padding:40px 0}h1{font-size:clamp(3rem,14vw,6rem)}nav,footer{gap:14px;font-size:.81rem}figure{max-width:335px}}
@media(prefers-reduced-motion:no-preference){figure{transition:transform .35s}figure:hover{transform:rotate(0)}html{scroll-behavior:smooth}}
</style>
</head>
<body id="top">
<nav><a href="index.html">← Blog</a><a href="#travel">Travel</a><a href="#interests">Interests</a><a href="#contact">Connect</a></nav>
<main>
<header>
<div>
<small>Hello from Houston, Texas</small>
<h1>Premkumar<br><i>Vemula</i></h1>
<blockquote>I code to declutter data.<br>I endure to declutter my mind.</blockquote>
<p>I’m a mechanical engineer who found his way into data science. At ExxonMobil, I work on oil and gas problems that let me use two subjects I’ve loved for years, math and physics.</p>
<p>Outside work, I run, swim and plan trips with my wife, Shradha. We both love to eat, which explains at least some of the running.</p>
<a href="index.html">Read my writing ↗</a>
</div>
<div role="group" aria-label="Travel photos from Instagram">
<figure><img id="photo" src="images/agra.jpg" alt="Shradha and me posing in front of the Taj Mahal"><figcaption aria-live="polite">Two tourists in Agra</figcaption></figure>
<div class="controls"><button aria-label="Previous photo">←</button><span>01 / 04</span><button aria-label="Next photo">→</button></div>
</div>
</header>
<article id="travel">
<small>Travel notes · Philippines</small>
<h2>Whose idea was it to<br> swim with sharks?</h2>
<p>For our first wedding anniversary, Shradha and I wanted to take our first international trip together. I’d seen a few reels of the Philippines. Cliff jumping? Swimming with whale sharks in Oslob? I wondered if Shradha would be up for it. I also wondered if I should be looking for something a little more romantic.</p>
<p>In the end, she was the one who had to convince me.</p>
<p>We went from snorkeling in Moalboal to diving in El Nido. Now I have a very modest ambition. I’d like to dive at every dive spot in the world.</p>
<a href="https://www.instagram.com/stories/highlights/17971742777964939/">Watch our Philippines highlights ↗</a>
</article>
<section id="interests">
<div><small>On my mind</small><h2>Things I keep coming back to</h2></div>
<div>
<details open><summary>What actually caused it?</summary>
<p>If a well produces more oil after we change something, how much of that improvement can we take credit for? I write about causal inference because I love questions like this.</p>
<a href="Causal%20Analysis/Why%20Causal%20Inference.html">Start with causal inference →</a></details>
<details><summary>How do you spot a leaking pump?</summary>
<p>My mechanical engineering side wants to know what’s happening inside the pump. My data science side wants to know how much we can infer from a handful of sensors.</p>
<a href="Causal%20Analysis/hydraulic-leakage.html">Explore my Bayesian network project →</a></details>
<details><summary>Can I play with the math?</summary>
<p>I like learning with a slider. Draw a sample, change its size and see what happens to the spread of the bootstrap means.</p>
<a href="fun%20experiments/index.html">Try the bootstrap experiment →</a></details>
<details><summary>One more lap</summary>
<p>When my head is full of code, I like having just one thing to think about. Sometimes it’s the next kilometer. In the pool, it’s the next breath.</p>
<a href="https://www.instagram.com/stories/highlights/18461263300049034/">My endurance highlights ↗</a></details>
</div>
</section>
</main>
<footer id="contact"><a href="#top"><img src="images/display_picture.jpg" alt="">Prem ↑</a>
<a href="https://www.linkedin.com/in/premkumar-vemula-978ba216a/">LinkedIn</a>
<a href="https://www.instagram.com/premssr_05/">Instagram</a></footer>
<script>
const slides = [
 ['agra','Shradha and me posing in front of the Taj Mahal','Two tourists in Agra'],
 ['boat','Me wearing a dive mask on a boat','Ready to get in the water'],
 ['dive','Two scuba divers holding a sign underwater','A postcard from underwater'],
 ['together','Shradha and me by the water under a tree','My favorite travel partner']
];
let current = 0;
const photo = document.querySelector('#photo');
function move(step) {
 current = (current + step + slides.length) % slides.length;
 const [file, alt, caption] = slides[current];
 photo.src = 'images/' + file + '.jpg';
 photo.alt = alt;
 document.querySelector('figcaption').textContent = caption;
 document.querySelector('.controls span').textContent = String(current+1).padStart(2,'0') + ' / 04';
}
document.querySelectorAll('.controls button').forEach((button,i) => {
 button.onclick = () => move(i ? 1 : -1);
 button.onkeydown = event => {
  if(event.key === 'ArrowLeft') move(-1);
  if(event.key === 'ArrowRight') move(1);
 };
});
</script>
</body></html>