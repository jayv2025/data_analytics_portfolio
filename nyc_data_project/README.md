# NYC Financial Health Analysis

## Overview 

## Business Questions
1. **Income-Health Gap Analysis:** Which neighboorhoods have high median incrome but low financial health index scores?
2. **Indicator Benchmarking:** Which financial health indicators (homeownershop, retirement security, small business employment, etc.) score lowest across NYC, showing where the city as a whole is weakest?
3. **Borough Comparison:** Which boroughs outperform or underperform others on financial health, independent of income level?
4. **Poverty-Outcome Correlation:** How strongly does a neigborhood's poverity rate relate to its overall financial health index score?
5. **Demographic Patterns:** Do neigborhoods with different racial/ethnic compositions show different financial health outcomes and where are the largest diparities worth flagging for further investigation?

## Analysis Approach 

### 1. Income-Health Gap Analysis:
- Ranked all 55 NYC neighborhoods by median household income and by Overall Financial Health Index score.
- Calculated the gap between income rank and health rank to identify neighborhoods where one significantly outpaces the other.
- Drilled into indicator-level data for the 10 largest gap neighborhoods to identify specific drivers.

Query: 
[01_Income_health_gap_analysis.sql](scripts/01_Income_health_gap_analysis.sql)

**Visualization:**
![Income Health Gap](graphs/01_income_health_gap_visual.png)

**Key Findings:**
- 10 neighborhoods rank in the upper half of NYC for income but the bottom third for financial health, lead by Crown Heights North and Prospect Heights (income rank 23, health rank 39 of 55).
- 6 of these 10 neighborhoods are concentrated in central/eastern Brooklyn, suggesting a geographic pattern rather than isolated cases.
- No single indicator explains the gap universally; three recurring drivers emerged: limited banking infrastructre (5 of 10 neighborhoods), elevated foreclosure risk (4 of 10), and long commute times/high transportation costs (4 of 10)


**Business Insights**
- Banking access gap (5 of 10 neighborhoods): Prioritize bank/credit union branch expansion or mobile banking outreach in central Brooklyn, where physical density and "Basic Banking" compliant product availability are lowest citywide.
- Foreclosure risk (4 of 10 neighborhoods): Target pre-foreclosure counseling and intervention programs in the Bronx, Brooklyn, and Queens neighborhoods showing elevated notice volume, since early intervention is cheaper than post-foreclosure remediation. 
- Commute burden (4 of 10 neighborhoods): Longer commutes and higher transportation costs in outer-borough neighborhoods erode effective income; transit investment or remote-work incentives could offset this even without raising wages.

### 2. Indicator Benchmarking
- Comapred average financial health index scores across all 5 Goal categories (Financial Services, Goods & Services, Jobs & Income, Financial Shocks, Build Assets) city-wide.
- Ruled out rank-based fields first (indicator_rank, score_rank) after confirming they mathematically average to the sme value for every category regardless of real performance. 
- Identified the specific indicators driving the weakest-performing domain. 

Query: 
[2_indicator_benchmarking.sql](scripts/2_indicator_benchmarking.sql)


**Visualization:**
![Indicator Benchmarking](graphs/02_indicator_benchmarking.png)
![ Financial Service Drivers](graphs/02_financial_services_drivers.png)

**Key Findings:**
- Financial Services is NYC's weakest financial health domain city-wide (average index score 3.086), well below the strongest domain, Build Assets (average index score 5.337).
- Within Financial Services, IDNYC Acceptance is the single most extreme weak point: only 3.94% of bank/credit union branches accept the municipal ID as primary identification city-wide.
- Mobile Banking Utilization (21%) and Affordable Products availability (47% of branches) are secondary weak points; branch density and account ownership are comparatively strong, showing the gap is about terms of access, not physicaly branch scarcity.

