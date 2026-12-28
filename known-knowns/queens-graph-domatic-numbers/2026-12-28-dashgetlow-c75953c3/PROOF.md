# One exact independent domatic number

**PROVED-HERE.** Model the board by pairs of coordinates from 0 through 12. Two different squares attack when their row, column, coordinate sum or coordinate difference agrees. The closed neighbourhood includes the square itself.

## A partition with 21 classes

Read the grid row by row. Each number labels one class. Every cell has exactly one label and every label from 0 through 20 occurs. For each class of size s, take the union of its lines, distinguishing the four line directions. The checker requires 4s distinct lines. This is equivalent to independence. Every square must lie on at least one line in that union. This checks domination, including membership. The grid has twenty classes of size eight and one of size nine.

## Why every larger count fails

The checker enumerates **all** independent dominating sets of size at most seven. Start with all squares missing from coverage and all squares eligible. For a partial set, choose a missing square with the fewest eligible hitters in its closed neighbourhood. Any completion must take at least one. Branch by the first such hitter in increasing square order, forbidding earlier hitters in later branches. After selection remove its closed neighbourhood from eligibility and from the missing squares. This excludes exactly the forbidden overlaps and attacks. With one choice left, intersect the remaining eligible set with the closed neighbourhoods of all missing squares. When nothing is missing, no further queen can be added independently. The empty choice set yields no completion. This argument partitions the search without assuming any symmetry or limiting the number of branches.

There are no teams of size at most six. Each of the 24 size-seven teams contains exactly one of the corners and center taken together. Distinct teams in a partition cannot share a square, so at most five teams can have size seven. Every other team has size at least eight. Thus k teams require at least 8k − 5 squares. At k = 22 this is 171, which exceeds 169, and the lower requirement only grows. No merging of independent classes is assumed.

## Two checkable SAT certifications

Each encoding imposes one class per square. A prohibits attacking pairs and requires each class in each closed neighbourhood. B defines a Boolean for whether each class occupies each line, prohibits two occupants of that class on a line and requires the class on one of the four lines through every square. Line indicators have both directions of the defining equivalence.

A counts each corner and the center twice and all other squares once, for total weight 174. By averaging, a class can be named first with weight at most floor(174/k). Occupied rows and occupied columns both count its members by independence. For each axis the counter increments for each occupied line and each occupied mark. Each threshold holds exactly when the preceding prefix already reached it or the new input is true and the prefix reached the preceding threshold. The extra clauses require all square indices 13r+c to be even for the chosen class if its weight is below eight. That implies size at most seven and the exhaustive check tests this property on every such team.

B chooses a class of size at most t = floor(169/k), with no marks when its size is exactly t. If no smaller class exists then at least k(t+1) − 169 classes have size t, more than the five marks at both k = 21 and k = 22. An unmarked one exists. Six vacant rows or six vacant columns force size at most seven. For every such team the checker verifies that vacant rows have uniform parity, as do vacant columns. B forbids each mixed-parity six-tuple of vacancies. Both reductions only rename teams or add tested consequences. The direct checks therefore apply to arbitrary partitions.

The SAT controls change variable signs reversibly, without pinning assignments. Undoing the signs must satisfy every original clause. Both decoded grids are tested for independence and domination. Each negative certificate is checked against its own regenerated, hash-identified formula. The two short certificates rely on the verified small-team properties above. The counting proof stands independently of either SAT calculation.
