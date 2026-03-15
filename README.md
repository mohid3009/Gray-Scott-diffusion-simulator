# Gray-Scott Reaction-Diffusion System Simulator

Reaction–diffusion systems are widely studied in physics, chemistry, and biology as models of self-organization and emergent pattern formation.

This project is an attempt to create a python simulation of the Gray-Scott Reaction-Diffusion system to explore Turing patterns produced by varying the feed rate (f) and kill rate (k).

The goal of this project is to explore how simple chemical
interactions can generate complex emergent structures such
as spots, stripes, labyrinths, and fingerprint-like patterns.


![img](img/e3.gif)


## What's a reaction-diffusion system?
A reaction–diffusion system is a mathematical model describing two processes occurring simultaneously:

1. **Reaction** – chemicals transform into one another
2. **Diffusion** – chemicals spread through space

**Gray-Scott Reaction-diffusion system is one such example of this system**
---

## Gray-Scott Reaction-diffusion system:
This system describes 2 chemicals:

1. U (the feed chemical)
2. V (the pattern forming chemical)

given by the equations:

```
dU/dt = Du ∇²U − UV² + f(1 − U)
dV/dt = Dv ∇²V + UV² − (f + k)V
```
where:
- f - feed rate
- k - kill rate
- UV² - autocatalytic reaction
- Du & Dv - diffusion coefficients

*The nonlinear term UV² represents the autocatalytic reaction in which V catalyses its own production by consuming U.*

Small fluctuations in chemical concentrations can grow into stable spatial structures such as spots and stripes. These structures are now known as Turing patterns.

The concept was first proposed by Alan Turing in 1952 in **"The Chemical Basis of Morphogenesis"**, where he suggested that reaction–diffusion mechanisms could explain biological pattern formation.

---
## This project:
This project simulates the Gray–Scott reaction–diffusion system, a mathematical model that produces complex spatial patterns from simple chemical interactions.

Two virtual chemicals diffuse and react across a 2D grid, leading to the spontaneous emergence of patterns such as spots, stripes, labyrinths, and fingerprint-like structures.

The simulator provides an interactive interface to explore how parameter changes affect pattern formation in real time.


---
## My Experiments and Observations:

Detailed experiment results and observations can be found here:

[View Experiments](OBSERVATIONS.md)
---


## Features:
- Real-time Gray–Scott simulation
- Interactive parameter sliders
- Preset pattern configurations
- Randomized initial conditions
- Pause and reset controls
- Pattern snapshots at multiple time steps
---

## Installation:

```
pip install numpy matplotlib
```
or
```
pip install -r requirements.txt
```

## Running the simulator:
```
python gray_scott.py
```

The ui:
[ui](img/ui.png)

The interface allows real-time exploration of parameters:

f – feed rate of chemical U  
k – removal rate of chemical V  
Du, Dv – diffusion rates  
Speed – number of simulation steps per frame

## Presets:

| Pattern      | f     | k     |
|--------------|------|------|
| Spots        | 0.055| 0.062|
| Stripes      | 0.035| 0.065|
| Labyrinth    | 0.025| 0.060|
| Mitosis      | 0.016| 0.048|
| Worms        | 0.062| 0.061|
| Fingerprint  | 0.042| 0.059|

## Future improvements:
- GPU acceleration using CUDA or PyTorch
- 3D reaction–diffusion simulations
- automatic pattern classification
