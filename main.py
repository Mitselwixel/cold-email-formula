#!/usr/bin/env python3
"""Write a reusable cold email formula to /output/entry.txt.

Stdlib only, offline, deterministic. The formula is product-agnostic:
swap every {{placeholder}} and send.
"""

import os

ENTRY = """SUBJECT (pick one):
1. {{first_name}}, quick idea for {{company}}'s {{pain_area}}
2. Noticed {{trigger}} at {{company}} - worth a look?
3. {{result}} without {{usual_cost}}?

Hi {{first_name}},

Saw {{specific_observation: e.g. "you hired 3 reps"}} at {{company}}. Teams then usually hit {{specific_problem}}: {{consequence}}.

We help {{similar_team}} get {{measurable_result}} with {{product}}: {{one_line_how_it_works}}. {{proof: e.g. "Acme cut ramp time 31% in 6 weeks"}}.

Open to a 15-min look at how it would work for {{company}}? Reply "yes" and I will send two times - or "no" and I will close the loop.

Thanks,
{{your_name}} | {{role}}, {{your_company}}

--- FOLLOW-UP (3 days later) ---
Subject: Re: {{original_subject}}

{{first_name}} - one angle I missed: {{new_insight_or_resource}} can ease {{specific_problem}} before {{bigger_change}}. Want the 2-min breakdown? Reply "send". Bad timing? Name a better month.
"""


def main() -> None:
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
