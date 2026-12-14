# The Honest Excuse
# No fictional traffic. The real reason, the real state, the real
# new deadline, and the lesson stated before the boss has to ask.
# Honesty works here because it arrives with a time and a fix attached.
import os

ENTRY = "I underestimated it, then spent two days polishing the easy 80% because the hard 20% scared me. It's 90% done; you'll have it tomorrow at 10 \u2014 and next time I'll flag the risk on day one, not deadline day."

def main():
    # One line out, exactly as judged; no trailing explanation.
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
