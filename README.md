# Distributed Climate Model

## Team roles

- **Communication:** Xander
- **Data:** Etienne
- **Computation:** Linus
- **Privacy:** Together

## Research goal

Show how small climate models work, introduce the challenges of scaling them through the four FDS topics, and explain how Climateprediction.net (CPDN) addresses those challenges in practice.

The presentation starts with a small weather model, then explores the challenges of increasing its complexity before turning to CPDN as a real-world example of distributed climate modelling.

## Research questions

### 1. Introduction — Small weather model

- How does a simple weather model work?
- What physical variables and input data are needed?
- How is the atmosphere divided into grid cells?
- How is the weather calculated over time?
- How do we move from short-term weather predictions to long-term climate simulations?

### 2. Computation

- How much computing power does a small weather model require?
- What happens when we increase the resolution or simulation duration?
- How can we split the calculations across multiple processors or computers?
- Why do we need multiple simulation runs?

### 3. Communication

- Why do computing nodes need to communicate during a weather simulation?
- How do computers exchange information during a simulation?
- How data dependencies affect synchronization?
- What happens when communication becomes a bottleneck?
- How can simulation system recover from node or communication failures?

### 4. Data

- How much data does a weather model generate?
- How does the amount of data increase with model complexity?
- How can data be distributed and stored across computers?
- How do we ensure consistent and correct results?

### 5. Scaling to CPDN

- What is Climateprediction.net?
- Why is distributed volunteer computing suitable for climate modelling?
- How does CPDN distribute simulations using BOINC?
- How does CPDN address the previously introduced computation, communication, and data challenges?
- What are the advantages compared to traditional supercomputers?

### 6. Privacy

- Why does privacy become relevant when using private computers?
- What information is collected from volunteers?
- How are volunteers' identities and private data protected?
- Which privacy concepts from the FDS lectures are applicable?

### 7. Conclusion

- What has CPDN achieved scientifically?
- What are the limitations of this distributed approach?
- What are the future opportunities?

## Presentation storyline

1. **Small weather model:** Understand the fundamental problem.
2. **Increasing complexity:** Explore higher resolution, longer periods, and more simulations.
3. **Scaling challenges:** Introduce computation, communication, and data.
4. **CPDN — Real-world solution:** Show how distributed volunteer computing supports climate simulations.
5. **Privacy:** Discuss new challenges introduced by volunteer computing.
6. **Conclusion:** Summarize achievements, limitations, and future opportunities.

Privacy should follow the introduction of CPDN, because volunteer computing introduces privacy concerns that are largely absent from a simple weather model.

CPDN should be presented as a solution for scaling the **number of climate simulations**, not necessarily the resolution of an individual simulation.
