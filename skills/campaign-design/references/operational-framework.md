# The operational framework as a map of ownership and scope

This file expands section 6 of SKILL.md. Doctrine is stated as doctrine; applications are marked "Application (by analogy)".

## What the framework is for

The operational framework is a cognitive tool that helps commanders and staffs visualize and describe the application of combat power in time, space, purpose, and resources in the concept of operations (ADP 3-0, 3-24). Each subordinate echelon nests its framework with that of its higher headquarters; commanders may build new models to fit the circumstances, but they do not diverge from the higher one (ADP 3-0, 3-25). The commonly used models are assigned areas; deep, close, and rear operations; and main effort, supporting effort, and reserve (ADP 3-0, 3-25).

Application (by analogy): Use the framework to check that a security program, and each team's plan inside it, describes the same map. A team may add its own view, but it should not invent a split of responsibilities that contradicts the program's.

## Assigned areas and the areas around them

| Idea | Doctrine | Application (by analogy) |
|---|---|---|
| Unassigned areas | A higher headquarters remains responsible for any area not assigned to a subordinate unit (ADP 3-0, 3-26). Commanders retain responsibility for any area they have not assigned, and corps and division commanders typically have such areas (FM 3-0, 3-137). | An asset, cloud account, or business process that no team has been given still belongs to whoever owns the program. Keep a list of these and shrink it on purpose. |
| Size of an assigned area | An area too large for a unit to control effectively, or beyond its area of influence, increases risk, allows enemy sanctuaries, and limits joint flexibility; an area too small constrains maneuver (FM 3-0, 3-137). | A two-person team "responsible" for every subsidiary's endpoints leaves gaps that an attacker can live in. Give a team only what it can watch and act on. |
| Area of influence | The area in which a commander can directly influence events with the maneuver, fire support, and information normally under their command or control (ADP 3-0, 3-30). | What your team can change itself: systems you administer, contracts you hold, policies you set. |
| Area of interest | The area of concern to the commander, including the area of influence, adjacent areas, and areas from which enemy forces could jeopardize the mission (ADP 3-0, 3-31). It also includes adjacent and other friendly forces whose actions or inactions could affect operations (FM 3-0, 3-149), and commanders update it as the situation develops, including the effects of enemy influence and disinformation (FM 3-0, 3-150). | Suppliers, managed service providers, cloud providers, and partners whose failure or inaction would hurt you sit in the area of interest even though you do not control them. So does disinformation about your company. Watch them and plan for their failure; do not assume you can act on their systems. |

## Deep, close, and rear by purpose

Commanders organize operations in time, space, and purpose by synchronizing deep, close, and rear operations, and the focus in time, space, and purpose, not necessarily physical location, decides which is which (ADP 3-0, 3-32). Deep operations shape future close operations and protect rear operations, and because resources for them are scarce they focus on the most dangerous enemy capabilities and vulnerabilities (ADP 3-0, 3-34). Rear operations facilitate movement, extend operational reach, maintain tempo, and include continuity of sustainment and command and control (ADP 3-0, 3-36).

Deep and rear operations set conditions for close operations, and their success is measured by their positive impact on the effectiveness and cost of close operations (FM 3-0, 3-161). Commanders establish rear operations before they can conduct deep and close operations (FM 3-0, 3-163). Enemy deep operations often target friendly rear operations because they are often both vulnerable and essential; commanders commit power to protect them while balancing that against close and deep needs, and they keep reevaluating the threat to them (FM 3-0, 3-166).

Application (by analogy):

- Close: the incident being handled now, or the deals being closed this quarter.
- Deep: work that shapes the next fight, such as threat intelligence, attack surface reduction, sharing indicators with an ISAC, and reports to providers or law enforcement. Judge it by how much it makes the next incident cheaper and shorter. Any action against systems outside your own networks belongs to authorized government bodies, not to private defenders.
- Rear: identity, logging, backups, the security tools themselves, and the out-of-band communications the response depends on. Set these up first. Attackers aim at them because they are both weak and essential, so plan their protection explicitly instead of assuming it. In business, the rear is payroll, finance, the supply chain, and the systems that keep sales running.

## Main effort, supporting effort, and reserve

Units at each echelon designate main efforts, supporting efforts, and reserves (ADP 3-0, 3-37). The main effort is the subordinate unit whose mission at a given time is most critical to overall success; it receives priority of support, and commanders typically shift it one or more times during execution (ADP 3-0, 3-38). Supporting efforts get the minimum assets necessary, and the commander accepts risk to weight the main effort (ADP 3-0, 3-39). The size of the reserve depends on the level of uncertainty, and a commander who commits the reserve forms a new one (ADP 3-0, 3-40).

Application (by analogy): In each phase of a security program, name one main effort (for example, recovery capability in the first phase, identity hardening in the second) and say what event will shift it. State openly which lines of effort are getting the minimum and what risk that creates. Keep some analysts or retainer hours uncommitted in proportion to how uncertain the threat picture is, and when you use them, rebuild that buffer.

## Mutual support must be agreed, not assumed

Mutual support is a planning consideration related to force disposition, not a command relationship (ADP 3-0, 2-32). Units within supporting distance that cannot communicate are not within supporting distance, whatever their proximity; with a common operational picture, the ability to coordinate matters more than proximity (ADP 3-0, 2-35). Contiguous boundaries do not imply that units can support each other; mutual support between adjacent units must be part of the commanders' dialogue so that risk is assumed deliberately and at the right echelon (FM 3-0, 3-144).

Application (by analogy): The network team, the cloud team, and the SOC sitting next to each other on an org chart does not mean they will help each other at 3 a.m. Agree in advance who supports whom, through which channel, and how fast. A shared view of the situation matters more than sitting in the same building. Between companies, the same applies to a managed service provider or a group company's security team.
