---
theme: default
title: Climate, distributed
subtitle: A small model, a big network, one shared planet
author: Xander · Etienne · Linus · University of Basel
layout: default
class: dcm-cover
colorSchema: light
highlighter: shiki
transition: slide-left
mdc: true
---

<div class="cover-copy">
  <div class="eyebrow"><span class="eyebrow-dot"></span> FOUNDATIONS OF DISTRIBUTED SYSTEMS <span class="eyebrow-rule"></span> HS 2026</div>
  <h1>Climate,<br><em>distributed.</em></h1>
  <p class="cover-subtitle">A small model, a big network,<br>one shared planet.</p>
  <div class="cover-byline"><span>UNIVERSITY OF BASEL</span><span>MINI SEMINAR</span></div>
</div>

<div class="cover-illustration" aria-hidden="true">
  <svg viewBox="0 0 520 520" role="img">
    <defs>
      <radialGradient id="earthFill" cx="34%" cy="27%">
        <stop offset="0" stop-color="#b5d89b"/>
        <stop offset=".42" stop-color="#5c9b79"/>
        <stop offset="1" stop-color="#234c48"/>
      </radialGradient>
      <clipPath id="earthClip"><circle cx="260" cy="260" r="143"/></clipPath>
      <filter id="glow"><feGaussianBlur stdDeviation="10" result="blur"/><feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
    </defs>
    <circle class="planet-halo" cx="260" cy="260" r="177"/>
    <g class="orbit orbit-one"><ellipse cx="260" cy="260" rx="222" ry="93"/></g>
    <g class="orbit orbit-two"><ellipse cx="260" cy="260" rx="196" ry="119"/></g>
    <g class="planet">
      <circle cx="260" cy="260" r="143" fill="url(#earthFill)"/>
      <g clip-path="url(#earthClip)" class="latlon">
        <ellipse cx="260" cy="260" rx="140" ry="48"/>
        <ellipse cx="260" cy="260" rx="140" ry="96"/>
        <ellipse cx="260" cy="260" rx="56" ry="140"/>
        <ellipse cx="260" cy="260" rx="104" ry="140"/>
        <path d="M116 260h288M127 210h266M127 310h266"/>
        <path class="land" d="M178 162l23-12 28 8 9 17-13 16 9 16-16 9-5 22-18-5-7-21-19-6-12-20 14-24zm111 79 19-13 22 4 9 17-8 17-15 5-4 22-17 12-16-13 2-22-10-13zM235 332l22-7 20 8 1 18-18 12-19-7-12-15z"/>
      </g>
      <circle cx="260" cy="260" r="143" fill="none" stroke="#d1edb1" stroke-opacity=".7"/>
    </g>
    <g class="network-nodes" filter="url(#glow)">
      <circle class="node node-a" cx="88" cy="218" r="7"/><circle class="node node-b" cx="418" cy="178" r="7"/>
      <circle class="node node-c" cx="361" cy="397" r="7"/><circle class="node node-d" cx="170" cy="415" r="6"/>
      <path d="M95 218l76 21M418 185l-55 34M356 391l-47-44M174 409l43-39"/>
    </g>
    <g class="art-labels"><text x="38" y="194">OBSERVE</text><text x="421" y="157">MODEL</text><text x="369" y="426">SHARE</text></g>
    <circle class="orbit-marker" cx="260" cy="167" r="5"/>
  </svg>
  <div class="art-caption"><span></span> EARTH SYSTEM · MANY COMPUTERS</div>
</div>

<div class="cover-footer"><span>COMMUNICATION</span><i>·</i><span>DATA</span><i>·</i><span>COMPUTATION</span><i>·</i><span>PRIVACY</span></div>

<!--
Opening · ~20 sec. Ask: if one model cannot run on one computer, how do we divide it—and still trust the result?
-->

---
class: dcm-light
---

<div class="section-head"><span>01 / START SMALL</span><span>THE MODEL</span></div>

