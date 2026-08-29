import numpy as np
import matplotlib.pyplot as plt

# Device parameters
BETA = 10e-3       # A/V^2
VT = 0.5           # Threshold Voltage in V
LAMBDA = 0         # Channel-length modulation parameter in 1/V
VDD = 1.0          # Supply Voltage in V

# Smoothing parameter
smooth = 0.015

''' 
Smooth maximum function
Parameters:
    a, b : input values
    s    : smoothing parameter
Returns:
    Smooth approximation of max(a, b)
'''
def smooth_max(a, b, s):
    return 0.5 * (a + b + np.sqrt((a - b)**2 + s**2))

'''
Calculate nMOSFET drain current
Parameters:
    VGS : Gate-to-source voltage (V)
    VDS : Drain-to-source voltage (V)
Returns:
    Drain current ID (A)
'''
def id_nmos(VGS, VDS):
    
    # Overdrive voltage
    VOV = VGS - VT

    # Smoothly enforce cutoff
    VOV_eff = smooth_max(VOV, 0.0, smooth)

    # Linear-region current
    ID_linear = BETA * (
        VOV_eff * VDS - 0.5 * VDS**2
    )

    # Saturation current
    ID_sat = 0.5 * BETA * VOV_eff**2

    # Smooth transition around: VDS = VOV
    transition = 1 / (
        1 + np.exp(-(VDS - VOV_eff) / smooth)
    )

    # Smoothly blend the two regions
    ID = (1 - transition) * ID_linear + transition * ID_sat

    # Drain current cannot be negative
    ID = np.maximum(ID, 0)

    return ID


# ID-VDS Characteristics
def plot_id_vds():
    VGS_values = np.array([
        0.50,
        0.55,
        0.60,
        0.65,
        0.70,
        0.75,
        0.80,
        0.85,
        0.90,
        0.95,
        1.00
    ])

    VDS = np.linspace(0, VDD, 1000)

    plt.figure(figsize=(9, 6))

    for VGS in VGS_values:
        ID = id_nmos(VGS, VDS)

        plt.plot(
            VDS,
            ID * 1000,
            label=f"$V_{{GS}}$ = {VGS:.1f} V"
        )

    # Linear / soft-saturation boundary where VDS = VGS - VT

    VGS_boundary = np.linspace(VT, VDD, 500)
    VDS_boundary = VGS_boundary - VT

    ID_boundary = id_nmos(
        VGS_boundary,
        VDS_boundary
    )

    plt.plot(
        VDS_boundary,
        ID_boundary * 1000,
        'k--',
        linewidth=2,
        label="Linear / Soft Saturation Boundary"
    )

    # Soft / deep saturation boundary where VDS = VGS

    VDS_deep = VGS_boundary

    ID_deep = id_nmos(
        VGS_boundary,
        VDS_deep
    )

    valid = VDS_deep <= VDD

    plt.plot(
        VDS_deep[valid],
        ID_deep[valid] * 1000,
        'r--',
        linewidth=2,
        label="Soft / Deep Saturation Boundary"
    )

    plt.xlabel("$V_{DS}$ (V)")
    plt.ylabel("$I_D$ (mA)")
    plt.title("$I_D-V_{DS}$ Characteristics")

    plt.grid(True)
    plt.legend()
    plt.xlim(0, VDD)
    plt.ylim(bottom=0)

    plt.tight_layout()

    plt.savefig(
        "plots/nmosfet_id_vds.png",
        dpi=300,
        bbox_inches="tight"
        )

    plt.show()


# ID-VGS characteristics
def plot_id_vgs():
    VGS = np.linspace(0, VDD, 1000)

    VDS_values = np.array([
        0.00,
        0.05,
        0.10,
        0.15,
        0.20,
        0.25,
        0.30,
        0.35,
        0.40,
        0.45,
        0.50])

    plt.figure(figsize=(9, 6))

    for VDS in VDS_values:
        ID = id_nmos(VGS, VDS)

        plt.plot(
            VGS,
            ID * 1000,
            label=f"$V_{{DS}}$ = {VDS:.1f} V"
        )

    plt.axvline(
        VT,
        linestyle="--",
        linewidth=2,
        label="Threshold Voltage"
    )

    plt.xlabel("$V_{GS}$ (V)")
    plt.ylabel("$I_D$ (mA)")
    plt.title("$I_D-V_{GS}$ Characteristics")

    plt.grid(True)
    plt.legend()
    plt.xlim(0, VDD)
    plt.ylim(bottom=0)

    plt.tight_layout()

    plt.savefig(
        "plots/nmosfet_id_vgs.png",
        dpi=300,
        bbox_inches="tight"
        )

    plt.show()

if __name__ == "__main__":
    plot_id_vds()
    plot_id_vgs()