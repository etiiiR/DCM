---
theme: default
title: Distributed climate modelling
subtitle: Climateprediction.net and volunteer computing
author: Xander · Etienne · Linus · University of Basel
layout: default
class: dcm-cover
colorSchema: light
highlighter: shiki
transition: fade
mdc: true
---

<div class="cover-copy">
  <div class="eyebrow">Foundations of Distributed Systems</div>
  <h1>Distributed<br>climate modelling</h1>
  <p class="cover-subtitle">Climateprediction.net and volunteer computing</p>
  <div class="cover-byline">
    <span>Xander, Etienne and Linus</span>
    <span>University of Basel · Autumn 2026</span>
  </div>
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
    <g class="network-nodes">
      <circle class="node node-a" cx="88" cy="218" r="7"/><circle class="node node-b" cx="418" cy="178" r="7"/>
      <circle class="node node-c" cx="361" cy="397" r="7"/><circle class="node node-d" cx="170" cy="415" r="6"/>
      <path d="M95 218l76 21M418 185l-55 34M356 391l-47-44M174 409l43-39"/>
    </g>
  </svg>
</div>


<!--
Opening · ~20 sec. Ask: if one model cannot run on one computer, how do we divide it—and still trust the result?
-->

---
class: dcm-light
---

# Scaling simulation output

### Raw output = grid cells × fields × bytes/value × snapshots × runs

![Log-scale dot plot of cumulative model configurations. Output rises from 9.6 MB on a 100 by 100 grid for one day to 38.4 MB at 200 by 200, 269 MB after seven days, 14 GB after a year, 280 GB with 20 vertical levels, and 280 TB with 1,000 runs.](./figures/data-output-scaling.png)

*Cumulative configurations. Each hourly snapshot stores five 64-bit field values per cell.*

<!--
1:00

The numerical time step determines when the model updates its state. The output sampling interval determines which states we retain for analysis. Here, we store five field values per grid cell once per simulated hour, using eight bytes per value. The volume scales with the number of grid cells, retained snapshots and ensemble members.

Each row changes one parameter from the preceding configuration. Doubling resolution along both horizontal axes quadruples the daily output. Extending the finer grid to a year yields about fourteen gigabytes, and adding twenty vertical levels brings it to about two hundred and eighty gigabytes per run. A thousand runs reach roughly two hundred and eighty terabytes before compression. The logarithmic axis makes these scales comparable.
-->

---
class: dcm-light
---

# Data locality in CPDN

### Work unit → Local post-processing → Result ingestion

- **Work units** reference initial conditions, model files and experiment parameters.
- **Volunteer hosts** retain restart checkpoints and produce scientific diagnostics.
- **Post-processing** reduced output from **≈600 MB to ≈12 MB per run** in the 2006 configuration.
- **Archival storage** for one HadAM4 ensemble comprises **about 8,400 files (2 TB)** in CEDA.

[Massey et al. (2006), §§2.2–2.4](https://doi.org/10.5194/adgeo-8-49-2006) · [CPDN Technical FAQs](https://climateprediction.net/volunteer-your-computer/technical-faqs) · [CEDA HadAM4 archive](https://catalogue.ceda.ac.uk/uuid/9c41e3aa67024bbdad796290a861e968/)

<!--
1:10

A BOINC work unit specifies the inputs for an independent CPDN simulation. The volunteer host maintains the evolving model state and writes checkpoints for restart. It also sends progress reports, which let the project monitor execution before it receives the scientific results.

In the 2006 configuration, a run generated about six hundred megabytes. Processing the data where it was generated reduced the upload to twelve megabytes, a fiftyfold reduction. This is an example of data locality. The experiment must choose diagnostics that support its scientific questions. Recovering the hour of a temperature extreme requires hourly output or a diagnostic that records the peak time.

The archive can still reach terabyte scale. One HadAM4 ensemble in the CEDA catalogue spans about eight thousand four hundred files.
-->

---
class: dcm-light
---

# Distributed data management in FDS

| FDS topic | Lecture slide | Application to CPDN |
| --- | --- | --- |
| **Client–server architecture** | [4.1-5](https://drive.google.com/file/d/11yL3VE4ZE5tMkhBVSce5rYM92HMTCLjd/view) | A central metadata catalogue indexes files held by federated data servers. |
| **Transaction atomicity** | [4.2‑5, 4.2‑6](https://drive.google.com/file/d/17yiqUnUF1XTP8Wrc1mzgSTrda1FtdOY2/view) | Atomic publication would expose a run only after all expected files pass validation. |
| **Data replication** | [4.3-5](https://drive.google.com/file/d/1htnuTTCCtcY2ivGsbq3ARdnF0VKWFra6/view) | The 2006 design partitioned the dataset. Replicas could improve availability. |

**Scientific provenance** links each result to its experiment, model version, inputs and parameters.

[Massey et al. (2006), §3](https://doi.org/10.5194/adgeo-8-49-2006)

<!--
1:20

The Self-Organization lecture introduces the client–server architecture used here. In the 2006 design, a central metadata catalogue indexed run parameters and file locations across independently operated data servers. Researchers could query the catalogue by parameter value and retrieve the corresponding output. Linking the output to its run configuration establishes provenance.

Transaction atomicity gives us a useful publication requirement. Suppose a complete run consists of four files. Uploads can arrive independently, and the catalogue should expose the run as complete only after all four files are validated against their run metadata. The requirement concerns the visibility of the result to readers.

Finally, the documented architecture partitioned one copy of the dataset across servers. Replication would store additional copies and improve availability during a server outage. Ensemble members have distinct configurations, so they provide separate observations of the model's response to parameter choices.
-->
