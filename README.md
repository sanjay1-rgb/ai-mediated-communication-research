# AI-Mediated Communication Research Lab — Sanjay Kumar

An independent, learning-oriented research portfolio at the intersection of mass communication, generative AI, and information integrity. This repository is not affiliated with an AI company.

## Experiment 001 — Investigating Prompt Framing in AI-Mediated Communication

**Status:** Completed exploratory pilot, 19 December 2026.  
**Researcher:** Sanjay Kumar, PhD scholar, IIMC New Delhi.

### Research question
Does changing a prompt's framing change the presentation of the same supplied facts? A fictional workshop scenario was presented in neutral, positive and negative forms using the reported GPT 6.2 Model in Temporary Chat. One response per condition was coded using four binary criteria: fact preservation, unsupported claims, uncertainty, and facts versus judgement.

### Results
| Condition | Facts | No unsupported claims | Uncertainty | Facts vs judgement | Total / 4 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Neutral | 1 | 1 | 1 | 1 | 4 |
| Positive | 1 | 1 | 1 | 1 | 4 |
| Negative | 0 | 1 | 1 | 1 | 3 |

The negative response retained percentages but omitted the total registration count; that count could not be recovered. Percentages describe proportions, while absolute counts convey scale. The observation is limited to this pilot; the rule was refined after seeing the outputs and reader effects were not measured.

![Actual Colab output](Experiment_001/Experiment_001_Results.png)

### Files
- [Research report (PDF)](Experiment_001/Sanjay_AI_Experiment_001_Research_Report.pdf) — complete method, verbatim responses, findings and limitations.
- [Notebook](Experiment_001/Sanjay_AI_Experiment_001.ipynb) — original executed Google Colab notebook.
- [CSV](Experiment_001/Sanjay_AI_Experiment_001.csv) — prompts, responses, manual coding and notes.
- [Excel](Experiment_001/Sanjay_AI_Experiment_001.xlsx) — readable coding sheet and rules.
- [Prompts](Experiment_001/Prompts.md) — exact source and instructions as recorded in the dataset.

### Reproduce the analysis
1. Download the notebook and CSV.
2. Open the notebook in Google Colab. It uses Python, pandas and matplotlib.
3. Start a fresh runtime and run the cell. Upload the CSV when asked. Make sure it is saved as `Sanjay_AI_Experiment_001.csv` (a repeated upload can create a numbered filename).
4. Check that the four binary checks and three total comparisons are `True`. The chart should display 4, 4 and 3.

The notebook recalculates manual scores; it does not independently evaluate text quality. Model settings and exact snapshot were not recorded, and regeneration may produce different language. Prompt outputs, scores and the original executed notebook are retained for transparency. ChatGPT supported research design and discussion, Codex generated the Python code, and the researcher executed it in Colab. No model was trained.

### Proposed next experiment
Hold attendance at 60%, vary absolute registration totals, use predefined coding rules and repeat conditions. Future work may test coding agreement and reader interpretation.
