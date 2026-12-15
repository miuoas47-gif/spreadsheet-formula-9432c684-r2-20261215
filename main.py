#!/usr/bin/env python3
"""Write the make.fun entry text: one Google Sheets formula that dedupes a
payment log and returns sorted per-customer billing totals."""
import os
from pathlib import Path

ENTRY = 'Google Sheets: deduped per-customer billing totals from a messy log.\nFormula (paste in E2; headers row 1, data A:C):\n=QUERY(UNIQUE(FILTER(A2:C1000,A2:A1000<>"")),"select Col1,sum(Col3) group by Col1 order by sum(Col3) desc label Col1 \'Customer\',sum(Col3) \'Total\'",0)\nExample A:C (Customer | Invoice | Amount):\nAna | INV-1 | 120\nBen | INV-2 | 80\nAna | INV-1 | 120  <- duplicate\nAna | INV-3 | 30\n(blank row)\nCy | INV-4 | 50\nResult in E:F:\nCustomer | Total\nAna | 150\nBen | 80\nCy | 50\nReach for it at month-end instead of hand-deduping imports then pivoting; new rows update live.\nError checklist:\n- Text amounts ("$120" as text) aren\'t summed: totals run silently low. Store bare numbers; format as currency after.\n- Only exact duplicates drop: same invoice, corrected amount, or "Ana " (trailing space) counts twice. Standardise first.\n- Data starts row 2; past row 1000 extend all three ranges together.\n- Keep E:F clear or spill fails #REF!; all-blank input gives #N/A.'


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