# A weather model is a grid<br>that moves through time.

<div class="model-layout">
  <div class="model-copy">
    <p class="intro">At each time step, a model updates the conditions in every cell.</p>
    <div class="variable-list"><span><i class="swatch temp"></i> temperature</span><span><i class="swatch wind"></i> wind</span><span><i class="swatch moisture"></i> moisture</span></div>
    <div class="model-equation"><span>new state</span><b>=</b><span>local state</span><b>+</b><span>neighbor cells</span><b>+</b><span>sun &amp; surface</span></div>
    <div class="model-footnote">A teaching sketch: real models use many more variables and physical processes.</div>
  </div>
  <div class="model-visual">
    <div class="visual-kicker">A PATCH OF ATMOSPHERE <span>↓</span> NEXT TIME STEP</div>
    <div class="weather-grid" aria-label="Illustration of weather grid cells">
      <i class="heat"></i><i class="heat"></i><i class="cool"></i><i class="cool"></i>
      <i class="cool"></i><i class="heat"></i><i class="heat"></i><i class="cool"></i>
      <i class="heat"></i><i class="focus-cell">T<br><small>wind · moisture</small></i><i class="heat"></i><i class="cool"></i>
      <i class="cool"></i><i class="heat"></i><i class="cool"></i><i class="cool"></i>
    </div>
    <div class="wind-line"><span>↗</span><span>↗</span><span>→</span><span>↘</span><span>→</span></div>
    <div class="time-rail"><span>t</span><div><i></i></div><span>t + Δt</span></div>
  </div>
</div>

<div class="source">Conceptual model grid · based on the climate-model overview in the research paper</div>

<!--
~1 min. Keep the toy model intuitive: values change over time and depend on neighboring cells and external forcing. This is a bridge from the science to the computation, not a numerical recipe.
-->

---
class: dcm-light
---

<div class="section-head"><span>01 / START SMALL</span><span>WEATHER → CLIMATE</span></div>

# Weather is a moment.<br><em>Climate is a pattern.</em>

<div class="time-compare">
  <div class="time-panel weather-panel">
    <div class="time-panel-head"><span>WEATHER</span><span>INITIAL CONDITIONS MATTER</span></div>
    <div class="weather-scene"><div class="sun"></div><div class="cloud cloud-one"></div><div class="cloud cloud-two"></div><div class="scene-ground"></div><div class="scene-label">one evolving forecast</div></div>
    <div class="time-track"><span>NOW</span><i></i><span>DAYS → WEEKS</span></div>
  </div>
  <div class="time-panel climate-panel">
    <div class="time-panel-head"><span>CLIMATE</span><span>SCENARIOS &amp; STATISTICS</span></div>
    <div class="climate-chart">
      <div class="chart-years"><span>2020</span><span>2050</span><span>2100</span></div>
      <svg viewBox="0 0 480 180" aria-label="Illustrative climate scenario paths">
        <path class="chart-gridline" d="M18 30H468M18 75H468M18 120H468M18 165H468"/>
        <path class="scenario-line line-a" d="M20 127C90 118 120 120 170 100S260 91 300 74s100-13 165-45"/>
        <path class="scenario-line line-b" d="M20 135C90 128 120 128 170 112S260 101 300 94s100-18 165-57"/>
        <path class="scenario-line line-c" d="M20 119C90 109 120 111 170 95S260 80 300 60s100-7 165-30"/>
      </svg>
      <div class="chart-label">Illustrative trajectories · not a projection</div>
    </div>
    <div class="time-track"><span>YEARS</span><i></i><span>DECADES → CENTURIES</span></div>
  </div>
</div>

<div class="takeaway light-takeaway"><b>SHIFT THE QUESTION</b><span>from “What will Tuesday be like?” to “How might the climate respond?”</span></div>
<div class="source">Research paper §2 · ECMWF, <a href="https://www.ecmwf.int/en/research/modelling-and-prediction" target="_blank">Modelling and Prediction</a></div>

