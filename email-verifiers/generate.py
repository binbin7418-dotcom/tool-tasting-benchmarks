"""Benchmark #3: email verifiers, 200 synthetic addresses.

No real people's addresses. Categories (40 each = 200):
valid-format, syntax-invalid, no-mx-domain, disposable-domain,
role-based. Ground truth is the category; a verifier scores by
flagging syntax/no-mx/disposable/role while passing valid-format.
Tools to run: EmailCheck (ours, disclose), ZeroBounce, NeverBounce,
MillionVerifier, Hunter. Record N/A until actually run.
"""
import csv

rows = []
for i in range(1, 41):
    rows.append((f"user{i:02d}@example.com", "valid-format"))
    rows.append((f"user{i:02d}@@example..com", "syntax-invalid"))
    rows.append((f"user{i:02d}@no-mx-{i:02d}.invalid", "no-mx-domain"))
    rows.append((f"user{i:02d}@mailinator.com", "disposable-domain"))
    rows.append((f"info{i:02d}@example.org", "role-based"))

assert len(rows) == 200, len(rows)
with open("dataset.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["email", "ground_truth"])
    w.writerows(rows)
print("wrote dataset.csv: 200 rows, 5 categories x 40")
