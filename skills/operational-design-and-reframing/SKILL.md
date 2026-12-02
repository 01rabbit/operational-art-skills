---
name: operational-design-and-reframing
description: Use when a security or business situation needs to be understood before it can be planned, such as reviewing a defensive posture after a major incident, rethinking a SOC's role, or responding to a shift in the threat or the market, using joint operational design, the Army design methodology, planning pitfalls, assessment measures, and reframing indicators from current US joint and Army doctrine.
---

# Operational design and reframing

Army doctrine separates two kinds of planning. Conceptual planning works out the environment, the problem, and the broad approach; detailed planning turns that approach into a complete plan (ADP 5-0, 2-85–2-86). The Army design methodology (ADM) is the tool for the first: a methodology for applying critical and creative thinking to understand, visualize, and describe problems and approaches to solving them (ADP 5-0, 2-89). Doctrine says there is no single prescribed set of steps, and that the activities are iterative (ADP 5-0, 2-89).

Joint doctrine describes the same work as operational design, "the analytical framework that underpins planning" (JP 5-0, IV-1). Its general methodology has nine steps: understand the strategic direction and guidance, the strategic environment, and the operational environment; define the problem; identify the assumptions needed to continue planning; develop options (the operational approach); identify decisions and decision points; refine the approach; and develop planning and assessment guidance (JP 5-0, IV-2–IV-3). Earlier work is revisited as later decisions change it (JP 5-0, IV-3).

This skill follows the ADM activities in FM 5-0 and adds what doctrine says about planning pitfalls, assessment, and reframing. Doctrine is stated as doctrine; carrying it over to security and business is marked "Application (by analogy)".

The wicked-problem-design skill in military-sciences-skills covers the academic history and the critique of military design (Chs. 47–50). Use that skill when the problem resists any definition. Use this one when you need a working operational approach that detailed planning can build on.

## When to use it

- After a major incident, when the old defensive approach clearly did not work but the new one is not yet clear
- When the request ("buy an EDR", "add a SOC tier") might be a symptom of a different problem
- When a security program's results stopped matching its plan
- When a business faces a market change and the existing plan rests on assumptions that may no longer hold

Doctrine advises ADM when problems are hard to identify, the end state is unclear, or a course of action is not self-evident (ADP 5-0, 2-90).

## 1. Frame the environment

An operational environment is a cognitive tool, not limited to the physical boundaries of an assigned area (FM 5-0, 4-39). Framing it answers questions such as what is going on, why the situation developed, who the relevant actors are, what their strengths, weaknesses, and relationships are, what causes tension among them, why the situation is undesirable, and what future conditions need to exist for success (FM 5-0, 4-39). The product describes both the current state and the desired state (FM 5-0, 4-40). The activities include understanding higher guidance, projecting how the environment may trend, and discerning the desired future states of other actors (FM 5-0, 4-40).

Joint doctrine adds that guidance from above is often vague, incomplete, outdated, or conflicting; planners condense it into a concise statement, keep asking for clarification, and treat what stays unclear as risk (JP 5-0, IV-3).

Application (by analogy): For a security posture review, the relevant actors include attacker groups, but also the business units that own the systems, suppliers, regulators, insurers, and your own IT department. Write down what each one wants. The desired states of other actors explain many failures that a purely technical review misses.

## 2. Frame the problem, not the symptom

A problem exists when there is a significant difference between what is desired and the current state (FM 5-0, 4-53). The planning team frames the problem to make sure it is "solving the right problem, instead of solving the symptoms of the problem" (FM 5-0, 4-54). Doctrine defines tension as resistance or friction among and between actors (FM 5-0, 4-54). The questions include what needs to change, what needs to be preserved, and what the opportunities and threats are from the enemy's and other actors' perspectives (FM 5-0, 4-54). The result is a narrative supported by visual models (FM 5-0, 4-55).

Planning analysis needs synthesis as well: understanding the parts alone does not show how they relate (ADP 5-0, 2-16).