<!--
~1 min. Weather and climate models share methods, but answer different questions. Climate projections explore outcomes under scenarios; they are not day-specific forecasts decades ahead.
-->

---
class: dcm-dark
---

<div class="section-head"><span>02 / ADD COMPLEXITY</span><span>THE SCALE-UP</span></div>

# More detail means more work.<br><em>More questions mean more runs.</em>

<div class="growth-scene">
  <div class="resolution-step" v-click>
    <div class="resolution-label"><span>01</span> FINER GRID</div>
    <div class="resolution-grids"><div class="mini-grid grid-coarse"><i v-for="n in 16" :key="n"></i></div><div class="growth-arrow">→</div><div class="mini-grid grid-fine"><i v-for="n in 64" :key="n"></i></div></div>
    <div class="resolution-copy"><b>10× finer spacing</b><span>≈ 100× as many horizontal cells</span><small>in this simplified area comparison</small></div>
  </div>
  <div class="run-step" v-click>
    <div class="resolution-label"><span>02</span> MORE SCENARIOS &amp; ENSEMBLE MEMBERS</div>
    <div class="run-constellation"><i>run 01</i><i>run 02</i><i>run 03</i><i>run 04</i><i>run 05</i><i>run 06</i><i>run 07</i><i>run 08</i><i class="run-more">…</i></div>
    <div class="resolution-copy"><b>Many separate simulations</b><span>Each run explores a different experiment.</span></div>
  </div>
</div>

<div class="growth-note"><span>THE NEXT QUESTION</span><b>What can be split—and where must machines still talk?</b></div>
<div class="source">Cell-count relationship is geometric; no model-specific runtime or cost estimate shown</div>

<!--
~1 min. Distinguish the two ways demand grows: finer resolution makes an individual simulation more demanding; ensembles increase the number of simulations. This distinction leads directly to CPDN.
-->

---
class: dcm-light
---

<div class="section-head"><span>03 / THE SYSTEMS LENS</span><span>FOUR FDS TOPICS</span></div>

# A larger model puts pressure<br>on three things.

<div class="pressure-map">
  <div class="pressure-card" v-click>
    <div class="pressure-icon compute-icon"><span></span><span></span><span></span><span></span></div>
    <div class="pressure-index">01</div><h2>Computation</h2><p>Can the work be divided and still finish in time?</p>
    <div class="pressure-tag">PROCESSING</div>
  </div>
  <div class="pressure-card" v-click>
    <div class="pressure-icon comm-icon"><i></i><i></i><i></i><i></i><b>↔</b></div>
    <div class="pressure-index">02</div><h2>Communication</h2><p>How do neighboring pieces exchange what they need?</p>
    <div class="pressure-tag">COORDINATION</div>
  </div>
  <div class="pressure-card" v-click>
    <div class="pressure-icon data-icon"><i></i><i></i><i></i><b>↗</b></div>
    <div class="pressure-index">03</div><h2>Data</h2><p>Can results be stored, restarted, and understood later?</p>
    <div class="pressure-tag">STATE &amp; OUTPUT</div>
  </div>
</div>

<div class="privacy-ribbon"><span>AND WHEN COMPUTING MOVES INTO HOMES?</span><b>Privacy joins the picture.</b></div>
<div class="source">FDS course framing · research paper §§3–7 and 10</div>

<!--
~45 sec. Introduce the three engineering pressures that affect the model itself. Keep privacy for after CPDN, where privately owned computers make it concrete.
-->

---
class: dcm-light
---

<div class="section-head"><span>04 / COMPUTATION</span><span>ONE SIMULATION</span></div>

# Divide the grid into patches.<br><em>Give each processor a piece.</em>

