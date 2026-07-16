# AI/ NLP Sentiment Analysis

## Overview 
This project analyzes 3,999 cusumer complaint narratives submitted to the Consumer Financial Protection Bureau(CFPB) regarding debt collection, filed between January and July 2026. Using natural language processing (VADER and DistilBERT transformer model), the project scores each complaint's sentiment and combines it with structured featues (legal citation presence, narrative length, company, sub-issue) to identify what distinguishes complaints that result in relief from those that don't.

## Business Questions
1. **Relief Prediction Patterns:** What language/text characteristics distinguish complaints that receive relief (monetary or non-monetary) from those closed with explanation only?
2. **Sentiment Landscape:** What's the overall emotional tone of debt collection complaints, and does it vary by sub-issue (e.g., "debt not yours" vs "frequent calls"?)
3. **Legal Language Signal:** Do complaints citing specific statutes (FDCPA, FCRA) get different outcomes than those that don't?
4. **Complaint Length & Outcome:** Does narrative length correlate with getting relief? do more detailed complaints fare better?
5. **Company Level Patterns:** Do certain companies show a distinct complaint sentiment/ outcome profile compared to others?

## Analysis Approach 

### 1. Relief Prediction Patterns
- Grouped the 5 raw company response categories into a binary outcome (Relief vs. No Relief), since "Closed with monetary relief" alone had only 10 rows which is too few to analyze independently.
- Compared average sentiment, legal citation rate, and narrative length between the two groups.
- Ran statistical test (t-test for continuous variables, chi-square for the categorical legal citation flag) to check whether observed difference are meaningful given sample size. 

Notebook:[3_Analysis](3_analysis.ipynb) 

**Visualization:**
![Relief vs. No Relief](graphs/3_relief_vs._no_relief.png)

**Key Findings:**
- Sentiment does ***not*** significantly differ between Relief (n = 713, mean = -0.15) and No Relief (n = 3,286, mean=-0.18) groups (t-test p = 0.377) tone alone doesn't predict outcome.
- Legal citation rate ***is*** significantly higher in the Relief group (54.1%) than the No Relief group (47.3%)(chi-square p = 0.004) is the only one of the three features tested that shows a statistically meaningful relationship with outcome
- Narrative length shows no significant difference between groups (p = 0.128), longer complaints don't reliably fare better.


**Business Insights**
- Sentiment/tone is not a useful signal for predicting whether a complaint will receive relief, resource allocation or triage systems should not weight "how upset" a complaint sounds.
- Legal citation presence is the one text-based signal in this analysis with a statistically significant link to outcome; worth investigating further (e.g, does citing FDCPA/FCRA cange how the company processes the complaint, or do more legally-informed consumers simply have stronger underlying cases?)
- This a modest effect size, not a strong predictive signal with only 3 features test, this analysis identifies one meaningful pattern worth futher study, not a ready-to-deply prediction model.



### 2. Sentiment Landscape
- Cleaned 3,999 complaint narratives, preserving punctuation/captialization for sentiment scoring while producing a separate fully tokenized version for word frequency analysis.
- Scored every narrative with both VADER(rule-based) and a DistilBERT transformer model, comparing where the two methods agree and disagree.
- Broke down average sentiment by sub issue category (filtered to sub-issues with 30+ complaints for reliability)


Notebooks:

[1_clean_narratives](1_clean_narratives.ipynb)

[2_sentiment_scoring](2_sentiment_scoring.ipynb)

[3_Analysis](3_analysis.ipynb) 



**Visualization:**
![Sentiment by subissue](graphs/2_sentiment_by_subissue.png)
![Sentiment Distribution](graphs/1_sentiment_distribution.png)

**Key Findings:**
- Complaint sentiment skews negative overall (mean VADER compound score = -0.17), as expected for consomer complaints, but a meaningful cluster scores positive due largely to complaints written in formal/legal language that VADER's lexicon misreads as neutral-to-positive (e.g, a debt collector's own formal notice scored as the single most 'positive' text in the dataset).
- "You told them to stop contacting you, but they kept trying" is the most negative sub-issue (mean = -0.62); "Debt was result of identity theft" scores unexpectedly positive (mean = +0.20), likely reflecting the same formal language misread rather than genuine positive sentiment.
- Comparing VADER against the DistilBERT transformer surfaces exactly these disagreement cases where the two methods diverge is a better signal of ambiguous/formal text than either score alone.

**Business Insights**
- VADER alone is not reliable for this text domain: any sentiment-based triage ssytem built on this data should use the transformer model rather than VADER alone, given its documented tendency to misread formal/legal complaint language.
- The "stop contacting you" sub-issue represnts the clearest, least ambiguous consumer distress signal in the dataset. A strong candidate for priority routing in a real complaint-handling system.
- Sub-issues with unexpectedly positive VADER scores (identity theft, legal notifications) should be flagged for manual review rather than deprioritized, since the sentiment score itself is likely unreliable for these categories.


