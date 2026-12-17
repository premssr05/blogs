# [Premkumar Vemula](about_me.html)
###### I am colorblind. If colors doesn't make sense, I am with you.

Articles
--------------

<style>
  details > summary, li > a {
    font: inherit;
    color: #003399;
    text-decoration: underline;
  }
  details > summary { cursor: pointer; }
</style>

<details style="width:fit-content;max-width:100%"
  onpointerenter="if(event.pointerType==='mouse') this.open=true"
  onpointerleave="if(event.pointerType==='mouse' &amp;&amp; !this.querySelector('a:focus-visible')) this.open=false"
  onkeydown="if(event.key==='Escape'){this.open=false;this.querySelector('summary').focus()}"
  onfocusout="if(event.relatedTarget &amp;&amp; !this.contains(event.relatedTarget)) this.open=false">
  <summary>Causal Inference</summary>
  <ul style="margin:0;padding:6px;list-style:none;background:#f6fff7;border:1px solid #235b37;border-radius:6px">
    <li><a style="display:block;padding:12px" href="Causal%20Analysis/Why%20Causal%20Inference.html">Why Causal Inference?</a></li>
    <li><a style="display:block;padding:12px" href="Causal%20Analysis/confounding.html">Confounding</a></li>
    <li><a style="display:block;padding:12px" href="Causal%20Analysis/Paradoxes.html">Why not to adjust for everything? Paradoxes</a></li>
    <li><a style="display:block;padding:12px" href="Causal%20Analysis/std_dags.html">Standard DAGS and practical senarios</a></li>
    <li><a style="display:block;padding:12px" href="Causal%20Analysis/std_dags.html">Standard datasets for practice</a></li>
  </ul>
</details>

Projects
--------
- [Diagnosing hydraulic pump leakage with Bayesian networks](Causal%20Analysis/hydraulic-leakage.html)

Fun Experiments
---------------
- [Bootstrapping the mean — explore sample size and standard error](fun%20experiments/index.html)
