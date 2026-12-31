# Skills used

Only tools I actually used are listed. A skill that was installed but not used does not appear here.

| Tool | Source | What it does | Used for | Limits |
|---|---|---|---|---|
| Humanizer | Claude plugin | Removes common AI writing patterns | A pass over the plan and every written day. Changes were mostly formatting: bold run-in labels removed, no dashes or stock phrases found | Needs a factual review after each pass |
| Ponytail | github.com/DietrichGebert/ponytail, Claude plugin | Pushes toward the smallest working code and one small test | All code in `ai-products/` | The author's benchmark numbers are self-reported and I have not verified them |
| Obscura | Local headless browser | Loads pages that block ordinary fetching | Reading a PayPal marketing page during research | Captured only that page, not PayPal's terms |
| Agent Reach | Local command-line tool | Reads public web pages and searches Reddit through public routes | Collecting public posts for the company studies | I did not run its setup, login or add commands. Reddit, YouTube and Facebook rate-limited it, and X needs a login |
| Graphify | github.com/Graphify-Labs/graphify | Builds a code knowledge graph that can be queried | Its code-only mode on the four projects, with no model calls | Its document mode uses a model and was not used. A scan by SkillSpector rated it critical, and all 14 findings looked benign on reading |
| SkillSpector | github.com/NVIDIA/SkillSpector | Scans skills for risky patterns before install | Checking skills and plugins before installing them | Static patterns give false positives, so each finding gets read |
| Skill Finder | github.com/ckorhonen/claude-skills | Searches a registry and installs skills | Read for ideas. I did not use its auto-install | Installs without asking by design |