### 3. Legal Language Signal
- Isolated the legal citation finding from Question1 for a closer look, since it was the only statistically significant text feature identified.
- Checked the citation rate gap (53.4% vs. 47.4%) against sample sizes to assess practicall, not just statistical significance.


Notebook: 
[3_Analysis](3_analysis.ipynb) 




**Key Findings:**
- 48.5% of all complaints in the dataset cite a specific statue (FDCPA, FCRA or U.S.C) and a surprisingly high rate, suggesting many consumers use complaint templates from legal aid or credit repaire resources rather than writing unprompted.
- The 6% point gap between Relief and No Relief groups is statistically significant (p=0.004) but modest in absolute size. Most complaints in both groups either do or do not cite statutues at similar rates.


**Business Insights**
- Given how common legal citations already are (48.5% of all complaints), consumer education about specific statutory rights may already be reaching a substantial share of complainants, also worth confirming whether this reflects effective outreach or organic template sharing.
- The modest size of the gap means legal language shouldn't be treated as a strong outcome predictor on its own, it is a real but small signal but is best combined with other factors rather than used in isolation.

### 4. Complaint Length & Outcome
- Compared average and median narrative length (in characters) between Relief and No Relief groups 
- Ran a t-test to check statisitcal significance given the imbalanced group sizes

Notebook: [3_Analysis](3_analysis.ipynb) 



**Key Findings:**
- No statistically signficant difference in narrative length between Relief (mean ~1,121 characters) and No Relief (mean ~1,069 characters) groups (p = 0.128)
- Narrative length ranges widely across the full dataset (43 to over 14,000 characters) but this variation doesn't track meaningfully with outcome.

**Business Insights**
- "Writing a longer, more detailed complaint" is not, on this evidence, an effective strategy for consumers seeking relief complaint content/substance likely matters more than lenght.
- Consumer-facing guidance (e.g., from legal aid organizations) shouldn't emphasize length as a factor, based on ths dataset.

### 5. Company Level Patterns:
- Aggregated sentiment and relief rate by company, restricted to companies with 20+ complaints to avoid noisy small-sample averages
- Plotted companies on a sentiment vs. relief rate grid with reference lines at the dataset wide average for each dimension, creating four interpretable quadrants.

Notebook: [3_Analysis](3_analysis.ipynb)

**Visualization:**

![Company Level Scatter]](graphs/4_sentiment_vs.relief.png)
**Key Findings:**
- Companies vary substantially in relief rate independent of complaint sentiment; some large companies (e.g, Portfolio Recovery Associates) show above-average relief rates despite below-average sentiment, while others show near zero relief rates regardless of sentiment.
- No clear overall relationship between a company's average complaint sentiment and its relief rate is visiblee at the company level, consistent with the individual complaint level finding in Question 1.

**Business Insights**
- Relief rate appears to be more a function of company policy/practice than of how negatively complaints are worded. Worth flagging companies with high complaint volume and low relief rate for closer regulatory attention, independent of complaint tone.
- Any company level monitoring dashboard built from this data should track relief rate directly rather than using sentiment as a proxy, since the two don't move together.

## Strategic Recommendations
1. **Prioritize the "stop contacting you" sub-issue for expedited handling**. It's the most consistently and unambiguously negative complaint category in the dataset, a strong candidate for automated priority routing in a real complaint-intake system.
2. **Don't use sentiment scores to triage or predict relief likelihood**. Sentiment showed no significant relationship with outcome (p=0.377), a triage system built on "how upset the complaint sounds" would not reliably identify complaints likely to receive relief.
3. **Investigate legal citation presence as a modest outcome signal**. It was the only text feature with a statistically significant link to relief (p=0.004) and this is worth a follow up study on whether this reflects stronger underlying cases or a processing difference at companies when statutes are cited.
4. **Flag high volumne, low relief rate companies for regulatory review**, using the company levle quadrant analysis, companies like those in the "any sentiment, low relief" band warrant closer attention regardless of their complaint tone.

5. **Use a transformer model over VADER for any production sentiment scoring on this text domain**. VADER's documented misreadings of formal/legal complaint language (e.g., scoring collector notices as "positive") make it unsuitable as a standalone tool here.

## Technical Details

- **Data Source:** CFPB Consumer Complaint Database- filtered to Debt Collection complaints with a public narrative, January-July 2026
- **Cleaning & Feature Engineering:** Python
- **Sentiment Scoring:** VADER (vaderSentiment) and DistilBERT(HuggingFace transformers)
- **Statistical Testing:** scipy 
- **Visualization:** Python
- **Environment:** Jupyter Notebook
