# Decision support, running estimates, and decisions during execution

This file expands sections 7, 8, and 10 of SKILL.md.

## Decision points and decision time

During planning, commanders tell leadership which decisions will be needed, when, and the uncertainty and risk of the decision and of delay (JP 5-0, IV-16). A decision point is the latest point in space and time to make a key decision; decision initiation is when the staff starts the actions that lead to it, and the gap between the two is the decision time available (JP 5-0, IV-16). Starting too early may overload the staff's battle rhythm, lead to premature decisions, and telegraph the operation to the adversary (JP 5-0, IV-16). Decision points are tied to CCIRs (JP 5-0, III-54).

Application (by analogy): For a ransomware incident, the decision "notify the regulator" has a latest point set by law; decision initiation is when legal starts drafting, which has to come early enough to leave time for review. For a product launch, the decision "go or delay" has a latest point set by marketing commitments; brief the executives ahead of time on what information will drive it and what a late decision costs.

## Decision support template and matrix

Decision support tools include the decision support template (DST), decision support matrix (DSM), execution matrix, and execution checklist; they help control operations and show when anticipated decisions are needed (FM 5-0, F-1). The DST shows where and when decisions will be required, such as committing the reserve or executing a branch plan (FM 5-0, F-4). The DSM is "a written record of a war-gamed course of action that describes decision points and associated actions at those decision points" (FM 5-0, F-10). It ties decision points to areas of interest, CCIRs, collection assets, and response options, and it is refined during planning and execution (FM 5-0, F-11). During execution it is used to judge whether the criteria for upcoming decisions have been met, and there can be one per COA or per branch (FM 5-0, F-12). An execution checklist lists key actions in order, the responsible units, and a code word for each (ADP 5-0, 4-33).

Application (by analogy): A playbook DSM with the doctrinal columns (FM 5-0, F-11) might look like this:

| # | Decision | Condition (if ... and ...) | Information requirement | Where we observe it | Action |
|---|---|---|---|---|---|
| 1 | Isolate the affected segment | Confirmed lateral movement from a compromised host, and no business-approved exception | Is there movement beyond the first host? | EDR and network flow on that segment | Network team isolates; incident lead informs business owner |
| 2 | Invoke the recovery branch | Encryption observed on production storage, and backups verified clean | Are backups intact and clean? | Backup console, integrity checks | Start isolated restore per recovery plan |
| 3 | Notify regulator and customers | Personal data likely accessed, and legal confirms reporting threshold | What data was in scope? | Data inventory, forensic findings | Legal and communications issue notices |

The same table works for a business program: "If the pilot's conversion rate is below the benchmark at week 6 and the cost per customer is above plan, then stop expansion and run the alternative channel."

## Event templates as a concept

An event template depicts the named areas of interest where activity, or lack of activity, will indicate which COA the enemy has adopted (FM 5-0, F-7). Because the threat's COA is unknown, the intelligence staff develops information requirements and indicators to determine it, and event templates and event matrices guide the collection plan (FM 5-0, G-13). The event template is used during execution to help determine which COA the threat has adopted, and the event matrix describes the indicators expected in each named area of interest (FM 5-0, G-14–G-15).

Application (by analogy): Inside your own environment, an event template is a set of hypotheses: "if the attacker is going for the backups, we would expect activity on the backup admin accounts; if for data theft, unusual outbound volume from the file servers". Each hypothesis names where you would look and what activity, or absence of activity, would distinguish it. This is hunting and detection planning on systems you are responsible for; it does not extend to observing or acting on systems outside your authority.

## Delegated authorities

The delegated authorities matrix records which decisions the commander has delegated and sets the order of leaders who decide when the commander is unavailable or cannot be reached; it lets the commander delegate time-sensitive actions (FM 5-0, F-13). Staffs recommend which decisions will be time sensitive or needed when key leaders are unavailable, and these often appear during wargaming (FM 5-0, F-14). Commanders direct adjustment decisions themselves and delegate implementing authority only after directing the major change (ADP 5-0, 4-29).

Application (by analogy): Rows for a security team might include "isolate a production host", "disable a privileged account", "shut down an internet-facing service", "engage the IR retainer", "approve external statement", and "change the playbook's decision criteria". For each, name the first, second, and third person who may decide. Pre-authorized containment applies within your own networks and contracts. Response actions outside your own networks belong to authorized government bodies, and the limits for private defenders come from law.

