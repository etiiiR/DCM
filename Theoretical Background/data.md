# Distributed data management in Climateprediction.net

Reference notes for the three-slide [Data section](../DCM/slides.md) and the [mini-seminar report](../report/cpdn-data-and-privacy.tex). The speaker notes total 3½ minutes.

## Scaling simulation output (1 minute)

The numerical time step governs the evolution of the model state. The output sampling interval governs the frequency at which fields or derived diagnostics enter the scientific dataset. Checkpoints serialise the state required to resume execution.

The plot assumes a dense output grid, five 64-bit field values per cell and one snapshot per simulated hour. At fixed precision, raw volume is proportional to the number of grid cells, saved snapshots and ensemble members. Doubling the horizontal resolution along both axes raises daily output from 9.6 MB to 38.4 MB. On the finer grid, 7 days yield about 269 MB and 365 days yield about 14 GB. Adding 20 vertical levels produces about 280 GB per year and scaling to 1,000 runs produces about 280 TB. These are illustrative uncompressed volumes in decimal units.

## Data locality in CPDN (1 minute 10 seconds)

A BOINC work unit specifies an independent simulation and references its inputs. The volunteer host maintains the model state and performs local post-processing. In the 2006 configuration, a simulation generated about 600 MB and the host uploaded about 12 MB after processing, a reduction by a factor of about fifty. Selecting diagnostics reduces network transfer and determines the temporal resolution of downstream analyses. Extracting the time of a peak requires finer output or a diagnostic designed to record it. [Massey et al. (2006), §§2.2–2.4](https://doi.org/10.5194/adgeo-8-49-2006) · [BOINC Data Flow](https://github.com/BOINC/boinc/wiki/DataFlow) · [CPDN Technical FAQs](https://climateprediction.net/volunteer-your-computer/technical-faqs)

The documented research infrastructure held NetCDF outputs on federated data servers and indexed the model parameters and file locations centrally. A later HadAM4 temperature archive contains about 8,400 files and 2 TB of six-hourly data. [Massey et al. (2006), §3](https://doi.org/10.5194/adgeo-8-49-2006) · [CEDA dataset catalogue](https://catalogue.ceda.ac.uk/uuid/9c41e3aa67024bbdad796290a861e968/)

## Distributed data management in FDS (1 minute 20 seconds)

The **client–server architecture** divides responsibilities between volunteer clients and project services. The documented central catalogue lets researchers select results by model parameters and resolve their file locations across the federated archive. [FDS slide 4.1-5](https://drive.google.com/file/d/11yL3VE4ZE5tMkhBVSce5rYM92HMTCLjd/view)

**Transaction atomicity** motivates a publication invariant. A run should become visible as complete only after its expected files have been validated and matched to its metadata. A possible design stages files durably before exposing a validated manifest in a single catalogue update. An idempotent retry can identify the output by run and file role and verify that the content matches. [FDS slides 4.2-5 and 4.2-6](https://drive.google.com/file/d/17yiqUnUF1XTP8Wrc1mzgSTrda1FtdOY2/view)

The 2006 design **partitioned** one copy of the dataset across servers. **Data replication** could improve availability by storing additional copies of each partition. **Computational replication** repeats a work unit to validate its output. An ensemble varies the run configuration to study model sensitivity and uncertainty. [FDS slide 4.3-5](https://drive.google.com/file/d/1htnuTTCCtcY2ivGsbq3ARdnF0VKWFra6/view) · [Massey et al. (2006), §3](https://doi.org/10.5194/adgeo-8-49-2006) · [BOINC Job Replication](https://github.com/BOINC/boinc/wiki/JobReplication)
