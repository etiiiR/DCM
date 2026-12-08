---
theme: default
title: Distributed climate modelling
subtitle: Weather model grids and volunteer computing at Climateprediction.net
author: Xander · Etienne · Linus · University of Basel
layout: default
class: dcm-cover
colorSchema: light
highlighter: shiki
transition: fade
mdc: true
---

<div class="cover-copy">
  <p class="cover-course">Foundations of Distributed Systems</p>
  <div class="cover-title">
    <h1>Distributed<br>climate modelling</h1>
    <p class="cover-subtitle">Climateprediction.net (CPDN) is a University of Oxford project that runs climate models on volunteers’ computers to study how climate change affects extreme weather.</p>
  </div>
  <div class="cover-byline">
    <span>Xander, Etienne and Linus</span>
    <span>University of Basel · HS 2026</span>
  </div>
</div>

<figure class="cover-illustration">
  <img
    src="./figures/weather-model-field.webp"
    alt="Illustrative temperature field and wind streamlines on a rectangular numerical weather model grid"
    width="1120"
    height="980"
  >
  <figcaption>
    <div>
      <strong>Illustrative weather model</strong>
      <span>Temperature and wind</span>
    </div>
    <div class="cover-temperature-key">
      <span>Cool</span>
      <span class="cover-temperature-scale" aria-hidden="true"></span>
      <span>Warm</span>
    </div>
  </figcaption>
</figure>

<!--
Opening · ~20 sec.

CPDN pools computing time donated by volunteers. Researchers run many versions of a climate experiment, called an ensemble, to estimate how likely events such as heatwaves are under different climate conditions.

