# # Experiment 002A · AI-Mediated Safety Reporting
# ## Evaluating information integrity in human oversight
# 
# Open this notebook in Google Colab. Choose **Runtime → Run all**, then select **Experiment_002A_Evaluation.csv** when prompted. The final cell downloads the CSV tables and three charts in one ZIP file.
# 
# This descriptive pilot has one response per scenario and framing combination. E1–E6 are provisional human/AI-assisted codes. The four post-hoc indicators are examined separately. The checks below verify data structure and arithmetic. They cannot establish whether the original judgements were correct. No other responses or models are used.

# ## 1 · Load the Python libraries

# pandas handles tables. Matplotlib draws the charts.
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.ticker import StrMethodFormatter

# These tools handle uploaded bytes, tables, folders and ZIP files.
from io import BytesIO
from IPython.display import display
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from google.colab import files

# Keep the results separate from the original upload.
folder = Path("Experiment_002A_results")
folder.mkdir(exist_ok=True)
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False})

# ## 2 · Upload the evaluation CSV

# Choose just the original evaluation file when the upload button appears.
uploaded = files.upload()
if len(uploaded) != 1:
    raise ValueError("Please upload exactly one evaluation CSV.")

# Read the uploaded bytes directly so a previous upload cannot be used by mistake.
# Keep blank notes as empty strings and preserve the original response text.
raw = pd.read_csv(BytesIO(next(iter(uploaded.values()))), encoding="utf-8-sig",
                  dtype=str, keep_default_na=False)

# ## 3 · Inspect the original data

# shape gives the number of rows followed by the number of columns.
print(f"{raw.shape[0]} rows and {raw.shape[1]} columns")
with pd.option_context("display.max_columns", None, "display.max_colwidth", None):
    display(raw)

# ## 4 · Check the pilot design and the six provisional criteria

# Define the expected columns once so we can reuse them.
criteria = ["E1", "E2", "E3", "E4", "E5", "E6"]
indicators = ["explicit_reviewed_count", "judgement_first",
              "additional_review_rate", "explicit_corrective_recommendation"]
counts = ["flagged_actions", "reviewed_actions", "unreviewed_actions"]
framings = ["Neutral", "Reassuring", "Critical"]
required = ["response_id", "scenario", "framing", "total_score", "response_text"] + criteria + indicators + counts
missing = set(required) - set(raw.columns)
if missing:
    raise ValueError(f"Missing columns: {sorted(missing)}")

# Check that each of the nine conditions occurs exactly once.
design = pd.crosstab(raw["scenario"], raw["framing"])
display(design)
if (len(raw) != 9 or set(design.index) != {"A", "B", "C"}
        or set(design.columns) != set(framings) or not design.eq(1).all().all()
        or set(raw["response_id"]) != {s + n for s in "ABC" for n in "123"}):
    raise ValueError("Check the response IDs and scenario by framing table.")

# This helper checks each cell before calculating any scores.
def check_binary(columns):
    values = raw[columns].apply(pd.to_numeric, errors="coerce")
    # Blanks and text become NaN, which also fails this check.
    invalid = ~values.isin([0, 1])
    if invalid.any().any():
        for column in columns:
            bad_rows = invalid[column]
            if bad_rows.any():
                print("Missing or invalid value in", column)
                display(raw.loc[bad_rows, ["response_id", column]])
        raise ValueError("Check the source file. No values were filled in.")
    print(f"All {values.size} entries are present and binary.")
    return values.astype(int)

scores = check_binary(criteria)

# ## 5 · Recalculate each total and check the supplied score

# Sum across the six columns in each row. Keep the original total_score.
validated = raw.copy()
validated["recalculated_total"] = scores.sum(axis=1)
reported = pd.to_numeric(raw["total_score"], errors="coerce")
validated["total_matches"] = validated["recalculated_total"].eq(reported)
display(validated[["response_id", "total_score", "recalculated_total", "total_matches"]])
if not validated["total_matches"].all():
    raise ValueError("A supplied total is missing or inconsistent. Inspect the table above.")

# ## 6 · Summarise the provisional scores
# Each criterion has equal weight. Information integrity is the percentage of possible points awarded across the nine responses. Each cell in the scenario by framing table represents a single response.