<div class="partition-layout">
  <div class="partition-figure">
    <div class="partition-caption"><span>ONE MODEL GRID</span><span>→</span><span>FOUR WORKERS</span></div>
    <div class="partition-grid">
      <div class="patch patch-one"><span>rank 0</span><i></i><i></i><i></i><i></i></div>
      <div class="patch patch-two"><span>rank 1</span><i></i><i></i><i></i><i></i></div>
      <div class="patch patch-three"><span>rank 2</span><i></i><i></i><i></i><i></i></div>
      <div class="patch patch-four"><span>rank 3</span><i></i><i></i><i></i><i></i></div>
      <svg class="partition-arrows" viewBox="0 0 500 300" aria-hidden="true"><defs><marker id="arrowMint" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto"><path d="M0 0L8 4L0 8" fill="none" stroke="#27745f" stroke-width="1.5"/></marker></defs><path d="M250 35V265M90 150H410" marker-end="url(#arrowMint)"/><path d="M410 150H90M250 265V35" marker-end="url(#arrowMint)"/></svg>
    </div>
    <div class="patch-key"><span><i class="key-cell"></i> local cells</span><span><i class="key-line"></i> neighboring patch</span></div>
  </div>
  <div class="partition-copy">
    <div class="big-number">01 <span>SIMULATION</span></div>
    <p>Work happens in parallel within a tightly coordinated job.</p>
    <div class="partition-facts"><span><b>MPI ranks</b> own grid patches</span><span><b>Threads / GPUs</b> can add parallel work inside a node</span><span><b>More ranks</b> usually means smaller patches</span></div>
  </div>
</div>
<div class="source">Domain decomposition and message passing · MPI Forum, <a href="https://www.mpi-forum.org/docs/" target="_blank">MPI documentation</a></div>

<!--
~1 min. One model is partitioned across ranks in a managed HPC job. The arrows show necessary neighbor communication; this arrangement is not the same as independent volunteer computers.
-->

---
class: dcm-dark
---

<div class="section-head"><span>05 / COMMUNICATION</span><span>EACH TIME STEP</span></div>

# The edge of your patch<br>belongs to someone else.

<div class="halo-layout">
  <div class="halo-sequence">
    <div class="halo-step" v-click><span>01</span><div><b>Compute the interior</b><small>Use local values first.</small></div></div>
    <div class="halo-step" v-click><span>02</span><div><b>Exchange halo values</b><small>Send boundary state to neighbors.</small></div></div>
    <div class="halo-step" v-click><span>03</span><div><b>Advance the grid</b><small>Update edge cells; coordinate the next step.</small></div></div>
  </div>
  <div class="halo-visual">
    <div class="halo-label">PROCESSOR PATCH <span>LOCAL CELLS</span></div>
    <div class="halo-grid">
      <i class="halo-cell remote"></i><i class="halo-cell remote"></i><i class="halo-cell remote"></i><i class="halo-cell remote"></i><i class="halo-cell remote"></i>
      <i class="halo-cell remote"></i><i class="halo-cell local"></i><i class="halo-cell local"></i><i class="halo-cell local"></i><i class="halo-cell remote"></i>
      <i class="halo-cell remote"></i><i class="halo-cell local"></i><i class="halo-cell core">T</i><i class="halo-cell local"></i><i class="halo-cell remote"></i>
      <i class="halo-cell remote"></i><i class="halo-cell local"></i><i class="halo-cell local"></i><i class="halo-cell local"></i><i class="halo-cell remote"></i>
      <i class="halo-cell remote"></i><i class="halo-cell remote"></i><i class="halo-cell remote"></i><i class="halo-cell remote"></i><i class="halo-cell remote"></i>
      <svg viewBox="0 0 320 320" aria-hidden="true"><path class="halo-flow flow-a" d="M38 160h70"/><path class="halo-flow flow-b" d="M282 160h-70"/><path class="halo-flow flow-c" d="M160 38v70"/><path class="halo-flow flow-d" d="M160 282v-70"/></svg>
    </div>
    <div class="halo-legend"><span><i class="legend-core"></i> owned by this rank</span><span><i class="legend-remote"></i> received from neighbors</span></div>
  </div>
