import os
import matplotlib.pyplot as plt
import numpy as np
import camb

'''Write figures to the script location by default'''
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
FIGURES_DIR = os.path.normpath(os.path.join(SCRIPT_DIR, "..", "figures"))

'''Set up the CAMB array and function to vary the chosen parameters'''
# Base CAMB parameters (defaults give one massive neutrino and helium set using BBN consistency).
base_vals = dict(H0=67.5, ombh2=0.022, omch2=0.122, mnu=0.06, omk=0,
            halofit_version='mead', lmax=3000)

# Array of compared values
AsArray = np.arange(0.5e-9, 3e-9, 0.5e-9)   # Base value As = 2e-9
nsArray = np.arange(0.665, 2.165, 0.3)      # Base value ns = 0.965
tauArray = np.arange(0.02, 0.12, 0.02)      # Base value tau = 0.06

# Define colours to be used in the plot
colors = ['#003f5c', '#58508d', '#bc5090', '#ff6361', '#ffa600']

# Functions to unpack the base parameters and vary the desired parameter
def make_params(**vary):
    return camb.set_params(**base_vals, **vary)

def total_tt(**vary):
    pars = make_params(**vary)
    results = camb.get_results(pars)
    return results.get_cmb_power_spectra(pars, CMB_unit='muK')['total'][:, 0]

'''Plot the variations of the TT power spectrum with respect to 
the three chosen parameters.'''

# Plot TT graphs, varying the super-horizon amplitude (A_{s})
tt = [total_tt(As=a, ns=0.965, tau=0.06) for a in AsArray]
ls = np.arange(len(tt[0]))
fig, ax = plt.subplots(3, 1, figsize=(12, 12))
ax[0].plot(ls, tt[0], color=colors[0], label=r'$A_{s} = 0.5 \times 10^{-9}$', linewidth=1)
ax[0].plot(ls, tt[1], color=colors[1], label=r'$A_{s} = 1.0 \times 10^{-9}$', linewidth=1)
ax[0].plot(ls, tt[2], color=colors[2], label=r'$A_{s} = 1.5 \times 10^{-9}$', linewidth=1)
ax[0].plot(ls, tt[3], color=colors[3], label=r'$A_{s} = 2.0 \times 10^{-9}$ (*)', linewidth=3)
ax[0].plot(ls, tt[4], color=colors[4], label=r'$A_{s} = 2.5 \times 10^{-9}$', linewidth=1)
ax[0].set_title(r'$TT\, [\mu K^{2}]$ (Total) - Varying Super-Horizon Amplitude')

# Plot TT graphs, varying the spectral index (n_{s})
tt_ns = [total_tt(As=2e-9, ns=n, tau=0.06) for n in nsArray]
ax[1].plot(ls, tt_ns[0], color=colors[0], label=r'$n_{s} = 0.665$', linewidth=1)
ax[1].plot(ls, tt_ns[1], color=colors[1], label=r'$n_{s} = 0.965$ (*)', linewidth=3)
ax[1].plot(ls, tt_ns[2], color=colors[2], label=r'$n_{s} = 1.265$', linewidth=1)
ax[1].plot(ls, tt_ns[3], color=colors[3], label=r'$n_{s} = 1.565$', linewidth=1)
ax[1].plot(ls, tt_ns[4], color=colors[4], label=r'$n_{s} = 1.865$', linewidth=1)
ax[1].set_title(r'$TT\, [\mu K^{2}]$ (Total) - Varying Spectral Index')

# Plot TT graphs, varying the optical depth (tau)
tt_tau = [total_tt(As=2e-9, ns=0.965, tau=t) for t in tauArray]
ax[2].plot(ls, tt_tau[0], color=colors[0], label=r'$\tau = 0.02$', linewidth=1)
ax[2].plot(ls, tt_tau[1], color=colors[1], label=r'$\tau = 0.04$', linewidth=1)
ax[2].plot(ls, tt_tau[2], color=colors[2], label=r'$\tau = 0.06$ (*)', linewidth=3)
ax[2].plot(ls, tt_tau[3], color=colors[3], label=r'$\tau = 0.08$', linewidth=1)
ax[2].plot(ls, tt_tau[4], color=colors[4], label=r'$\tau = 0.10$', linewidth=1)
ax[2].set_title(r'$TT\, [\mu K^{2}]$ (Total) - Varying Optical Depth')

for a in ax:
    a.set_xlim(0, 3000)
    a.set_xlabel(r'$\ell$')
    a.grid()
    legend = a.legend(edgecolor="black")
    legend.get_frame().set_alpha(None)

plt.tight_layout()
os.makedirs(FIGURES_DIR, exist_ok=True)
plt.gcf().savefig(os.path.join(FIGURES_DIR, 'tt_spectrum_parameter_variations.png'),
                  dpi=300, bbox_inches='tight')
plt.show()