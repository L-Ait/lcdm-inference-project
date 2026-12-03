info = {'likelihood': {'planck_2018_lowl.EE': None,
                'planck_2018_lowl.TT': None,
                'planck_NPIPE_highl_CamSpec.TTTEEE': None,
                'planckpr4lensing': {'package_install': {'github_repository': 'carronj/planck_PR4_lensing',
                                                         'min_version': '1.0.2'}}},
 'params': {'As': {'latex': 'A_\\mathrm{s}',
                   'value': 'lambda logA: 1e-10*np.exp(logA)'},
            'cosmomc_theta': {'derived': False,
                              'value': 'lambda theta_MC_100: '
                                       '1.e-2*theta_MC_100'},
            'logA': {'drop': True,
                     'latex': '\\log(10^{10} A_\\mathrm{s})',
                     'prior': {'max': 3.91, 'min': 1.61},
                     'proposal': 0.001,
                     'ref': {'dist': 'norm', 'loc': 3.05, 'scale': 0.001}},
            'mnu': 0.06,
            'ns': {'latex': 'n_\\mathrm{s}',
                   'prior': {'max': 1.2, 'min': 0.8},
                   'proposal': 0.002,
                   'ref': {'dist': 'norm', 'loc': 0.965, 'scale': 0.004}},
            'ombh2': {'latex': '\\Omega_\\mathrm{b} h^2',
                      'prior': {'max': 0.1, 'min': 0.005},
                      'proposal': 0.0001,
                      'ref': {'dist': 'norm', 'loc': 0.0224, 'scale': 0.0001}},
            'omch2': {'latex': '\\Omega_\\mathrm{c} h^2',
                      'prior': {'max': 0.99, 'min': 0.001},
                      'proposal': 0.0005,
                      'ref': {'dist': 'norm', 'loc': 0.12, 'scale': 0.001}},
            'tau': {'latex': '\\tau_\\mathrm{reio}',
                    'prior': {'max': 0.8, 'min': 0.01},
                    'proposal': 0.003,
                    'ref': {'dist': 'norm', 'loc': 0.055, 'scale': 0.006}},
            'theta_MC_100': {'drop': True,
                             'latex': '100\\theta_\\mathrm{MC}',
                             'prior': {'max': 10, 'min': 0.5},
                             'proposal': 0.0002,
                             'ref': {'dist': 'norm',
                                     'loc': 1.04109,
                                     'scale': 0.0004},
                             'renames': 'theta'}},
 'sampler': {'mcmc': {'Rminus1_cl_stop': 0.6,
                      'Rminus1_stop': 0.5,
                      'covmat': 'auto',
                      'drag': True,
                      'oversample_power': 0.4,
                      'proposal_scale': 1.9}},
 'theory': {'camb': {'extra_args': {'lens_potential_accuracy': 1,
                                    'nnu': 3.044,
                                    'num_massive_neutrinos': 1,
                                    'theta_H0_range': [20, 100]}}}}


import sys
for k, v in {"-f": "force", "-r": "resume", "-d": "debug"}.items():
    if k in sys.argv:
        info[v] = True

from cobaya.run import run

updated_info, sampler = run(info)

# Export the results to GetDist
gd_sample = sampler.products(to_getdist=True)["sample"]

# Analyze and plot
mean = gd_sample.getMeans()[:2]
covmat = gd_sample.getCovMat().matrix[:2, :2]
print("Mean:")
print(mean)
print("Covariance matrix:")
print(covmat)
# %matplotlib inline  # uncomment if running from the Jupyter notebook
import getdist.plots as gdplt

gdplot = gdplt.get_subplot_plotter()
gdplot.triangle_plot(gd_sample, ["ombh2", "omch2", "theta_MC_100", "tau", "logA", "ns"], filled=True)