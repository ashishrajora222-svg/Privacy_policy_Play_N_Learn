"""Final-product guard (chairperson rule, 20 Dec 2026): no reference/model channel name, creator name or internal
style name may appear anywhere a viewer can see it. Run on every file that feeds on-screen text, thumbnails,
titles, descriptions, tags or captions BEFORE delivery:
    python3 tools/check_public.py <files...>      (exit 1 and list the hits if anything is found)"""
import sys, re
BANNED = [r"देशभक्त", r"deshbhakt", r"desh\s*bhakt", r"akash\s*banerjee", r"आकाश\s*बनर्जी", r"smita\s*sharma",
          r"स्मिता\s*शर्मा", r"dhruv\s*rathee", r"ध्रुव\s*राठी", r"khoji\.1", r"खोजी\.1", r"CB-STY", r"inspiration", r"inspired by",
          r"reference\s+video", r"प्रेरणा"]
hits = 0
for f in sys.argv[1:]:
    for n, line in enumerate(open(f, encoding="utf-8", errors="ignore"), 1):
        for b in BANNED:
            if re.search(b, line, re.I):
                hits += 1; print(f"{f}:{n}: '{b}' -> {line.strip()[:120]}")
print("OK: no banned names" if not hits else f"BLOCKED: {hits} hit(s)")
sys.exit(1 if hits else 0)
