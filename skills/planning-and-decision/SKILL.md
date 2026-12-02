---
name: planning-and-decision
description: Use when an operational approach already exists and has to become a plan someone can execute and decide on, such as an incident response plan or playbook, a security program roadmap, an investment, a project, or a product launch. Covers facts and assumptions, developing and screening courses of action, wargaming and tabletop exercises, risk decisions and how to brief them, decision points and decision support matrices, delegated authorities, running estimates, rehearsals, decisions during execution, and the assessment plan, drawing on the Army MDMP and the joint planning process in current US doctrine.
---

# Planning and decision

Army doctrine places planning on a continuum. Conceptual planning works out the environment, the problem, the end state, and the broad approach; detailed planning "translates the broad operational approach into a complete and practical plan" (ADP 5-0, 2-85–2-86). Detailed planning does not mean excessive control measures; it leaves much of the how to subordinates (ADP 5-0, 2-86). The dynamic runs both ways: detailed constraints can force a change in the approach (ADP 5-0, 2-87).

The Army tool for detailed planning is the military decision-making process (MDMP); the joint equivalent is the joint planning process (JPP), which the planning staff typically uses to develop options, identify resources, and identify and mitigate risk (JP 5-0, I-20). This skill takes what those processes do after design: assumptions, courses of action (COAs), wargaming, risk, decision support, running estimates, preparation, decisions during execution, and the assessment plan.

The operational-design-and-reframing skill covers framing, the operational approach, planning pitfalls, branches and sequels, MOP/MOE basics, and reframing. Start there if the problem is not yet understood. Use this skill when the approach is agreed and people now need a plan, a decision, and a way to know whether it is working.

Doctrine is stated as doctrine. Carrying it over to security operations or business is marked "Application (by analogy)".

## When to use it

- Writing or reviewing an incident response plan, a playbook, or a crisis communication plan
- Choosing between options for a security investment, an architecture change, a vendor, or a business project or launch
- Preparing a tabletop exercise to test a plan before it is needed
- Briefing a board or executive on risk and on the decisions they will have to make
- Deciding, in the middle of an incident or a program, whether to stay with the plan, switch to a prepared branch, or change course
- Designing how a program will be measured before it starts

## 1. Separate facts from assumptions, and keep assumptions few

A fact is a statement known to be true; facts that are briefed must add value to the planning conversation (ADP 5-0, 2-135). An assumption is a supposition presumed true in the absence of facts; it must be valid (logical and realistic) and necessary for planning to continue (ADP 5-0, 2-136). Joint doctrine gives three characteristics of a valid assumption: logical, realistic, and essential for planning to continue, and warns never to assume away adversary capabilities or assume unrealistic friendly capabilities (JP 5-0, III-17). If planning can continue without an assumption, it is unnecessary and not used (FM 5-0, 3-23). Assumptions should be kept to the minimum, since each one adds to the probability of error and needs CCIRs to check its validity (JP 5-0, IV-13).

Doctrine warns against assumptions based on preconceptions, bias, false historical analogies, or wishful thinking, and against accepting a broad assumption without understanding its sublevel components (ADP 5-0, 2-137). "Often, an unstated assumption or an assumption mislabeled as a fact may prove more dangerous than a stated assumption proven wrong" (FM 5-0, 5-43). Planners guard their reasoning against confirmation, status quo, sunk cost, sample size, and anchoring bias (FM 5-0, 1-108–1-110), and evaluate opinions rather than discard them (FM 5-0, 3-24).

Application (by analogy): "Backups are offline", "EDR covers every server", and "the cloud provider will restore within four hours" are assumptions until someone checks them. "The market will grow 20 percent" is an assumption in a business case. Break each broad one into its parts: for backups, isolation, credentials, restore time, and the last successful test. List them explicitly; the unlisted ones are the dangerous ones.

## 2. Treat each assumption as a risk until it is validated, then retire it

