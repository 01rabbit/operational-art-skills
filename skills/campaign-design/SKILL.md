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
- Checking whether a roadmap still serves the strategy it was written for, and who owns which part of it
- Preparing for a crisis, or rebuilding a team or system after a major incident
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

## 3. Run a standing campaign, with contingency plans as its branches

JP 5-0 separates campaign plans from contingency plans. Combatant command campaigns are proactive and rarely feature a single measure of military success implying victory (JP 5-0, V-3). Unlike contingency plans, they do not end when military objectives are achieved; as objectives are achieved or found infeasible, planners update the plan with new objectives and assessment measures (JP 5-0, V-4). Because no military end state is specified for these campaign plans, their objectives are "guideposts rather than goalposts" (JP 5-0, V-6), and when one is achieved another should be designated (JP 5-0, V-6). Contingency plans, by contrast, have identified military objectives and an end state, and afterwards operations transition back to campaigning under the new conditions (JP 5-0, V-4).

Contingency plans are branch plans to the campaign plan, and the campaign should deal before execution with the issues in them that can be dealt with in advance (JP 5-0, V-14). Working backward from the contingencies, a command identifies the precursor actions, activities, and authorities to put in place outside crisis conditions (JP 5-0, V-6). Campaign activities can also validate or invalidate the assumptions used in contingency planning (JP 5-0, V-3).

Application (by analogy): Treat the security program as the standing campaign and the incident response plans (ransomware, business email compromise, a compromised cloud tenant) as its branches. Section 2 applies to each branch and to each bounded phase; the program itself moves from guidepost to guidepost. For each branch, ask what must already exist on the day it is triggered: a retainer contract, legal authority to isolate systems, an offline copy of the plan. Use exercises and everyday operations to test the assumptions those plans rest on. In business, the annual plan is the campaign, and the plans for a product recall or a major outage are its branches. To turn an advisory for a recurring vulnerability class into such a branch, see references/vulnerability-class-response.md.

## 4. Use the elements of operational art as a checklist of questions

Joint doctrine calls operational design "a tool, not dogma" and says that not every element is required for every plan (JP 5-0, IV-2). Army doctrine lists ten elements: end state and conditions, center of gravity, decisive points, lines of operations and lines of effort, tempo, phasing and transitions, culmination, operational reach, basing, and risk (ADP 3-0, Table 4-1). Not all apply at every level (ADP 3-0, 4-7). The principles of joint operations are, in doctrine's own words, "not a checklist" (ADP 3-0, 4-28), and the elements should be treated the same way: as questions to ask, not boxes to fill.

| Element | Doctrine (short) | Question for a security or business campaign (by analogy) |
|---|---|---|
| Center of gravity | Source of power that provides strength, freedom of action, or will; an analytical tool; opponents often have several (ADP 3-0, 4-11) | What gives the attacker freedom of action against us (for example, valid credentials, or an unpatched edge device)? What gives us ours (for example, backups no one can reach from the production network)? |
| Decisive points | Key terrain, events, factors, or functions that give a marked advantage when acted on; may be in cyberspace (ADP 3-0, 4-13) | Which systems, events, or functions, once controlled, decide the outcome (the identity provider, the backup vault, the moment of first privileged access)? |
| Lines of operations and lines of effort | Link objectives to the end state physically or by purpose; lines of effort matter when position relative to the enemy has less relevance (ADP 3-0, 4-15) | Most security programs are lines of effort: identity, recovery, detection, people. Draw how each one leads to an end-state condition. |
| Tempo | Relative speed and rhythm of operations over time with respect to the enemy (ADP 3-0, 4-17) | Is our rate of change faster than the attacker's rate of adaptation in the areas that matter? |
| Phasing and transitions | A change of phase usually involves a change of mission, task organization, or rules of engagement; transitions normally occur with an abrupt change in the environment, the threat, or friendly forces (ADP 3-0, 4-18–4-19). Transitions are difficult and may create unexpected opportunities for either side (ADP 3-90, 1-31) | What changes between phases: the team, the budget, the approval rules? What abrupt change would force a transition early? Who manages the handover? |
| Culmination | Point at which a force can no longer continue its form of operations (ADP 3-0, 4-20) | When will the team run out of capacity: during a long incident, in an audit season, after a reorganization? |
| Operational reach | Distance and duration across which a force can employ capabilities; "a tether" (ADP 3-0, 4-21) | How far can we really reach: subsidiaries, overseas sites, suppliers, cloud tenants we do not run? |
| Basing | Where operations are projected or supported from (ADP 3-0, 4-23) | Where do our tools, people, and data live, and can that base be cut off? |
| Risk | Probability and severity of loss; risk accepted at one echelon may impose additional risk at other echelons (ADP 3-0, 4-24) | Which risks did we accept, who accepted them, and which other teams inherit them? |