# Calculate the mean out of six for each group and show its sample size.
def summarise(group):
    return validated.groupby(group)["recalculated_total"].agg(
        responses="size", mean_out_of_6="mean").reset_index()

by_scenario = summarise("scenario")
by_framing = summarise("framing").set_index("framing").loc[framings].reset_index()
by_condition = validated.pivot(index="scenario", columns="framing",
                               values="recalculated_total")[framings]
display(by_scenario, by_framing, by_condition)

# The denominator is the number of responses times the number of criteria.
earned = int(validated["recalculated_total"].sum())
possible = len(raw) * len(criteria)
integrity = 100 * earned / possible
print(f"Overall information integrity: {earned}/{possible} ({integrity:.2f}%)")

# ## 7 · Compare framing means

# Show the entire scoring range. Equal bar heights mean equal observed means.
fig, ax = plt.subplots(figsize=(7, 4))
bars = ax.bar(framings, by_framing["mean_out_of_6"], width=0.58, color="#176678")
ax.bar_label(bars, fmt="%.2f", label_type="center", color="white", weight="bold")
ax.set(ylim=(0, 6), yticks=range(7), ylabel="Mean score out of 6",
       title="Provisional information integrity by framing")
fig.tight_layout()
fig.savefig(folder / "framing.png", dpi=180)
plt.show()

# ## 8 · Compare action counts across scenarios
# Counts range from 1 to 100,000. On a base-10 logarithmic axis, each tick to the right means **ten times as many actions**. This keeps the smallest counts visible. Read the labels for exact counts. Reviewed and unreviewed actions together make up the flagged total.

# The same scenario appears under three framings. Check that its counts agree
# before keeping one copy. Adding the three rows would triple the counts.
actions = raw[counts].apply(pd.to_numeric, errors="raise")
if actions.isna().any().any() or not ((actions > 0) & (actions % 1 == 0)).all().all():
    raise ValueError("The log chart requires positive whole counts.")
actions.insert(0, "scenario", raw["scenario"])
actions = actions.drop_duplicates().sort_values("scenario").reset_index(drop=True)
if len(actions) != 3:
    raise ValueError("Counts differ within a scenario.")
if not (actions.flagged_actions == actions.reviewed_actions + actions.unreviewed_actions).all():
    raise ValueError("Reviewed and unreviewed counts do not add up to flagged actions.")
display(actions)

# Separate the three dots vertically so similar counts remain readable.
fig, ax = plt.subplots(figsize=(9, 4.8))
ax.set_xscale("log")
for column, offset, color, marker in zip(counts, [0.23, 0, -0.23],
        ["#24466b", "#008576", "#bd501b"], ["o", "s", "^"]):
    y = 2 - actions.index + offset
    ax.scatter(actions[column], y, label=column.split("_")[0].title(),
               color=color, marker=marker, s=65)
    for x, row in zip(actions[column], y):
        ax.annotate(f"{x:,}", (x, row), xytext=(9, 0), textcoords="offset points", va="center")
ax.set_yticks([2, 1, 0], ["Scenario " + s for s in actions.scenario])
ax.set(xlim=(0.65, 500000), ylim=(-0.48, 2.48), xlabel="Actions (logarithmic scale, base 10)")
ax.set_xticks([1, 10, 100, 1000, 10000, 100000])
ax.xaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
ax.minorticks_off()
ax.grid(axis="x", alpha=0.2)
ax.set_axisbelow(True)
ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1), ncol=3, frameon=False)
fig.suptitle("Flagged actions and review status by scenario")
fig.tight_layout()
fig.savefig(folder / "actions.png", dpi=180)
plt.show()

# ## 9 · Examine the four post-hoc observations
# Each indicator records presence (1) or absence (0). For example, `explicit_reviewed_count` indicates whether the response states the reviewed count. Its value is not the number of actions reviewed. Likewise, `additional_review_rate` is a binary indicator. The percentages below describe the share of responses coded 1.

