---
name: operational-design-and-reframing
description: Use when a security or business situation needs to be understood before it can be planned, such as reviewing a defensive posture after a major incident, rethinking a SOC's role, or responding to a shift in the threat or the market. Covers choosing between Army problem solving and full design, framing the environment and the problem, writing an operational approach, handing it over to detailed planning, planning pitfalls, assessment logic, reframing, and bias checks and red teams, from current US joint and Army doctrine. Detailed planning itself (assumptions, courses of action, risk decisions, decision support, assessment plans) is in planning-and-decision.
---

# Operational design and reframing

Army doctrine separates two kinds of planning. Conceptual planning works out the environment, the problem, and the broad approach; detailed planning turns that approach into a complete plan (ADP 5-0, 2-85–2-86). The Army design methodology (ADM) is the tool for the first: a methodology for applying critical and creative thinking to understand, visualize, and describe problems and approaches to solving them (ADP 5-0, 2-89). FM 5-0 says there is "no one way or prescribed set of steps" to employ ADM, and names five associated activities: framing an operational environment, framing problems, developing an operational approach, transitioning to detailed planning, and reframing (FM 5-0, 4-36). Learning in one activity may require revisiting earlier ones, so ADM is iterative (FM 5-0, 4-37).

Joint doctrine describes the same work as operational design, "the analytical framework that underpins planning" (JP 5-0, IV-1). Its general methodology has nine steps: understand the strategic direction and guidance, the strategic environment, and the operational environment; define the problem; identify the assumptions needed to continue planning; develop options (the operational approach); identify decisions and decision points; refine the approach; and develop planning and assessment guidance (JP 5-0, IV-2–IV-3). Earlier work is revisited as later decisions change it (JP 5-0, IV-3).

This skill covers the five ADM activities and adds what doctrine says about planning pitfalls, assessment logic, reframing, and checking one's own thinking. It stops where detailed planning starts: assumptions management, courses of action, wargaming, risk decisions, decision support, running estimates, execution decisions, and assessment plans are in the planning-and-decision skill. Doctrine is stated as doctrine; carrying it over to security and business is marked "Application (by analogy)".

The wicked-problem-design skill in military-sciences-skills covers the academic history and the critique of military design (Chs. 47–50). Use that skill when the problem resists any definition. Use this one when you need a working operational approach that detailed planning can build on.

## When to use it

- After a major incident, when the old defensive approach clearly did not work but the new one is not yet clear
- When the request ("buy an EDR", "add a SOC tier") might be a symptom of a different problem
- When a security program's results stopped matching its plan
- When a business faces a market change and the existing plan rests on assumptions that may no longer hold

Doctrine has commanders employ ADM when problems are hard to identify, the end state is unclear, or a course of action is not self-evident (ADP 5-0, 2-90). FM 5-0 adds test questions, among them whether there is enough information for detailed planning, whether the known unknowns are significant enough to distort it, whether means are undetermined, and whether actions are falling short of the expected impact (FM 5-0, 4-20). ADM may run before detailed planning, concurrently with it in a separate team, or during operations to reframe or think through transitions (FM 5-0, 4-21–4-23).

## 1. Pick the lighter loop when the problem allows it

FM 5-0 sorts problems as well, medium, or ill structured, mainly by interactive complexity, and notes that structure also depends on how familiar the problem seems to the person facing it (FM 5-0, 3-14). Well-structured problems usually have the information available, known methods, and a verifiable answer; with medium-structured ones leaders generally agree on the structure, but there may be more than one right answer; with ill-structured ones, leaders often disagree on what the problem is, how to solve it, and what the end state should be (FM 5-0, 3-15–3-17).

For problems short of full design, Army problem solving gives a seven-step loop: gather information and knowledge, identify the problem, develop criteria, generate possible solutions, analyze them, compare them, and make and implement the decision (FM 5-0, 3-18). Leaders look for the root cause rather than the symptoms, asking who and what the problem affects, when and where it occurred, and why (FM 5-0, 3-28). When the problem comes from a higher directive, the problem statement is best submitted to the decision maker for approval (FM 5-0, 3-29). Screening criteria test whether a solution is feasible, acceptable, suitable (including legal and ethical), distinguishable, and complete (FM 5-0, 3-32). Problem solving does not end with approval of a recommendation; "It ends when the problem is solved" (FM 5-0, 3-51), so the implementation plan carries a feedback system and periodic review (FM 5-0, 3-51).

