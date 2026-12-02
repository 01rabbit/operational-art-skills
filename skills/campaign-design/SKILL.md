---
name: campaign-design
description: Use when turning a security strategy or business goal into a sequence of operations over months or years, such as a multi-year security program, a detection engineering roadmap, a ransomware readiness campaign, or a market entry plan, using the operational art of current US joint and Army doctrine, the Handbook of Military Sciences, Sun Tzu, and Go Rin no Sho.
---

# Campaign design with operational art

Operational art connects what an organization wants to achieve with the individual actions it can actually take. Army doctrine uses the joint definition: the cognitive approach by which commanders and staffs develop strategies, campaigns, and operations by integrating ends, ways, and means (ADP 3-0, 4-6). It gives the concept two jobs: keep military actions aligned with strategy, and make sure tactical actions happen under the most favorable conditions available (ADP 3-0, 4-6).

This skill applies that idea to security programs and business campaigns. Doctrine is stated as doctrine. Wherever it is carried over to cyber defense or business, the text says "Application (by analogy)".

## When to use it

- Planning a security program that runs over several quarters or years, and deciding what to do first and what to leave for later
- Building a campaign against a specific threat, such as ransomware or business email compromise, rather than a list of controls
- Checking whether a roadmap still serves the strategy it was written for
- Planning a business campaign such as entering a market, launching a product, or responding to a competitor

For a problem whose definition is itself unsettled, start with operational-design-and-reframing or the wicked-problem-design skill from military-sciences-skills, and come back here once an operational approach exists.

## 1. Accept that you will not win in one move

Doctrine assumes that the joint force "normally will not achieve victory in a single decisive effort" and must conduct successive operations, arranged in time and space (ADP 3-0, 4-5). A campaign is a series of related operations aimed at strategic and operational objectives within a given time and space (ADP 3-0, 4-3). Against capable opponents, doctrine expects to build and expand relative advantages over time (ADP 3-0, 1-85).

Sun Tzu adds the cost side. He warns that a protracted campaign drains the state, and that no country has benefited from prolonged warfare (Sunzi II.2–6). The two views are compatible: plan for several operations, but do not let the campaign drag on without progress.

Application (by analogy): A security program is rarely won by a single purchase. Write it as a sequence of operations, each with its own objective, and set a review point where you ask whether the campaign is still moving or has become an open-ended commitment.

## 2. Write the end state as conditions

The end state is the set of required conditions that defines achievement of the commander's objectives (ADP 3-0, 4-8). Doctrine asks commanders to describe it explicitly for every operation, because otherwise "missions lack purpose, and operations lose focus" (ADP 3-0, 4-9). It also allows that the end state may change during an operation and should be reassessed (ADP 3-0, 4-10).

Joint doctrine admits that strategic guidance can be vague, incomplete, outdated, or conflicting, and says that where it cannot be clarified, planners treat those areas as risk (JP 5-0, IV-3). It also notes that planning informs policy, not only the other way round (JP 5-0, IV-4).

The Handbook adds a warning. Høiback points out that military planners do not always receive the what and the why from the political level, which makes the how hard to find, and that some problems are wicked (Ch. 3). Waiting for a perfect end state from leadership is wishful thinking.

Application (by analogy): Do not write "improve security". Write conditions, for example "we can restore core business systems within 72 hours without paying a ransom" or "no account with access to customer data authenticates with a password alone". If leadership cannot state the end state, write your best version, show it to them, and record which conditions are assumptions.

## 3. Use the elements of operational art as a checklist of questions

Joint doctrine calls operational design "a tool, not dogma" and says that not every element is required for every plan (JP 5-0, IV-2). Army doctrine lists ten elements: end state and conditions, center of gravity, decisive points, lines of operations and lines of effort, tempo, phasing and transitions, culmination, operational reach, basing, and risk (ADP 3-0, Table 4-1). Not all apply at every level (ADP 3-0, 4-7). The principles of joint operations are, in doctrine's own words, "not a checklist" (ADP 3-0, 4-28), and the elements should be treated the same way: as questions to ask, not boxes to fill.

