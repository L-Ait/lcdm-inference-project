# Cosmological Parameter Constraints Using Bayesian Inference

This repository contains the code I used in my investigation of how Bayesian inference can be utilised to bound the six-parameter $\Lambda$-CDM cosmological model, using the Cobaya Python framework (https://cobaya.readthedocs.io/en/latest/).
I carried out this work as a summer research project at the University of Warwick as part of the Undergraduate Research Support Scheme (URSS). The project is showcased here: https://urss.warwick.ac.uk/items/show/668.

## Contents
- `scripts/cobaya-inference-run.py` — MCMC inference of the six $\Lambda$-CDM parameters using Cobaya, reproducing the Planck 2018 posteriors.
- `scripts/camb-param-variation.py` — CAMB computation of the TT power spectrum for varied values of the super-horizon amplitude ($A_{s}$), scalar spectral index ($n_{s}$) and optical depth ($\tau$).
- `figures/` — contains the TT power spectrum variation plot (`tt_spectrum_parameter_variations.png`) and the triangle plot from the MCMC run (`cobaya_triangle_plot.png`).
- `project-poster.pdf` — the finalised poster presenting and discussing the results.

## Method

- CAMB Variation: This script varies each of $A_{s}$, $n_{s}$ and $\tau$ individually around the values reported in the Planck 2018 results ($A_{s} = 2\times10^{-9}, n_{s} = 0.965, \tau = 0.06$), which are 
marked by $(\ast)$ as well as a thicker curve on the plot. The figure shows the TT power spectrum as a result of the parameter variation.
- Inference: Runs the Planck 2018 temperature and polarisation combination of likelihoods: `planck_2018_lowl.TT`, `planck_2018_lowl.EE`, `planck_NPIPE_highl_CamSpec.TTTEEE` 
and `planckpr4lensing` (PR4 lensing, `carronj/planck_PR4_lensing`, min_version 1.0.2). Sampling was done using Cobaya's MCMC sampler - based on the Metropolis–Hastings algorithm - using the six identified parameters and assuming one massive neutrino
($m_{\nu} = 0.06$ eV). The posteriors obtained closely matched the ones seen in the Planck 2018 constraints and can be seen in the triangle plot.

## Reproducing

The general requirements are Python 3 with `numpy` and `matplotlib`. One must also install `cobaya`, `camb` and `getdist`. Planck likelihood data should be downloaded by Cobaya on the first run. Please note that 
the exact package versions used in the original run were not recorded. The PR4 lensing package is the only recorded version constraint.

## Notes
These scripts were cleaned up for publication to this repository and in the process one correction was made. The original legend in the TT figure for the variation of $\tau$ mistakenly set the fifth curve as $\tau = 1.00$ when in reality 
the code correctly plotted $\tau = 0.10$. The legend has been updated to match the plotted values.
