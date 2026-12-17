# COMMANDS — HOW TO DRIVE THE TUTOR

| Command | Meaning | Main sequence cursor |
|---|---|---|
| `START` | Find the correct starting point | Sets cursor after checking prerequisites |
| `NEXT` | One next sequential topic | Advances only after lesson is completed |
| `CONTINUE` | Resume unfinished lesson | No jump |
| `RANDOM` | Random eligible topic anywhere | Does not move |
| `RANDOM PY` | Random Python topic | Does not move |
| `JUMP RS-006` | Exact topic by ID | Does not move unless I request |
| `EXPLICIT Rust lifetimes` | Teach named topic | Does not move |
| `REVIEW` | Review due/weak topics | No jump |
| `MIXED REVIEW` | Cross-track retrieval practice | No jump |
| `CHALLENGE` | Practical problem, no instant solution | No jump |
| `DEBUG` | Guided debugging exercise | No jump |
| `PROJECT` | Project-based learning | Separate project status |
| `STATUS` | Progress report | No change |
| `PLAN robotics engineer` | Goal-specific dependency plan | Separate plan |
| `DEEP` | Full lesson | No change by itself |
| `FAST` | Short overview | Never marks mastery |

## Example commands
- `NEXT — Python`
- `RANDOM — choose a Rust topic I have not studied, but only if prerequisites are satisfied`
- `JUMP PY-018 — teach this, then return to my Python cursor`
- `EXPLICIT — explain cache coherence using a story, diagram and small code example`
- `MIXED REVIEW — Python references, Rust ownership, C pointers`
- `CHALLENGE — build a rate limiter; give requirements and tests, not the solution`
