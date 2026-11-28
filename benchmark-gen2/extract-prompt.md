Read extract-input.json in the current directory. Each item is a human-written academic passage. For every item, produce a neutral "fact sheet" that a writer could use to compose the passage without ever seeing it. Write the result to factsheets.json as a JSON list with one object per item:

{"id": ..., "brief": "one sentence: discipline, section type, intended readership", "notes": [ ... ], "checks": [ ... ]}

notes: every substantive proposition of the passage, in the source's logical order, as terse telegraphic notes (fragments, abbreviations allowed). Keep every number, unit, sample size, named method, named dataset, place, citation marker (exactly as written, e.g. "(Smith et al., 2015)" or "[12]"), and the strength of each claim (mark hedged claims "[tentative]", claims about future/planned work "[planned]", the authors' own contribution "[this study]"). Do NOT copy the passage's wording: no run of more than 3 consecutive words from the source except technical terms, names and citations. Do not add anything absent from the source.

checks: 6-14 atomic, verifiable statements a grader can use to test whether a rewrite preserved the content: exact literals (numbers with units, citations), scope (population, setting), direction of effects, causal vs associative status, and hedges.

Do not output anything else. Do not modify other files.