Application (by analogy): "Our alert backlog grows every Monday" is usually medium structured: run the problem-solving loop, agree the problem statement with the SOC manager, and check the result after a month. "What should security be for after the merger" is ill structured: use the full design activities below. If the loop keeps producing solutions that people reject for reasons outside the criteria, the problem is probably less structured than it looked. Criteria, comparison, and decision matrices in detail are in planning-and-decision.

## 2. Frame the environment

An operational environment is a cognitive tool, not limited to the physical boundaries of an assigned area (FM 5-0, 4-39). Framing it answers questions such as what is going on, why the situation developed, who the relevant actors are, what their strengths, weaknesses, and relationships are, what causes tension among them, why the situation is undesirable, and what future conditions need to exist for success (FM 5-0, 4-39). The product, the environmental frame, describes both the current state and the desired state (FM 5-0, 4-40). There is no "one way" to build it, but five activities help: understand higher guidance and direction, understand the current state, project how the environment may trend, discern the desired future states of other actors, and envision a desired end state (FM 5-0, 4-40).

Joint doctrine adds that guidance from above is often vague, incomplete, outdated, or conflicting; planners condense it into a concise statement, keep asking for clarification, and treat what stays unclear as risk (JP 5-0, IV-3).

Application (by analogy): For a security posture review, the relevant actors include attacker groups, but also the business units that own the systems, suppliers, regulators, insurers, and your own IT department. Write down what each one wants. The desired states of other actors explain many failures that a purely technical review misses.

## 3. Frame the problem, not the symptom

A problem exists when there is a significant difference between what is desired and the current state; an operational problem is the issue or set of issues that impede commanders from achieving their desired end state (FM 5-0, 4-53). The planning team frames the problem to make sure it is "solving the right problem, instead of solving the symptoms of the problem" (FM 5-0, 4-54). Doctrine defines tension as resistance or friction among and between actors (FM 5-0, 4-54). The questions start with three differences: between the current state and the desired end state, between the natural tendency of the environment and the desired end state, and between other actors' desired end states and the commander's (FM 5-0, 4-54). They continue with what prevents reaching the end state, what needs to change, what needs to be preserved, and the opportunities and threats from the friendly, enemy, and other actors' perspectives (FM 5-0, 4-54). The result describes a set of interrelated problems, a "system of problems", in a narrative supported by visual models (FM 5-0, 4-55).

Planning analysis needs synthesis as well: understanding the parts alone does not show how they relate (ADP 5-0, 2-16).

Application (by analogy): "Our EDR missed the attack" is a symptom. The problem might be that no one owns the alerts at night, that a supplier's remote access bypassed every control, or that the business would not accept downtime for patching; often it is several of these at once. Ask what must be preserved as well as what must change; a security plan that breaks a key business process will be worked around. The natural-tendency question matters in business too: if the organization is drifting toward more SaaS and less central IT anyway, an approach that fights the drift will likely cost more than one that uses it.

## 4. Write an operational approach, not a course of action

An operational approach is a description of the broad actions the force must take to transform current conditions into those desired at end state (FM 5-0, 4-64). It accounts for higher direction, describes resources in general terms, and accounts for risk (FM 5-0, 4-65). It is "not a course of action"; it gives focus and boundaries for later course of action development (FM 5-0, 4-66).

The questions to answer are how to go from existing conditions to the end state, what obstacles or tensions lie between them, what broad actions help, what resources are needed, and what the risks are (FM 5-0, 4-67). There is no prescribed set of steps; the commander and planning team use the elements of operational art, helped by these activities: determine enemy and friendly centers of gravity, identify decisive points, determine a direct or indirect approach, establish objectives and devise lines of operations and effort, refine the approach, and document the results (FM 5-0, 4-68). Refinement brings in further elements such as operational reach and culmination, tempo, phasing and transitions, and risk (FM 5-0, 4-80). (See the campaign-design skill for those elements.)

Application (by analogy): An operational approach for ransomware readiness might read: "Make recovery independent of the production identity system first, then reduce the number of paths to domain administrator, then build detection around those paths." That sentence is the approach; product selection and schedules come later in detailed planning.

