# MOSFET & FinFET Characteristic Simulator

A Python-based educational device simulator for studying the electrical characteristics of conventional nMOSFET and FinFET devices.

The project generates simulated \(I_D-V_{DS}\) and \(I_D-V_{GS}\) characteristics and visualizes transitions between different device operating regions.

## Features

* Conventional nMOSFET characteristic simulation
* FinFET compact-model simulation
* \(I_D-V_{DS}\) characteristics
* \(I_D-V_{GS}\) characteristics
* Linear/triode region modeling
* Saturation region modeling
* Channel-length modulation
* Smooth cutoff behavior
* Smooth transition between linear and saturation regions
* Operating-region boundary visualization

## Device Models

| Parameter           |  nMOSFET |  FinFET |
| ------------------- | -------: | ------: |
| β                   | 10 mA/V² | 1 mA/V² |
| \(V_T\)             |    0.5 V |   0.5 V |
| λ                   |    0 V⁻¹ |   1 V⁻¹ |
| \(V_{DD}\)          |      1 V |     1 V |
| Smoothing parameter |  0.015 V |   0.1 V |

The drain current is modeled using conventional MOSFET linear and saturation equations.

For saturation:

$$
I_D = \frac{1}{2}\beta V_{OV}^2(1+\lambda V_{DS})
$$

where

$$
V_{OV}=V_{GS}-V_T
$$

Smooth approximations are used around cutoff and the linear-to-saturation transition to produce continuous simulated characteristics.

The FinFET implementation is intended as an **educational compact model** rather than a full physics-based FinFET model.

## Project Structure

```text
mosfet-finfet-simulator/
│
├── nmosfet.py
├── finfet.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── plots/
    ├── nmosfet_id_vds.png
    ├── nmosfet_id_vgs.png
    ├── finfet_id_vds.png
    └── finfet_id_vgs.png
```

## Installation

Install the required Python packages:

```bash
pip install -r requirements.txt
```

## Running the Simulators

Run the nMOSFET simulator:

```bash
python3 nmosfet.py
```

Run the FinFET simulator:

```bash
python3 finfet.py
```

The programs display the simulated characteristics and save the generated plots in the `plots/` directory.

## Example Results

### nMOSFET \(I_D-V_{DS}\)

![nMOSFET ID-VDS](plots/nmosfet_id_vds.png)

### nMOSFET \(I_D-V_{GS}\)

![nMOSFET ID-VGS](plots/nmosfet_id_vgs.png)

### FinFET \(I_D-V_{DS}\)

![FinFET ID-VDS](plots/nfinfet_id_vds.png)

### FinFET \(I_D-V_{GS}\)

![FinFET ID-VGS](plots/nfinfet_id_vgs.png)

## Future Improvements

* Add configurable device parameters
* Add automatic MOSFET/FinFET characteristic comparison
* Incorporate additional short-channel effects
* Implement more detailed FinFET compact models
* Add interactive parameter sweeps

## Technologies

Python • NumPy • Matplotlib
