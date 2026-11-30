# Fixed Income Analytics
Yield curve construction and interest rate modeling

[![Python tests](https://github.com/f-gh/fixed-income/actions/workflows/tests.yml/badge.svg)](https://github.com/f-gh/fixed-income/actions/workflows/tests.yml)

Fixed income analytics and interest rate modeling

**Library functionalities:**
 * Download and clean US treasury par yields,
 * Fit Nelson-Siegel (NS) and Nelson-Siegel-Svensson (NSS) curves,
 * Calibrate parameters of NS and NSS models.

The notebooks demonstrate package's functionalities.

## Project structure
```text
├── src/fixed_income/   # Core library functionality
├── tests/              # Unit tests
├── notebooks/          # Examples and analysis
├── data/               # Raw and processed data
└── artifacts/          # Generated plots and outputs
```

## Example curve fitting
As an example, we fit NS and NSS curves to US treasury par yields on a specific date. It is important to consider that US treasury par yields are not directly observed rates of market instruments; they are derived by fitting a curve to bid-side market price quotations. Therefore, fitting NS and NSS curves does not independently reconstruct a yield curve. However, they can provide estimates for missing maturities.

### The following chart compares the calibrated NS and NSS yield curves using line search and grid search, respectively:
![Calibrated NS and NSS Comparison](artifacts/plots/ns_and_nss_optimized.png)

## Example PCA 
As an example we perform PCA analysis on US treasury par yields from 2022 to 2026 using three different time horizons: past 5 years, past 3 years and 1 year.
![Yield curve PCA loadings](artifacts/plots/yield_curve_pca_loadings.png)
![Yield curve PCA explained variance ratio](artifacts/plots/explained_variance_ratio.png)

