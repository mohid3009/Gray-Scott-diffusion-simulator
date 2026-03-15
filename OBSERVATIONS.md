# Experiments and Observations

This document records my observations of different patterns caused by varying the parameters of the Gray-scott reaction diffusion system

---
**Notations:**
f : feed rate
k : kill rate
Du : Diffusion of U (activator)
Dv : Diffusion of V (inhibitor)
---

## For different parameter values:

### when Du is lesser than Dv:
No stable patterns were observed for any tested values of F and K under this condition.
This suggests that the relative diffusion rates significantly influence pattern formation.
---

### F=0.03718 K=0.062 Du=0.214 Dv=0.105:

![leopard](img/e1.png)

For this set of parameters, a *spot* pattern emerged similar to those observed in leopard coat markings.
---

### F=0.030 K=0.057 Du=0.214 Dv=0.105:

![img](img/e2.png)

For this parameter set, a *stripe* pattern emerged similar to those observed in zebra coat markings.
---

### F=0.02549 K=0.0613 Du=0.214 Dv=0.1055:

![img](img/image.png)

![gif](img/e3.gif)

This set of values were interesting, it showed emergent spot replication dynamics.

The spot replication rate decreased as the grid was filled.
---

### F > 0.05518:

**Increasing feed rate f beyond 0.055 suppressed pattern formation entirely**
---

### F=0.0297 K=0.0642 Du=0.214 Dv=0.1055:

This parameter set produced similar spot replication behavior; however, increasing the kill rate reduced the replication rate beyond a certain threshold.
analogous to how pigmentation patterns propagate during embryonic skin development

The spot replication is done through splitting of the spots similar to mitosis
---

## Overall Observations:

Pattern formation in the Gray–Scott model appears highly sensitive to the interaction between feed rate (F) and kill rate (K).
Certain parameter regimes produce stable structures such as spots and stripes, while others suppress pattern formation entirely.