Any assumption that is not validated, including those from higher guidance, becomes a risk to the mission, the force, or both (JP 5-0, I-6). Key assumptions need branches to execute if they prove false (ADP 5-0, 2-138), and an assumption may lead to a branch plan or a new COA once it is invalidated (JP 5-0, I-21). Staffs keep collecting information to turn assumptions into facts as quickly as possible and recheck key assumptions before judgments and decisions (FM 5-0, 5-43–5-44). When the information is needed for a key decision, the requirement can be designated a CCIR, and all assumptions should be identified in the plan or decision matrix so they are reviewed before execution (JP 5-0, III-18). Assumptions made during planning are confirmed as facts when a plan is implemented (JP 5-0, III-74). Strategic assumptions handed down should be questioned (JP 5-0, II-5).

Application (by analogy): Keep an assumption register next to the risk register: owner, how it will be checked, by when, the branch if it fails, and status (open, validated, invalidated, retired). Before a plan goes live, close or escalate every open line. See references/assumptions-and-risk.md.

## 3. Fix the evaluation criteria first, then develop and screen courses of action

Evaluation criteria are developed during mission analysis, before COAs are analyzed, "to eliminate a source of bias" (FM 5-0, 5-63; JP 5-0, III-22–III-23). Each criterion has a short title, definition, unit of measure, benchmark, and formula, and leaders state the rationale for each weight (FM 5-0, 5-64–5-65).

Every COA is then screened. The Army screening criteria are feasible, acceptable, suitable, distinguishable, and complete (FM 5-0, 5-74); joint doctrine requires every COA to be suitable, feasible, acceptable, distinguishable, and complete and rejects any that fail (JP 5-0, III-32, III-41–III-42). Acceptable means the COA balances cost and risk with the advantage gained (FM 5-0, 5-74).

Application (by analogy): For a ransomware readiness investment, write criteria such as "time to restore the ERP system (hours, benchmark 24, less is better)" before anyone names a product. Then build two or three options that differ in kind (for example, immutable backup, isolated recovery environment, managed recovery service), not three vendors offering the same thing. A product launch decision works the same way: fix criteria for revenue, regulatory exposure, and support load before the teams pitch their options.

## 4. Wargame each course of action: action, reaction, counteraction

Wargaming visualizes the flow of an operation using an action-reaction-counteraction method (FM 5-0, 5-118; JP 5-0, III-45). Counteractions are how the first side improves its action in response to the reactions (FM 5-0, 5-139). Participants stay objective, avoid defending their own COA, record advantages and disadvantages, reject COAs that fail screening, and avoid comparing COAs during the analysis (FM 5-0, 5-115). The intelligence officer tries "to realistically win for the enemy" so that friendly responses are fully addressed (FM 5-0, 5-152). Wargaming produces decision points, branches and sequels, CCIRs, a refined event template, and a draft decision support template (JP 5-0, III-53–III-54). Assumptions are reviewed as both true and false during wargaming or red teaming (JP 5-0, III-17).

Application (by analogy): A tabletop exercise is a wargame of an incident response plan. One team plays the attacker at the level of objectives and observable effects, a facilitator adjudicates, and the defenders respond. This is a paper exercise; any technical testing of the plan is limited to systems you own or are authorized to test. See references/courses-of-action-and-wargaming.md.

## 5. Compare by criterion, and let the decision maker decide

The decision matrix may rest on highly subjective judgments (FM 5-0, 5-169). "A decision matrix is a starting point for dialogue between the commander and staff"; planners avoid conclusions drawn from quantitative analysis of subjective weights, and comparing by each criterion is probably more useful than comparing totals (FM 5-0, 5-170). Joint doctrine says COA comparison is subjective and should not become a strictly mathematical process (JP 5-0, III-58). Sun Tzu put the same point in planning terms: the general who wins makes many calculations in the temple before the battle (Sunzi I.26).

Application (by analogy): Present a vendor or investment decision as a table read row by row ("option B restores faster; option A costs less and needs fewer staff"), not as a single weighted score. If the scores were set by the team that prefers one option, say so.

## 6. Make risk decisions explicit, at the right level