Application (by analogy): "Our EDR missed the attack" is a symptom. The problem might be that no one owns the alerts at night, that a supplier's remote access bypassed every control, or that the business would not accept downtime for patching. Ask what must be preserved as well as what must change; a security plan that breaks a key business process will be worked around.

## 3. Write an operational approach, not a course of action

An operational approach is a description of the broad actions the force must take to transform current conditions into those desired at end state (FM 5-0, 4-64). It accounts for higher direction, describes resources in general terms, and accounts for risk (FM 5-0, 4-65). It is "not a course of action"; it gives focus and boundaries for later course of action development (FM 5-0, 4-66). Planners build it with the elements of operational art: centers of gravity, decisive points, direct or indirect approach, objectives with lines of operations and effort, and refinement (FM 5-0, 4-68). (See the campaign-design skill for those elements.)

The questions to answer are how to go from existing conditions to the end state, what obstacles or tensions lie between them, what broad actions help, what resources are needed, and what the risks are (FM 5-0, 4-67).

Application (by analogy): An operational approach for ransomware readiness might read: "Make recovery independent of the production identity system first, then reduce the number of paths to domain administrator, then build detection around those paths." That sentence is the approach; product selection and schedules come later in detailed planning.

## 4. Avoid the four planning pitfalls

Doctrine lists four common pitfalls, all coming from a failure to appreciate uncertainty (ADP 5-0, 2-139):

- Attempting to forecast and dictate events too far into the future (ADP 5-0, 2-140)
- Trying to plan in too much detail; "the less certain the situation, the fewer details a plan should include" (ADP 5-0, 2-141)
- Using the plan as a script for execution (ADP 5-0, 2-142)
- Institutionalizing rigid planning methods (ADP 5-0, 2-143)

Doctrine also describes the trap behind the second pitfall: uncertainty creates anxiety, anxiety leads to more detailed planning, and the resulting plan does not survive friction (ADP 5-0, 2-141). The measure of a good plan is "not whether execution transpires as planned, but whether the plan facilitates effective action in the face of unforeseen events" (ADP 5-0, 2-6). Musashi said something similar about sword guards: a guard exists and yet does not, because the sword is held according to the opponent and the place (Go Rin no Sho, Water: 有構無構の事).

Application (by analogy): An incident response plan that specifies every step for every scenario will be abandoned in the first hour of a real incident. Keep the plan to what two or more teams need to coordinate, and leave the rest to the people executing it (ADP 5-0, 2-141). A three-year security roadmap with quarterly deliverables in detail is the first pitfall; replace the far quarters with decision points.

## 5. Use branches, sequels, and decision points instead of more detail

Doctrine states that the object of planning is not to eliminate uncertainty but to develop a framework for action in the midst of it (ADP 5-0, 2-34). Its tools are decision points tied to critical information requirements (ADP 5-0, 2-37), branches as contingency options inside the plan (ADP 5-0, 2-39), and sequels as the next operation based on success, stalemate, or defeat (ADP 5-0, 2-40). Waiting until an event occurs to start planning for it can cede the initiative (ADP 5-0, 2-35).

Application (by analogy): For a security program, write a few decision points in advance: "If the identity migration slips by a quarter, we move budget to compensating controls" or "If a supplier breach affects us, we switch to the isolation branch." For an incident, prepare the sequels: what happens after containment succeeds, stalls, or fails.

## 6. Measure both performance and effectiveness

Assessment answers four questions: where are we, what happened, why do we think it happened, and so what (ADP 5-0, 5-2). A measure of performance asks "Are we doing things right?" and a measure of effectiveness asks "Are we doing the right things?" (ADP 5-0, 5-15, 5-17). Indicators should be relevant, observable, responsive, and resourced (ADP 5-0, 5-14). Effective assessment depends on making the plan's logic explicit (ADP 5-0, 5-38), and doctrine warns that cause and effect is hard to establish, especially for changes in human behavior (ADP 5-0, 5-39).

Application (by analogy): "Patches applied within 30 days" is a measure of performance. "Attackers can no longer reach domain administrator from a user workstation in a red team exercise" is closer to a measure of effectiveness. Write down why you believe the first produces the second; that belief is what the assessment tests. Be careful when claiming that a security awareness program changed behavior, since that is exactly the kind of causal link doctrine warns about.

