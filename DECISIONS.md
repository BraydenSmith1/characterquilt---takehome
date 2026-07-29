# Decisions

Short notes are fine. Fill this in before you submit.

- Time actually spent: 1:25 MST - 3:25 MST
- What changed between your roadmap and what you shipped: I intially thought the looping error lived entirely in failure-traces but it turned out to be in the build_campaign_plan function
- What you had the coding agent do, and where you overrode it: It's little recommendations at the end were leading me down its recommended path whereas the logical next step for me were in a different direction
- What you chose not to fix: I'm deciding to stay with collapsing accounts into sets rather than "deduping" them on the front end. I feel like the latter is more robust but I'm out of time and don't want to change the whole interface
- What you are still unsure about: i've now changed preference to the requested kit as opposed to the saved one which leaves the saved_ids completely useless and i'm not sure if they're useful anymore. I'm also not sure what would happen if a customer wanted to place another order of the same kit, thereby creating a duplicate. I'd need more time with this