## 5. Hand over to detailed planning without losing the reasoning

Documenting ADM turns the tacit knowledge in the planners' heads into explicit products: the environmental frame, the problem frame, the operational approach, the initial commander's intent, planning guidance (timings, resources in broad terms, and risk), and reframing criteria (FM 5-0, 4-91). "Briefing the results of ADM and handing over associated products to another planning team is not an effective approach" (FM 5-0, 4-92); often the same team leads detailed planning, or its key members join the team that does (FM 5-0, 4-92). In mission analysis the products are refined and the assumptions made during ADM are rechecked and validated (FM 5-0, 4-93).

Application (by analogy): When an architecture review board hands its target design to a project team, put one or two of the people who framed the problem on that team, and give the team the reframing criteria along with the diagrams. From here, use planning-and-decision.

## 6. Avoid the planning pitfalls

FM 5-0 lists seven common pitfalls, which generally stem from a failure to appreciate the unpredictability and uncertainty of operations (FM 5-0, 1-135; ADP 5-0, 2-139):

- Lacking commander involvement; commanders are the central figures in planning and must devote significant time and effort to it (FM 5-0, 1-136)
- The commander failing to make timely decisions, which can cost agility, initiative, or opportunities, hold back subordinate planning, and may increase risk to the mission and force (FM 5-0, 1-137)
- Attempting to forecast and dictate events too far into the future, since planners tend to assume the future will be a linear continuation of the present (FM 5-0, 1-138; ADP 5-0, 2-140)
- Trying to plan in too much detail; "the less certain the situation, the fewer details a plan should include" (FM 5-0, 1-139; ADP 5-0, 2-141)
- Using the plan as a script, so that people focus on meeting the plan rather than deciding and acting effectively (FM 5-0, 1-140; ADP 5-0, 2-142)
- Institutionalizing rigid planning methods (FM 5-0, 1-141; ADP 5-0, 2-143)
- Lacking sufficient planning detail, which results in unsynchronized and uncoordinated actions; finding the balance requires a trained and experienced staff with commander involvement (FM 5-0, 1-142)

ADP 5-0 describes the trap behind the over-detail pitfall: detailed plans under uncertainty generate more anxiety, which leads to still more detailed planning, and the result does not survive friction (ADP 5-0, 2-141). The measure of a good plan is "not whether execution transpires as planned, but whether the plan facilitates effective action in the face of unforeseen events" (ADP 5-0, 2-6). Musashi said something similar about sword guards: a guard exists and yet does not, because the sword is held according to the opponent and the place (Go Rin no Sho, Water: 有構無構の事).

Application (by analogy): An incident response plan that specifies every step for every scenario will be abandoned in the first hour of a real incident. Keep the plan to what two or more teams need to coordinate, and leave the rest to the people executing it (ADP 5-0, 2-141). The last pitfall cuts the other way: a handover between the SOC and an outside forensics firm does need exact detail. A three-year security roadmap with quarterly deliverables in detail is the forecasting pitfall; replace the far quarters with decision points. A CISO who will not decide between two architectures for two months is the timely-decision pitfall, whatever the quality of the analysis.

## 7. Use branches, sequels, and decision points instead of more detail

Doctrine states that the object of planning is not to eliminate uncertainty but to develop a framework for action in the midst of it (ADP 5-0, 2-34). Its tools are decision points tied to critical information requirements (ADP 5-0, 2-37), branches as contingency options inside the plan (ADP 5-0, 2-39), and sequels as the next operation based on success, stalemate, or defeat (ADP 5-0, 2-40). Waiting until an event occurs to start planning for it can cede the initiative (ADP 5-0, 2-35).

Application (by analogy): For a security program, write a few decision points in advance: "If the identity migration slips by a quarter, we move budget to compensating controls" or "If a supplier breach affects us, we switch to the isolation branch." For an incident, prepare the sequels: what happens after containment succeeds, stalls, or fails. Building the decision support around these is covered in planning-and-decision.

## 8. Record the logic, and measure performance and effectiveness separately

