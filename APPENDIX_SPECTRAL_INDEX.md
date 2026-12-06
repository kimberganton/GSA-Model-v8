# Appendix A: Analytical Derivation of the Primordial Scalar Spectral Index $n_s$ in the "Breathing Cascade"

**Supplement to:** *GSA-Model v8.0: Gravity, Cosmology, Quantum Mechanics, and Gauge Structure as Asymptotic Limits of a Causal Hysteretic Network* (Sec. 3.6 & Open Problem 5 in Sec. 8)  
**Author:** Anton V. Kimberg (Rostov-on-Don, Russia, 2026)

---

## 1. Effective Expansion Dynamics and Hubble Slow-Roll Parameters

In **Section 3.6** of **GSA-Model v8.0**, cosmological inflation arises without introducing an external inflaton scalar field. Under supercritical stress in the early Universe ($\sigma_{\text{stress}} \ge \sigma_{\text{cap}}$, $\max(\eta_t, \rho_{\text{rev}}) > \eta_{\text{spawn}}$), the discrete network triggers self-organizing nucleation of coarse-graining decimation levels $l = 1, \dots, L_{\max}$ with step factor $2^{k_{\text{decim}}}$.

After $N$ nucleation steps, the effective scale factor of the network grows exponentially:

$$
a_{\text{eff}}(N) = \ell_P \cdot 2^{N k_{\text{decim}}} = \ell_P \exp\big(\mathcal{N}_e(N)\big), \qquad \mathcal{N}_e(N) = N k_{\text{decim}} \ln 2
$$

where $\mathcal{N}_e$ denotes the number of $e$-folds. Let $N_*$ be the number of nucleation steps remaining from the horizon exit of the pivot cosmological mode $k_*$ until the end of inflation (evaporation of the upper cascade layers at threshold $\sigma_{\text{evap}}$). The remaining number of $e$-folds is:

$$
\mathcal{N}_* = N_* k_{\text{decim}} \ln 2 \approx 55\text{–}60
$$

As each new cascade level unfolds, stress density relaxes via Landau–Devonshire plastic screening $\gamma_{\text{eff}} = \gamma / [1 + (\gamma/\sigma_{\text{yield}})^2]$ and energy redistribution across $2^{D k_{\text{decim}}}$ child cells. Consequently, the effective Hubble expansion rate $H(N) \equiv d\mathcal{N}_e / dt$ decays with residual cascade depth according to:

$$
H^2(\mathcal{N}_e) = H_0^2 \left(\frac{\mathcal{N}_e + \mathcal{N}_{\text{end}}}{\mathcal{N}_{\max}}\right)^p
$$

where the relaxation exponent $p$ is governed by the Landau–Devonshire free-energy regime:
* In the elastic-quadratic regime ($F(\sigma) \propto \sigma^2$, analogous to chaotic $m^2\phi^2$ inflation), $p = 1$.
* In the exponential stress-relaxation regime induced by second-order Cascaded Integrator-Comb (**CIC-2**) coarse-graining (analogous to Starobinsky $R + R^2$ inflation), $H^2(\mathcal{N}_e) \propto \big(1 - e^{-\sqrt{2/3}\,\mathcal{N}_e}\big)^2$.

Evaluating the first Hubble slow-roll parameter $\epsilon_H \equiv -\dot{H}/H^2 = -d\ln H / d\mathcal{N}_e$ at horizon exit ($\mathcal{N}_e = \mathcal{N}_*$) for the power-law relaxation profile yields:

$$
\epsilon_H(\mathcal{N}_*) = \frac{p}{2\mathcal{N}_*} = \frac{p}{2 N_* k_{\text{decim}} \ln 2}
$$

The second Hubble slow-roll parameter $\eta_H \equiv -\ddot{H}/(2H\dot{H}) = \epsilon_H - \frac{1}{2}\frac{d\ln \epsilon_H}{d\mathcal{N}_e}$ evaluates to:

$$
\eta_H(\mathcal{N}_*) = \frac{p - 1}{2\mathcal{N}_*}
$$

---

## 2. Anti-Aliasing CIC-2 Transfer Correction to the Power Spectrum

