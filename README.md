# DoubleKickedTop

Python package for studying the **double kicked top (DKT)** using two complementary approaches: a Qiskit-based implementation and a variational quantum algorithm (VQA) workflow in PennyLane. The package is based on the model and analysis presented in
*Study of the double kicked top: A classical and quantum perspective* - Purohit, Avadhut V., and Udaysinh T. Bhosale , Phys. Rev. E **112 (2025): 014217** https://journals.aps.org/pre/abstract/10.1103/w9ml-jt9c.

## Overview

The DKT is an extension of a paragigmatic quantum kicked top and is useful for studying signatures of quantum chaos, entanglement dynamics, and the transition between time-reversal symmetric and broken-symmetry dynamics. The referenced article sshows that the transformed kick parameters $k_r$ and $k_\theta$ play distinct roles, with $k_r$ showing stronger chaos growth and $k_\theta$ showing weaker growth.

This repository provides:
- A **Qiskit implementation** of the DKT.
- A **PennyLane VQA implementation** for variational studies of the same model.
- Utilities for metrics, sweeps parameters across the domain of interest, optimization, and visualization.


## Implementations

### 1. Qiskit

The `dkt_qiskit` module contains the Qiskit-side implementation of the DKT, including utilities for building circuits and running model-specific workflows.

Typical use cases:
- Constructing DKT circuits in Qiskit.
- Running circuit-based simulations.
- Comparing model behavior across parameter settings.
- Using Qiskit-native tooling for inspection and experimentation.

Specifically: 
- Simulating and reproducing results of a few-qubit quantum many-body DKT systems. 
- Observing how dynamical entanglement grows with $k_r$.
- Realization of $k_\theta$ as an ergodicity parameter that controls the entanglement without disturbing chaos.
- Implementing VQA using cost function linear entropy. Currently, extremum (maximum and minimum both) values of $k'$ are found and showing that the cost function is for $k'=k$ (or equivalently, $k_\theta = 0$) even in this deep quantum regime.  


### 2. PennyLane VQA

The `dkt_pennylane` module contains the PennyLane-side implementation, focused on variational quantum algorithms and analysis workflows. PennyLane is designed for differentiable hybrid quantum-classical computation and supports integration with Qiskit-style workflows.


Typical use cases:
- Defining variational ansätze for the DKT model.
- Optimizing circuit parameters with classical optimizers.
- Studying metrics such as entanglement-related quantities or other observables across sweeps.
- Generating plots for entropy dynamics and parameter-dependent behavior.

Specifically:
- Generating a plot of extremum value of $k'$ versus $k$. This includes both maximum and minimum of the cost function.
- Finding the initial spin-coherent-state for which the cost function is minimum. 


### Noise Models and Fidelity Decay in the DKT

This file `noise.ipynb` implements several standard quantum noise channels and control-error models for the DKT, including Pauli noise, dephasing, amplitude damping, thermal damping, depolarizing noise, and coherent control errors. The resulting fidelity decay is used to quantify the robustness of DKT dynamics against decoherence and imperfections.



## Repository Structure

```text
DoubleKickedTop/
├── img/                      # Generated figures and plots
├── index1.ipynb              # Example notebook
├── index2.ipynb              # Example notebook
├── LICENSE
├── pyproject.toml
├── README.md
└── src
    ├── dkt_pennylane
    │   ├── __init__.py
    │   ├── metrics.py
    │   ├── model.py
    │   ├── optimizer.py
    │   ├── plot.py
    │   └── sweep.py
    └── dkt_qiskit
        ├── __init__.py
        ├── utils.py
        └── vqa.py
```

## Installation

Clone the repository and install it in editable mode:

```bash
git clone https://github.com/avadhut1987/DoubleKickedTop.git
cd DoubleKickedTop
pip install -e .
```

If you are using a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -e .
```

## Quick Start

### Qiskit workflow

```python
from dkt_qiskit import utils, vqa
```

Use this path when working directly with the Qiskit-side implementation of the DKT.

### PennyLane workflow

```python
from dkt_pennylane import model, metrics, optimizer, plot, sweep
```

Use this path when running variational experiments, optimization loops, metric evaluation, and visualization.

## Figures

The `img/` directory contains example outputs generated from simulations and sweeps, including:
- Entropy heatmaps for different parameter settings.
- Entropy-versus-time plots.
- Visual summaries of parameter-dependent behavior in the DKT model.

These outputs are intended to support the analysis of chaos-related and correlation-related structure discussed in the reference study.

## Scientific Context

This package follows the model and research direction described in:

**Study of the DKT: A classical and quantum perspective** - Avadhut Purohit and Udaysinh Bhosale, Phys. Rev. E 112, 014217 – Published 21 July, 2025. DOI: https://doi.org/10.1103/w9ml-jt9c

The study examines the DKT as an extension of the quantum kicked top, including classical and quantum signatures of chaos, fixed-point structure, Lyapunov and entropy-based analysis, and quantum-correlation behavior across regimes.


## Citation
If you use this package in your research, please cite
```
Purohit, Avadhut V., and Udaysinh T. Bhosale.
Study of the double kicked top: A classical and quantum perspective, Phys. Rev. E 112, 014217 (2025).
```

## Author
Avadhut V. Purohit

GitHub https://github.com/avadhut1987

# License
This project is licensed under the MIT License.  
See the `LICENSE` file for details.