Risk management has five steps: identify hazards, assess hazards, develop controls and make risk decisions, implement controls, and supervise and evaluate; it is integrated into the operations process, not stand-alone (FM 5-0, G-78). When the unit can no longer mitigate a risk, commanders discuss it with the higher echelon (FM 5-0, G-80), and commanders obtain higher approval to accept any risk that might imperil the higher mission (FM 5-0, 5-175). Commanders may avoid, eliminate (including transferring the risk to a unit better postured to manage it), mitigate, or accept risk (ADP 3-37, A-2). Risk should first be avoided, then eliminated if possible, and the remainder mitigated before the commander accepts the residual risk (ADP 3-37, A-3; ADP 3-37, 3-24).

Identifying residual risk to senior leaders builds common understanding, and commanders should understand its impact before execution (JP 5-0, I-22). Risk is explained in standard terms such as mission success, time, forces, and political implications (JP 5-0, III-25–III-26), and risk discussions should use concrete terms (JP 5-0, I-22). "There is no magic formula for quantification of risk" (JP 5-0, I-6).

Application (by analogy): Insurance and outsourcing are the "transfer" part of eliminate; accepting residual risk is a named person's decision, recorded with the date and the conditions under which it will be reviewed. Tell the board "if we defer the identity project, we expect recovery from a domain compromise to take about three weeks rather than one", not "risk: high". For the difference between accepting risk and gambling, see initiative-and-tempo.

## 7. Build decision support before you need it

Decision points are the latest point in space and time when a commander can make a key decision; the space between decision initiation and the decision point is the decision time available (JP 5-0, IV-16). Commanders make sure senior leaders understand the timelines and the impact of delayed decisions (JP 5-0, IV-17). "Decision points do not dictate what the decision is, only that the commander must make one" (FM 5-0, 5-137).

The decision support template depicts decision points and timelines, and the decision support matrix lists for each decision point the decision, the conditions to evaluate, the information requirements, and the action (FM 5-0, F-3, F-10–F-11). The matrix is used during execution to judge whether the criteria for upcoming decisions have been met (FM 5-0, F-12). An event template shows the named areas of interest where activity, or lack of activity, will indicate which COA the enemy has adopted (FM 5-0, F-7). A delegated authorities matrix records which decisions are delegated and the order of leaders who decide when the commander cannot be reached (FM 5-0, F-13–F-14).

Application (by analogy): A playbook's decision support matrix might read: "Decision: isolate the payment segment. Condition: confirmed lateral movement from a compromised admin host and no business-approved exception. Information: EDR alert on segment hosts. Action: network team isolates; CISO informed." Pre-authorize such containment within your own networks in the delegated authorities matrix, with a ranked fallback for nights and holidays. Response actions outside your own networks are not a playbook option; they belong to authorized government bodies, and private defenders' limits come from law. See references/decision-support.md.

## 8. Keep running estimates

A running estimate is the continuous assessment of the current situation used to judge whether the operation is proceeding according to intent and whether planned operations are supportable (FM 5-0, 1-125). Each staff section keeps one covering facts, assumptions, friendly and enemy considerations, and conclusions and recommendations with associated risk (FM 5-0, C-2). Running estimates always include recommendations for anticipated decisions (FM 5-0, C-3), are maintained at least for friendly capabilities even when not engaged in operations (FM 5-0, C-5), and are updated when new facts appear, when assumptions become facts or prove invalid, and when the mission changes (FM 5-0, C-7).

Application (by analogy): Ask each function (threat intelligence, detection, IT operations, legal, communications) to keep a one-page estimate that ends in a recommendation and its risk. In business, the equivalent is a finance, sales, or operations estimate that can answer "can we support this?" at any time.

## 9. Prepare and rehearse

"Mission success depends as much on preparation as on planning" (ADP 5-0, 3-9). Preparation includes improving situational understanding, building a common understanding of the plan, and training on critical tasks (ADP 5-0, 3-2). Confirmation briefs and rehearsals check understanding (ADP 5-0, 3-27–3-28); rehearsals help identify weaknesses or problems in the plan (ADP 5-0, 3-28). The plans-to-operations transition brief covers decision support products, known friction points, branches and sequels, and open requests for information (ADP 5-0, 3-30). The force is often most vulnerable during preparation (ADP 5-0, 3-10).

