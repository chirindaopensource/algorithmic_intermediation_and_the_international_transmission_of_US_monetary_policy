# **`README.md`**

# Algorithmic Intermediation and the International Transmission of U.S. Monetary Policy

<!-- PROJECT SHIELDS -->
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Python Version](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![Source](https://img.shields.io/badge/Source-arXiv%20Preprint-B31B1B)](https://arxiv.org/abs/2607.15385)
[![Year](https://img.shields.io/badge/Year-2026-purple)](https://github.com/chirindaopensource/algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy)
[![Discipline: Macro](https://img.shields.io/badge/Discipline-Macroeconomics%20(DSGE)-00529B)](https://github.com/chirindaopensource/algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy)
[![Discipline: IntFin](https://img.shields.io/badge/Discipline-International%20Finance-00529B)](https://github.com/chirindaopensource/algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy)
[![Discipline: FinEcon](https://img.shields.io/badge/Discipline-Financial%20Economics-00529B)](https://github.com/chirindaopensource/algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy)
[![Discipline: Econometrics](https://img.shields.io/badge/Discipline-Panel%20Econometrics-00529B)](https://github.com/chirindaopensource/algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy)
[![Method: LLN](https://img.shields.io/badge/Method-Exact%20Law%20of%20Large%20Numbers-orange)](https://github.com/chirindaopensource/algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy)
[![Method: PanelOLS](https://img.shields.io/badge/Method-Fixed--Effects%20Panel%20OLS-orange)](https://github.com/chirindaopensource/algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy)
[![Method: Herding](https://img.shields.io/badge/Method-Rolling%20Correlation%20Proxy-orange)](https://github.com/chirindaopensource/algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy)
[![Method: Thresholds](https://img.shields.io/badge/Method-State--Dependent%20Thresholds-orange)](https://github.com/chirindaopensource/algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy)
[![Data: IMF](https://img.shields.io/badge/Data-IMF%20BPM6%20%26%20WEO-lightgrey)](https://data.imf.org/)
[![Data: BIS](https://img.shields.io/badge/Data-BIS%20Locational%20Banking-lightgrey)](https://www.bis.org/statistics/about_lbs_stats.htm)
[![Data: USMPD](https://img.shields.io/badge/Data-SF%20Fed%20USMPD-lightgrey)](https://www.frbsf.org/research-and-insights/data-and-indicators/usmpd/)
[![Data: VIX](https://img.shields.io/badge/Data-CBOE%20VIX-lightgrey)](https://www.cboe.com/tradable_products/vix/)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![Pandas](https://img.shields.io/badge/pandas-%23150458.svg?style=flat&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![NumPy](https://img.shields.io/badge/numpy-%23013243.svg?style=flat&logo=numpy&logoColor=white)](https://numpy.org/)
[![SymPy](https://img.shields.io/badge/sympy-green.svg?style=flat&logo=python&logoColor=white)](https://www.sympy.org/)
[![Pydantic](https://img.shields.io/badge/pydantic-e92063.svg?style=flat&logo=pydantic&logoColor=white)](https://docs.pydantic.dev/)
[![Open Source](https://img.shields.io/badge/Open%20Source-%E2%9D%A4-brightgreen)](https://github.com/chirindaopensource/algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy)

**Repository:** `https://github.com/chirindaopensource/algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy`

**Owner:** 2026 Craig Chirinda (Open Source Projects)

## Table of Contents
- [Introduction](#introduction)
- [Theoretical Background](#theoretical-background)
- [Features](#features)
- [Methodology Implemented](#methodology-implemented)
- [Core Components (Notebook Structure)](#core-components-notebook-structure)
- [Key Callable: run_end_to_end_research_pipeline](#key-callable-run_end_to_end_research_pipeline)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Input Data Structure](#input-data-structure)
- [Usage](#usage)
- [Output Structure](#output-structure)
- [Project Structure](#project-structure)
- [Customization](#customization)
- [Contributing](#contributing)
- [Recommended Extensions](#recommended-extensions)
- [License](#license)
- [Citation](#citation)
- [Acknowledgments](#acknowledgments)

## Introduction

This project is an independent, professional-grade implementation of the theoretical models, mathematical proofs, and empirical econometric protocols from the arXiv preprint titled **"Algorithmic Intermediation and the International Transmission of U.S. Monetary Policy"** by the authors:
*   **Fernando Toledo**
*   **Luis Dimotta Bré**
*   **Gabriel Montes-Rojas**

This repository provides a complete, end-to-end computational framework that bridges advanced Dynamic Stochastic General Equilibrium (DSGE) modeling with rigorous panel econometrics. The central thesis of the paper is that the critical source of financial instability is **not** the presence of algorithmic trading *per se*, but the **similarity of the models** employed across funds. When algorithms rely on correlated signals, their forecast errors compound, amplifying capital-flow volatility during stress episodes. 

By enforcing strict mathematical fidelity to the original equations via symbolic calculus (`SymPy`) and robust econometric estimation (`linearmodels`), this framework equips macroprudential regulators and quantitative researchers with a state-contingent apparatus to measure algorithmic model homogeneity, monitor its evolution, and intervene to preserve systemic diversity.

## Theoretical Background

The implemented framework addresses the transmission of U.S. monetary policy shocks to emerging markets through the lens of heterogeneous financial intermediaries.

**1. The Two-Region DSGE Model:**
The framework models a center (the U.S.) that sets monetary policy via an inertial Taylor rule, and a periphery (a representative emerging market) that receives cross-border lending. The real economy is governed by standard New Keynesian frictions, including CRRA utility, elastic labor supply, and quadratic investment adjustment costs.

**2. The Intermediation Friction:**
The intermediation sector is bifurcated:
*   **Traditional Funds:** Operate sluggishly, maximizing profit subject to quadratic loan-book adjustment costs.
*   **Algorithmic Funds:** Operate rapidly, forming Bayesian minimum-MSE forecasts and executing static mean-variance lending rules without adjustment frictions.

**3. Algorithmic Homogeneity ($\phi$) and the Exact Law of Large Numbers:**
Algorithmic funds extract signals contaminated by both common ($\zeta_t$) and idiosyncratic ($u_{j,t}$) noise. The parameter $\phi \in [0,1]$ defines the fraction of forecast-error variance that is common across funds. Applying the exact law of large numbers for a continuum (Sun, 2006), idiosyncratic errors integrate to zero, while common errors survive aggregation. Thus, aggregate algorithmic lending $L_t^A$ inherits a volatility multiplier proportional to $\sqrt{\phi}$.

**4. The State-Dependent Sign Reversal (Proposition 3):**
The precision of local fundamental signals is state-dependent: $\sigma_{LOC,t}^2 = \sigma_0^2 + \kappa_F (F_t - \bar{F})^2$. As fundamentals deteriorate during a crisis, local signals become noisier, weakening the stabilizing information-processing channel. Consequently, the critical threshold $\phi^*$ falls. A fixed level of homogeneity $\phi$ that stabilizes flows in calm times ($\phi < \phi^*$) will amplify capital flight during stress ($\phi > \phi^*$).

## Features

-   **Absolute Mathematical Fidelity:** Utilizes `SymPy` to symbolically derive the household intertemporal Lagrangian, firm FOCs, and the exact analytical proofs for Propositions 1, 2, and 3, eliminating floating-point approximation errors.
-   **Strict Configuration Engineering:** Employs Pydantic V2 to enforce rigorous schema validation and mathematical domain bounds (e.g., Taylor principle $\varphi_\pi > 1$) on the `config.yaml` file. Embeds a deterministic SHA-256 cryptographic hash to prevent silent parameter drift.
-   **Robust Econometrics:** Implements the fully saturated triple-interaction fixed-effects model (Equation 27) using `linearmodels.PanelOLS` with country-clustered standard errors, ensuring correct $t(G-1)$ reference distributions for small cluster counts ($N=19$).
-   **Comprehensive Robustness Battery:** Automates the execution of the 12 pre-registered sensitivity specifications (Table 6), including two-way FE, winsorization, dynamic panels, and alternative shock/regime definitions.
-   **Automated Provenance & Packaging:** Automatically generates publication-grade CSV tables, Matplotlib figures, a policy synthesis memo, and a `pip freeze` environment manifest, packaging them into a timestamped, cryptographically hashed ZIP archive.

## Methodology Implemented

The key steps in the proposed research methodology can be summed as follows:

1.  **Theoretical Derivation:** Symbolically constructs the DSGE micro-foundations, applies continuum integration to derive the aggregate lending rule, and proves the variance amplification and state-dependent threshold propositions.
2.  **Data Cleansing & Alignment:** Harmonizes raw IMF BPM6 equity flows, BIS Locational Banking Statistics, USMPD high-frequency shocks, and CBOE VIX data to a strict quarterly `PeriodIndex`.
3.  **Shock & Regime Engineering:** Sign-flips the USMPD yield surprises ($r_t = - \text{Surprise\\_bps} / 100$) so positive values denote expansionary shocks. Constructs the binary stress regime dummy $\text{Crisis}_t = \mathbb{I}(\text{VIX} > 30)$.
4.  **Herding Proxy Construction:** Computes the 8-quarter rolling Pearson correlation of country-level external position changes against a global cross-sectional benchmark, lagging the result by one quarter ($\text{A\\_herding}_{i,t-1}$).
5.  **Econometric Estimation:** Fits the baseline and saturated triple-interaction panel models to isolate the conditional amplification effect of algorithmic homogeneity during stress regimes.
6.  **Second-Moment Variance Testing:** Extracts mean-equation residuals and regresses $\log(\hat{\varepsilon}_{it}^2 + \epsilon)$ on the herding-crisis interaction to test dispersion amplification.

The illustration below shows the Inputs-Processes and Outputs of the proposed research methodology:
<div align="center">
  <img src="https://github.com/chirindaopensource/algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy/blob/main/algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy_ipo_main_two.png" alt="Pipeline Architecture" width="100%">
</div>

## Core Components (Notebook Structure)

*Note: All orchestrator callables and their constituent helper functions are contained within a singular, comprehensive Jupyter Notebook (`algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy_draft.ipynb`).*

The notebook is structured as a logical sequence of 16 distinct tasks, culminating in the master orchestrator. Key sections include:
-   **Phase A: Configuration Validation & Theoretical Core (Tasks 1-5):** Pydantic schema validation, symbolic derivation of household/firm blocks, intermediary aggregation, and analytical proposition proofs.
-   **Phase B: Data Validation & Cleansing (Tasks 6-8):** Strict schema enforcement, missing-value handling, temporal alignment, and shock/regime construction.
-   **Phase C: Proxy Construction & Panel Assembly (Tasks 9-10):** Rolling correlation computation for $A\_herding$ and MultiIndex panel merging with exogenous interaction generation.
-   **Phase D: Econometric Estimation & Robustness (Tasks 11-15):** Panel OLS estimation for Table 5, execution of the 12-specification robustness battery for Table 6, and the second-moment variance test.
-   **Phase E: Final Verification & Artifact Packaging (Task 16):** Target-match auditing, figure generation, policy memo synthesis, and reproducibility bundle creation.

## Key Callable: `run_end_to_end_research_pipeline`

The project is designed around a single, top-level user-facing interface function:

-   **`run_end_to_end_research_pipeline`:** This apex orchestrator function coordinates the entire research protocol. A single call to this function safely parses the YAML configuration, ingests the five raw DataFrames, executes the symbolic derivations, runs the econometric pipeline, performs the robustness checks, generates the publication-grade artifacts, and packages the results into a cryptographically hashed archival directory. It maintains a strict, immutable execution sequence and a comprehensive audit trail.

## Prerequisites

-   Python 3.10+
-   Core Python dependencies: `numpy`, `pandas`, `sympy`, `scipy`, `matplotlib`, `linearmodels`, `pydantic`, `pyyaml`.

## Installation

1.  **Clone the repository:**
    ```sh
    git clone https://github.com/chirindaopensource/algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy.git
    cd algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy
    ```

2.  **Create and activate a virtual environment (recommended):**
    ```sh
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install Python dependencies:**
    ```sh
    pip install numpy pandas sympy scipy matplotlib linearmodels pydantic pyyaml
    ```

## Input Data Structure

The pipeline requires five primary raw data structures (pandas DataFrames) and a static YAML configuration file (`config.yaml`). The DataFrames must adhere strictly to the following schemas:

1.  **`df_flows_raw`**: `Country_ISO3`, `Indicator` (must be 'P_F5'), `Accounting_Entry` (must be 'L_NIL_T'), `Period` (YYYY-QX), `Value_USD` (float).
2.  **`df_bis_raw`**: `Country_ISO3`, `Report_Date` (YYYY-QX), `Counterparty_Sector` (aggregated to 'All'), `Position_USD` (float, strictly positive).
3.  **`df_usmpd_raw`**: `Date`, `Is_FOMC_Meeting` (bool), `Surprise_bps` (float, positive = tightening).
4.  **`df_vix_raw`**: `Date`, `VIX_Close` (float, strictly positive).
5.  **`df_macro_raw`**: `Country_ISO3`, `Period`, `GDP_growth` (float), `CA_GDP` (float).

## Usage

Here is a granular, step-by-step guide to executing the end-to-end pipeline. This example demonstrates how to programmatically generate high-fidelity synthetic representations of the five required datasets, load the study configuration from `config.yaml`, and execute the master research pipeline orchestrator.

*Note: It is assumed that all the callables that are defined in the `algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy_draft.ipynb` notebook reside in the same single Jupyter notebook environment. It is also assumed that the `config.yaml` file has been generated and saved in the current working directory.*

### **Step 1: Synthetic Data Generation (`raw_study_datasets`)**

```python
import os
import sys
import yaml
import logging
import numpy as np
import pandas as pd
from typing import Dict, Any, Tuple

def generate_synthetic_study_datasets(
    start_year: int = 2000,
    end_year: int = 2024
) -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Generates synthetic representations of the five core raw international macro datasets."""
    if start_year >= end_year:
        raise ValueError(f"start_year ({start_year}) must be strictly before end_year ({end_year}).")

    np.random.seed(42)
    iso_codes = [
        'ARG', 'BRA', 'CHL', 'CHN', 'COL', 'CZE', 'HUN', 'IND',
        'IDN', 'MYS', 'MEX', 'NGA', 'PER', 'POL', 'RUS', 'ZAF',
        'THA', 'TUR', 'VNM'
    ]
    quarters = pd.period_range(start=f"{start_year}Q1", end=f"{end_year}Q4", freq='Q')

    flows_rows, bis_rows, macro_rows = [], [], []

    for country in iso_codes:
        for q in quarters:
            q_str = str(q)
            year = q.year

            # Enforce unbalanced panel bounds
            if country == 'CHN' and year < 2005: continue
            if country == 'MYS' and year < 2002: continue
            if country == 'NGA' and year < 2014: continue
            if country == 'VNM' and year > 2014: continue

            flow_usd = float(np.random.normal(loc=5e7, scale=2e8))
            flows_rows.append({
                'Country_ISO3': country, 'Indicator': 'P_F5',
                'Accounting_Entry': 'L_NIL_T', 'Period': q_str, 'Value_USD': flow_usd
            })

            pos_usd = float(np.abs(np.random.normal(loc=1.2e11, scale=3e10)) + 1e10)
            bis_rows.append({
                'Country_ISO3': country, 'Period': q_str, 'Position_USD': pos_usd
            })

            gdp_g = float(np.random.normal(loc=3.0, scale=2.5))
            ca_gdp = float(np.random.normal(loc=-1.5, scale=3.0))
            macro_rows.append({
                'Country_ISO3': country, 'Period': q_str,
                'GDP_growth': gdp_g, 'CA_GDP': ca_gdp
            })

    df_flows_raw = pd.DataFrame(flows_rows)
    df_bis_raw = pd.DataFrame(bis_rows)
    df_macro_raw = pd.DataFrame(macro_rows)

    daily_dates = pd.date_range(start=f"{start_year}-01-01", end=f"{end_year}-12-31", freq='B')
    fomc_dates = daily_dates[::30]
    surprises_bps = np.random.normal(loc=0.5, scale=4.0, size=len(fomc_dates))
    
    df_usmpd_raw = pd.DataFrame({
        'Date': fomc_dates, 'Is_FOMC_Meeting': True, 'Surprise_bps': surprises_bps
    })

    vix_base = np.random.gamma(shape=4.0, scale=4.0, size=len(daily_dates)) + 10.0
    df_vix_raw = pd.DataFrame({'Date': daily_dates, 'VIX_Close': vix_base})

    return df_flows_raw, df_bis_raw, df_usmpd_raw, df_vix_raw, df_macro_raw

# Generate the synthetic datasets
df_flows_raw, df_bis_raw, df_usmpd_raw, df_vix_raw, df_macro_raw = generate_synthetic_study_datasets()
```

### **Step 2: Loading the Configuration (`config.yaml`)**

```python
def load_study_configuration(filepath: str = "config.yaml") -> Dict[str, Any]:
    """Reads the project YAML configuration file into a native Python dictionary."""
    if not isinstance(filepath, str):
        raise TypeError(f"filepath must be a string, got {type(filepath).__name__}.")
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Configuration file not found at: {filepath}")

    with open(filepath, "r", encoding="utf-8") as file_stream:
        config = yaml.safe_load(file_stream)

    if not isinstance(config, dict) or not config:
        raise ValueError(f"Configuration at {filepath} did not parse into a valid non-empty dictionary.")

    print(f"Successfully loaded configuration dictionary from '{filepath}'.")
    return config

# Load the study configuration dictionary
config = load_study_configuration("config.yaml")
```

### **Step 3: Executing the Pipeline (`run_end_to_end_research_pipeline`)**

```python
# ==============================================================================
# Execution of the Master End-to-End Research Pipeline
# ==============================================================================

if __name__ == "__main__":
    if all([
        isinstance(df_flows_raw, pd.DataFrame),
        isinstance(df_bis_raw, pd.DataFrame),
        isinstance(df_usmpd_raw, pd.DataFrame),
        isinstance(df_vix_raw, pd.DataFrame),
        isinstance(df_macro_raw, pd.DataFrame),
        isinstance(config, dict)
    ]):
        print("Initiating Algorithmic Intermediation Research Pipeline Execution...\n")
        
        output_directory = "./pipeline_output_artifacts"

        # Execute the master end-to-end research pipeline orchestrator
        master_results = run_end_to_end_research_pipeline(
            df_flows_raw=df_flows_raw,
            df_bis_raw=df_bis_raw,
            df_usmpd_raw=df_usmpd_raw,
            df_vix_raw=df_vix_raw,
            df_macro_raw=df_macro_raw,
            config_raw=config,
            output_dir=output_directory
        )

        # ==============================================================================
        # Inspecting Master Pipeline Results & Verification Artifacts
        # ==============================================================================

        print("\n" + "="*80)
        print("MASTER RESEARCH PIPELINE EXECUTION COMPLETE")
        print("="*80)

        print(f"\n[Configuration Digest]")
        print(f"Config SHA-256 Hash: {master_results['final_verification_report']['reproducibility_hash']}")

        print("\n[Theoretical Propositions Verification]")
        props = master_results['propositions']
        print(f" - Proposition 1 (Variance Amplification): Verified = {props['prop_1']['variance_verified']}")
        print(f" - Proposition 2 (Diversity Attenuation):  Verified = {props['prop_2']['limit_verified']}")
        print(f" - Proposition 3 (Falling Threshold):      Verified = {props['prop_3']['threshold_verified']}")

        print("\n[Table 5: Panel Regressions of Equity Portfolio Flows]")
        print(master_results['table5_results']['table5'])

        print("\n[Table 6: Robustness Battery Summary (First 5 Specs)]")
        print(master_results['robustness_table'][['Specification', 'gamma', 'std_err', 'p_value', 'sign_negative']].head())

        print("\n[Task 15: Second-Moment Variance Test]")
        var_test = master_results['variance_test']
        print(f" - Interaction Estimate (θ_3): {var_test['interaction_estimate']:.4f}")
        print(f" - Cluster-Robust Std Error:  {var_test['interaction_se']:.4f}")
        print(f" - p-value (t-distribution):   {var_test['interaction_pvalue']:.4f}")

        print("\n" + "="*80)
        print("FINAL FIDELITY & REPRODUCIBILITY REPORT")
        print("="*80)
        verif_report = master_results['final_verification_report']['verification_report']
        print(f" - Panel Observation Count Match (N=1636): {verif_report['panel_obs_count']['pass']}")
        print(f" - Baseline Triple Interaction γ (-9.581):  {verif_report['col4_gamma']['pass']}")
        print(f" - Cluster-Robust Standard Error (4.069):   {verif_report['col4_gamma_se']['pass']}")

    else:
        print("Error: Missing or invalid raw DataFrames or configuration. Execution aborted.")
```

### **Summary of the Execution Flow**

1.  **Configuration Loading & Cryptographic Freezing:** The `load_study_configuration` helper reads `config.yaml`. The pipeline validates it against Pydantic V2 schemas (`ModelParameters`, `CountryPanel`, `MethodConfig`, `Reproducibility`) and embeds a canonical SHA-256 hash.
2.  **Theoretical Derivation & Proposition Proofs:** SymPy symbolically constructs the intertemporal Lagrangian, derives household and firm FOCs, applies Sun's (2006) exact Law of Large Numbers for a continuum to obtain aggregate algorithmic lending ($L_t^A$), and proves Propositions 1–3 analytically.
3.  **Raw Data Validation & Cleansing:** The pipeline enforces structural column schemas, data types, and Table 3 country coverage. It computes $Y_{it} = \text{Value\\_USD} / 10^9$, converts daily VIX closes to quarterly means, constructs the binary $\text{Crisis}_t = \mathbb{I}(\text{VIX} > 30)$ dummy, and sign-flips high-frequency monetary surprises ($r_t = - \text{Surprise\\_bps} / 100$).
4.  **Herding Proxy Construction & Panel Assembly:** External asset changes ($\Delta X_{it}$) are correlated against the global cross-sectional benchmark over an 8-quarter rolling window (requiring $\ge 6$ pairs) and lagged by 1 quarter ($A\_herding_{i,t-1}$). Features are inner-joined onto a `(Country_ISO3, Period)` MultiIndex panel, generating the full interaction tree exogenously.
5.  **Econometric Estimation & Robustness Battery:** Within-estimator Panel OLS regressions are fitted with country fixed effects and cluster-robust standard errors for Columns 1–5 (Table 5). The orchestrator then iterates over 12 sensitivity specifications for Table 6 and executes the log-squared residual variance test.
6.  **Artifact Generation & Reproducibility Packaging:** Output figures (Figures 1 & 2), CSV tables, a policy memo, and environment version manifests (`pip_freeze.txt`) are generated and bundled into a timestamped ZIP archive.

## Output Structure

The pipeline returns a comprehensive, timestamped directory containing the following key artifacts:
-   **`table_5.csv`**: The formatted baseline and triple-interaction panel regression results.
-   **`table_6.csv`**: The 12-specification robustness battery summary.
-   **`table5_coefficients.json`**: Machine-readable raw coefficient estimates, standard errors, and p-values.
-   **`fig1_amplification_factor.png`**: Visualization of the theoretical variance amplification multiplier $\mathcal{A}$.
-   **`fig2_threshold.png`**: Visualization of the state-dependent threshold $\phi^*$ falling as fundamentals deteriorate.
-   **`policy_memo.txt`**: A synthesized macroprudential policy document grounded in the validated empirical chain.
-   **`pip_freeze.txt`**: The exact Python environment dependency manifest.
-   **`repro_bundle_<hash>_<timestamp>.zip`**: A cryptographically hashed, compressed archive containing all the above artifacts and the frozen configuration JSON.

## Project Structure

```
algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy/
│
├── algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy_draft.ipynb
├── config.yaml                                                                 
├── requirements.txt                                                            
│
├── pipeline_output_artifacts/                                                  
│   ├── table_5.csv
│   ├── table_6.csv
│   ├── table5_coefficients.json
│   ├── fig1_amplification_factor.png
│   ├── fig2_threshold.png
│   ├── policy_memo.txt
│   ├── pip_freeze.txt
│   ├── frozen_config.json
│   └── repro_bundle_<hash>_<timestamp>.zip
│
├── LICENSE                                                                     
└── README.md                                                               
```

## Customization

The pipeline is highly customizable via the `config.yaml` file. Researchers and macroprudential regulators can modify study parameters such as:
-   **DSGE Calibration:** Adjust structural parameters like risk aversion ($\sigma$), inverse Frisch elasticity ($\nu$), or the state-dependence curvature ($\kappa_F$) under `MODEL_PARAMETERS` to test alternative theoretical environments.
-   **Empirical Setup:** Modify the `vix_threshold` (default 30) or the `window_length_quarters` (default 8) under `METHOD_CONFIG` to evaluate the sensitivity of the state-dependent amplification effect.
-   **Robustness Checks:** Alter the winsorization percentiles or the specific exclusion periods (e.g., GFC, COVID) under `robustness_checks` to stress-test the econometric findings.

## Contributing

Contributions are welcome. Please fork the repository, create a feature branch, and submit a pull request with a clear description of your changes. 

**Strict Engineering Standards:** Adherence to PEP-8, strict static type hinting (`typing` module), Pydantic V2 schema validation, SymPy symbolic proofs, and the draconian requirement for line-by-line in-text comments that explain the mathematical or logical purpose of every single line of code is strictly required for all pull requests to maintain the implementation-grade standard of this repository.

## Recommended Extensions

Future extensions, building upon this foundational framework, could include:
-   **High-Frequency Fund Flows:** Integrating high-frequency EPFR mutual fund and ETF flow data to complement the quarterly BPM6 balance-of-payments data, allowing for higher-resolution testing of the herding proxy.
-   **Explicit Exchange-Rate Channels:** Expanding the two-region DSGE model to include an explicit exchange-rate channel, relaxing the "dilemma not trilemma" hypothesis to study the interaction between algorithmic homogeneity and currency volatility.
-   **Real-Time Macroprudential Dashboards:** Developing automated, real-time surveillance dashboards based on the state-dependent threshold $\phi^*$, providing central banks with live early-warning indicators of impending capital-flow reversals.

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.

## Citation

If you use this code or the methodology in your research, please cite the original arXiv preprint:

```bibtex
@misc{toledo2026algorithmic,
  title={Algorithmic Intermediation and the International Transmission of U.S. Monetary Policy},
  author={Toledo, Fernando and Dimotta Bré, Luis and Montes-Rojas, Gabriel},
  howpublished={arXiv preprint arXiv:2607.15385 [econ.GN]},
  year={2026},
  url={https://arxiv.org/abs/2607.15385}
}
```

For the implementation itself, you may cite this repository:
```bibtex
@misc{chirinda2026algorithmicimpl,
  author = {Chirinda, Craig S.},
  title = {Algorithmic Intermediation and the International Transmission of U.S. Monetary Policy: A Python Implementation},
  year = {2026},
  publisher = {GitHub},
  howpublished = {\url{https://github.com/chirindaopensource/algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy}}
}
```

## Acknowledgments

-   Credit to **Fernando Toledo, Luis Dimotta Bré, and Gabriel Montes-Rojas** for the foundational theoretical framework, the rigorous application of DSGE modeling to non-bank financial intermediation, and the synthesis of the state-dependent amplification mechanism.
-   This project is built upon the exceptional tools provided by the open-source community. Sincere thanks to the developers of the scientific Python ecosystem, particularly the **NumPy**, **Pandas**, **SymPy**, **linearmodels**, and **Pydantic** contributors.