[About CPDN](https://climateprediction.net/) · [Climate ensembles](https://climateprediction.net/resources-for-schools/climate-ensembles)
-->

[//]: # (---)

[//]: # (class: dcm-light dcm-figure dcm-template)

[//]: # (---)

[//]: # ()
[//]: # (# What information must be exchanged?)

[//]: # ()
[//]: # (## Communication · 1/3)

[//]: # ()
[//]: # (*Add one sentence identifying the model inputs, outputs or dependencies.*)

[//]: # ()
[//]: # (> Add a diagram showing who sends what to whom.)

[//]: # ()
[//]: # (*Add the source or FDS lecture reference.*)

[//]: # ()
[//]: # (---)

[//]: # (class: dcm-light dcm-figure dcm-template)

[//]: # (---)

[//]: # ()
[//]: # (# How a BOINC job moves through CPDN)

[//]: # ()
[//]: # (## Communication · 2/3)

[//]: # ()
[//]: # (*Add one sentence about the exchange between the volunteer host and the project server.*)

[//]: # ()
[//]: # (> Add a sequence diagram for job assignment, execution and upload.)

[//]: # ()
[//]: # (*Add the source or FDS lecture reference.*)

[//]: # ()
[//]: # (---)

[//]: # (class: dcm-light dcm-figure dcm-template)

[//]: # (---)

[//]: # ()
[//]: # (# Communication between model years)

[//]: # ()
[//]: # (## Communication · 3/3)

[//]: # ()
[//]: # (*Add the main takeaway about the Weather@Home handoff.*)

[//]: # ()
[//]: # (> Add a diagram showing how the state at the end of one year starts the next job.)

[//]: # ()
[//]: # (*Add the source or FDS lecture reference.*)

---
class: dcm-light dcm-figure
---

# Message Passing and Causality
## Communication · 1/4
<div class="grid grid-cols-[1.2fr_1fr] item-center gap-8 mt-6">
    <img 
        src="./figures/communication/haloExchange.webp"
        alt="Neighboring grid exchanging boundary data"
        class="w-full max-h-72 object-contain"
    />
    <div>
        <h3 style="font-size: 18px;">Boundary Data Exchange</h3>
        <ul style="font-size: 15px; line-height: 1.5;">
            <li>In weather simulation processing, each node needs information from neighboring subdomains to calculate the next time step.</li>
            <li>When we distribute a simulation across multiple computing nodes, each node has separate memory; then requires message passing. (For example MPI...)</li>
            <li>Due to data dependencies, a node cannot compute its boundary cells for the next time step until it receives target data from its neighbors.</li>
            <li>This introduces a happened-before causal dependency. Synchronization is necessary</li>
        </ul>
    </div>
</div>

---
class: dcm-light dcm-figure
---

# Communication Overhead
## Communication · 2/4
<div style="display: grid; grid-template-columns: minmax(0, 1.2fr) minmax(0, 1fr); align-items: center; gap: 32px; margin-top: 24px;">
    <img 
        src="./figures/communication/communication_overhead.webp"
        alt="Neighboring grid exchanging boundary data"
        class="w-full max-h-72 object-contain"
    />
    <div>
        <h3 style="font-size: 18px;">More Nodes <strong>≠</strong> Better Performance</h3>
        <ul style="font-size: 15px; line-height: 1.5;">
            <li>For fixed problem size, if we increase the number of computing nodes, the workload per node will decrease. However, dividing the computation domain into small subdomain creates more internal boundaries.</li>
            <li>In theory, the communication and synchronization overhead can outweigh the benefits of parallelization.</li>
            <li>Therefore, reducing unnecessary communication and coordination is important for scalability</li>
        </ul>
    </div>

<div style="grid-column: 1 / -1; text-align: center; margin-top: -42px; font-size: 0.82em;">

$$
T_{total}(n) = \frac{T_1}{n} + T_{overhead}(n)
$$

</div>
</div>

---
class: dcm-light dcm-figure
---

# Reliability and Fault Tolerance
## Communication · 3/4

<div style="font-size: 15px; line-height: 1.5;">
It is difficult to distinguish a crashed node from a slow or unresponsive one. We can use timeout to detect a potential communication failures. For node failure, we can use checkpointing mechanism, which periodically save node's state to persistent storage. We can restart from the latest valid checkpoint instead of starting from the begining.
But for distributed simulation, the state from a single node is not enough; we need a consistent global state, which relates to the distributed snapshot.
</div>

<div class="recovery-flow">
  <div>
    <span>Message loss</span><span aria-hidden="true">→</span>
    <strong>Retransmission</strong>
  </div>
  <div>
    <span>Unresponsive Node</span><span aria-hidden="true">→</span>
    <strong>Timeout and retry</strong>
  </div>
  <div>
    <span>Node crash</span><span aria-hidden="true">→</span>
    <strong>Checkpoint and restart</strong>
  </div>
</div>

<style>
.recovery-flow {
  display: grid;
  gap: 14px;
  margin-top: 32px;
}
.recovery-flow > div {
  display: grid;
  grid-template-columns: minmax(0, 1fr) 48px minmax(0, 1.25fr);
  align-items: center;
  padding: 18px 24px;
  border-left: 4px solid #649076;
  background: #e9eee4;
  font-size: 20px;
}
.recovery-flow span[aria-hidden] {
  color: #518a70;
}
</style>

---
class: dcm-light cpdn-comparison dcm-figure
---

# Communication in CPDN
## Communication · 4/4

<div class="cpdn-overview">
<p class="cpdn-intro">
In CPDN, instead of distributing a single simulation across multiple volunteer computers, CPDN distributes independent simulation runs. Therefore, computing nodes do not need to exchange boundary data or synchronize with each other during computation. (Asynchronous) For failure tolerance, each volunteer can checkpoint and recover independently. This significantly reduces the communication overhead and isolates the failures, making large-scale scalability possible.
</p>
<img src="./figures/communication/cpdnCommunication.webp" alt="CPDN communication diagram" width="1478" height="634" />
</div>

|        | Tightly Coupled Simulation | CPDN |
| :--- | :--- | :--- |
| Synchronization | Required between nodes | Independent simulation |
| Communication | Frequent Halo exchange | Asynchronous client-server communication |
| Recovery | Distributed snapshot | Local checkpointing |
| Failure impact | Effect entire simulation | Failure isolation |

---
class: dcm-light dcm-figure
---

# Scaling simulation output

## Data · 1/3

An **ensemble** is a set of simulations with different starting conditions or model settings. Researchers can compare ensembles to estimate how often heatwaves occur in different climates.

![Log-scale dot plot of cumulative model configurations. Output rises from 9.6 MB on a 100 by 100 grid for one day to 38.4 MB at 200 by 200, 269 MB after seven days, 14 GB after a year, 280 GB with 20 vertical levels, and 280 TB with 1,000 runs.](./figures/data-output-scaling.png)

*Illustrative calculation. Each row builds on the previous setup and saves five 64-bit values per cell every model hour.*

<!--
1:00

The numerical time step determines when the model updates its state. The output sampling interval determines which states we retain for analysis. Here, we store five field values per grid cell once per simulated hour, using eight bytes per value. The volume scales with the number of grid cells, retained snapshots and ensemble members.

Each row changes one parameter from the preceding configuration. Doubling resolution along both horizontal axes quadruples the daily output. Extending the finer grid to a year yields about fourteen gigabytes, and adding twenty vertical levels brings it to about two hundred and eighty gigabytes per run. A thousand runs reach roughly two hundred and eighty terabytes before compression. The logarithmic axis makes these scales comparable.
-->

---
class: dcm-light dcm-figure
---

# Data locality in CPDN

## Data · 2/3

**BOINC** is the software that downloads jobs to volunteers’ PCs and uploads results to CPDN.

![Bar chart comparing about 600 MB generated locally with about 12 MB uploaded per run, a 98% reduction.](./figures/cpdn-data-locality.png)

Processing results on the volunteer’s PC cuts the amount sent over the network. The chart shows an [early CPDN configuration (2006)](https://doi.org/10.5194/adgeo-8-49-2006).

**Weather@Home** runs the global and regional models for one model year per job. The PC sends the final state back to CPDN to start the next year’s job. Ensemble members can run in parallel. [§§4.3–4.4](https://doi.org/10.1002/qj.2455)

<!--
1:10

In Weather@Home, a BOINC work unit runs both the global and regional models on one volunteer PC for one model year. The global model supplies boundary data to the regional model on that PC, with no grid exchange between volunteers during the job. The host returns results and the final model state to the server, which uses that state to initialise the next year's job. Parallel across ensemble members, sequential across years within each member.

The chart shows a separate CPDN configuration documented in 2006. Local post-processing reduced about six hundred megabytes of model output to about twelve megabytes to upload, a fiftyfold reduction. The choice of diagnostics determines what researchers can recover later, such as the hour of a temperature extreme.

The archive can still reach terabyte scale. One HadAM4 ensemble in the CEDA catalogue spans about eight thousand four hundred files and two terabytes.

[Weather@Home, §§4.3–4.4](https://doi.org/10.1002/qj.2455) · [CEDA HadAM4 archive](https://catalogue.ceda.ac.uk/uuid/9c41e3aa67024bbdad796290a861e968/)
-->

---
class: dcm-light dcm-figure
---

# Distributed data management in FDS

## Data · 3/3

CPDN’s central catalogue tells researchers which servers hold the files for each simulation.

![Two archive layouts. Partitioning stores A on server 1 and B on server 2. Replication stores both A and B on each server.](./figures/archive-partitioning-replication.png)

One way to apply **atomicity** is to mark a result complete only after all its files pass validation.

[Client–server 4.1-5](https://drive.google.com/file/d/11yL3VE4ZE5tMkhBVSce5rYM92HMTCLjd/view) · [Atomicity 4.2‑5, 4.2‑6](https://drive.google.com/file/d/17yiqUnUF1XTP8Wrc1mzgSTrda1FtdOY2/view) · [Replication 4.3-5](https://drive.google.com/file/d/1htnuTTCCtcY2ivGsbq3ARdnF0VKWFra6/view) · [CPDN archive](https://doi.org/10.5194/adgeo-8-49-2006)

<!--
1:20

The Self-Organization lecture introduces the client–server architecture used here. In the 2006 design, a central metadata catalogue indexed run parameters and file locations across independently operated data servers. Researchers could query the catalogue by parameter value and retrieve the corresponding output. Linking the output to its run configuration establishes provenance.

Transaction atomicity gives us a useful publication requirement. Suppose a complete run consists of four files. Uploads can arrive independently, and the catalogue should expose the run as complete only after all four files are validated against their run metadata. The requirement concerns the visibility of the result to readers.

Finally, the documented architecture partitioned one copy of the dataset across servers. Replication would store additional copies and improve availability during a server outage. Ensemble members have distinct configurations, so they provide separate observations of the model's response to parameter choices.
-->

---
class: dcm-light dcm-figure dcm-template
---

# What makes a climate simulation expensive?

## Computation · 1/3

- Subdividing 3D space scales $O(N^3)$
- Higher resolution forces smaller timesteps to avoid numerical instability
- Final theoretical scaling is $O(N^4)$

<div class="text-xs">

| **Model**           | **Type**                        | **Time Step**                        | **Approx. Grid Spacing**                                 | **Vertical Levels**            |
|-----------------|-----------------------------|----------------------------------|----------------------------------------------------------------------|----------------------------|
| HadCM3 / HadSM3 | Global Coupled / Slab Ocean | 30m - 3h (Atmosphere) 1h (Ocean) | ~280 km × 295 km (Atmosphere) ~140 km × 100 km (Ocean) | 19 (Atmosphere) 20 (Ocean) |
| HadAM3P         | Global Atmosphere-Only      | 10m - 3h                         | ~140 km × 150 km                                                     | 19                         |
| HadAM4          | Global Atmosphere-Only      | 15m                              | ~90 km or ~60 km                                                     | 38 to 85                   |
| HadRM3P         | Nested Regional Model       | 5m                               | ~50 km × 50 km ~25 km × 25 km                                        | 19                         |

</div>

https://climateprediction.net/resources-for-schools/models-used-in-cpdn

---
class: dcm-light dcm-figure dcm-template flex flex-col
---

# How CPDN distributes the computation

## Computation · 2/3

<div class="my-auto">

- Every volunteer computer runs an independent simulation
- Results get combined into **Probability Density Funcions**
  - Filtering: some results will not be physically plausible
  - Weighting: each run gets weighted according to its historical accuarcy
  - Interpolating: estimate the result of parameter combination that were not simulated
  - Comparison: use independent models to prevent structural overconfidence
  
Grusdt et al. (2026). On combining climate models into weighted ensembles 10.5194/esd-17-1589-2026. 

</div>

---
class: dcm-light dcm-figure dcm-template flex flex-col
---


# How CPDN scales

## Computation · 3/3

<div class="my-auto">

- CPDN is Embarrassingly Parallel during the simulation
- Single simulations still suffer from strong dependencies
- Number of simulations scales linearly
- Simulation resolutions hits a wall on consumer hardware

</div>
---
class: dcm-light dcm-figure
---

# Who can see volunteer metadata?

## Privacy · 1/3

**Pseudonymity** · Volunteers can use an alias on their public profile. Reusing that alias on a profile that identifies them can expose their CPDN contribution history.

![Three observers have different views. A public profile may show a chosen name, contribution summary and hardware details. The project operator has account information. A network observer may see connection endpoints and timing.](./figures/privacy-volunteer-visibility.png)

[CPDN Rules and Policies](https://climateprediction.net/volunteer-your-computer/rules-and-policies) · [FDS 6.1 Privacy](https://drive.google.com/file/d/1j4RkuiCz38g1n4rAYguLqwcuhJhxdQMT/view)

<!--
0:35

CPDN lets volunteers choose a public account name, so they can participate under a pseudonym. The public profile may show contributions under that name. The project operator can still link the account to its registration email. A public observer could identify a volunteer who reuses the same pseudonym on a profile that shows their real name. A network observer may infer participation from connection endpoints or timing.
-->

---
class: dcm-light dcm-figure
---

# Separate research output from account data

## Privacy · 2/3

Researchers need to trace each result to its model settings. CPDN can keep volunteer account details in a restricted record.

![Data minimisation example. A public scientific catalogue holds run IDs, model versions and outputs. Restricted participation services hold account details, host capabilities and credit records. Access to the mapping between runs and accounts is restricted.](./figures/privacy-data-minimisation.png)

*Illustrative data minimisation design.* [FDS 6.1 Privacy](https://drive.google.com/file/d/1j4RkuiCz38g1n4rAYguLqwcuhJhxdQMT/view)

<!--
0:35

The scientific catalogue needs the run identifier, model version and output metadata. Scheduling and credit may need to associate that run with a host or account. Keeping the mapping within participation services preserves scientific provenance and limits what a public observer can link. CPDN also signs executables, which authenticates the distributed code. Runtime permissions determine what that code can access on a volunteer's device.
-->

---
class: dcm-light dcm-figure
---

# Differential privacy as an improvement

## Privacy · 3/3

**Potential weakness** · If CPDN published exact counts by region, a change from zero to one in a small region could reveal who joined to someone with local knowledge.

![Theoretical Laplace error for regional volunteer counts. Privacy parameters 0.25, 0.5, 1 and 2 yield mean absolute errors of 4, 2, 1 and 0.5 volunteers per region respectively.](./figures/privacy-laplace-error.png)

**Proposed improvement** · Add calibrated noise to limit what the published counts reveal about any one volunteer. [FDS 6.2b Differential Privacy](https://drive.google.com/file/d/1WDVBnY5hV299kc7um714UEBAvAoUEUnQ/view)

<!--
0:35

Suppose a small region’s published count goes from zero to one. Someone who knows who might have joined could infer that person’s participation. Differential privacy is a proposed improvement for this kind of release. With one region per volunteer, adding or removing one person changes the histogram by at most one count. At epsilon zero point five, the Laplace mechanism introduces a mean absolute error of two volunteers per region. The guarantee applies to the released counts. Public profiles require separate protections.
-->