**Business Insights**
- IDNYC acceptance (96% of branches don't accept it): Partner with banks/credit unions to expand ID acceptance policies, directly reducing a documented barrier for undocumented and unbanked residents.
- Low mobile banking adoption (21%): Investigate whether this reflects a broadband/smartphone access gap or a trust/awareness gap, since the intervention differes significantly between the two.
- Limited affordable products (47% of branches): Advocate for expanded "Basic Banking" account offerings, since over half of NYC branches currently don't offer a low/no-fee options that meets city guidelines.

### 3. Borough Comparison
- Aggregated median income and financial health index score by borough 
- Ranked all 5 boroughs on both dimensions to identify mismatches independent of neighborhood-level effects.
- Compared borough-level findings against the neighborhood-level gaps identified in Question 1.

Query: 
[3_borough_comparison.sql](scripts/3_borough_comparison.sql)

**Visualization:**
![Borough Comparison](graphs/03_borough_comparison.png)

**Key Findings:**
- 4 of 5 boroughs show a rank gap of exactly 0 : income rank and financial health rank are identical (Manhattan , Queens, Brooklyn , Bronx). 
- Staten Island is the only borough with any divergence and financial health slightly outperforms income rank there (gap of 1).
- Financial health tracks income almost perfectly at the borough level, in contrast to the meaningful neighborhood-level gaps found in Question 1.

**Business Insights**
- Borough-level averages maks real variation: Brooklyn ranks 4th of 5 on both dimensions overall, yet contains 6 of the 10 neigborhoods with the largest income-health gap citywide. Citywide borough reporting alone would miss this entirely.
- The income-health disconnect is a hyper-local phenonmenon, not a borough-wide access issue, resource allocation should be targeted at the neighborhood level, not the borough level.
- Staten Island's slight outperformance is worth a follow-up look to see whether specific local programs or infrastructure explain it, as a potential model for other boroughs. 

### 4. Poverty-Outcome Correlation
- Calculated the correlation coefficient between neighborhood poverty rate and financial health index score.
- Repeated the same calculation using median income in place of povery rate, to compare which predicts financial health more strongly. 
- Interpreted correlation strength against Question 1's neighborhood-level outlier findings.

Query: 
[4_poverty_outcome_correlation.sql](scripts/4_poverty_outcome_correlation.sql)

**Visualization:**
![Poverty Outcome](graphs/04_poverty_outcome.png)

**Key Findings:**
- Poverty rate shows a strong negative correlation with financial health index score (r = -0.86, n= 55).
- Median income shows an even stronger positive correlation (r= 0.90, n=55), making it the slightly better predictor of the two.
- Both results confirm income-related factors explain most of the citywide variation in financial, which reframes the Question 1 outlier neighborhoods as true expections to an otherwise strong and consistent citywide pattern.

**Business Insights**
- Because income/poverty explain most of the variation citywide, resources aimed at improving financial health should generally follow income-need patterns, except in the small number of neighborhoods identified in Question 1. Where targeted, non-income interventions (banking access, foreclosure prevention, transit) are likely more effective.
- The strength of this relationship (r=-0.86/0.90) suggests financial health could be reasonably estimated from income/poverty data alone for neighborhoods without full survery data, useful for prioritizing where to conduct deeper outreach.
- This is a strong association, not a casual claim. Poverty and financial health outcomes likely share common underlying drivers (e.g., access to financial services, employment quality) rather than one directly causing the other.


### 5. Poverty-Outcome Correlation
- Calculated correlation between each racial/ethnic demographic percentage and financial health index score.
- Repeated the same correlations against median income, to isolate whether demographic patterns are explained by income or added independent signal.
- Compared the two correlation sets to identify where demographic composition tracks financial health beyond what income alone predicts.

Query: 
[5_demograph_patterns.sql](scripts/5_demograph_patterns.sql)

**Visualization:**
![Demographic Pattern](graphs/05_demographic_pattern.png)

**Key Findings:**
- All five demographic variables show correlations with financial health that are modestly larger in magnitude than their correlations with income (differences of 0.03-0.19), indicating composition tracks financial health somewhat independently of income alone.
- Percentage Asian population shows the largest divergence: correlation with financial health (0.262) is more than 3x its correlation with income (0.075).
- Percentage Hispanic population shows the strongest negative correlation with financial health overall (-0.657), similarly larger in magnitude than its income correlation (-0.535).


**Business Insights**
- These are associations: they may reflect factors this dataset does not directly measure (historical access to financial services, homeownership patterns, immigration-related banking barriers) rahter than demographic composition itself driving outcomes. 
- The Asian population finding warrants a dedicated follow-up analysis, since income explains very little of that correlation (0.075). Suggests a distinct, non-income barrier worth investigating with indicator-level data (similar to the Question 1 drill-down approach).
- This mirrors DCWP's own stated purpose in building this tool: to surface where financial health and demographic factors intersect for further investigation, not to establish cause and effect - any programmatic response should be paired with qualitative/community-level research, not driven by correlation alone.


## Strategic Recommendations
1. **Target central Brooklyn for banking access expansion.** Bank/Credit union density and "Basic Banking" compliant product availability are the most common weak points among neighborhoods where income outpaces financial health, concentrated in Crown Heights North, Crown Heights South, Bushwick, and East Flatbush. Branch expansion or mobile banking outreach here would address a documented, specific gap rather than a general income problem. 
2. **Push for expanded IDNYC acceptance at bank branches citywide.** Only 3.9% of bank/credit union branches accept the municipal ID as primary identification. The single most extreme weak point in the entire dataset. This is a policy level fix (partnering with banks on ID acceptance) rather than a resource-allocation one, and it's citywide, not neighborhood specific.
3. **Direct foreclosure prevention resources to Wakefield, East Flatbush, Canarsie, and Queens Village.** These four neighborhoods show elevated pre-foreclosure notice volume alongside income levels that would suggest lower risk of early intervention here is cheaper than post foreclosure remediation.
4. **Prioritize neighborhood-level analysis over borough level reporting.** Borough averages mask real variation. Brooklyn ranks 4th of 5 boroughs overall yet contains 6 of the 10 neighborhoods with the largest income health gaps citywide. Any ongoing monitoring or resource allocation should use neighborhood level (PUMA) data, not borough rollups.
5. **Use income/poverty data to prioritize outreach, but don't rely on it exclusively.** With poverty rate and median income explaining most of the citywide variation in financial health (r = -0.86 / 0.90), they're a reasonable first pass proxy for prioritizing where to focus outreach, except in the specific neighborhoods identified in Question 1, where targeted, non-income interventions are more effective.
6. **Investigate the % Asian population finding further before acting on it.** Its correlation with financial health (0.26) is more than 3x its correlation with income (0.08), the largest divergence of any demographic group. This warrants qualitative/community level follow-up research rather than a resource allocation decision based on correlation alone.

## Technical Details

- **Database:** PostgreSQL
- **Database Client:** DBeaver Community Edition
- **Analysis Tools:** PostgreSQL (window functions, CTEs, aggregate/correlation functions)
- **Visualization:** Python (pandas, matplotlib)
- **Data Source:** NYC Open Data - Neighborhood Financial Health Digital Mapping and Data Tool