## Running estimates

Running estimates support understanding, assessing progress, and decisions throughout an operation (ADP 5-0, 1-54). They contain facts, assumptions, friendly and enemy status, civil considerations, and conclusions and recommendations (ADP 5-0, 1-55), and always include recommendations for anticipated decisions (ADP 5-0, 1-56). The commander's own estimate is a mental process that integrates staff estimates with personal knowledge and subordinates' assessments (FM 5-0, C-4). A generic format runs from situation and considerations, through facts and assumptions, mission, COAs, analysis, and comparison, to recommendations and conclusions (FM 5-0, C-6). Estimates are as thorough as time permits (FM 5-0, C-7). Staff elements incorporate risk management into their estimates (FM 5-0, C-14). During execution, running estimates serve as a key assessment tool (FM 5-0, C-16). The details may vary with the situation and the commander's preference (FM 5-0, C-18).

Application (by analogy): A one-page estimate for each function might hold: current situation, facts, assumptions and their status, what the function can and cannot support, risks, and a recommendation. Update it when facts change or assumptions are confirmed or invalidated (FM 5-0, C-7), not only on a calendar.

## Decisions during execution

When a threat or opportunity appears, the unit makes two decisions: whether to act or continue with the plan, and if it deviates, how large the change is (FM 5-0, 6-7). An execution decision makes minor modifications, often by executing a planned branch at a decision point; an adjustment decision modifies the ongoing COA because of substantial variance and may include reframing (FM 5-0, 6-8–6-9). When a variance is so extreme that no branch or sequel fits, the commander and staff may have to reframe the problem (FM 5-0, 6-5).

| Situation | Decision | Typical action |
|---|---|---|
| Minor variance, within acceptable limits | Execution decision | Execute planned actions; issue a fragmentary order (FM 5-0, 6-12–6-13) |
| Variance within the limits anticipated for a branch or sequel | Execution decision | Review and execute the branch or sequel (ADP 5-0, 4-28) |
| Significant unanticipated variance, positive or negative | Adjustment decision | Reallocate resources, change the concept, or, as a last resort, change the mission (ADP 5-0, 4-29–4-30) |

Planners identify likely variances and options during planning, and staffs use running estimates to watch for indicators of variance (FM 5-0, 6-18). Doctrine's examples of change indicators, referenced there, include identification of threats to communications or computer systems (FM 5-0, 6-18).

The rapid decision-making and synchronization process (RDSP) is used during execution: "Rapid analysis is often more important than detailed analysis", and much of it may be mental (FM 5-0, 6-14). While the MDMP seeks the optimal solution, the RDSP seeks a timely and effective solution within the commander's intent (FM 5-0, 6-15). It has five steps; the first two, comparing the current situation to the order and determining the decision required, may be done in any order or concurrently (FM 5-0, 6-17). Verbal orders given in a hurry are confirmed by written fragmentary orders at higher levels, and leaders verify understanding with confirmation briefs or backbriefs if time permits (ADP 5-0, 4-38).

Application (by analogy): Write the playbook so that the incident lead can classify each surprise quickly: within limits (carry on), a prepared branch (execute it), or neither (adjust, and decide who must approve). Keep a short list of change indicators for the SOC: loss of a log source, an attacker technique not in the playbook, a compromised account in the response team's own tooling. For a business program, the same three classes apply to a missed milestone, an expected competitor move, and an unexpected regulatory change.

## Orders that can be executed

Mission orders focus on what to do and why, without prescribing exactly how (FM 5-0, D-13), and are as brief and simple as possible (FM 5-0, D-14). "Simple plans executed on time are better than detailed plans executed late" (FM 5-0, D-18). Orders avoid meaningless expressions such as "as soon as possible", and vague or passive language (FM 5-0, D-20); they do not repeat SOPs but refer to them (FM 5-0, D-21). Even with attachments, an effective base order contains enough to be executed without them (FM 5-0, D-45).

Application (by analogy): An incident tasking message should state the task, its purpose, the deadline as a time, and who reports to whom, and refer to the runbook rather than copying it. An executive directive for a project should be executable from its first page.
