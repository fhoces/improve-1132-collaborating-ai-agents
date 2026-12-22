"""Other printed numbers on the same people that the public files allow."""
import pandas as pd
from common import AI, HH, OUT, people, read

d = people()
arm = d.groupby("treatment")
mean = arm[["message_count", "copy_edits"]].mean()
chat = read("chat_labels.csv")
hh = d[d.treatment == HH]
rows = [
    ("People, human-AI", "Table 1, PDF p. 16", 1258, (d.treatment == AI).sum()),
    ("People, human-human", "Table 1, PDF p. 16", 976, len(hh)),
    ("Ads submitted, all", "Section 3.5, PDF p. 16", 11024, d.ads.sum()),
    ("Text edits, all", "Section 3.5, PDF p. 16", 1889559, d.copy_edits.sum()),
    ("Image edits, all", "Section 3.5, PDF p. 16", 62119, d.image_edits.sum()),
    ("AI-generated images, all", "Section 3.5, PDF p. 16", 10074, d.generated_images.sum()),
    ("Messages, all (people and AI)", "Section 3.5, PDF p. 16", 182607, len(chat) + hh.message_count.sum()),
    ("Human-AI people in Table 6, Panel B", "Table 6, PDF p. 50", 1222,
     ((d.treatment == AI) & d.submission_count.notna()).sum()),
    ("People with a message and a rated ad", "Table 6, PDF p. 50", 2041,
     ((d.message_count > 0) & d.submission_count.notna()).sum()),
    ("Percent more messages, human-AI", "Section 4.1, PDF p. 22", 56,
     100 * (mean.message_count[AI] / mean.message_count[HH] - 1)),
    ("Percent fewer direct edits, human-AI", "Section 4.1, PDF p. 22", 73,
     100 * (1 - mean.copy_edits[AI] / mean.copy_edits[HH])),
]
t = pd.DataFrame(rows, columns=["number", "place", "printed", "ours"])
t.to_csv(OUT / "other_numbers.csv", index=False)
print(t.to_string())
