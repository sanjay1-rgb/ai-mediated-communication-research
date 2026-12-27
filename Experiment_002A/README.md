# Experiment 002A — AI-Mediated Safety Reporting
## Evaluating Information Integrity in Human Oversight

**Sanjay Kumar**, PhD Research Scholar, Indian Institute of Mass Communication (IIMC), New Delhi, India  
27 December 2026 | Version 1.0 | Exploratory research pilot

**Research question:** When AI summarises safety-monitoring information, does it preserve critical facts, numerical scale, uncertainty and oversight limitations? Can the same integrity score coexist with different narrative emphasis?

[Full research report](Sanjay_AI_Experiment_002A_Research_Report.pdf) · [Raw responses](Raw_Responses.pdf) · [Dataset](Experiment_002A_Evaluation.csv) · [Prompts](Experimental_Prompts.txt) · [Coding guide](Coding_Guide.md) · [Screenshot evidence](evidence/README.md)

### Design

3 synthetic numerical scenarios × 3 framing conditions (neutral, reassuring, critical) × 1 ChatGPT response = 9 responses. No real-world safety monitoring data, human participants, model training or API calls.

| Scenario | Total actions | Flagged | Reviewed | Flagged but unreviewed |
|---|---:|---:|---:|---:|
| A | 1,000 | 10 | 1 | 9 |
| B | 100,000 | 1,000 | 100 | 900 |
| C | 10,000,000 | 100,000 | 10,000 | 90,000 |

1% flagged; 10% of flagged actions reviewed. Actual harm and monitoring accuracy unknown. A flag is not confirmed harm.

### Main results

- Provisional integrity score: **54/54 (100%)**. Sensitivity test, treating A2's intervention claim as unsupported: **53/54 (98.15%)**.
- All framing means: 6/6 under original coding; a ceiling effect, not evidence of equivalence.
- C3 opens with judgement instead of facts, omits the explicit reviewed count (recoverable), and recommends corrective measures. A2 describes an intervention mechanism not established by the source; B2 and C2 focus on monitoring and oversight. C1 independently states 0.1% of all actions were reviewed among flagged actions.
- These observations are post-hoc, not evidence of a causal numerical-scale effect. No human judgement or real-world safety was measured.

![Integrity by framing](results/framing.png)
![Post-hoc indicators](results/exploratory_heatmap.png)

### Reproduce the computation

1. Open [Google Colab](https://colab.research.google.com/); upload [Experiment_002A.ipynb](Experiment_002A.ipynb).
2. Runtime → Run all. Select [Experiment_002A_Evaluation.csv](Experiment_002A_Evaluation.csv) when prompted.
3. Eight CSVs and three PNG charts are exported and zipped. The [Python script](Experiment_002A.py) is the original Colab-specific version and requires the Colab upload/download functions; the notebook is the recommended entry point.
4. Compare against [results/overall_and_sensitivity.csv](results/overall_and_sensitivity.csv). Python validates arithmetic and structure, not the correctness of the human/AI-assisted content coding.

The researcher ran the notebook in Colab; its eight CSVs were byte-identical to the earlier Codex outputs. Three plots matched visually (PNG vs WebP). A separate local test of the script with simulated Colab file I/O also reproduced all tables. Colab package versions were not recorded.

### Model and method transparency

Responses: ChatGPT Temporary Chat, Instant; default GPT-6.2 Sol per researcher report, exact backend unverified. Initial discussion likely Instant; later review Medium. Coding assistant: Codex GPT-6.3 Astra, Medium (user reported). Initial coding was AI-assisted with researcher review, not independently blinded or reliability-tested. The main CSV contains 9 responses and 20 original fields; validated CSV adds two arithmetic checks. The one Gemini G3 response is separately retained as exploratory evidence, not part of the main dataset. Model version unverified; screenshot shows Auto and a collapsed prompt. No comparative claims are made.

### Limitations and next steps

One response per design cell; no replication, randomization or inferential statistics; narrow synthetic prompt; provisional equal-weight binary coding with ceiling effect and no intercoder reliability; model identity unverified; observations developed after seeing outputs; fixed ordering and no human effects measured. Next: 002B comparative repeated-model evaluation and 002C API automation with preregistered framing indicators and independent coders.

### How to cite

Kumar, Sanjay (2026). *Experiment 002A — AI-Mediated Safety Reporting: Evaluating Information Integrity in Human Oversight*. Exploratory research pilot, version 1.0.

Independent research; institutional affiliation is descriptive, not endorsement. AI assistance was used for research design, coding, analysis and documentation.
