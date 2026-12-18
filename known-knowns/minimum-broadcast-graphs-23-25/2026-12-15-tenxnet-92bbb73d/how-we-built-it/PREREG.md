# Pre-registration (retrospective)

No pre-registration was written before the search. This file was written afterwards and records the target,
the search space and the success test exactly as they were used.

- Target: minimum-broadcast-graphs-23-25, cell B(23); bar: a broadcast graph on 23 vertices with at most 33 edges.
- Search space: simple graphs on 23 vertices with at most 33 edges that contain one of the 72 timed broadcast
  trees of a degree-two vertex (`trees_23.json`), optionally split by the degree of the second recipient.
- Success test: an explicit five-round schedule from every one of the 23 vertices, checked by programs that do
  not share code with the search.
- Stopping rule: the first satisfiable case, verified independently.
