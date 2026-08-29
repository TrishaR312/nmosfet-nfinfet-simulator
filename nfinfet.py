import numpy as np
import matplotlib.pyplot as plt

# Device parameters
BETA = 1e-3       # A/V^2
VT = 0.5          # Threshold voltage (V)
LAMBDA = 1.0      # Channel-length modulation parameter (1/V)
VDD = 1.0         # Supply voltage (V)

# Smoothing parameter
smooth = 0.1

# Smooth maximum function returns smooth approximation of max(a,b).
def smooth_max(a, b, s):
    return 0.5 * (a + b + np.sqrt((a - b)**2 + s**2))

# Drain current ID
def id_nfin(VGS,VDS):
    # Overdrive Voltage
    VOV = VGS - VT 
    VOV_eff = smooth_max(VOV, 0, smooth)
    
    ID_linear = BETA * (VOV_eff * VDS - 0.5 * VDS**2)
    ID_sat = 0.5 * BETA * VOV_eff**2 * (1+LAMBDA*VDS)
    
    # Transition around VDS = VOV
    T = 1 / (1 + np.exp(-(VDS - VOV_eff) / smooth))

    # Blend the two regions
    ID = ((1-T)*ID_linear + T*ID_sat)

    # Prevent negative current
    ID = np.maximum(ID,0)

    return ID


# ID-VDS Characteristics
def plot_id_vds():
    VGS_values = np.array([0.5, 0.6, 0.7, 0.8, 0.9, 1.0])

    VDS = np.linspace(0, VDD, 1000)

    plt.figure(figsize=(9,6))

    for VGS in VGS_values:
        ID = id_nfin(VGS,VDS)

        plt.plot(
            VDS,
            ID * 1e6,
            label=f"$V_{{GS}}$ = {VGS:.1f} V"
            )

    # Linear/Soft Saturation Boundary
    VGS_boundary = np.linspace(VT,VDD,500)
    VDS_boundary = VGS_boundary - VT

    ID_boundary = id_nfin(VGS_boundary,VDS_boundary)

    plt.plot(
        VDS_boundary,
        ID_boundary * 1e6,
        "k--",
        linewidth=2,
        label="Linear/Soft Saturation Boundary"
    )

    # Soft/Deep Saturation Boundary
    VDS_deep = VGS_boundary

    ID_deep = id_nfin(VGS_boundary,VDS_deep)

    valid = VDS_deep <= VDD

    plt.plot(
        VDS_deep[valid],
        ID_deep[valid] * 1e6,
        "r--",
        linewidth=2,
        label="Soft / Deep Saturation Boundary"
    )

    plt.xlabel("$V_{DS}$ (V)")
    plt.ylabel("$I_D$ ($\\mu$A)")
    plt.title("$I_D-V_{DS}$ Characteristics")

    plt.grid(True)
    plt.legend()
    plt.xlim(0, VDD)
    plt.ylim(bottom=0)

    plt.tight_layout()

    plt.savefig(
        "plots/nfinfet_id_vds.png",
        dpi=300,
        bbox_inches="tight"
        )

    plt.show()

# ID-VGS Characteristics
def plot_id_vgs():
    VGS = np.linspace(0, VDD, 1000)

    VDS_values = np.array([0.0, 0.1, 0.2, 0.3, 0.4, 0.5])

    plt.figure(figsize=(9,6))

    for VDS in VDS_values:
        ID = id_nfin(VGS,VDS)

        plt.plot(
            VGS,
            ID * 1e6,
            label=f"$V_{{DS}}$ = {VDS:.1f} V"
        )

    # Cut-off Boundary
    plt.axvline(
        VT,
        linestyle="--",
        linewidth=2,
        label="Threshold Voltage"
    )

    plt.xlabel("$V_{GS}$ (V)")
    plt.ylabel("$I_D$ ($\\mu$A)")
    plt.title("$I_D-V_{GS}$ Characteristics")

    plt.grid(True)
    plt.legend()
    plt.xlim(0, VDD)
    plt.ylim(bottom=0)

    plt.tight_layout()

    plt.savefig(
        "plots/nfinfet_id_vgs.png",
        dpi=300,
        bbox_inches="tight"
        )

    plt.show()

if __name__ == "__main__":
    plot_id_vds()
    plot_id_vgs()