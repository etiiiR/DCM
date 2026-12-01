# Research Questions



## Goal of the Research:

First we show how to model small climate models and then we go on and show how to scale it to CPDN, like we start with a small example how to model the weather and then go on with CPDN.


The idea is to start with a small weather model, introduce the challenges of scaling it up through the four FDS topics, and then show how CPDN addresses these challenges in practice.

# **Research To-Do – From Weather Modelling to CPDN**

## **1. Introduction – Small weather model**

- How does a simple weather model work?
- What physical variables and input data are needed?
- How is the atmosphere divided into grid cells?
- How is the weather calculated over time?
- How do we move from short-term weather predictions to long-term climate simulations?

## **2. Computation**

- How much computing power does a small weather model require?
- What happens when we increase the resolution or simulation duration?
- How can we split the calculations across multiple processors or computers?
- Why do we need multiple simulation runs?

## **3. Communication**

- How do computers exchange information during a simulation?
- When do computers need to synchronize?
- What happens when communication becomes a bottleneck?
- What happens when a computer fails?

## **4. Data**

- How much data does a weather model generate?
- How does the amount of data increase with model complexity?
- How can data be distributed and stored across computers?
- How do we ensure consistent and correct results?

## **5. Scaling to CPDN**

- What is Climateprediction.net?
- Why is distributed volunteer computing suitable for climate modelling?
- How does CPDN distribute simulations using BOINC?
- How does CPDN address the previously introduced computation, communication and data challenges?
- What are the advantages compared to traditional supercomputers?

## **6. Privacy**

- Why does privacy become relevant when using private computers?
- What information is collected from volunteers?
- How are volunteers' identities and private data protected?
- Which privacy concepts from the FDS lectures are applicable?

## **7. Conclusion**

- What has CPDN achieved scientifically?
- What are the limitations of this distributed approach?
- What are the future opportunities?

## **Presentation storyline**

**Small weather model**

Understanding the fundamental problem

**Increasing complexity**

Higher resolution, longer periods, more simulations

Computation

Communication

Data

Challenges of scaling

**CPDN – Real-world solution**

Distributed volunteer computing

**Privacy**

New challenges introduced by volunteer computing

**Conclusion**

I would deliberately place privacy after introducing CPDN, because volunteer computing introduces privacy concerns that are largely absent from a simple weather model.

Also, CPDN should be presented as a solution for scaling the **number of climate simulations**, not necessarily the resolution of an individual simulation.