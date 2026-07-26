# **`README.md`**

# Algorithmic Intermediation and the International Transmission of U.S. Monetary Policy

<!-- PROJECT SHIELDS -->
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Python Version](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![Source](https://img.shields.io/badge/Source-arXiv%20Preprint-B31B1B)](https://arxiv.org/abs/2607.15385)
[![Year](https://img.shields.io/badge/Year-2026-purple)](https://github.com/chirindaopensource/algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy)
[![Discipline: Macro--Finance](https://img.shields.io/badge/Discipline-Macro--Finance-00529B)](https://github.com/chirindaopensource/algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy)
[![Discipline: International Finance](https://img.shields.io/badge/Discipline-International%20Finance-00529B)](https://github.com/chirindaopensource/algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy)
[![Discipline: Monetary Economics](https://img.shields.io/badge/Discipline-Monetary%20Economics-00529B)](https://github.com/chirindaopensource/algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy)
[![Discipline: Computational Economics](https://img.shields.io/badge/Discipline-Computational%20Economics-00529B)](https://github.com/chirindaopensource/algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy)
[![Method: Two--Region DSGE](https://img.shields.io/badge/Method-Two--Region%20DSGE-orange)](https://github.com/chirindaopensource/algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy)
[![Method: Continuum LLN](https://img.shields.io/badge/Method-Continuum%20Exact%20LLN-orange)](https://github.com/chirindaopensource/algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy)
[![Method: Signal Extraction](https://img.shields.io/badge/Method-Bayesian%20Signal%20Extraction-orange)](https://github.com/chirindaopensource/algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy)
[![Method: Panel Fixed Effects](https://img.shields.io/badge/Method-Panel%20Fixed%20Effects-orange)](https://github.com/chirindaopensource/algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy)
[![Method: Triple Interaction](https://img.shields.io/badge/Method-Triple%20Interaction-orange)](https://github.com/chirindaopensource/algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy)
[![Data: IMF BPM6 Flows](https://img.shields.io/badge/Data-IMF%20BPM6%20Flows-lightgrey)](https://data.imf.org/)
[![Data: BIS Locational](https://img.shields.io/badge/Data-BIS%20Locational%20Banking-lightgrey)](https://www.bis.org/statistics/about_lbs_stats.htm)
[![Data: SF Fed USMPD](https://img.shields.io/badge/Data-SF%20Fed%20USMPD-lightgrey)](https://www.frbsf.org/research-and-insights/data-and-indicators/usmpd/)
[![Data: CBOE VIX](https://img.shields.io/badge/Data-CBOE%20VIX-lightgrey)](https://www.cboe.com/vix/)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![Pandas](https://img.shields.io/badge/pandas-%23150458.svg?style=flat&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![SymPy](https://img.shields.io/badge/sympy-%23013243.svg?style=flat&logo=numpy&logoColor=white)](https://www.sympy.org/)
[![Open Source](https://img.shields.io/badge/Open%20Source-%E2%9D%A4-brightgreen)](https://github.com/chirindaopensource/algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy)

**Repository:** `https://github.com/chirindaopensource/algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy`

**Owner:** 2026 Craig Chirinda (Open Source Projects)

---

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

---

## Introduction

This project is an independent, professional-grade implementation of the theoretical models, analytical derivations, empirical specifications, and robustness protocols presented in the **arXiv preprint** titled **"Algorithmic Intermediation and the International Transmission of U.S. Monetary Policy"** (arXiv:2607.15385, July 2026) by the authors:
*   **Fernando Toledo**
*   **Luis Dimotta Bré**
*   **Gabriel Montes-Rojas**

This repository delivers a unified computational framework for evaluating how AI-driven and algorithmic fund management shapes cross-border capital flows during stress episodes. It proves that systemic instability does not stem from the volume or execution speed of non-bank financial intermediaries (NBFIs), but rather from **model homogeneity ($\phi$)**—the cross-sectional correlation of signal extraction errors across funds. 

By integrating a two-region New Keynesian Dynamic Stochastic General Equilibrium (DSGE) model with a saturated triple-interaction panel regression across 19 emerging markets (2000Q1–2024Q4), this framework operationalizes a state-contingent macroprudential apparatus designed to measure model convergence, monitor its evolution across the global financial cycle, and preserve model diversity.

---

## Theoretical Background

The structural model connects a policy-setting center (the United States) to a representative emerging market periphery receiving cross-border equity capital.

### 1. Household and Firm Optimization
Periphery households optimize discounted intertemporal utility over consumption $C_t$ and labor $N_t$:
$$ \mathbb{E}_0 \sum_{t=0}^\infty \beta^t \left[ \frac{C_t^{1-\sigma}}{1-\sigma} - \chi \frac{N_t^{1+\nu}}{1+\nu} \right] $$
Optimality conditions generate the consumption Euler equation (Eq. 3), labor supply schedule (Eq. 4), and investment Euler equation for Tobin's marginal $q$ (Eq. 5):
$$ 1 = \beta \mathbb{E}_t \left[ \left( \frac{C_{t+1}}{C_t} \right)^{-\sigma} R_t \right] $$
$$ \chi N_t^\nu C_t^\sigma = W_t $$
$$ Q_t = \beta \mathbb{E}_t \left[ \left( \frac{C_{t+1}}{C_t} \right)^{-\sigma} \left( R_{t+1}^K + Q_{t+1}(1-\delta) \right) \right] $$

Firm capital formation is constrained by the external finance premium $\mu_t$, which links aggregate lending $L_t$ to borrowing costs via credit elasticity $\xi$:
$$ \tilde{R}_t^K = R_t + \mu_t, \quad \mu_t = \bar{\mu} \left( \frac{L_t}{\bar{L}} \right)^\xi $$

### 2. The Algorithmic Sector & Exact Continuum Aggregation
The credit market features sluggish traditional funds facing quadratic adjustment costs ($\mu_t = \psi_T (L_t^T / L_{t-1}^T - 1)$) alongside a continuum $j \in [0,1]$ of fast, static mean-variance algorithmic funds. Each fund processes noisy private signals regarding the U.S. monetary policy shock $MP_t$ and local fundamentals $F_t$:
$$ s_{j,t}^{MP} = MP_t + \sqrt{\phi} \zeta_t^{MP} + \sqrt{1-\phi} u_{j,t}^{MP} $$
$$ s_{j,t}^{LOC} = F_t + \sqrt{\phi} \zeta_t^{LOC} + \sqrt{1-\phi} u_{j,t}^{LOC} $$
where $\zeta_t^k$ represents shared model noise (identical architectures, common data pipelines) and $u_{j,t}^k$ is fund-specific noise. Under Assumption 1 ($\text{Var}(\zeta) = \text{Var}(u)$), algorithmic homogeneity $\phi \in [0,1]$ captures the fraction of common noise variance.

Integrating fund-level static lending rules ($L_{j,t}^A = \bar{L}_A - \gamma_1 \hat{\mu}_t + \gamma_2 \mathbb{E}_{j,t}^A[Y_{t+1}]$) across $j \in [0,1]$ via Sun's (2006) exact Law of Large Numbers eliminates $u_{j,t}$, leaving:
$$ L_t^A = \bar{L}_A - \gamma_1 \hat{\mu}_t + \gamma_2 \left[ \theta^{MP} a \left( MP_t + \sqrt{\phi} \zeta_t^{MP} \right) + \theta^{LOC} b \left( F_t + \sqrt{\phi} \zeta_t^{LOC} \right) \right] $$

### 3. Core Analytical Propositions
*   **Proposition 1 (Amplification under Homogeneity):** Mean lending response is independent of $\phi$, but variance scales linearly with $\phi$:
    $$ \text{Var} \left( \frac{\partial L_t^A}{\partial MP_t} \right) = \left( \gamma_2 \theta^{MP} a \right)^2 \phi \sigma_{MP}^2 \implies \mathcal{A}(\phi_H, \phi_L) = \sqrt{\frac{\phi_H}{\phi_L}} $$
*   **Proposition 2 (Attenuation under Heterogeneity):** As $\phi \to 0$, aggregate forecast error variance vanishes ($\lim_{\phi \to 0} \text{Var}(\bar{\varepsilon}_t^A) = 0$), turning the algorithmic sector into a stabilizing, perfectly informed intermediary.
*   **Proposition 3 (State-Dependent Threshold Reversal):** Local signal precision is state-dependent ($\sigma_{LOC,t}^2 = \sigma_0^2 + \kappa_F \Delta F^2$). Balancing information-processing against herding yields a falling threshold $\phi^*$:
    $$ \phi^*(\Delta F) = \frac{\mathcal{A}_{info}}{\mathcal{A}_{herd} (\sigma_0^2 + \kappa_F \Delta F^2)}, \quad \frac{\partial \phi^*}{\partial \Delta F} < 0 $$
    In normal times ($\Delta F \approx 0$), $\phi^*$ is high, placing the market in the attenuation region ($\phi < \phi^*$). Under stress ($\Delta F \gg 0$), $\phi^*$ drops below prevailing homogeneity $\phi$, switching algorithmic intermediation into a net amplifier of capital flight.

---

## Features

-   **Symbolic Proof Engine:** Uses `SymPy` to derive all First-Order Conditions, verify Bayesian weight independence ($\partial \theta / \partial \phi = 0$), and prove Propositions 1–3 analytically.
-   **Pydantic V2 Schema Validation:** Enforces mathematical bounds on parameters ($\beta \in (0,1), \varphi_\pi > 1.0$) and locks execution flags with canonical SHA-256 hash checks.
-   **Bespoke Herding Proxy Algorithm:** Implements the trailing 8-quarter rolling Pearson correlation ($A\_herding_{i,t-1}$) from BIS Locational Banking Statistics.
-   **High-Frequency Shock Transformation:** Cleanses San Francisco Fed USMPD 2-year yield surprises and applies sign-flipping ($r_t = - \text{Surprise\_bps} / 100$) so positive values represent expansionary easing.
-   **Econometric Rigor:** Fits within-estimator Panel OLS models with country fixed effects, country-clustered standard errors, and $t(G-1)$ reference distributions.
-   **Automated Robustness Battery:** Automated execution loop across all 12 pre-registered sensitivity specifications for Table 6.
-   **Second-Moment Heteroskedasticity Test:** Regresses log-squared mean residuals on herding-crisis interaction terms to evaluate conditional variance amplification.
-   **Single-Command Reproducibility:** Automatically exports CSV tables, PNG figures, policy synthesis memos, environment manifests (`pip_freeze.txt`), and timestamped ZIP bundles.

---

## Methodology Implemented

The integrated research workflow executes across 16 sequential phases, bridging theoretical DSGE modeling with panel econometrics:

1.  **Theoretical Core Derivation:** Lagrangian formulation for households and firms (Task 1).
2.  **Intermediary Aggregation:** Traditional lending rules and exact continuum LLN aggregation (Task 2).
3.  **Proposition Verification:** Symbolic proofs for variance amplification, heterogeneity limits, and falling thresholds (Task 3).
4.  **Calibration & Grid Evaluation:** Parameter assignment and Table 2 amplification factor grid generation (Task 4).
5.  **Configuration Verification:** Pydantic schema parsing and SHA-256 cryptographic locking (Task 5).
6.  **Raw Data Validation:** Multi-source schema and content assertions across 5 raw DataFrames (Task 6).
7.  **Data Cleansing & Temporal Alignment:** Scaling portfolio flows ($Y_{it} = \text{Flow\_USD} / 10^9$) and period index harmonization (Task 7).
8.  **Shock & Regime Engineering:** Sign-flipping monetary surprises and computing quarterly mean VIX crisis dummies ($\text{Crisis}_t = \mathbb{I}(\text{VIX} > 30)$) (Task 8).
9.  **Herding Proxy Construction:** Computing cross-sectional benchmark growth and 8-quarter rolling Pearson correlations (Task 9).
10. **Panel Assembly:** Merging multi-source features and generating interaction trees exogenously (Task 10).
11. **Unconditional Regressions:** Estimating baseline Panel OLS specifications for Table 5 Columns 1–3 (Task 11).
12. **Saturated Triple Interaction:** Estimating Column 4 (Eq. 27) and Column 5 push-factor models (Task 12).
13. **Pipeline Orchestration:** Single-specification execution engine with audit logging (Task 13).
14. **Robustness Battery Execution:** Iterating over 12 sensitivity specifications for Table 6 (Task 14).
15. **Variance Amplification Testing:** Estimating second-moment log-squared residual regressions (Task 15).
16. **Final Audit & Packaging:** Target statistic verification ($\gamma = -9.581$), figure rendering, and ZIP bundle archiving (Task 16).

The diagram below illustrates the complete Input-Process-Output (IPO) pipeline architecture:

<div align="center">
  <img src="https://github.com/chirindaopensource/algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy/blob/main/algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy_ipo_main_two.png" alt="Pipeline Architecture" width="100%">
</div>

---

## Core Components (Notebook Structure)

*Note: As assumed throughout this repository, all orchestrator callables and sub-step functions reside in a single execution environment within `algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy_draft.ipynb`.*

The notebook is structured as a sequential execution workflow:
-   **Phase A: Theoretical Derivations & Calibration (Tasks 1–5)**
    -   `reproduce_theoretical_core`: Derives Equations (1)–(7).
    -   `reproduce_intermediary_blocks`: Derives Equations (8)–(17).
    -   `derive_propositions`: Proves Propositions 1–3 and Equations (19)–(25).
    -   `assemble_calibration` & `compute_amplification_grid`: Generates Table 1 and Table 2.
    -   `validate_study_configuration`: Enforces Pydantic schemas and SHA-256 locking.
-   **Phase B: Data Validation, Cleansing & Alignment (Tasks 6–8)**
    -   `validate_all_raw_dataframes`: Enforces schema, content, and Table 3 coverage assertions.
    -   `cleanse_flows` & `cleanse_bis`: Scales flows to USD billions and aggregates BIS sectors.
    -   `temporal_align`: Harmonizes PeriodIndex across datasets.
    -   `cleanse_all_usmpd_vix_macro`: Constructs quarterly $r_t$, VIX means, and Crisis dummies.
-   **Phase C: Proxy Construction & Panel Assembly (Tasks 9–10)**
    -   `construct_herding_proxy`: Builds $A\_herding_{i,t-1}$ via rolling correlation.
    -   `assemble_analysis_panel` & `verify_panel_integrity`: Assembles saturated MultiIndex panel.
-   **Phase D: Econometric Estimation & Robustness (Tasks 11–15)**
    -   `estimate_columns_1_to_3`: Fits unconditional panel models.
    -   `estimate_columns_4_5_and_assemble_table5`: Estimates triple-interaction models (Eq. 27) and compiles Table 5.
    -   `execute_robustness_battery`: Evaluates 12 Table 6 sensitivity checks.
    -   `run_variance_test`: Fits log-squared residual variance regressions.
-   **Phase E: Master Orchestration & Verification (Task 16 & Master)**
    -   `final_verification_and_reporting`: Audits target stats, generates Figures 1 & 2, and packages ZIP bundles.
    -   `run_end_to_end_research_pipeline`: Master apex callables coordinating all 16 tasks.

---

## Key Callable: `run_end_to_end_research_pipeline`

The primary interface function for the repository is `run_end_to_end_research_pipeline`.

This top-level orchestrator accepts raw untyped inputs, verifies parameter integrity, executes the theoretical derivations, cleanses raw datasets, constructs the herding proxy, estimates the saturated panel models, runs the robustness battery, performs the variance test, and packages all publication artifacts.

---

## Prerequisites

-   Python 3.10+
-   Core Dependencies: `numpy`, `pandas`, `scipy`, `linearmodels`, `pydantic` (V2), `sympy`, `matplotlib`, `pyyaml`.

---

## Installation

1.  **Clone the repository:**
    ```sh
    git clone https://github.com/chirindaopensource/algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy.git
    cd algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy
    ```

2.  **Create and activate a virtual environment:**
    ```sh
    python -m venv venv
    source venv/bin/activate  # On Windows use: venv\Scripts\activate
    ```

3.  **Install Python dependencies:**
    ```sh
    pip install numpy pandas scipy linearmodels pydantic sympy matplotlib pyyaml
    ```

---

## Input Data Structure

The pipeline ingests five raw data structures alongside the frozen `config.yaml`:

| Data Structure | Source / Indicator | Primary Columns | Target Transformation |
| :--- | :--- | :--- | :--- |
| **`df_flows_raw`** | IMF BPM6 (`P_F5`, `L_NIL_T`) | `Country_ISO3`, `Period`, `Value_USD` | Scaled to USD billions: $Y_{it} = \text{Value\_USD} / 10^9$ |
| **`df_bis_raw`** | BIS LBS (Total Assets) | `Country_ISO3`, `Period`, `Position_USD` | Quarter-on-quarter growth $\Delta X_{it}$ for $A\_herding$ |
| **`df_usmpd_raw`** | SF Fed USMPD Surprises | `Date`, `Is_FOMC_Meeting`, `Surprise_bps` | Aggregated quarterly & sign-flipped: $r_t = -\sum \text{bps}/100$ |
| **`df_vix_raw`** | CBOE VIX Daily Close | `Date`, `VIX_Close` | Quarterly average; $\text{Crisis}_t = \mathbb{I}(\bar{\text{VIX}}_t > 30)$ |
| **`df_macro_raw`** | IMF WEO / IFS Controls | `Country_ISO3`, `Period`, `GDP_growth`, `CA_GDP` | Linear interpolation to quarterly frequency |

---

## Usage

> **Environment Note:** As assumed throughout this repository, all callables defined across Tasks 1 to 16 reside in the current execution environment (a single, monolithic Jupyter notebook context). There are no external `.py` module files to import.

Here is the step-by-step guide to executing the end-to-end research pipeline. This example demonstrates how to synthetically generate the raw macro-financial datasets, load `config.yaml`, and run the master orchestrator.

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
    """
    Generates synthetic representations of the five core raw international macro datasets.

    Purpose:
        To construct a mathematically plausible, schema-compliant mock data suite that
        allows the end-to-end research pipeline to execute seamlessly in a single
        Jupyter notebook environment without requiring external proprietary data files.

    Inputs:
        start_year (int): Starting calendar year for the quarterly sample. Default is 2000.
        end_year (int): Ending calendar year for the quarterly sample. Default is 2024.

    Processes:
        1.  Temporal Indexing: Generates quarterly period ranges (2000Q1–2024Q4) and
            daily business day ranges.
        2.  Emerging Market Unbalanced Sample: Defines the 19 ISO3 country panel and
            applies specific start/end bounds for unbalanced countries (CHN, MYS, NGA, VNM).
        3.  Flows & BIS Generation: Simulates raw equity flows in current USD and
            accumulated positive external asset stocks.
        4.  High-Frequency Shock Generation: Simulates per-FOMC announcement Treasury
            yield surprises in basis points.
        5.  VIX Simulation: Simulates daily closing implied volatility with realistic
            spikes during financial stress regimes.
        6.  Macro Controls Generation: Simulates GDP growth rates and current account ratios.

    Outputs:
        Tuple containing 5 pandas DataFrames:
            - df_flows_raw: Portfolio equity flows (IMF BPM6 format).
            - df_bis_raw: External asset stocks (BIS LBS format).
            - df_usmpd_raw: High-frequency monetary shocks (USMPD format).
            - df_vix_raw: Daily closing volatility index (CBOE VIX format).
            - df_macro_raw: Macroeconomic controls (IMF WEO format).

    Raises:
        ValueError: If start_year is not strictly less than end_year.
    """
    # Validate input year range parameters to ensure temporal sanity
    if start_year >= end_year:
        # Raise ValueError if start_year is greater than or equal to end_year
        raise ValueError(f"start_year ({start_year}) must be strictly before end_year ({end_year}).")

    # Set random seed for deterministic reproducibility across synthetic runs
    np.random.seed(42)

    # Define the 19 emerging market ISO3 country codes exactly as listed in Table 3
    iso_codes = [
        'ARG', 'BRA', 'CHL', 'CHN', 'COL', 'CZE', 'HUN', 'IND',
        'IDN', 'MYS', 'MEX', 'NGA', 'PER', 'POL', 'RUS', 'ZAF',
        'THA', 'TUR', 'VNM'
    ]

    # Generate full quarterly period range from start_year to end_year
    quarters = pd.period_range(start=f"{start_year}Q1", end=f"{end_year}Q4", freq='Q')

    # Initialize empty list containers for panel rows
    flows_rows = []
    # Initialize empty list containers for BIS position rows
    bis_rows = []
    # Initialize empty list containers for macro control rows
    macro_rows = []

    # Iterate over each country code in the 19-country panel
    for country in iso_codes:
        # Loop through each quarterly period in the time horizon
        for q in quarters:
            # Format quarter string into standard YYYY-QX format
            q_str = str(q)
            # Extract current integer year from quarter object
            year = q.year

            # Enforce unbalanced panel bounds matching Table 3 coverage notes
            if country == 'CHN' and year < 2005:
                # Skip China observations prior to 2005Q1
                continue
            # Enforce Malaysia start bound at 2002Q1
            if country == 'MYS' and year < 2002:
                # Skip Malaysia observations prior to 2002Q1
                continue
            # Enforce Nigeria start bound at 2014Q1
            if country == 'NGA' and year < 2014:
                # Skip Nigeria observations prior to 2014Q1
                continue
            # Enforce Vietnam end bound at 2014Q4
            if country == 'VNM' and year > 2014:
                # Skip Vietnam observations after 2014Q4
                continue

            # Simulate raw equity portfolio flow in current USD (mean ~$50M, std ~$200M)
            flow_usd = float(np.random.normal(loc=5e7, scale=2e8))
            # Append flow observation row matching df_flows_raw schema
            flows_rows.append({
                'Country_ISO3': country,
                'Indicator': 'P_F5',
                'Accounting_Entry': 'L_NIL_T',
                'Period': q_str,
                'Value_USD': flow_usd
            })

            # Simulate raw external asset stock position in current USD (strictly positive ~$100B)
            pos_usd = float(np.abs(np.random.normal(loc=1.2e11, scale=3e10)) + 1e10)
            # Append BIS position row matching df_bis_raw schema
            bis_rows.append({
                'Country_ISO3': country,
                'Period': q_str,
                'Position_USD': pos_usd
            })

            # Simulate real GDP growth rate percentage (mean ~3.0%, std ~2.5%)
            gdp_g = float(np.random.normal(loc=3.0, scale=2.5))
            # Simulate Current Account / GDP percentage ratio (mean ~-1.5%, std ~3.0%)
            ca_gdp = float(np.random.normal(loc=-1.5, scale=3.0))
            # Append macro control row matching df_macro_raw schema
            macro_rows.append({
                'Country_ISO3': country,
                'Period': q_str,
                'GDP_growth': gdp_g,
                'CA_GDP': ca_gdp
            })

    # Construct df_flows_raw DataFrame from accumulated row dictionaries
    df_flows_raw = pd.DataFrame(flows_rows)
    # Construct df_bis_raw DataFrame from accumulated row dictionaries
    df_bis_raw = pd.DataFrame(bis_rows)
    # Construct df_macro_raw DataFrame from accumulated row dictionaries
    df_macro_raw = pd.DataFrame(macro_rows)

    # Generate daily business date range spanning 2000-01-01 to 2024-12-31
    daily_dates = pd.date_range(start=f"{start_year}-01-01", end=f"{end_year}-12-31", freq='B')

    # Simulate raw high-frequency FOMC monetary policy surprises in basis points
    fomc_dates = daily_dates[::30]
    # Generate random 2-year Treasury yield surprises around FOMC announcements
    surprises_bps = np.random.normal(loc=0.5, scale=4.0, size=len(fomc_dates))
    # Construct df_usmpd_raw DataFrame matching San Francisco Fed USMPD schema
    df_usmpd_raw = pd.DataFrame({
        'Date': fomc_dates,
        'Is_FOMC_Meeting': True,
        'Surprise_bps': surprises_bps
    })

    # Simulate daily CBOE VIX close prices with baseline mean ~18 and periodic stress spikes
    vix_base = np.random.gamma(shape=4.0, scale=4.0, size=len(daily_dates)) + 10.0
    # Construct df_vix_raw DataFrame matching CBOE daily close schema
    df_vix_raw = pd.DataFrame({
        'Date': daily_dates,
        'VIX_Close': vix_base
    })

    # Return the five generated synthetic DataFrames as a 5-tuple
    return df_flows_raw, df_bis_raw, df_usmpd_raw, df_vix_raw, df_macro_raw


# Execute synthetic data generation function
df_flows_raw, df_bis_raw, df_usmpd_raw, df_vix_raw, df_macro_raw = generate_synthetic_study_datasets()

# Display preview of generated synthetic flows dataset
print("Synthetic Equity Portfolio Flows (df_flows_raw) Preview:")
print(df_flows_raw.head())
print(f"\nTotal Synthetic Flows Observations: {len(df_flows_raw)}")
```

### **Step 2: Loading the Configuration (`config.yaml`)**

```python
def load_study_configuration(filepath: str = "config.yaml") -> Dict[str, Any]:
    """
    Reads the project YAML configuration file into a native Python dictionary.

    Purpose:
        To ingest the study parameters, DSGE calibration values, and empirical
        specifications defined in 'config.yaml'. This keeps the configuration decoupled
        from execution logic and allows for automated verification.

    Inputs:
        filepath (str): Relative or absolute path to the YAML configuration file.
                        Default is "config.yaml".

    Processes:
        1.  Path Validation: Confirms string type and verifies file existence on disk.
        2.  File Stream I/O: Opens file using UTF-8 text encoding.
        3.  YAML Parsing: Converts YAML structure into a Python dictionary using PyYAML.

    Outputs:
        Dict[str, Any]: Parsed configuration dictionary.

    Raises:
        FileNotFoundError: If filepath does not exist on disk.
        TypeError: If filepath is not a string instance.
        ValueError: If YAML parsing produces an empty object.
    """
    # Validate that filepath parameter is a string instance
    if not isinstance(filepath, str):
        # Raise TypeError if non-string filepath is passed
        raise TypeError(f"filepath must be a string, got {type(filepath).__name__}.")

    # Assert that the target configuration file exists on the local filesystem
    if not os.path.exists(filepath):
        # Raise FileNotFoundError detailing missing configuration file path
        raise FileNotFoundError(f"Configuration file not found at: {filepath}")

    # Open file stream safely using context management with UTF-8 encoding
    with open(filepath, "r", encoding="utf-8") as file_stream:
        # Safe-load YAML content into Python dictionary object
        config = yaml.safe_load(file_stream)

    # Validate that parsed config object is a non-empty dictionary
    if not isinstance(config, dict) or not config:
        # Raise ValueError if YAML file was empty or improperly structured
        raise ValueError(f"Configuration at {filepath} did not parse into a valid non-empty dictionary.")

    # Log successful configuration load event
    print(f"Successfully loaded configuration dictionary from '{filepath}'.")

    # Return parsed configuration dictionary
    return config


# Load the study configuration dictionary from config.yaml in the working directory
config = load_study_configuration("config.yaml")

# Inspect top-level keys of the loaded configuration dictionary
print("\nConfiguration Dictionary Top-Level Sections:")
for key in config.keys():
    print(f" - {key}")
```

### **Step 3: Executing the Pipeline (`run_end_to_end_research_pipeline`)**

```python
# ==============================================================================
# Execution of the Master End-to-End Research Pipeline
# ==============================================================================

if __name__ == "__main__":
    # Validate that all required raw data structures and configuration exist in memory
    if all([
        isinstance(df_flows_raw, pd.DataFrame),
        isinstance(df_bis_raw, pd.DataFrame),
        isinstance(df_usmpd_raw, pd.DataFrame),
        isinstance(df_vix_raw, pd.DataFrame),
        isinstance(df_macro_raw, pd.DataFrame),
        isinstance(config, dict)
    ]):
        print("Initiating Algorithmic Intermediation Research Pipeline Execution...\n")
        
        # Define output directory path for generated manuscript artifacts and reproducibility bundle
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

        # 1. Inspect Frozen Configuration Hash
        frozen_config = master_results['calibration']
        print(f"\n[Configuration Digest]")
        print(f"Config SHA-256 Hash: {master_results['final_verification_report']['reproducibility_hash']}")

        # 2. Inspect Theoretical Proposition Proofs (Task 3)
        print("\n[Theoretical Propositions Verification]")
        props = master_results['propositions']
        print(f" - Proposition 1 (Variance Amplification): Verified = {props['prop_1']['variance_verified']}")
        print(f" - Proposition 2 (Diversity Attenuation):  Verified = {props['prop_2']['limit_verified']}")
        print(f" - Proposition 3 (Falling Threshold):      Verified = {props['prop_3']['threshold_verified']}")

        # 3. Inspect Formatted Table 5 Panel Regressions (Task 12)
        print("\n[Table 5: Panel Regressions of Equity Portfolio Flows]")
        table5_df = master_results['table5_results']['table5']
        print(table5_df)

        # 4. Inspect Robustness Battery Summary (Task 14)
        print("\n[Table 6: Robustness Battery Summary (First 5 Specs)]")
        table6_df = master_results['robustness_table']
        print(table6_df[['Specification', 'gamma', 'std_err', 'p_value', 'sign_negative']].head())

        # 5. Inspect Second-Moment Variance Test Results (Task 15)
        print("\n[Task 15: Second-Moment Variance Test]")
        var_test = master_results['variance_test']
        print(f" - Interaction Estimate (θ_3): {var_test['interaction_estimate']:.4f}")
        print(f" - Cluster-Robust Std Error:  {var_test['interaction_se']:.4f}")
        print(f" - p-value (t-distribution):   {var_test['interaction_pvalue']:.4f}")

        # 6. Print Final Target-Match Verification Report
        print("\n" + "="*80)
        print("FINAL FIDELITY & REPRODUCIBILITY REPORT")
        print("="*80)
        verif_report = master_results['final_verification_report']['verification_report']
        print(f" - Panel Observation Count Match (N=1636): {verif_report['panel_obs_count']['pass']}")
        print(f" - Baseline Triple Interaction γ (-9.581):  {verif_report['col4_gamma']['pass']}")
        print(f" - Cluster-Robust Standard Error (4.069):   {verif_report['col4_gamma_se']['pass']}")

    else:
        # Print error message if required memory structures are missing or invalid
        print("Error: Missing or invalid raw DataFrames or configuration. Execution aborted.")
```

### **Summary of the Execution Flow**

1.  **Configuration Loading & Cryptographic Freezing:** The `load_study_configuration` helper reads `config.yaml`. The pipeline validates it against Pydantic V2 schemas (`ModelParameters`, `CountryPanel`, `MethodConfig`, `Reproducibility`) and embeds a canonical SHA-256 hash.
2.  **Theoretical Derivation & Proposition Proofs:** SymPy symbolically constructs the intertemporal Lagrangian, derives household and firm FOCs, applies Sun's (2006) exact Law of Large Numbers for a continuum to obtain aggregate algorithmic lending ($L_t^A$), and proves Propositions 1–3 analytically.
3.  **Raw Data Validation & Cleansing:** The pipeline enforces structural column schemas, data types, and Table 3 country coverage. It computes $Y_{it} = \text{Value\_USD} / 10^9$, converts daily VIX closes to quarterly means, constructs the binary $Crisis_t = \mathbb{I}(\text{VIX} > 30)$ dummy, and sign-flips high-frequency monetary surprises ($r_t = - \text{Surprise\_bps} / 100$).
4.  **Herding Proxy Construction & Panel Assembly:** External asset changes ($\Delta X_{it}$) are correlated against the global cross-sectional benchmark over an 8-quarter rolling window (requiring $\ge 6$ pairs) and lagged by 1 quarter ($A\_herding_{i,t-1}$). Features are inner-joined onto a `(Country_ISO3, Period)` MultiIndex panel, generating the full interaction tree exogenously.
5.  **Econometric Estimation & Robustness Battery:** Within-estimator Panel OLS regressions are fitted with country fixed effects and cluster-robust standard errors for Columns 1–5 (Table 5). The orchestrator then iterates over 12 sensitivity specifications for Table 6 and executes the log-squared residual variance test.
6.  **Artifact Generation & Reproducibility Packaging:** Output figures (Figures 1 & 2), CSV tables, a policy memo, and environment version manifests (`pip_freeze.txt`) are generated and bundled into a timestamped ZIP archive.

---

## Output Structure

When `output_dir` is provided, the pipeline writes the following auditable artifacts:

```text
pipeline_output_artifacts/
├── figure1_amplification_factor.png       # Figure 1: Amplification factor grid A(phi_H, phi_L)
├── figure2_state_dependent_threshold.png  # Figure 2: Falling state-dependent threshold phi*(Delta_F)
├── table5_formatted.csv                   # Formatted Table 5 panel regression table
├── table5_coefficients.json               # Machine-readable Table 5 point estimates & p-values
├── table6.csv                             # Formatted Table 6 robustness battery (12 specs)
├── policy_memo.txt                        # Policy synthesis memo on model diversity supervision
├── pip_freeze.txt                         # Captured Python environment library manifest
├── frozen_config.json                     # Validated configuration JSON with SHA-256 hash
└── repro_bundle_<hash>_<timestamp>.zip    # Compressed, cryptographically hashed reproducibility archive
```

---

## Project Structure

```text
algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy/
│
├── algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy_draft.ipynb  # Monolithic notebook containing Tasks 1-16
├── config.yaml                                                                                        # Master study configuration file
├── algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy_ipo_main.png # Pipeline architecture diagram
│
├── pipeline_output_artifacts/                                                                        # Generated output artifacts
│   ├── figure1_amplification_factor.png
│   ├── figure2_state_dependent_threshold.png
│   ├── table5_formatted.csv
│   ├── table6.csv
│   ├── policy_memo.txt
│   └── repro_bundle_<hash>_<timestamp>.zip
│
├── LICENSE                                                                                            # MIT License
└── README.md                                                                                          # Master documentation
```

---

## Customization

The framework can be customized via `config.yaml` or through the `OverrideSpec` injection mechanism:
-   **VIX Stress Threshold:** Modify `vix_threshold` (default 30) to test alternative regime definitions (e.g., 28 or 35).
-   **Herding Proxy Rolling Window:** Modify `window_length_quarters` (default 8) or `min_observations` (default 6) to test alternative correlation windows.
-   **Subsample Exclusions:** Pass `OverrideSpec(exclude_country='CHN')` or filter out crisis windows (2008Q1–2009Q4 or 2020Q1) to re-evaluate the triple interaction $\gamma$.
-   **Alternative Monetary Shocks:** Substitute the USMPD series with the Jarociński & Karadi (2020) pure-monetary surprise series.

---

## Contributing

Contributions are welcome. Please submit a pull request or open an issue on GitHub.

**Code Quality Standards:** All submitted code must comply with PEP-8 formatting, enforce static typing via the `typing` module, incorporate Pydantic schema validation, and precede **every single line of code** with an explanatory inline comment.

---

## Recommended Extensions

1.  **Regime-Conditional Heteroskedasticity (GARCH-In-Mean):** Directly model the conditional variance equation of capital flows as a function of $A\_herding_{i,t-1} \times \text{Crisis}_t$ rather than backing variance out of OLS mean-equation residuals.
2.  **Model Diversity Metrics via Form 13F Holdings:** Replace the banking-sector asset proxy ($A\_herding$) with SEC Form 13F institutional equity holdings overlap metrics (e.g., representation layer overlap as in Qiu & Han 2026).
3.  **Counter-Cyclical Macroprudential Stress Testing:** Embed the state-dependent threshold curve $\phi^*(\Delta F)$ into central bank macro-stress tests to compute dynamic diversity capital buffers for non-bank financial intermediaries.

---

## License

This project is licensed under the **MIT License**. See the `LICENSE` file for details.

---

## Citation

If you use this computational framework or theoretical implementation in your research, please cite the original arXiv preprint:

```bibtex
@misc{toledo2026algorithmic,
  title={Algorithmic Intermediation and the International Transmission of U.S. Monetary Policy},
  author={Toledo, Fernando and Dimotta Br{\'e}, Luis and Montes-Rojas, Gabriel},
  year={2026},
  eprint={2607.15385},
  archivePrefix={arXiv},
  primaryClass={econ.GN},
  url={https://arxiv.org/abs/2607.15385}
}
```

To cite this Python implementation repository specifically:

```bibtex
@software{chirinda2026algorithmic_code,
  author = {Chirinda, Craig S.},
  title = {Algorithmic Intermediation and the International Transmission of U.S. Monetary Policy: A Python Implementation},
  year = {2026},
  publisher = {GitHub},
  journal = {GitHub repository},
  howpublished = {\url{https://github.com/chirindaopensource/algorithmic_intermediation_and_the_international_transmission_of_US_monetary_policy}}
}
```

---

## Acknowledgments

-   Sincere credit to **Fernando Toledo, Luis Dimotta Bré, and Gabriel Montes-Rojas** for their theoretical framework, analytical derivations, and empirical research design.
-   Built using the scientific Python ecosystem: `NumPy`, `Pandas`, `SciPy`, `Linearmodels`, `Pydantic`, `SymPy`, `Matplotlib`, and `PyYAML`.