Application (by analogy): Rehearse the playbook's decision points, not only its technical steps. Hand a new plan from the architects to the SOC with a transition brief, and treat migrations and cutovers as periods of higher exposure.

## 10. Decide during execution: continue, execute a branch, or adjust

A variance is the difference between the actual situation and what the plan forecast, and it can be an opportunity or a threat (ADP 5-0, 4-26). Execution decisions implement planned actions, such as executing a branch; adjustment decisions respond to the unanticipated, by reallocating resources, changing the concept of operations, or changing the mission, the last only as a last resort (ADP 5-0, 4-28–4-30). When modifying the plan, commanders make the fewest changes possible and avoid foreclosing future options (ADP 5-0, 4-34–4-35). Inexperienced units tend to "fight the plan rather than the enemy" (FM 5-0, 6-10); commanders balance abandoning a good plan too soon against persisting in a failing effort too long (FM 5-0, 6-11). Exceptional information usually reveals a need for an adjustment decision (FM 5-0, 6-19). Joint doctrine names three ways ahead when updating the approach: the plan stays suitable with no or minor change (such as a branch), a new operational approach is needed, or the mission or objectives are no longer valid, so a new COA and a new approach are required (JP 5-0, VII-3).

Application (by analogy): In an incident, "the attacker used the expected path" is an execution decision; "the attacker is in the backup system we assumed was isolated" calls for an adjustment, and possibly a reframe (see operational-design-and-reframing). See references/decision-support.md.

## 11. Write the assessment plan with the plan

"Commanders should regard a plan which does not include assessment considerations and guidance as incomplete" (JP 5-0, VI-9), and "a common error is not considering assessment until the plan is completed" (JP 5-0, K-4). The assessment plan should match the logic of the plan, for example by lines of effort (FM 5-0, 8-20). It assigns a source and collector for each indicator, removes indicators that cannot be resourced, assigns who analyzes and recommends, and says how results reach the decision maker (FM 5-0, 8-30–8-32). MOPs do not roll up into MOEs: "MOPs do not contribute to MOEs or combine in any way to produce MOEs" (FM 5-0, 8-27). Commanders reject the tendency to measure something just because it is measurable (ADP 5-0, 5-33).

Application (by analogy): For each objective of a security program, write the MOE, its indicator, the data source, who collects it, how often, and who briefs it. See references/assessment-plan.md.

## Output

When you use this skill, return:

1. Facts and assumptions, with an owner, check, and branch for each key assumption
2. Evaluation criteria with benchmarks, then two or three distinguishable COAs that pass screening
3. Wargame or tabletop results: decision points, branches, risks, and changes to each COA
4. A criterion-by-criterion comparison and a recommendation, with the reasoning
5. Risk decisions: controls, residual risk, and who accepts it
6. A decision support matrix and delegated authorities
7. The running estimates to keep and the rehearsals to hold
8. Execution decision rules: what is an execution decision, what triggers an adjustment
9. The assessment plan

Mark each doctrinal statement with its source, and mark each application as "Application (by analogy)".

## Related skills

- operational-design-and-reframing: framing the problem and the operational approach this skill details; reframing when variance is too large
- campaign-design: when the plan is one step of a longer campaign
- initiative-and-tempo: tempo, risk versus gambling, and reserves during execution
- mission-command: intent, mission orders, and information requirements that the decision support matrix depends on
- defense-in-depth: what the security controls in a COA should look like
- adversary-campaign-analysis: building the opponent's COAs that wargaming plays against

## Source

- Headquarters, Department of the Army. ADP 3-37 *Protection* (6 April 2026); ADP 5-0 *The Operations Process* (31 July 2019); FM 5-0 *Planning and Orders Production* (4 November 2024, incl. Change 1, 8 August 2025). Approved for public release; distribution is unlimited.
- Joint Chiefs of Staff. JP 5-0 *Joint Planning* (1 December 2020). Cited by page.
- Sun Tzu, *The Art of War*, translated by Lionel Giles (1910). Public domain.
- The applications to cybersecurity and business are this repository's own analogies, not statements of the sources.