## 7. Decide in advance what would make you reframe

A reframe is a shift in understanding that leads to a new perspective on the problem or its resolution (FM 5-0, 4-95). Doctrine lists triggers: lack of progress or regression, invalid key assumptions, unanticipated success or failure, a catastrophic change, a periodic review that shows a problem, and a change in mission or end state from higher authority (FM 5-0, 4-95). Commanders develop reframing indicators in advance; some may become critical information requirements (FM 5-0, 4-98). Examples include changes in the problem statement, in the threat's composition or approach, in friendly capability, in higher policy, in international support or domestic will, and invalid key assumptions (FM 5-0, 4-98).

Musashi describes two moves for a stalled fight. When both sides lock up in the same mind, abandon that mind and win by a different advantage (Go Rin no Sho, Fire: 四手をはなす事). When the fight becomes tangled, shake off the mood and begin again as if new (Go Rin no Sho, Fire: 新たになる事).

Application (by analogy): Write reframing indicators for your security program at the start, for example: "a new initial access technique against our sector succeeds twice in a quarter", "the company acquires a business with a different IT stack", "the board changes risk appetite", "our assumption that backups are isolated proves false in a test". When one fires, schedule a design session instead of adding another control to the old plan.

## 8. Use red teams against your own thinking

JP 5-0 defines a red team as an organizational element of trained members that provides "an independent capability to fully explore alternatives in plans and operations" from the perspective of adversaries and others (JP 5-0, J-1). Red teams counter institutional and individual bias and explore unintended consequences (JP 5-0, J-1), and their most effective use in planning is normally during mission analysis (JP 5-0, J-2). In center-of-gravity analysis, joint doctrine warns against ascribing to the threat the attitudes and values of one's own side; a rational decision from the threat's perspective may look irrational from ours (JP 5-0, IV-24). Army doctrine uses red teams to help staffs avoid groupthink, mirror imaging, cultural missteps, and tunnel vision, and to challenge assumptions (ADP 5-0, 1-70). Critical thinking helps commanders counter their biases (ADP 5-0, 1-66). Musashi's instruction to "become the enemy", putting yourself in the opponent's place to think (Go Rin no Sho, Fire: 敵になると云ふ事), points the same way.

Application (by analogy): A penetration test checks systems. A red team in the doctrinal sense also checks the plan: it asks how an attacker, a regulator, or a key customer would see the operational approach. Bring it in at the start, when the problem is being framed, rather than to review a finished plan. See adversary-campaign-analysis for reading the attacker's side.

## Output

When you use this skill, return:

1. The environmental frame: current state, desired state, relevant actors and their desired states
2. The problem frame: the core problem, the tensions, what must change, what must be preserved
3. The operational approach in a few sentences, with the risks
4. Decision points, branches, and sequels
5. Measures of performance and effectiveness, with the logic that links them
6. Reframing indicators

Mark each doctrinal statement with its source, and mark each application as "Application (by analogy)".

## Related skills

- campaign-design: to turn the operational approach into a campaign
- initiative-and-tempo: for decisions during execution
- adversary-campaign-analysis: to frame the opponent's side
- wicked-problem-design (military-sciences-skills): when the problem has no settled definition

## Source

- Headquarters, Department of the Army. ADP 5-0 *The Operations Process* (31 July 2019); FM 5-0 *Planning and Orders Production* (4 November 2024). Approved for public release; distribution is unlimited.
- Joint Chiefs of Staff. JP 5-0 *Joint Planning* (1 December 2020). Cited by page.
- Sookermany, A. M. (ed.) *Handbook of Military Sciences*. Springer, 2026. https://doi.org/10.1007/978-3-030-27279-1 (CC BY 4.0). Chapters 47–50 (via wicked-problem-design).
- 宮本武蔵『五輪書』. Public domain. Checked against 国民思想叢書 必要篇 (1931), National Diet Library Digital Collections.
- The applications to cybersecurity and business are this repository's own analogies, not statements of the sources.
