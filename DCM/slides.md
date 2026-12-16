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
duration: 10min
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
**0:00–0:15** · 15 sec · Part 1 of 10

CPDN pools computing time donated by volunteers. Researchers run many versions of a climate experiment, called an ensemble, to estimate how likely events such as heatwaves are under different climate conditions.

[About CPDN](https://climateprediction.net/) · [Climate ensembles](https://climateprediction.net/resources-for-schools/climate-ensembles)
-->

---
src: ./cpdn-opening.md
---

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

<!--
**0:55–1:30** · 35 sec · Part 2 of 10
-->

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

<!--
**1:30–2:05** · 35 sec · Part 2 of 10
-->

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

<!--
**2:05–2:35** · 30 sec · Part 3 of 10
-->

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

<!--
**2:35–3:10** · 35 sec · Part 3 of 10
-->

---
class: dcm-light dcm-figure output-scaling
---

# Scaling simulation output

## Data · 1/3

A 100 × 100 grid produces **9.6 MB per day** when we save five 8-byte values per cell every hour.<br>
Each row builds on the one above it by changing a single setting.

![Log-scale dot plot of cumulative model configurations. Output rises from 9.6 MB on a 100 by 100 grid for one day to 38.4 MB at 200 by 200, 269 MB after seven days, 14 GB after a year, 280 GB with 20 vertical levels, and 280 TB with 1,000 runs.](./figures/data-output-scaling.png)

An **ensemble** is a set of runs with different starting conditions or model settings.<br>
In this example, 1,000 runs at 280 GB each produce **280 TB** of uncompressed output.

<!--
**3:10–4:05** · 55 sec · Part 4 of 10

How much data does a climate simulation produce? Let’s start with a grid of 100 by 100 cells. Every hour, we save five values per cell, including temperature and pressure. At eight bytes per value, that gives us 9.6 megabytes per day.

Each row changes one setting. Doubling the resolution in both directions gives us four times as much data. Extend the simulation to a year and add twenty vertical levels, and we reach about 280 gigabytes.

Now imagine an ensemble of a thousand runs with slightly different starting conditions. That’s 280 terabytes before compression. How much of that data actually needs to travel over the network?

**Sources**

- Illustrative calculation, separate from CPDN measurements. Decimal bytes = grid width × grid height × levels × 5 × 8 × hours × runs. Assume 365 days per year, hourly output, no compression and no file overhead.
- The six totals before rounding are 9.6 MB, 38.4 MB, 268.8 MB, 14.016 GB, 280.32 GB and 280.32 TB.
- CPDN, Climate Ensembles. https://climateprediction.net/resources-for-schools/climate-ensembles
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
**4:05–5:15** · 1 min 10 sec · Part 5 of 10

The previous slide was an example calculation. These numbers come from a real CPDN experiment described in 2006.

BOINC delivers a simulation job to a volunteer’s computer. That computer can process the output locally before sending results back. This is what we mean by data locality.

Look at the two bars. The simulation generated about 600 megabytes, but the computer uploaded only 12. That’s a 98 percent reduction.

The trade-off is what we can learn later. Suppose we save only the daily average temperature. We can no longer tell how many hours exceeded 35 degrees. We’d need to count those hours before discarding the hourly readings.

Weather at Home also keeps the global and regional models together on one computer. Once the results come back, how do researchers find a particular run?

**Sources**

- Massey et al. (2006), Data access and analysis with distributed federated data servers in climateprediction.net, sections 2.2 and 3. https://doi.org/10.5194/adgeo-8-49-2006
- Upload reduction ≈ 1 − 12/600 = 98%. This compares output sizes for one configuration.
- Massey et al. (2015), weather@home, sections 4.3–4.4. https://doi.org/10.1002/qj.2455
- Lizana et al. (2023), HadAM4 ensemble, CEDA. https://catalogue.ceda.ac.uk/uuid/9c41e3aa67024bbdad796290a861e968/
-->

---
class: dcm-light dcm-figure archive-layout
---

# Distributed data management in FDS

## Data · 3/3

CPDN’s central catalogue tells researchers which servers hold the files for each simulation.

| Storage layout | Partitioning only (2006) | With replication (example) |
| :--- | :---: | :---: |
| Server 1 | Run A | Runs A and B |
| Server 2 | Run B | Runs A and B |
| If Server 1 fails | Only run B is available | Both runs remain available |

One way to apply **atomicity** is to mark a result complete only after all its files pass validation.

[Client–server 4.1-5](https://drive.google.com/file/d/11yL3VE4ZE5tMkhBVSce5rYM92HMTCLjd/view) · [Atomicity 4.2‑5, 4.2‑6](https://drive.google.com/file/d/17yiqUnUF1XTP8Wrc1mzgSTrda1FtdOY2/view) · [Replication 4.3-5](https://drive.google.com/file/d/1htnuTTCCtcY2ivGsbq3ARdnF0VKWFra6/view) · [CPDN archive](https://doi.org/10.5194/adgeo-8-49-2006)

<!--
**5:15–6:30** · 1 min 15 sec · Part 6 of 10

Suppose we need the temperature output for run A. Our client asks CPDN’s central catalogue which server holds the files and which model settings produced them. That’s a **client–server architecture**.

The middle column illustrates **partitioning** in CPDN’s 2006 archive. The servers shared one copy of the dataset. In our example, if Server 1 goes offline, we can still download B, but A is unavailable.

BOINC can run the same job on multiple computers to check whether the results agree. That’s **computational replication**.

The right column shows how **data replication** could improve availability. We could store both runs on both servers. Either server could then fail without interrupting access to the results, at twice the storage cost.

Finally, suppose run A has four files. We could use **atomicity** to publish them together. The files can arrive separately. Once all four pass validation, a single transaction publishes all four catalogue links or none.

**Sources**

- Massey et al. (2006), Data access and analysis with distributed federated data servers in climateprediction.net, sections 2.2 and 3. https://doi.org/10.5194/adgeo-8-49-2006
- The 2006 paper describes distributed storage and a central metadata database. The two-server example simplifies that design. Full replication and atomic publication are teaching examples.
- BOINC, [Job replication](https://github.com/BOINC/boinc/wiki/Job-replication). Projects can optionally run the same job on multiple hosts to validate results.
- H. Schuldt, FDS 4.1, slide 5, client–server architecture. https://drive.google.com/file/d/11yL3VE4ZE5tMkhBVSce5rYM92HMTCLjd/view
- H. Schuldt, FDS 4.2, slides 5–6, transaction atomicity. https://drive.google.com/file/d/17yiqUnUF1XTP8Wrc1mzgSTrda1FtdOY2/view
- H. Schuldt, FDS 4.3, replication and availability. https://drive.google.com/file/d/1htnuTTCCtcY2ivGsbq3ARdnF0VKWFra6/view
-->

---
class: dcm-light dcm-figure
---

# Who can see volunteer metadata?

## Privacy · 1/3

**Pseudonymity** · Volunteers can use an alias on their public profile. Reusing that alias on a profile that identifies them can expose their CPDN contribution history.

![Three observers have different views. A public profile may show a chosen name, contribution summary and hardware details. The project operator has account information. A network observer may see connection endpoints and timing.](./figures/privacy-volunteer-visibility.png)

[CPDN Rules and Policies](https://climateprediction.net/volunteer-your-computer/rules-and-policies) · [FDS 6.1 Privacy](https://drive.google.com/file/d/1j4RkuiCz38g1n4rAYguLqwcuhJhxdQMT/view)

<!--
**6:30–7:05** · 35 sec · Part 7 of 10

What can people learn about volunteers? According to CPDN’s privacy policy, the website can show my chosen name, contributions and hardware details. CPDN knows my email address but keeps it and my computer’s network address off the public site.

Someone observing network traffic might still infer that I participate.

And pseudonymity has limits. If I reuse my username on a personal website, someone could link both profiles.

**Sources**

- CPDN, Rules and Policies, “Privacy policy”, “Information about your computer” and “Your email address”. https://climateprediction.net/volunteer-your-computer/rules-and-policies
- Massey et al. (2006), Data access and analysis with distributed federated data servers in climateprediction.net, sections 2.2 and 3. https://doi.org/10.5194/adgeo-8-49-2006
- I. Wagner, FDS 6.1, Introduction to privacy, pseudonymity and unlinkability. https://drive.google.com/file/d/1j4RkuiCz38g1n4rAYguLqwcuhJhxdQMT/view
- Network visibility is an illustrative threat model. What an observer can infer depends on their position and the network configuration.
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
**7:05–7:40** · 35 sec · Part 7 of 10

CPDN’s public code shows one example of access control. Its OpenIFS file service checks who’s signed in and whether they’re authorised to upload files.

Here we propose data minimisation. To study a heatwave, researchers need the temperature files and model settings. Why give them the volunteer’s email?

A separate research ID could improve unlinkability. Only the credit service would need the link between that ID and the volunteer’s account.

**Sources**

- I. Wagner, FDS 6.1, Introduction to privacy, pseudonymity and unlinkability. https://drive.google.com/file/d/1j4RkuiCz38g1n4rAYguLqwcuhJhxdQMT/view
- CPDN, Rules and Policies, “Privacy policy”, “Information about your computer” and “Your email address”. https://climateprediction.net/volunteer-your-computer/rules-and-policies
- CPDN, [OpenIFS file service and approved uploaders](https://github.com/CPDN-git/oifs_ancil_repo_scripts#readme) and [upload handler](https://github.com/CPDN-git/oifs_ancil_repo_scripts/blob/master/oifs_upload_handler.php).
- The separate research ID and restricted mapping are a proposed design. CPDN’s public upload code does not establish how its volunteer database is structured.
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
**7:40–8:20** · 40 sec · Part 8 of 10

CPDN’s dashboard code counts successful simulations by batch. We found no evidence of differential privacy in the public code we reviewed.

Where might it help? Suppose CPDN published regional volunteer counts. A rise from zero to one could reveal who joined in a small community.

We could add calibrated random noise to those counts. On this graph, smaller epsilon means stronger privacy and more error. At zero point five, the counts are off by two volunteers per region on average.

**Sources**

- CPDN, [OpenIFS batch statistics](https://github.com/CPDN-git/oifs_webpages/blob/master/oifs_batch_runtime.py#L110-L115). The code counts successful results by batch. Regional volunteer counts are a hypothetical example.
- I. Wagner, [FDS 6.2b, Differential Privacy](https://drive.google.com/file/d/1WDVBnY5hV299kc7um714UEBAvAoUEUnQ/view). The graph assumes one region per volunteer and Laplace noise with sensitivity one.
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

<!--
**8:20–8:55** · 35 sec · Part 9 of 10
-->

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

<!--
**8:55–9:30** · 35 sec · Part 10 of 10
-->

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

<!--
**9:30–10:00** · 30 sec · Part 10 of 10
-->

---
class: dcm-light dcm-figure conclusion
disabled: true
---

# Conclusion

<img src="./figures/basel-skyline.png" alt="Basel skyline along the Rhine" />