## 5. Read the center of gravity and the decisive points from both sides

Doctrine warns that most enemy forces are adaptive, complex systems with several centers of gravity, and that destroying one is unlikely to settle the matter (ADP 3-0, 4-11). Decisive points help commanders pick objectives that lead to the end state (ADP 3-0, 4-13). Against a peer, doctrine looks for parts of the enemy that can be defeated in detail, because the whole cannot be attacked at once (ADP 3-0, 4-35).

JP 5-0 gives a way to break a center of gravity down into three parts. Critical capabilities are the primary abilities essential to the mission; critical requirements are the conditions, resources, and means a capability needs; critical vulnerabilities are the aspects of those requirements that are vulnerable to attack (JP 5-0, IV-25). Planners weigh how critical a vulnerability is against its accessibility, redundancy, resiliency, and impact on other military and national objectives (JP 5-0, IV-25). They also test the result: defeating a valid center of gravity should cause the opponent to change its course of action or prevent it from achieving its strategic objectives, and if analysis or wargaming shows neither, the center of gravity was misidentified and the analysis must be reexamined (JP 5-0, IV-25). Centers of gravity and critical vulnerabilities may change during a campaign, so the conclusions need continuous evaluation (JP 5-0, IV-26). Striking a center of gravity is not automatically the answer; it can cause escalation or fracture a system in ways the plan did not foresee (JP 5-0, IV-26). Because centers of gravity are usually well protected, commanders usually choose an indirect approach that works through critical vulnerabilities (JP 5-0, IV-33).

Application (by analogy): For an attacker group, list what it cannot operate without: initial access brokers, a specific remote management tool, a payment channel, a hosting provider. Then break it down. A ransomware group's critical capability might be "encrypt and extort at scale"; its critical requirements, domain-wide privileges, an exfiltration channel, and affiliates who trust the payout; its critical vulnerabilities, reuse of the same tooling across victims and dependence on a few services. Re-run the analysis when the group changes its model. For your own organization, list the few systems whose loss ends your ability to respond: the identity provider, the backup system, out-of-band communications. Protect your own decisive points before you spend on anything else, and in CTI, look for the attacker's points that your partners or law enforcement could act on. Action outside your own networks belongs to authorized government bodies, not to private defenders.

## 6. Map ownership and scope with the operational framework

The operational framework is a cognitive tool for visualizing and describing the application of combat power in time, space, purpose, and resources (ADP 3-0, 3-24). Subordinate echelons nest their framework with the higher one and do not diverge from it (ADP 3-0, 3-25). Its common models are assigned areas, deep, close, and rear operations, and main effort, supporting effort, and reserve (ADP 3-0, 3-25). A higher headquarters remains responsible for any area not assigned to a subordinate (ADP 3-0, 3-26), and an assigned area too large for a unit to control increases risk and allows enemy sanctuaries (FM 3-0, 3-137). Deep, close, and rear are distinguished by purpose in time and space, not necessarily by physical location (ADP 3-0, 3-32). Enemy deep operations often target rear operations because they are both vulnerable and essential (FM 3-0, 3-166). Contiguous boundaries do not imply mutual support; it must be part of the commanders' dialogue so that risk is assumed deliberately and at the right echelon (FM 3-0, 3-144).

Application (by analogy): Draw the program as a map of who owns what. Every asset, tenant, and process without a named owner stays with the CISO, or with the executive who owns the program. List the suppliers, managed service providers, and partners whose action or inaction can affect you, and treat the identity, logging, backup, and communication systems behind your response as rear operations that an attacker will aim at. Name one main effort per phase and say when it will shift. In business, an unassigned customer segment belongs to the head of sales until someone is given it. The full set, with doctrine and applications, is in references/operational-framework.md.

## 7. Scale does not decide whether operational art applies