</div>

<div class="halo-takeaway"><span>SCALING TRADE-OFF</span><b>More processors → smaller patches → more boundary communication.</b></div>
<div class="source">Conceptual halo exchange · MPI + domain decomposition · research paper §§3–5</div>

<!--
~1 min. Step through interior work, boundary exchange, and the next time step. The exact halo shape and synchronization pattern depends on the model and numerical scheme.
-->

---
class: dcm-light
---

<div class="section-head"><span>06 / DATA</span><span>KEEP THE RESULT USEFUL</span></div>

# Data has two jobs:<br><em>help the run recover, help science travel.</em>

<div class="data-routes">
  <div class="data-route restart-route">
    <div class="route-overline">DURING THE RUN <span>A / RESILIENCE</span></div>
    <div class="route-title">Restart coherently.</div>
    <div class="checkpoint-strip"><i>rank 0</i><i>rank 1</i><i>rank 2</i><b>checkpoint</b></div>
    <p>Save compatible model state so a failed run can resume from a known point.</p>
    <div class="route-caption"><span class="route-dot"></span> restart image ≠ transaction log</div>
  </div>
  <div class="route-divider"><span>AND</span></div>
  <div class="data-route publish-route">
    <div class="route-overline">AFTER THE RUN <span>B / REUSE</span></div>
    <div class="route-title">Make results interpretable.</div>
    <div class="metadata-stack"><i>dataset</i><i>version</i><i>provenance</i><b>catalogue</b></div>
    <p>Keep outputs with identifiers, metadata, and provenance so others can find and compare them.</p>
    <div class="route-caption"><span class="route-dot"></span> storage + context = reusable science</div>
  </div>
</div>
<div class="source">Research paper §§6–7 · ESGF federation discussed in the paper’s data architecture</div>

<!--
~1 min. Separate restart consistency from published data discovery. They are different guarantees at different stages of the workflow.
-->

---
class: dcm-dark
---

<div class="section-head"><span>07 / THE DISTRIBUTION CHOICE</span><span>WHERE CPDN FITS</span></div>

# One climate question.<br><em>Many independent runs.</em>

<div class="scale-choice">
  <div class="scale-option tightly-coupled">
    <div class="option-label"><span>A</span> ONE RUN, MANY PROCESSORS</div>
    <div class="chip-orchestra"><div class="chip chip-main">MODEL<br>GRID</div><div class="chip ch1">rank 0</div><div class="chip ch2">rank 1</div><div class="chip ch3">rank 2</div><div class="chip ch4">rank 3</div><i class="wire w1"></i><i class="wire w2"></i><i class="wire w3"></i><i class="wire w4"></i></div>
    <h2>Tightly coupled</h2><p>Split a single simulation. Ranks exchange values every time step.</p>
    <div class="option-foot">HPC · FAST NETWORK · FREQUENT COORDINATION</div>
  </div>
  <div class="choice-divider"><span>OR</span><i></i><span>OR</span></div>
  <div class="scale-option ensemble-option">
    <div class="option-label"><span>B</span> MANY RUNS, MANY COMPUTERS</div>
    <div class="ensemble-orbit"><div class="ensemble-sun">ONE<br>QUESTION</div><i>run 01</i><i>run 02</i><i>run 03</i><i>run 04</i><i>run 05</i><i>run 06</i></div>
    <h2>Loosely coupled</h2><p>Give independent model runs to separate computers and compare outcomes.</p>
    <div class="option-foot">VOLUNTEER COMPUTING · MANY INDEPENDENT RUNS</div>
  </div>
</div>

<div class="scale-insight"><b>CPDN scales the number of simulations.</b><span>It does not automatically make each individual model run higher resolution.</span></div>
<div class="source">CPDN, <a href="https://climateprediction.net/volunteer-your-computer" target="_blank">Volunteer your computer</a> · BOINC, <a href="https://boinc.berkeley.edu/download.php?all_platforms=1" target="_blank">About BOINC</a></div>