| Element | Doctrine (short) | Question for a security or business campaign (by analogy) |
|---|---|---|
| Center of gravity | Source of power that provides strength, freedom of action, or will; an analytical tool; opponents often have several (ADP 3-0, 4-11) | What gives the attacker freedom of action against us (for example, valid credentials, or an unpatched edge device)? What gives us ours (for example, backups no one can reach from the production network)? |
| Decisive points | Key terrain, events, factors, or functions that give a marked advantage when acted on; may be in cyberspace (ADP 3-0, 4-13) | Which systems, events, or functions, once controlled, decide the outcome (the identity provider, the backup vault, the moment of first privileged access)? |
| Lines of operations and lines of effort | Link objectives to the end state physically or by purpose; lines of effort matter when position relative to the enemy has less relevance (ADP 3-0, 4-15) | Most security programs are lines of effort: identity, recovery, detection, people. Draw how each one leads to an end-state condition. |
| Tempo | Relative speed and rhythm of operations over time with respect to the enemy (ADP 3-0, 4-17) | Is our rate of change faster than the attacker's rate of adaptation in the areas that matter? |
| Phasing and transitions | A phase usually changes mission, task organization, or rules; transitions are hard (ADP 3-0, 4-18–4-19) | What changes between phases: the team, the budget, the approval rules? Who manages the handover? |
| Culmination | Point at which a force can no longer continue its form of operations (ADP 3-0, 4-20) | When will the team run out of capacity: during a long incident, in an audit season, after a reorganization? |
| Operational reach | Distance and duration across which a force can employ capabilities; "a tether" (ADP 3-0, 4-21) | How far can we really reach: subsidiaries, overseas sites, suppliers, cloud tenants we do not run? |
| Basing | Where operations are projected or supported from (ADP 3-0, 4-23) | Where do our tools, people, and data live, and can that base be cut off? |
| Risk | Probability and severity of loss; accepted risk at one echelon imposes risk at others (ADP 3-0, 4-24) | Which risks did we accept, who accepted them, and which other teams inherit them? |

## 4. Read the center of gravity and the decisive points from both sides

Doctrine warns that most enemy forces are adaptive, complex systems with several centers of gravity, and that destroying one is unlikely to settle the matter (ADP 3-0, 4-11). Decisive points help commanders pick objectives that lead to the end state (ADP 3-0, 4-13). Against a peer, doctrine looks for parts of the enemy that can be defeated in detail, because the whole cannot be attacked at once (ADP 3-0, 4-35).

JP 5-0 gives a way to break a center of gravity down into three parts. Critical capabilities are the primary abilities essential to the mission; critical requirements are the conditions, resources, and means a capability needs; critical vulnerabilities are the aspects of those requirements that are vulnerable to attack (JP 5-0, IV-25). Planners weigh how critical a vulnerability is against its accessibility, redundancy, and resiliency (JP 5-0, IV-25). They also test the result: if defeating the supposed center of gravity would not change the enemy's course of action, it was misidentified (JP 5-0, IV-25). Striking a center of gravity is not automatically the answer; it can cause escalation or fracture a system in ways the plan did not foresee (JP 5-0, IV-26). Because centers of gravity are usually well protected, commanders usually choose an indirect approach that works through critical vulnerabilities (JP 5-0, IV-33).

Application (by analogy): For an attacker group, list what it cannot operate without: initial access brokers, a specific remote management tool, a payment channel, a hosting provider. Then break it down. A ransomware group's critical capability might be "encrypt and extort at scale"; its critical requirements, domain-wide privileges, an exfiltration channel, and affiliates who trust the payout; its critical vulnerabilities, reuse of the same tooling across victims and dependence on a few services. For your own organization, list the few systems whose loss ends your ability to respond: the identity provider, the backup system, out-of-band communications. Protect your own decisive points before you spend on anything else, and in CTI, look for the attacker's points that your partners or law enforcement could act on.

## 5. Scale does not decide whether operational art applies

Operational art was born in large armies. The Handbook shows that small militaries in Australia, Canada, and the Nordic and Baltic states adopted it anyway, through a "functional approach" that separates the concept from the scale it was designed for (Ch. 10). The Australian definition ends with the words "regardless of scale" (Ch. 10). Army doctrine likewise says operational art is not limited to a specific echelon (ADP 3-0, 4-26). Musashi made a related point about scale. Introducing the Fire scroll in the Earth scroll, he writes that the way of battle is the same whether it is one person against one person or ten thousand against ten thousand (Go Rin no Sho, Earth: 第三火の卷).

Application (by analogy): A five-person security team runs a campaign too. What makes it operational art is that the team links a strategic aim to its daily actions on purpose, not the size of the team.

## 6. Keep strategy and action connected

