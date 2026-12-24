import csv
from pathlib import Path

import matplotlib.pyplot as plt
from Bio.Restriction import AllEnzymes

folder = Path(__file__).parent  # save results next to this file

# 1. Group enzymes by recognition site
groups = {}
for enzyme in AllEnzymes:
    groups.setdefault(enzyme.site, []).append(enzyme)

# 2. Also compare where they cut ("unknown" counts as one pattern)
cut_groups = {(e.site, e.fst5, e.fst3, e.scd5, e.scd3) for e in AllEnzymes}

print("Total enzymes:", len(AllEnzymes))
print("Different sites:", len(groups))
print("Repeated enzymes:", len(AllEnzymes) - len(groups))
print("Groups after comparing cut positions:", len(cut_groups))

# 3. Sort sites from most repeated to least
ranked = sorted(groups.items(), key=lambda item: (-len(item[1]), item[0]))

# 4. Save a table
with open(folder / "enzyme_groups.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["site", "number_of_enzymes", "enzymes"])
    for site, enzymes in ranked:
        writer.writerow([site, len(enzymes), " ".join(sorted(str(e) for e in enzymes))])

# 5. Draw a bar chart of the 10 most repeated sites
top = ranked[:10]
fig, ax = plt.subplots(figsize=(7, 4.5))
bars = ax.barh([site for site, _ in top], [len(e) for _, e in top])
ax.bar_label(bars, padding=3)
ax.invert_yaxis()
ax.set_xlabel("Number of enzymes")
ax.set_ylabel("Recognition site")
ax.set_title("10 most repeated restriction sites")
fig.tight_layout()
fig.savefig(folder / "top_sites.png", dpi=200)
print("Saved enzyme_groups.csv and top_sites.png")
plt.show()