<!--
~1 min. The crucial architectural distinction: climate models use HPC to parallelize one run; volunteer computing can distribute many independent runs. CPDN’s sweet spot is ensemble scale, not low-latency coordination inside one run.
-->

---
class: dcm-light
---

<div class="section-head"><span>08 / CPDN IN PRACTICE</span><span>THE WORKFLOW</span></div>

# Spare computer time becomes<br><em>a climate experiment.</em>

<div class="boinc-flow">
  <div class="flow-station" v-click><div class="station-icon scientist-icon"><i></i><i></i><i></i></div><span class="station-number">01</span><h3>Design an experiment</h3><p>Researchers define the model, scenario, and ensemble.</p></div>
  <div class="flow-connector"><i></i><b>→</b></div>
  <div class="flow-station" v-click><div class="station-icon server-icon"><i></i><i></i><i></i></div><span class="station-number">02</span><h3>BOINC assigns work</h3><p>CPDN uses BOINC to coordinate the volunteer project.</p></div>
  <div class="flow-connector"><i></i><b>→</b></div>
  <div class="flow-station" v-click><div class="station-icon home-icon"><i></i><i></i></div><span class="station-number">03</span><h3>Computers run models</h3><p>Climate simulations run on volunteers’ computers.</p></div>
  <div class="flow-connector"><i></i><b>→</b></div>
  <div class="flow-station" v-click><div class="station-icon results-icon"><i></i><i></i><i></i></div><span class="station-number">04</span><h3>Results return</h3><p>Outputs are collected to study climate questions.</p></div>
</div>

<div class="boinc-bottom"><div><span class="signal-dot"></span><b>Many volunteers</b><i>×</i><b>many separate runs</b><i>=</i><b>large ensembles</b></div><small>BOINC = Berkeley Open Infrastructure for Network Computing</small></div>
<div class="source">Climateprediction.net, <a href="https://climateprediction.net/" target="_blank">About CPDN</a> · <a href="https://climateprediction.net/volunteer-your-computer/technical-faqs" target="_blank">Technical FAQs</a></div>

<!--
~1 min. Follow one experiment from research design to a volunteer’s computer and back. CPDN describes running large ensembles and collecting completed model output for research.
-->

---
class: dcm-light
---

<div class="section-head"><span>08 / CPDN IN PRACTICE</span><span>SAMPLE ARCHITECTURE</span></div>

# From a research question<br><em>to an ensemble of results.</em>

<div class="architecture-intro"><span class="architecture-key"><i></i> project services</span><span class="architecture-key"><i class="volunteer-key"></i> volunteer computers</span><span class="architecture-key"><i class="result-key"></i> returned results</span></div>

```mermaid { scale: 0.91, theme: 'neutral' }
flowchart LR
  Research["Research team<br/>Scenario + ensemble"] --> Queue["CPDN / BOINC<br/>Work scheduler"]
  Queue --> A["Volunteer A<br/>Model run 1"]
  Queue --> B["Volunteer B<br/>Model run 2"]
  Queue --> C["Volunteer C<br/>Model run 3"]
  A --> Store["Returned outputs<br/>Collection + checks"]
  B --> Store
  C --> Store
  Store --> Ensemble["Ensemble<br/>analysis"]

  classDef projectNode fill:#dce9dc,stroke:#4d846d,color:#253d31,stroke-width:1.5px
  classDef volunteerNode fill:#f4e3d5,stroke:#c98863,color:#4a392f,stroke-width:1.5px
  classDef resultNode fill:#e3ead4,stroke:#8aa35e,color:#354333,stroke-width:1.5px
  class Research,Queue projectNode
  class A,B,C volunteerNode
  class Store,Ensemble resultNode
```

