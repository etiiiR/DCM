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

# What drives model output volume?

### Output volume = cells × fields × bytes/value × snapshots × runs

![Log-scale dot plot of cumulative model configurations. Output rises from 9.6 MB on a 100 by 100 grid for one day to 38.4 MB at 200 by 200, 269 MB after seven days, 14 GB after a year, 280 GB with 20 vertical levels, and 280 TB with 1,000 runs.](./figures/data-output-scaling.png)

*Each row changes one assumption. All cases save five eight-byte fields every simulated hour.*

<!--
1:00

The model advances its state at each numerical time step. This example saves a snapshot every simulated hour, with five eight-byte fields per cell. The horizontal axis is logarithmic because the configurations span several orders of magnitude.

Read the rows as successive changes. Doubling the grid in both directions quadruples the daily output, from about ten to thirty-eight megabytes. Extending the run from a day to a year brings the finer grid to about fourteen gigabytes. Add twenty vertical levels and the same run reaches about two hundred and eighty gigabytes. A thousand such runs would produce about two hundred and eighty terabytes before compression. That is why choosing which fields and time steps to save matters before a large experiment starts.
-->

---
class: dcm-light
---

# Data locality in CPDN

### Work unit → Local processing → Selected scientific output

- **Inputs** include initial conditions, model files and experiment parameters.
- **Local processing** writes diagnostics for analysis and checkpoints for restart.
- **Uploads** include progress reports and results. Early CPDN reduced roughly **600 MB to 12 MB per run**.
- **Archive scale** for one CEDA HadAM4 temperature ensemble is **about 8,400 files (2 TB)**.

[Massey et al. (2006), §§2.2–2.4](https://doi.org/10.5194/adgeo-8-49-2006) · [CPDN Technical FAQs](https://climateprediction.net/volunteer-your-computer/technical-faqs) · [CEDA HadAM4 archive](https://catalogue.ceda.ac.uk/uuid/9c41e3aa67024bbdad796290a861e968/)

<!--
1:10

A BOINC work unit specifies the inputs for an independent CPDN simulation. The volunteer's machine holds the evolving state and can save checkpoints to resume a run. Small progress reports let the project track the task while its scientific outputs are being generated.

In the early configuration documented by Massey and colleagues, local post-processing reduced six hundred megabytes of output to twelve megabytes to upload, a factor of fifty. That is data locality. What the experiment chooses to retain shapes later analysis. A daily mean supports a question about average conditions. To recover the hour of a peak, we would need more frequent output or a separate diagnostic.

The archive can still be substantial. One later HadAM4 temperature ensemble listed by CEDA spans about eight thousand four hundred files and two terabytes. At that scale, the catalogue tells researchers which files to retrieve.
-->

---
class: dcm-light
---

# Data fundamentals in the FDS lectures

| FDS topic | Lecture slide | Application to CPDN |
| --- | --- | --- |
| **Self-organization** | [4.1-5](https://drive.google.com/file/d/11yL3VE4ZE5tMkhBVSce5rYM92HMTCLjd/view) | A central catalogue locates files on separate data servers. |
| **Transactions** | [4.2-5, 4.2-6](https://drive.google.com/file/d/17yiqUnUF1XTP8Wrc1mzgSTrda1FtdOY2/view) | Publish a result as complete once its files and run metadata agree. |
| **Replication** | [4.3-5](https://drive.google.com/file/d/1htnuTTCCtcY2ivGsbq3ARdnF0VKWFra6/view) | Early CPDN partitioned one dataset across servers. Replication would add copies. |

**Run metadata** links each output to its experiment, model version and parameter settings.

[Massey et al. (2006), §3](https://doi.org/10.5194/adgeo-8-49-2006)

<!--
1:20

Chapter four gives us three ways to analyse this design. The client–server slide in Self-Organization explains the division of roles. In the documented CPDN architecture, a central catalogue records run parameters and where files are stored. Researchers can select the right runs through that catalogue and retrieve the outputs from the relevant servers.

Transactions give us a way to think about publishing a complete result. Imagine that a run should produce four files, but only three have arrived. A catalogue entry can track the run as incomplete until the remaining file arrives and the files match the run metadata. This is a consistency requirement for the publication step.

For replication, the early CPDN design spread one copy of the dataset across servers. That is partitioning. A second copy would improve availability if a server failed. The different parameter settings in an ensemble serve a separate scientific purpose. Their outputs let researchers examine how the model responds to those choices.
-->