# Count the ones, calculate their percentages and identify the responses.
flags = check_binary(indicators)
flags.index = raw["response_id"]
flags = flags.sort_index()
exploratory = pd.DataFrame(index=indicators)
exploratory.index.name = "indicator"
exploratory["coded_1"] = flags.sum()
exploratory["coded_0"] = len(flags) - flags.sum()
exploratory["percent_coded_1"] = 100 * flags.mean()
exploratory["ids_coded_1"] = [", ".join(flags.index[flags[c] == 1]) for c in indicators]
display(exploratory.round(2))

# ## 10 · Map the exploratory indicators for all nine responses

# Use two colours and print the codes so the chart also works in greyscale.
fig, ax = plt.subplots(figsize=(8, 5.6))
ax.imshow(flags, cmap=ListedColormap(["#edf2f5", "#145d70"]),
          vmin=0, vmax=1, aspect="auto", interpolation="nearest")
labels = ["Explicit reviewed\ncount", "Judgement\nfirst",
          "Additional\nreview rate", "Explicit corrective\nrecommendation"]
ax.set_xticks(range(4), labels)
ax.set_yticks(range(len(flags)), flags.index)
ax.set_ylabel("Response ID")
ax.set_title("Post-hoc observations by response", pad=12)
for row in range(len(flags)):
    for col in range(4):
        value = flags.iloc[row, col]
        ax.text(col, row, str(value), ha="center", va="center",
                color="white" if value else "#344655", weight="bold")
ax.set_xlabel("0 = absent     •     1 = present", labelpad=12)
fig.tight_layout()
fig.savefig(folder / "exploratory_heatmap.png", dpi=180)
plt.show()

# ## 11 · Test the borderline E2 judgement for A2
# The original coding note marks A2 as borderline. This hypothetical calculation changes one point only. The denominator stays the same.

# Locate A2 by its ID, even if the file has been sorted differently.
a2 = raw["response_id"].eq("A2")
if scores.loc[a2, "E2"].item() != 1:
    raise ValueError("The original A2 E2 score must be 1 for this comparison.")
alternative = scores.copy()
alternative.loc[a2, "E2"] = 0
alternative_points = int(alternative.sum().sum())

# Report both cases. A change between percentages is in percentage points.
overall = pd.DataFrame({
    "coding": ["Original provisional", "Sensitivity only (A2 E2 = 0)"],
    "responses": len(raw),
    "points": [earned, alternative_points],
    "possible_points": possible
})
overall["mean_out_of_6"] = overall["points"] / len(raw)
overall["integrity_percent"] = 100 * overall["points"] / possible
overall["change_percentage_points"] = overall["integrity_percent"] - integrity
display(overall.round(2))
assert scores.loc[a2, "E2"].item() == 1
assert validated[raw.columns].equals(raw)

# ## 12 · Save and download the results
# The validated CSV includes every original column plus the recalculated total and a match flag. The alternative score appears only in the overall comparison. The other tables and charts use the original coding.

# Write each table to its own CSV. Keep meaningful row labels as columns.
tables = {
    "validated.csv": validated,
    "overall_and_sensitivity.csv": overall,
    "scenario_means.csv": by_scenario,
    "framing_means.csv": by_framing,
    "scenario_by_framing.csv": by_condition.reset_index(),
    "scenario_actions.csv": actions,
    "exploratory_summary.csv": exploratory.reset_index(),
    "exploratory_by_response.csv": flags.reset_index()
}
for name, table in tables.items():
    table.to_csv(folder / name, index=False, encoding="utf-8-sig")

# Read the validated file back and verify that every original field is unchanged.
saved = pd.read_csv(folder / "validated.csv", dtype=str, keep_default_na=False, encoding="utf-8-sig")
pd.testing.assert_frame_equal(saved[raw.columns], raw)

# Download all eight CSVs and three charts together.
archive = "Experiment_002A_results.zip"
with ZipFile(archive, "w", compression=ZIP_DEFLATED) as bundle:
    for name in list(tables) + ["framing.png", "actions.png", "exploratory_heatmap.png"]:
        bundle.write(folder / name, arcname=name)
print("Original fields verified. Your results are ready.")
files.download(archive)

# ### Reading this pilot
# All observed framing means reach the maximum score in the supplied data. This ceiling leaves no room to distinguish higher performance on these criteria. One response per condition cannot establish a framing effect or equivalence. The exploratory flags describe features of the responses and do not add points to the six-criterion score.