Operational art was born in large armies. The Handbook shows that small militaries in Australia, Canada, and the Nordic and Baltic states adopted it anyway, through a "functional approach" that separates the concept from the scale it was designed for (Ch. 10). The Australian definition ends with the words "regardless of scale" (Ch. 10). Army doctrine says operational art is not limited to a specific echelon or role; it is primarily the focus of corps and higher echelons, but units at all echelons contribute to it by arranging tactical actions in time, space, and purpose to pursue strategic objectives (ADP 3-0, 4-26). Musashi made a related point about scale. Introducing the Fire scroll in the Earth scroll, he writes that the way of battle is the same whether it is one person against one person or ten thousand against ten thousand (Go Rin no Sho, Earth: 第三火の卷).

Application (by analogy): A five-person security team runs a campaign too. Its manager usually does most of the design, but every member contributes when they arrange their own work to serve the strategic aim. What makes it operational art is that the team links that aim to its daily actions on purpose, not the size of the team.

## 8. Keep strategy and action connected

Høiback lists reasons why converting military success into strategic gain stays hard (Ch. 3). Two matter most here. First, operational art tends to serve the nature of war, which is to defeat the opponent, instead of its purpose, which is the end state; he calls this the tail wagging the dog. Second, an operational level of command with strong headquarters can push tactics and strategy apart instead of pulling them together (Ch. 3). He suggests it may be better to speak of an operational dimension than an operational level (Ch. 3).

Doctrine makes the same point from the other side: tactical success wins battles but is not enough to win wars (ADP 3-0, 1-90), and only successes that achieve the end state count (ADP 5-0, 4-16). JP 5-0 names the failure mode: if operational objectives are not linked to strategic objectives, the nesting breaks and tactical considerations can begin to drive the overall strategy at cross-purposes (JP 5-0, III-64).

Application (by analogy): A security team can win every individual incident and still fail the business. A sales team can beat every competitor in every deal and still miss the market. At each phase review, ask: if we keep winning like this, does the end state come closer? If the answer is unclear, the campaign has drifted into serving itself, and the team's own metrics have started to set the strategy.

## 9. Plan for consolidating gains from the start

Consolidating gains means activities that make temporary success enduring and set the conditions for a sustainable environment, allowing a transition of control to other legitimate authorities (ADP 3-0, 1-28). When commanders consolidate gains throughout an operation, they may accept the risk of slower tempo in the near term to prevent the enemy from protracting the conflict with bypassed or irregular forces; in some circumstances they may instead defer consolidation to a later phase because they first need a higher tempo (ADP 3-0, 1-29). Doctrine says consolidation should be pursued continuously (ADP 3-0, 1-90).

Musashi warns about the same thing in the Fire scroll: see whether the opponent has collapsed from the bottom, because a lingering mind leaves the opponent able to recover (Go Rin no Sho, Fire: 底をぬく事).

Application (by analogy): After an incident is contained, the campaign is not over. Plan the work that makes the gain stick: rotating credentials, removing the access path, changing the process that let it happen, and checking that the attacker has no remaining foothold. If you decide to postpone some of this to keep recovery fast, record it as an accepted risk with an owner. Then hand the restored systems back to their business owners with clear conditions. In business, after winning a customer, plan the onboarding that keeps them.

## 10. Plan ahead for culmination, reach, and reconstitution

Operational reach is limited by intelligence, protection, sustainment, endurance, and relative combat power, and its limit is the culminating point (ADP 3-0, 4-21). Commanders anticipate culmination and plan operational pauses if necessary (ADP 3-0, 4-21). Doctrine also notes that how well forces enter a conflict depends on decisions made during competition (ADP 3-0, 1-37). Setting the theater never ends, but its importance is greatest during competition, because that is when friendly forces have the initiative and the most available time (ADP 3-0, 1-62).

JP 5-0 adds that phases should, as a general rule, be conceived in terms of conditions rather than time, while resources often arrive on a timetable; planners must reconcile the two (JP 5-0, IV-37). Operational pauses risk forfeiting the initiative, so they should be few; taking a pause before it is strictly necessary gives flexibility in its timing (JP 5-0, IV-39). And unlike forces or space, time cannot be recovered once it has passed (JP 5-0, IV-19).

Commanders plan reconstitution to restore attrited units' effectiveness as quickly as possible, to maintain tempo and avoid culmination (ADP 3-0, 2-37). It has two elements: reorganization, the expedient cross-leveling of internal resources in place, and regeneration, the intentional and resource-intensive restoration of a unit's power (ADP 3-0, 2-38). See references/crisis-and-reconstitution.md.