Høiback lists reasons why converting military success into strategic gain stays hard (Ch. 3). Two matter most here. First, operational art tends to serve the nature of war, which is to defeat the opponent, instead of its purpose, which is the end state; he calls this the tail wagging the dog. Second, an operational level of command with strong headquarters can push tactics and strategy apart instead of pulling them together (Ch. 3). He suggests it may be better to speak of an operational dimension than an operational level (Ch. 3).

Doctrine makes the same point from the other side: tactical success wins battles but is not enough to win wars (ADP 3-0, 1-90), and only successes that achieve the end state count (ADP 5-0, 4-16).

Application (by analogy): A security team can win every individual incident and still fail the business. A sales team can beat every competitor in every deal and still miss the market. At each phase review, ask: if we keep winning like this, does the end state come closer? If the answer is unclear, the campaign has drifted into serving itself.

## 7. Plan for consolidating gains from the start

Consolidating gains means activities that make temporary success enduring (ADP 3-0, 1-28). Doctrine accepts a slower tempo in the short term to keep an opponent from protracting the conflict with bypassed forces (ADP 3-0, 1-29), and says consolidation should be pursued continuously (ADP 3-0, 1-90).

Musashi warns about the same thing in the Fire scroll: see whether the opponent has collapsed from the bottom, because a lingering mind leaves the opponent able to recover (Go Rin no Sho, Fire: 底をぬく事).

Application (by analogy): After an incident is contained, the campaign is not over. Plan the work that makes the gain stick: rotating credentials, removing the access path, changing the process that let it happen, and checking that the attacker has no remaining foothold. In business, after winning a customer, plan the onboarding that keeps them.

## 8. Plan ahead for culmination and reach

Operational reach is limited by intelligence, protection, sustainment, endurance, and relative combat power, and its limit is the culminating point (ADP 3-0, 4-21). Commanders anticipate culmination and plan operational pauses if necessary (ADP 3-0, 4-21). Doctrine also notes that how well forces enter a conflict depends on decisions made during competition (ADP 3-0, 1-37), and that setting the theater matters most in peacetime, when friendly forces have the most time (ADP 3-0, 1-62).

JP 5-0 adds that phases should, as a rule, be defined by conditions rather than by dates (JP 5-0, IV-37). Operational pauses risk forfeiting the initiative, so they should be few; taking a pause before it is strictly necessary gives flexibility in its timing (JP 5-0, IV-39). And unlike forces or space, time cannot be recovered once it has passed (JP 5-0, IV-19).

Application (by analogy): Plan where the team will run out of people, money, or attention, and plan the pause before you hit it. End phases when their conditions are met, not on a calendar date, and reconcile that with budget cycles explicitly. Do the preparation that only peacetime allows: contracts with incident response firms, legal agreements with suppliers, offline copies of runbooks, and exercises. During an incident there is no time left for these.

## Output

When you use this skill, return:

1. The end state written as conditions, with assumptions marked
2. A sequence of operations (phases) with the objective of each
3. Answers to the element questions in section 3 that matter for this case
4. Your own decisive points and the opponent's (or the competitor's)
5. Where culmination is likely and the planned pause
6. How gains will be consolidated after each phase
7. A short note on how each phase connects to the end state
8. A final check: the plan reaches the end state at acceptable risk and does not foreclose future options (JP 5-0, IV-45)

Mark each doctrinal statement with its source, and mark each application to security or business as "Application (by analogy)".

## Related skills

- operational-design-and-reframing: when the problem itself is not yet clear
- initiative-and-tempo: when deciding how fast to move inside a phase
- defense-in-depth: for the defensive operations within a campaign
- adversary-campaign-analysis: to read the opponent's campaign
- mission-command: to delegate execution of the campaign

## Source

- Headquarters, Department of the Army. ADP 3-0 *Operations* (21 March 2025); ADP 5-0 *The Operations Process* (31 July 2019). Approved for public release; distribution is unlimited.
- Joint Chiefs of Staff. JP 5-0 *Joint Planning* (1 December 2020). Cited by page.
- Sookermany, A. M. (ed.) *Handbook of Military Sciences*. Springer, 2026. https://doi.org/10.1007/978-3-030-27279-1 (CC BY 4.0). Chapters 3 and 10.
- Sun Tzu, *The Art of War*, translated by Lionel Giles (1910). Public domain.
- 宮本武蔵『五輪書』. Public domain. Checked against 国民思想叢書 必要篇 (1931), National Diet Library Digital Collections.
- The applications to cybersecurity and business are this repository's own analogies, not statements of the sources.