<div class="architecture-note"><b>KEY IDEA</b><span>Workers run independent simulations. They don’t synchronize with one another at every model time step.</span><small>Conceptual CPDN architecture.</small></div>
<div class="source">Climateprediction.net, <a href="https://climateprediction.net/volunteer-your-computer" target="_blank">Volunteer your computer</a> · BOINC, <a href="https://boinc.berkeley.edu/download.php?all_platforms=1" target="_blank">Platform overview</a></div>

<!--
~1 min. Trace one path: the project schedules independent model runs, each volunteer computer executes a run, and completed output is collected for ensemble analysis. This is a conceptual architecture; components are grouped to explain the flow rather than document a specific deployment.
-->

---
class: dcm-light
---

<div class="section-head"><span>08 / CPDN IN PRACTICE</span><span>VALUE &amp; LIMITS</span></div>

# Great for breadth.<br><em>Not a magic supercomputer.</em>

<div class="tradeoff-layout">
  <div class="tradeoff-visual">
    <div class="ensemble-result-label">THE SCIENTIFIC PAYOFF</div>
    <div class="ensemble-spread"><div class="spread-axis"><span>cooler</span><i></i><span>warmer</span></div><div class="spread-runs"><i style="--x:46%;--y:36%"></i><i style="--x:30%;--y:50%"></i><i style="--x:61%;--y:50%"></i><i style="--x:41%;--y:43%"></i><i style="--x:70%;--y:64%"></i><i style="--x:22%;--y:64%"></i><i style="--x:49%;--y:64%"></i><i style="--x:55%;--y:36%"></i><i style="--x:36%;--y:50%"></i><i style="--x:80%;--y:50%"></i><i style="--x:27%;--y:64%"></i><i style="--x:65%;--y:36%"></i></div><div class="spread-caption">many runs → a range of outcomes</div></div>
    <div class="supported-questions"><span>long-term climate</span><span>extreme weather risk</span></div>
  </div>
  <div class="tradeoff-copy">
    <div class="tradeoff-good"><div class="tradeoff-mark">+</div><div><b>More experiments</b><p>Volunteer resources can support large ensembles and varied research studies.</p></div></div>
    <div class="tradeoff-limit"><div class="tradeoff-mark">−</div><div><b>Less predictable turnaround</b><p>Runs on home computers may take days to months; unfinished runs cannot simply be handed to another volunteer.</p></div></div>
    <div class="tradeoff-foot">Independent simulations are easier to distribute than the tightly synchronized pieces inside one simulation.</div>
  </div>
</div>

<div class="source">CPDN, <a href="https://climateprediction.net/volunteer-your-computer/technical-faqs" target="_blank">Technical FAQs</a> and <a href="https://climateprediction.net/volunteer-your-computer/system-requirements" target="_blank">System Requirements</a></div>

<!--
~1 min. State the scientific fit and the operational limit together. CPDN’s own guidance says model runs may take days to months and incomplete runs cannot be handed to another participant.
-->

---
class: dcm-dark
---

<div class="section-head"><span>09 / PRIVACY</span><span>WHEN THE NETWORK REACHES HOME</span></div>

# A volunteer contributes a computer.<br><em>What else is visible?</em>

<div class="privacy-layout">
  <div class="privacy-orbit">
    <div class="privacy-core"><span>YOUR</span><b>COMPUTER</b><i>+</i><span>YOUR</span><b>ACCOUNT</b></div>
    <div class="orbit-ring ring-one"></div><div class="orbit-ring ring-two"></div>
    <i class="privacy-node pnode-one"></i><i class="privacy-node pnode-two"></i><i class="privacy-node pnode-three"></i>
    <div class="orbit-label label-host">HOST PROFILE</div><div class="orbit-label label-account">ACCOUNT</div>
  </div>
  <div class="privacy-details">
    <div class="privacy-row"><span class="privacy-icon public-icon">↗</span><div><b>Displayed on CPDN</b><p>Your chosen account name and a summary of contributed work may be public.</p></div></div>
    <div class="privacy-row"><span class="privacy-icon host-icon">⌘</span><div><b>Used to assign work</b><p>Computer details such as processor type and memory are recorded and shown.</p></div></div>
    <div class="privacy-row"><span class="privacy-icon private-icon">✓</span><div><b>Kept off the public profile</b><p>CPDN says your email is not shown publicly or shared; network address and location are not shown.</p></div></div>
    <div class="privacy-principle"><span>FDS DESIGN LENS</span><b>Collect what the project needs.<br>Keep the rest private.</b></div>
  </div>