Assessment helps answer six questions: where are we, what happened, why do we think it happened, so what, what are the likely future opportunities and risks, and what do we need to do (ADP 5-0, 5-2). A measure of performance asks "Are we doing things right?" and a measure of effectiveness asks "Are we doing the right things?" (ADP 5-0, 5-15, 5-17). FM 5-0 adds that there is no hierarchy between them: "MOPs do not contribute to MOEs or combine in any way to produce MOEs" (FM 5-0, 8-27). Indicators should be relevant, observable, responsive, and resourced (ADP 5-0, 5-14). Effective assessment depends on making the plan's logic explicit (ADP 5-0, 5-38); the assessment plan carries the reframing criteria as MOEs and MOPs and records why the commander believes the actions will produce the desired results, so the staff can tell when assumptions prove false or the logic looks flawed (FM 5-0, 4-99). Doctrine warns that cause and effect is hard to establish, especially for changes in human behavior (ADP 5-0, 5-39).

Application (by analogy): "Patches applied within 30 days" is a measure of performance. "Attackers can no longer reach domain administrator from a user workstation in a red team exercise" is closer to a measure of effectiveness. Do not add up patch rates and call the total effectiveness. Write down why you believe patching changes the attacker's reach, measure the two separately, and treat a gap between them (patching on target, reach unchanged) as evidence about your logic. The same applies to a sales program: calls made is performance, retained customers is effectiveness. Be careful when claiming that a security awareness program changed behavior, since that is exactly the kind of causal link doctrine warns about. Building the full assessment plan is in planning-and-decision.

## 9. Decide in advance what would make you reframe

A reframe is a shift in understanding that leads to a new perspective on the problem or its resolution (FM 5-0, 4-95). Doctrine lists triggers: lack of progress or regression, invalid key assumptions, unanticipated success or failure, a catastrophic change, a periodic review that shows a problem, and a change in mission, objectives, or end state from higher authority (FM 5-0, 4-95). Commanders decide to reframe when they realize the desired conditions have changed, are not achievable, or cannot be attained through the current approach; changes during execution are expected, and recognizing them is essential to an organization's ability to learn (FM 5-0, 4-96). During execution, commanders question the early assumptions, hypotheses, and conclusions behind the plan in design sessions, conferences, or long-range assessment meetings (FM 5-0, 4-97).

Commanders and planning teams develop reframing indicators in advance (FM 5-0, 4-98). Many will not meet the bar for commander's critical information requirements, but some may be included when they would prompt the commander to consider near-term reframing (FM 5-0, 4-98). Examples include changes in the problem statement, significant changes in the threat's composition or approach or in friendly capability, higher echelon policy changes or directives that change the desired end state, an unexpected lack of friendly progress, shifts in international support or domestic will, and invalid key assumptions (FM 5-0, 4-98).

Joint doctrine gives the possible outcomes. Commanders continually review a plan to decide whether to refine, adapt, terminate, or execute it; adapting is for major modifications driven by changes in the strategic direction, the environment, or the problem, and can include modifying the operational approach (JP 5-0, III-8). During execution there are three ways ahead: the plan stays suitable with no or minor change, such as executing a branch; the mission is sound but the approach is no longer feasible or acceptable, so a new approach is needed; or the mission or objectives are no longer valid, so a new approach is needed to support further planning (JP 5-0, VII-3).

Musashi describes two moves for a stalled fight. When both sides lock up in the same mind, abandon that mind and win by a different advantage (Go Rin no Sho, Fire: 四手をはなす事). When the fight becomes tangled, shake off the mood and begin again as if new (Go Rin no Sho, Fire: 新たになる事).

Application (by analogy): Write reframing indicators for your security program at the start, for example: "a new initial access technique against our sector succeeds twice in a quarter", "the company acquires a business with a different IT stack", "the board changes risk appetite", "our assumption that backups are isolated proves false in a test". Promote only the ones that would make you rethink this quarter into the executive's priority information. When one fires, sort it into the three ways ahead: run a branch, write a new approach to the same goal, or go back to the board about the goal itself. Do not answer it by adding another control to the old plan.

## 10. Check your own thinking: biases and red teams

