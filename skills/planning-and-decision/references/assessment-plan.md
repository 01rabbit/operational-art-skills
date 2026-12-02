# The assessment plan in detail

This file expands section 11 of SKILL.md. For the definitions of MOP and MOE and for reframing indicators, see operational-design-and-reframing.

## Start assessment when planning starts

Assessment begins in planning, as the commander identifies the end state, operational approach, objectives, and tasks; the staff asks how it will know it is creating the desired conditions, what information it needs, and who is best postured to provide it (ADP 5-0, 5-24). Joint doctrine adds the question "Are we achieving the objectives" and warns that a common error is leaving assessment until the plan is complete (JP 5-0, K-4). If a higher assessment plan exists, align with it (ADP 5-0, 5-25). Failing to consider assessment during planning can lead to objectives that cannot be assessed (JP 5-0, VI-9).

During planning, a baseline understanding of the environment helps set objectives, desired rates of change, and thresholds for success and failure, where useful (JP 5-0, K-8).

## The six steps

ADP 5-0 offers six steps as a guide, noting that there is no single way to conduct assessment (ADP 5-0, 5-23): develop the assessment approach, develop the assessment plan, collect, analyze, communicate feedback and recommendations, and adapt plans or operations. FM 5-0 breaks the second step, developing the plan, into its own six steps (FM 5-0, 8-20):

1. Gather tools and assessment data, including the higher plan and existing assessments (FM 5-0, 8-21)
2. Understand current and desired conditions from the commander's intent (FM 5-0, 8-22–8-23)
3. Develop an assessment framework that follows the logic of the plan, from end state conditions to objectives to tasks, with MOEs and MOPs attached (FM 5-0, 8-24, 8-28)
4. Develop the collection plan: each indicator is an information requirement with a named source and collector, and unresourced indicators are removed (FM 5-0, 8-30)
5. Assign who analyzes and generates recommendations (FM 5-0, 8-31)
6. Identify the feedback mechanism: who presents what, when, where, and why (FM 5-0, 8-32)

Assessment questions help focus indicators, for example "How well are we accomplishing our task" (FM 5-0, 8-29).

## What the written plan contains

Army orders carry the assessment plan in Annex M (FM 5-0, E-52–E-53). Its sample format (figure E-13) asks for the assessment concept and priorities, nesting with higher and lateral headquarters, a data collection plan with the responsible agency for each measure, the frequency of collection for each data element, reframing criteria, and the unit or section responsible for collecting, analyzing, and recommending for each measure (FM 5-0, E-53). The data collection plan should minimize the impact on subordinate units (FM 5-0, E-53).

Application (by analogy): A security program's assessment plan can be one table:

| Objective | MOE | Indicator | Source | Collector | Frequency | Analyst | Briefed to |
|---|---|---|---|---|---|---|---|
| Attackers cannot reach domain admin from a user workstation | Red team success rate against the tier-0 path | Paths found per exercise | Authorized red team report | Red team lead | Twice a year | Identity architect | CISO, quarterly risk committee |
| Ransomware recovery within 24 hours | Restore time in tests | Hours to restore core system | Recovery test logs | IT operations | Quarterly | BCM lead | CIO, board risk committee |

Add the MOPs (tasks done to standard) separately; they track execution, not effect.

## Choosing indicators

Indicators should be relevant, observable, responsive, and resourced (FM 5-0, 8-25). MOPs and MOEs answer different questions, and "There is no direct hierarchical relationship among MOPs to MOEs" (FM 5-0, 8-27). Joint doctrine adds:

- Choose distinct indicators, since similar ones double-count change; include indicators from different causal chains (JP 5-0, K-19).
- Avoid or minimize new reporting requirements; excessive reporting can make an otherwise valid assessment plan untenable (JP 5-0, K-19–K-20).
- Write each indicator clearly enough that any staff member understands exactly what information it describes (JP 5-0, K-20).
- Know the data type. Ordinal data has an order but no meaningful interval; interval and ratio data support more arithmetic (JP 5-0, K-21–K-22).
- For each information requirement, ask about its usage, source, measurability, impact (including "What is the risk if it is false?"), timeliness, and cost (JP 5-0, K-24).
- Link each data item to its source, ask whether external data is raw or processed, and identify back-up or corroborating sources (JP 5-0, K-27).

Collection and monitoring "should reject the tendencies to measure things simply because they are measurable", to demand measures where valid data does not exist, or to ignore something because it is hard to measure (JP 5-0, VI-9).

Application (by analogy): A risk heat map scored 1 to 5 is ordinal. Averaging those scores across business units, or saying one unit is "twice as risky", treats them as ratio data. Report the distribution instead, or convert to a measured quantity such as expected restore time.

## Analysis and its limits

Evaluation asks why progress is or is not being made and whether changes can be attributed to friendly actions; experts challenge key facts and assumptions (ADP 5-0, 5-18). It also asks whether desired conditions have changed or cannot be achieved through the current approach, and an invalidated assumption may call for reframing (ADP 5-0, 5-19). Analysis separates real change from noise or normal variation (JP 5-0, K-11), and should state limits such as uncertainty and correlation versus causation (JP 5-0, K-8). The presence of numbers or mathematical formulae in an assessment "does not imply deterministic certainty, rigor, or quality" (JP 5-0, K-11–K-12). Assessment answers six questions: where are we, what happened, why, so what, what are the likely future opportunities and risks, and what do we need to do (JP 5-0, K-12).

## Recommendations and feedback

Assessment is incomplete without recommending or directing action (ADP 5-0, 5-20). Recommendations range from continuing as planned, to executing a branch, to unanticipated adjustments (ADP 5-0, 5-21), and can include updating or removing critical assumptions, adjusting decision points, and refining the assessment plan itself (ADP 5-0, 5-29). The staff makes its recommendations in time to affect the operation (ADP 5-0, 5-22). Communication of results should fit how the commander takes in information and decides (ADP 5-0, 5-30). As the operation evolves, so does the assessment plan (ADP 5-0, 5-31). The assessment plan focuses on information that directly supports the commander's decisions, and generally the echelon that conducts an action should be the echelon that assesses it (ADP 5-0, 5-33). Assessment that does not answer the commander's questions about recommended actions provides no value (JP 5-0, VI-9).

Application (by analogy): End every security metrics review with a recommendation that maps to a decision: keep the plan, execute a branch, move budget, retire an assumption, or change an indicator. A metrics pack with no recommendation is a report, not an assessment.