</div>
<div class="source">CPDN, <a href="https://climateprediction.net/volunteer-your-computer/rules-and-policies" target="_blank">Rules, Policies &amp; Privacy</a></div>

<!--
~1 min. Separate public science output from participant profile information. These details summarize the CPDN policy page; do not imply that every project’s settings are identical.
-->

---
class: dcm-light
---

<div class="section-head"><span>10 / TAKEAWAYS</span><span>CLIMATE × SYSTEMS</span></div>

# Scale the science.<br><em>Put coordination where it belongs.</em>

<div class="takeaway-grid">
  <div><span>01</span><b>A model is a grid<br>evolving through time.</b><i>→</i></div>
  <div><span>02</span><b>One simulation needs<br>fast neighbor exchange.</b><i>→</i></div>
  <div><span>03</span><b>Many simulations can<br>run independently.</b><i>→</i></div>
  <div><span>04</span><b>CPDN uses volunteers<br>to grow ensembles.</b><i>→</i></div>
</div>

<div class="closing-question"><span>DISCUSS</span><b>Which work belongs on a supercomputer—and which can wait for spare time?</b></div>
<div class="source">Distributed climate modelling · Foundations of Distributed Systems · University of Basel</div>

<!--
~30 sec. Return to the main idea: match the level of coordination to the task. Invite the room to discuss which workloads need tight coupling and which can be distributed as independent runs.
-->

---
class: dcm-dark sources-slide
---

<div class="section-head"><span>FURTHER READING</span><span>SELECTED SOURCES</span></div>

# The model, the network,<br><em>and the evidence.</em>

<div class="source-grid">
  <div><span>CLIMATE MODEL FOUNDATIONS</span><a href="https://www.dkrz.de/en/about-en/aufgaben/dkrz-and-climate-research/DKRZ_Rolle" target="_blank">DKRZ · Climate research &amp; modelling</a><a href="https://www.ecmwf.int/en/research/modelling-and-prediction" target="_blank">ECMWF · Modelling &amp; prediction</a><a href="https://www.mpi-forum.org/docs/" target="_blank">MPI Forum · Message Passing Interface</a></div>
  <div><span>CPDN &amp; VOLUNTEER COMPUTING</span><a href="https://climateprediction.net/" target="_blank">Climateprediction.net · Project overview</a><a href="https://climateprediction.net/volunteer-your-computer" target="_blank">CPDN · Volunteer your computer</a><a href="https://climateprediction.net/volunteer-your-computer/technical-faqs" target="_blank">CPDN · Technical FAQs</a><a href="https://boinc.berkeley.edu/download.php?all_platforms=1" target="_blank">BOINC · Platform overview</a></div>
  <div><span>DATA, PRIVACY &amp; DISTRIBUTED SYSTEMS</span><a href="https://climateprediction.net/volunteer-your-computer/rules-and-policies" target="_blank">CPDN · Rules, policies &amp; privacy</a><a href="https://doi.org/10.1145/214451.214456" target="_blank">Chandy &amp; Lamport · Distributed snapshots</a><a href="https://doi.org/10.1145/1465482.1465560" target="_blank">Amdahl · Parallel scaling</a></div>
</div>

<div class="sources-footer">Prepared by Xander, Etienne &amp; Linus · FDS Mini-Seminar · University of Basel · HS 2026</div>