Thinking may be faulty and biased; when information is lacking, people tend to rely on prior beliefs and assumptions, and planners need to be aware of how mindset and cognitive biases influence them (FM 5-0, 1-108). Critical thinking helps leaders counter their biases and avoid logic errors (FM 5-0, 1-109; ADP 5-0, 1-66). FM 5-0 names confirmation, status quo, sunk cost, sample size, and anchoring bias as common (FM 5-0, 1-110). In framing, effective analysis identifies potential biases in both the team members and the subjects of analysis, and examines all actors from multiple perspectives (FM 5-0, 4-45). Assumptions should not rest on preconceptions, bias, false historical analogies, or wishful thinking (FM 5-0, 1-130).

JP 5-0 defines a red team as an organizational element of trained members that provides "an independent capability to fully explore alternatives in plans and operations" from the perspective of adversaries and others (JP 5-0, J-1; JP 5-0, III-76). Red teams can help a staff avoid false mind-sets, biases, group thinking, and inaccurate analogies when framing the problem (JP 5-0, III-76), counter institutional and individual bias, and explore unintended consequences (JP 5-0, J-1). Their most effective use in planning is normally during mission analysis (JP 5-0, J-2), where one primary task is to help frame the problem, define end states, and challenge weak assumptions or suspect facts (JP 5-0, J-4). They should join early so the staff has time to weigh their input before key decisions, and should work their input into the planning team's products rather than produce competing materials; stand-alone think pieces should never be cast as criticisms of those products (JP 5-0, J-3). In ADM, red team members help broaden understanding, challenge assumptions, and identify areas for assessment (FM 5-0, 4-33). In center-of-gravity analysis, joint doctrine warns against ascribing to the threat the attitudes and values of one's own side (JP 5-0, IV-24). Army doctrine uses red teams to help staffs avoid groupthink, mirror imaging, cultural missteps, and tunnel vision (ADP 5-0, 1-70). Musashi's instruction to "become the enemy", putting yourself in the opponent's place to think (Go Rin no Sho, Fire: 敵になると云ふ事), points the same way.

Application (by analogy): After an incident, sunk cost ("we just bought this platform") and anchoring on the first hypothesis are the usual distortions; name them in the framing session. A penetration test checks systems. A red team in the doctrinal sense also checks the plan: it asks how an attacker, a regulator, or a key customer would see the operational approach. Bring it in when the problem is being framed, and have it write into the team's documents rather than issue a separate verdict at the end. See adversary-campaign-analysis for reading the attacker's side.

## Output

When you use this skill, return:

1. Whether the problem calls for the problem-solving loop or full design, and why
2. The environmental frame: current state, desired state, relevant actors and their desired states, likely trends
3. The problem frame: the core problems and how they connect, the tensions, what must change, what must be preserved
4. The operational approach in a few sentences, with the risks
5. The handover package: frames, approach, initial intent, planning guidance, and who carries the reasoning into detailed planning
6. Decision points, branches, and sequels at the level of the approach
7. The logic linking actions to conditions, with measures of performance and effectiveness kept separate
8. Reframing indicators, and which of them rise to priority information
9. The biases most likely to affect this framing, and where a red team should challenge it

Mark each doctrinal statement with its source, and mark each application as "Application (by analogy)".

## Related skills

- planning-and-decision: for detailed planning after the handover (assumptions, courses of action, risk decisions, decision support, running estimates, execution decisions, assessment plans)
- campaign-design: to turn the operational approach into a campaign
- initiative-and-tempo: for decisions during execution
- adversary-campaign-analysis: to frame the opponent's side
- wicked-problem-design (military-sciences-skills): when the problem has no settled definition

## Source

- Headquarters, Department of the Army. ADP 5-0 *The Operations Process* (31 July 2019); FM 5-0 *Planning and Orders Production* (4 November 2024, incl. Change 1, 8 August 2025). Approved for public release; distribution is unlimited.
- Joint Chiefs of Staff. JP 5-0 *Joint Planning* (1 December 2020). Cited by page.
- Sookermany, A. M. (ed.) *Handbook of Military Sciences*. Springer, 2026. https://doi.org/10.1007/978-3-030-27279-1 (CC BY 4.0). Chapters 47–50 (via wicked-problem-design).
- 宮本武蔵『五輪書』. Public domain. Checked against 国民思想叢書 必要篇 (1931), National Diet Library Digital Collections.
- The applications to cybersecurity and business are this repository's own analogies, not statements of the sources.