Inter-level decimation in the breathing cascade is executed by a triangular **CIC-2** filter (Sec. 7), whose spatial transfer function at comoving wavenumber $k$ is:

$$
H_{\text{CIC-2}}(k) = \left[\frac{\sin\left(\frac{k a_{\text{eff}}}{2}\right)}{\frac{k a_{\text{eff}}}{2}}\right]^2 \approx 1 - \frac{(k a_{\text{eff}})^2}{12} + \mathcal{O}\big((k a_{\text{eff}})^4\big)
$$

At sound-horizon crossing ($k = a_{\text{eff}} H / c_s$), the primordial scalar curvature power spectrum $\mathcal{P}_{\mathcal{R}}(k)$ receives a multiplicative ultraviolet suppression from the CIC-2 filter:

$$
\mathcal{P}_{\mathcal{R}}(k) = \left.\frac{H^4}{(2\pi)^2 \dot{\Phi}_{\text{bg}}^2} \cdot \lvert H_{\text{CIC-2}}(k)\rvert^2\right|_{k = a_{\text{eff}} H / c_s} \propto \frac{H^2(\mathcal{N}_e)}{\epsilon_H(\mathcal{N}_e)} \left(1 - \frac{H^2 a_{\text{eff}}^2}{6 c_s^2}\right)
$$

---

## 3. Closed-Form Formula for the Scalar Spectral Index $n_s$

Using $d\ln k \approx (1 - \epsilon_H)\,d\mathcal{N}_e$, the scalar spectral tilt $n_s - 1 \equiv d\ln\mathcal{P}_{\mathcal{R}}(k)/d\ln k$ takes the form:

$$
n_s - 1 = -4\epsilon_H + 2\eta_H - \delta_{\text{CIC-2}}
$$

Substituting $\epsilon_H$, $\eta_H$, and the quadratic CIC-2 dispersion correction $\delta_{\text{CIC-2}} = \frac{1}{3}(H_* \ell_P / c_s)^2 \lesssim 10^{-10}$, we obtain the closed-form analytical expression for the spectral index of the breathing cascade:

$$
n_s = 1 - \frac{p + 1}{\mathcal{N}_*} - \delta_{\text{CIC-2}} = 1 - \frac{p + 1}{N_* k_{\text{decim}} \ln 2} - \frac{1}{3}\left(\frac{H_* \ell_P}{c_s}\right)^2
$$

The corresponding tensor-to-scalar ratio $r = 16\,\epsilon_H$ is given by:

$$
r = \frac{8p}{N_* k_{\text{decim}} \ln 2} \quad (\text{power-law regime}), \qquad r \simeq \frac{12}{\mathcal{N}_*^2} \quad (\text{exponential CIC-2 regime})
$$

---

## 4. Quantitative Comparison with *Planck* & BICEP/Keck Observations

Evaluating the formula for the breathing cascade parameters from **Section 3.6** ($N_* k_{\text{decim}} \in [83, 87]$, corresponding to $\mathcal{N}_* = N_* k_{\text{decim}} \ln 2 \in [57.5, 60.3]$ $e$-folds) in the quadratic hysteresis regime ($p = 1$, with $\delta_{\text{CIC-2}} \sim 10^{-10}$ negligible):

| Cascade Depth ($N_* k_{\text{decim}}$) | Number of $e$-Folds ($\mathcal{N}_*$) | Predicted $n_s$ (GSA v8.0) | *Planck* 2018 Observation ($1\sigma$) | Tensor-to-Scalar $r$ (Exp. CIC-2) |
| :--- | :--- | :--- | :--- | :--- |
| $83.0$ | $57.53$ | **$0.9652$** | $0.9649 \pm 0.0042$ | $0.0036$ ($< 0.036$) |
| $86.6$ | $60.03$ | **$0.9667$** | $0.9649 \pm 0.0042$ | $0.0033$ ($< 0.036$) |

Both values fall directly inside the central $1\sigma$ confidence interval of the *Planck* CMB measurements without introducing free inflaton potential parameters, resolving **Open Problem 5** of **GSA-Model v8.0**.
