# Data in distributed climate modelling

These notes follow the three Data slides in the [Slidev deck](../DCM/slides.md). Allow 3½ minutes for the section.

## What drives model output volume? (1 minute)

A weather model starts from an estimate of the atmosphere and updates values such as temperature, pressure, humidity and wind on a grid. The model uses its current state for the calculation and saves selected snapshots for analysis. A checkpoint is a saved model state that allows a run to resume.

The plot starts with a 100 × 100 grid, five values per cell, eight bytes per value and one snapshot per simulated hour. The daily output is 9.6 MB before compression. Doubling the horizontal resolution in both directions gives 38.4 MB per day. Keeping that grid and extending the run to 7 days gives about 269 MB and extending it to a year gives 14 GB. Adding 20 vertical levels raises the annual total to about 280 GB per run. A 1,000-member ensemble produces about 280 TB under the same assumptions.

## Data locality in CPDN (1 minute 10 seconds)

Climateprediction.net (CPDN) uses BOINC to send a volunteer the files for an independent simulation and collect the results. The volunteer computer processes the model output locally and uploads the selected results. In one setup documented in 2006, a run produced about 600 MB and uploaded about 12 MB after processing, roughly fifty times less data. This illustrates **data locality**. Processing output where it is generated saves bandwidth. Choosing what to keep also limits what researchers can ask later. For example, daily averages alone cannot show when an hourly peak occurred.

One later CPDN HadAM4 temperature archive contains about 8,400 files and 2 TB. [CEDA dataset catalogue](https://catalogue.ceda.ac.uk/uuid/9c41e3aa67024bbdad796290a861e968/)

Sources include the [CPDN Technical FAQs](https://climateprediction.net/volunteer-your-computer/technical-faqs), [BOINC Data Flow](https://github.com/BOINC/boinc/wiki/DataFlow) and [Massey et al. (2006), §§2.2–2.4](https://doi.org/10.5194/adgeo-8-49-2006).

## Data fundamentals in the FDS lectures (1 minute 20 seconds)

The CPDN design documented in 2006 used a central catalogue to record model parameters and file locations. Scientific output was spread across several data servers. In terms of **FDS 4.1**, volunteers used a client-server system. Project servers coordinated file transfers.

**FDS 4.2** explains why consistency matters when separate updates affect shared data. CPDN runs can finish and upload independently because each run has its own model state. When a result arrives, its files still need to be associated with the correct run and settings so researchers can compare experiments.

**FDS 4.3** distinguishes partitioning from replication. The documented design spread different parts of the dataset across servers. Replication would store copies of the same data on multiple servers to improve availability. An ensemble contains runs with different settings so that researchers can study uncertainty.

See [FDS slide 4.1-5 on client–server architecture](https://drive.google.com/file/d/11yL3VE4ZE5tMkhBVSce5rYM92HMTCLjd/view), [FDS slides 4.2-5 and 4.2-6 on transactions and ACID](https://drive.google.com/file/d/17yiqUnUF1XTP8Wrc1mzgSTrda1FtdOY2/view), [FDS slide 4.3-5 on data replication](https://drive.google.com/file/d/1htnuTTCCtcY2ivGsbq3ARdnF0VKWFra6/view) and [Massey et al. (2006), §3](https://doi.org/10.5194/adgeo-8-49-2006).