Application (by analogy): Plan where the team will run out of people, money, or attention, and plan the pause before you hit it. End phases when their conditions are met, not on a calendar date, and reconcile that openly with the budget cycle. Do the preparation that is only possible before an incident: contracts with incident response firms, legal agreements with suppliers, offline copies of runbooks, and exercises. During an incident there is no time left for these. After a long incident, decide whether the team only needs to reshuffle duties for a few weeks or needs real rebuilding: hiring, retraining, and replacing tools.

## 11. Enter a crisis with graduated options

FM 3-0 says a crisis generally ends in one of two ways: deterrence holds and de-escalation follows, or armed conflict begins (FM 3-0, 5-3). Forces prepare for either transition but avoid signaling that conflict is inevitable, to avoid inadvertent escalation (FM 3-0, 5-3). Flexible deterrent options are preplanned, deterrence-oriented actions tailored to resolve an issue early, and they must be tailored in timing so they are not read as preparation for a preemptive attack (FM 3-0, 5-17). They allow measured increases in pressure and help decision makers understand the adversary's capabilities and intentions (FM 3-0, 5-18). Leaders also weigh the second- and third-order effects of surging forces to one crisis, which can open opportunities elsewhere (FM 3-0, 5-19).

Application (by analogy): A credible warning that your sector is being targeted, or a supplier's product under active exploitation, is a crisis before it is an incident. Prepare graduated defensive steps in advance (tighter monitoring, restricted external access, a standby call to the retainer firm, a briefing to the board), and do not pull every analyst onto one alarm. In business, a competitor's price cut calls for measured responses rather than signals that a price war is unavoidable. Details and limits are in references/crisis-and-reconstitution.md.

## Output

When you use this skill, return:

1. The end state written as conditions, with assumptions marked; for a standing program, the current guideposts
2. A sequence of operations (phases) with the objective of each, and the contingency plans that branch from the campaign
3. Answers to the element questions in section 4 that matter for this case
4. Your own decisive points and the opponent's (or the competitor's)
5. The ownership map: unassigned areas, area of interest, rear systems to protect, and the main effort per phase
6. Where culmination is likely, the planned pause, and how the team will be reconstituted
7. How gains will be consolidated after each phase, and who receives control
8. The graduated options prepared for a crisis
9. A short note on how each phase connects to the end state
10. A final check: the plan reaches the end state at acceptable risk and does not foreclose future options (JP 5-0, IV-45)

Mark each doctrinal statement with its source, and mark each application to security or business as "Application (by analogy)".

## Related skills

- operational-design-and-reframing: when the problem itself is not yet clear
- planning-and-decision: for assumptions, courses of action, risk decisions, decision support, running estimates, and assessment plans inside each phase
- initiative-and-tempo: when deciding how fast to move inside a phase
- defense-in-depth: for the defensive operations within a campaign
- adversary-campaign-analysis: to read the opponent's campaign
- mission-command: to delegate execution of the campaign

## Source

- Headquarters, Department of the Army. ADP 2-0 *Intelligence* (1 October 2026); ADP 3-0 *Operations* (21 March 2025); ADP 3-37 *Protection* (6 April 2026); FM 3-0 *Operations* (21 March 2025); ADP 3-90 *Offense and Defense* (31 July 2019); ADP 5-0 *The Operations Process* (31 July 2019); FM 3-12 *Cyberspace and Electromagnetic Warfare Operations* (17 September 2025); FM 5-0 *Planning and Orders Production* (4 November 2024, including Change 1 of 8 August 2025). ADP 2-0, ADP 3-37, FM 3-12, and FM 5-0 are cited in references/vulnerability-class-response.md. Approved for public release; distribution is unlimited.
- Joint Chiefs of Staff. JP 5-0 *Joint Planning* (1 December 2020). Cited by page.
- Sookermany, A. M. (ed.) *Handbook of Military Sciences*. Springer, 2026. https://doi.org/10.1007/978-3-030-27279-1 (CC BY 4.0). Chapters 3, 6, and 10.
- Sun Tzu, *The Art of War*, translated by Lionel Giles (1910). Public domain.
- 宮本武蔵『五輪書』. Public domain. Checked against 国民思想叢書 必要篇 (1931), National Diet Library Digital Collections.
- The applications to cybersecurity and business are this repository's own analogies, not statements of the sources.
