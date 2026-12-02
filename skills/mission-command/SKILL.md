---
name: mission-command
description: Use when deciding how much to delegate and how to give direction, such as writing intent for an incident response, designing SOC or CSIRT escalation and approval rules, setting critical information requirements for leadership, protecting your own command channels from an attacker, planning command when communications are degraded, or decentralizing a business unit or a Japanese organization used to approval chains, using the mission command doctrine of ADP 6-0, the 指揮の要訣 of the Imperial Japanese Army manuals, Sun Tzu, and Go Rin no Sho.
---

# Mission command

ADP 6-0 defines mission command as "the Army's approach to command and control that empowers subordinate decision making and decentralized execution appropriate to the situation" (ADP 6-0, 1-37). It rests on the view that war is chaotic and uncertain, that no plan covers every possibility, and that "No single person is ever sufficiently informed to make every important decision" (ADP 6-0, 1-37). ADP 6-0 calls mission command the doctrinal solution to operating in degraded environments (ADP 6-0, 4-95).

The 2026 edition defines the C2 system as the arrangement of people, processes, data and networks, and C2 nodes (ADP 6-0, 4-12). C2 nodes, physical or virtual, are the focal points of C2 (ADP 6-0, 3-45), and commanders design them to be temporary and reconfigurable rather than relying on the permanence of any single node (ADP 6-0, 4-67). Use "C2 node", not "command post", when citing this edition.

This skill applies mission command to security operations and to businesses. Doctrine and classics are stated as they are; applications are marked "Application (by analogy)".

## When to use it

- Writing the commander's intent for an incident or a security campaign
- Deciding what analysts and responders may do without approval
- Setting what leadership must be told immediately (critical information requirements)
- Protecting the SOC tools, identity systems, and incident channels that an attacker may target on purpose
- Planning how to keep working when email, chat, or the identity system is down
- Using analytics and AI in decisions without handing the decision to the tool
- Running a long incident: handovers, rest, and team structure
- Working with vendors, MSSPs, partner companies, and other departments, and keeping stakeholders informed
- Moving decisions closer to the people who see the situation, in a SOC or in a business
- Introducing delegation in a Japanese organization whose habits come from approval chains

The security-team-leadership skill in military-sciences-skills covers leadership research and team dynamics, and scarce-capability-operations covers centralizing scarce capability. This skill focuses on the mechanics of direction and delegation.

## 1. Use the seven principles as a checklist for readiness

Mission command is enabled by seven principles: competence, mutual trust, shared understanding, commander's intent, mission orders, disciplined initiative, and risk acceptance (ADP 6-0, 1-49).

- Competence: commanders continually assess the competence of subordinates and organizations, and that assessment informs the degree of trust they have in subordinates' ability to execute mission orders at acceptable risk (ADP 6-0, 1-50).
- Mutual trust: built over time through shared experience; there are few shortcuts (ADP 6-0, 1-53–1-56). A common doctrine and language create a basic level of trust that, until proven otherwise, new team members or adjacent units will work to a common standard (ADP 6-0, 1-57).
- Shared understanding: "Collaboration is more than coordination" (ADP 6-0, 1-60); commanders may learn from the most junior subordinate (ADP 6-0, 1-61); "understanding what outcome to achieve is more important than agreement on how to achieve it" (ADP 6-0, 1-63).
- Commander's intent, mission orders, disciplined initiative, and risk acceptance: see sections 2–5.

Application (by analogy): Before decentralizing a SOC or an incident response team, check each principle honestly. If competence is uneven, delegate by person, not by role. If trust is low, build it in exercises before a real incident. A common playbook vocabulary across shifts and partners is a cheap way to raise baseline trust with people you have not worked with before.

## 2. Write intent that survives when the plan does not

The commander's intent is a clear and concise expression of the purpose of an operation and the desired objectives and military end state (ADP 6-0, 1-64). It nests within the intent two levels up (ADP 6-0, 1-64), must be easy to remember and understood two echelons down (ADP 6-0, 1-65), and includes the purpose, key tasks, and end state (ADP 6-0, 1-66–1-68). Subordinates use key tasks to focus their efforts when significant opportunities arise or the concept of operations no longer fits, and commanders state the purpose of each key task (ADP 6-0, 1-67). Commanders write their own intent and deliver it in person when possible (ADP 6-0, 1-69).

Application (by analogy): An incident intent might read: "Purpose: keep customer payments running and stop data leaving. Key tasks: protect the payment system and the backup environment, so recovery stays possible; preserve evidence, so we can scope the breach and meet legal duties; keep regulators informed on time. End state: attacker access removed, payments uninterrupted, notification obligations met." With this, a responder at 3 a.m. can decide whether to cut off a server without calling anyone.

## 3. Issue mission orders, not scripts

Mission orders "emphasize to subordinates the results to be attained, not how they are to achieve them" (ADP 6-0, 1-71). They are not a separate type of order but a way of writing orders (ADP 6-0, 1-71 note). They never repeat what standard operating procedures already cover (ADP 6-0, 1-73), and the level of detail depends on the situation; some phases need tight control (ADP 6-0, 1-74). Using mission orders does not remove supervision; commanders remain responsible (ADP 6-0, 1-76).

Sun Tzu lists three ways a ruler brings misfortune on an army: ordering advances or retreats it cannot carry out, governing an army like a kingdom, and placing officers without regard to circumstances (Sunzi III.12–15). Among his five essentials for victory is military capacity that is "not interfered with by the sovereign" (Sunzi III.17).

Application (by analogy): A tasking such as "reimage these 40 hosts by Friday" is a script. "Remove the attacker from the finance network by Friday; the payment servers must stay online" is a mission order. Executives who direct technical steps during an incident without knowing what the team can do are, in Sun Tzu's terms, hobbling the army. Agree in advance which decisions belong to leadership and which to the responders.

## 4. Set the level of control on purpose

Determining the level of control, including delegating authorities, is an essential aspect of mission command; the level of control is constantly evolving and is continuously assessed and adjusted (ADP 6-0, 1-47). Commanders give subordinates "the greatest freedom of action equal to the level of acceptable risk" (ADP 6-0, 1-47). Besides the mission variables, considerations include enemy disposition and capabilities, the integration and synchronization required, constraints from higher, risk, legal and ethical ambiguity, rules of engagement, cohesion, training, trust, and shared understanding (ADP 6-0, 1-47). Operations that need close synchronization, such as a breach or an air assault, may be controlled more centrally; a pursuit offers more room for initiative; even in a highly controlled operation, subordinates still use initiative when existing orders no longer make sense (ADP 6-0, 1-48).

Delegation may be verbal or written, may cover a specialty, an area, or kinds of action, and may be limited in time or enduring; commanders make sure everyone understands who holds which authority (ADP 6-0, 2-42). Commanders delegate authority but cannot delegate responsibility (ADP 6-0, 1-43), and they identify decisions that only they can make (ADP 6-0, 1-41). Certain control measures may not be delegated: the commander's intent, the mission statement, planning guidance, CCIRs, and EEFIs (ADP 6-0, 3-50).

Application (by analogy): Write a short delegation table and publish it. Containing a single workstation: analyst decides and reports. Disabling a privileged account: shift lead decides. Taking a customer-facing service offline: incident commander with business owner. Contacting police or regulators: designated executive. Give temporary authorities an expiry. Tighten control when the adversary is capable and fast, or when actions must happen at once, such as a coordinated eviction; loosen it for hunting. Revisit the table as the incident changes. The intent, the CCIRs, and the list of what must not leak stay with the incident commander or CISO.

## 5. Expect disciplined initiative, protect it, and watch the risk add up

Disciplined initiative means following orders until they no longer fit the situation, then acting within the commander's intent and reporting when able (ADP 6-0, 1-77). Subordinates must act in the absence of orders, when orders no longer apply, or when an opportunity or threat appears (ADP 6-0, 1-78). They weigh at least whether the benefit outweighs the risk of desynchronizing the whole, and whether the action furthers the intent (ADP 6-0, 1-80). "The main consideration in exercising initiative is the urgency of the situation" (ADP 6-0, 1-81). If time permits, subordinates first communicate their new situation and recommended course of action; they must depart from orders when they cannot contact the commander or time to seize a fleeting opportunity is short (ADP 6-0, 1-81). "If doubt exists about whether to contact their commander or depart from orders and act to seize a fleeting opportunity" (ADP 6-0, 1-81), they should act if they can do so within the intent (ADP 6-0, 1-81). To the greatest extent possible, subordinates report what they intend to do and then act unless specifically denied permission (ADP 6-0, 1-90).

Commanders build this by underwriting good-faith mistakes in training (ADP 6-0, 1-82). The cover has limits: commanders do not underwrite actions outside the intent or poor judgment that endangers life or the mission, and do not tolerate repeated mistakes, failure to learn, or breaches of the Army ethic (ADP 6-0, 2-91).

Risk acceptance belongs with it: "Expecting to avoid all risk is unrealistic and detrimental to mission accomplishment" (ADP 6-0, 1-86), and "Reasonably estimating and intentionally accepting risk is not gambling" (ADP 6-0, 1-87). A series of separate decisions can raise risk in ways the commander does not see, while subordinates close to the change may see it (ADP 6-0, 2-37). Assumptions can change or compound, and it is as much the subordinate's duty to keep higher echelons informed as the higher commander's to seek risk analysis (ADP 6-0, 2-38). During operations, commanders may need to intervene when a subordinate accepts risk that exceeds the expected benefit (ADP 6-0, 2-40).

Application (by analogy): Adopt the "report intent, then act unless stopped" pattern for responders, with a short silence timer for time-critical containment; when there is time, call first. In exercises, reward reasonable decisions that turned out wrong; punishing them teaches people to wait for approval during real incidents. State the limits as plainly: no cover for acting outside the intent, for the same mistake twice, or for legal and ethical breaches such as touching systems you are not authorized to touch or hiding an incident. For accumulating risk, keep one register of exceptions (a delayed patch, a temporary firewall rule, an MFA exemption, a staff cut in the SOC) and make it part of the job of whoever sees the total rise to say so. The same applies in business to discount approvals or supplier exceptions granted one at a time.

## 6. Tie information requirements to decisions, and ask for less

A commander's critical information requirement is specific information "essential to facilitate timely decision making" and is directly tied to a decision (ADP 6-0, 2-77). Commanders keep the number small (ADP 6-0, 2-78). Priority intelligence requirements concern the enemy and environment; friendly force information requirements concern one's own forces (ADP 6-0, 2-79–2-80). Essential elements of friendly information describe what must be protected rather than collected, and they are the first step of operations security (ADP 6-0, 2-81). CCIRs can become irrelevant as the situation changes, so they are reviewed regularly, which also forces a re-check of planning assumptions (FM 3-0, 8-21). Exceptional information is an unexpected event, opportunity, or threat that directly affects success: "It would have been a CCIR if it had been foreseen" (FM 3-0, 8-22).

Doctrine also distinguishes data, information, knowledge, and understanding; "Understanding is knowing enough about the situation to change it by applying action" (ADP 6-0, 2-15–2-20). Excessive information demands burden subordinates and discourage initiative; "At worst, excessive information demands corrupt the trust required for a mission command approach" (ADP 6-0, 3-10). "The key is relevance, not volume" (ADP 6-0, 4-34), and sending incomplete information sooner is better than complete information too late to matter (ADP 6-0, 4-35). Commanders whose climate makes subordinates reluctant to share bad news are likely to be poorly informed and to work from faulty assumptions (ADP 6-0, 3-35).

Application (by analogy): A security dashboard full of metrics is data. Ask leadership which decisions they expect to make (pay or not, notify or not, shut down a service or not) and define the few facts each decision needs. Those are your CCIRs; report them immediately and the rest on schedule, and review them at each incident phase. Tell responders that anything they would have reported had leadership thought to ask (a second intrusion, a regulator's call, a press inquiry) is reported at once. Write EEFIs too: for example, which incident details must not appear in chat channels the attacker may be reading. Thank people for bad news in public; the alternative is a leadership that learns of the breach from the press.

## 7. Use analytics and AI as evidence, and keep the decision

Whether a commander relies on analytics or intuition, the responsibility for the decision rests with the commander, not the analytic tools (ADP 6-0, 2-23). Doctrine describes AI as a tool of decision optimization; to use it well, commanders craft questions as nuanced as their intent, know how the tools were developed, and evaluate the training data, because distortions in training can bias recommendations (ADP 6-0, 2-26–2-27). Leaders need data literacy, the ability to read, understand, and evaluate data (ADP 6-0, 3-13). Analytics has four levels, descriptive, diagnostic, predictive, and prescriptive, each deeper than the last (ADP 6-0, 3-16). Analytics "can provide evidence for a decision, but it is up to leaders to judge the strength of that evidence" (ADP 6-0, 3-20 note).

Application (by analogy): When an AI triage tool or an LLM summary feeds an incident decision, the incident commander owns the decision, not the vendor. Write the question to the tool with the same care as the intent, ask what data the model was trained and tuned on, and label each output by level: "what happened" is not "what will happen" or "what we should do". In business, treat a forecast or a recommended action from a model the same way: evidence to weigh, not a decision already made. Doctrine's statements on AI describe aims, not proven capability; do not cite them as such.

## 8. Protect your own C2 from an attacker who targets it

C2 node planning weighs effectiveness against survivability, and the two often pull against each other: fewer, larger nodes help collaboration but create single points of failure and a high-payoff target, while many smaller nodes survive better but add friction and slow decisions (ADP 6-0, 4-57–4-58). Effective C2 relies on tasks distributed across nodes, since "no single node can perform all the functions simultaneously" (ADP 6-0, 4-59). The enemy treats friendly C2 nodes as high-value targets and conducts systematic counter-C2 operations, so nodes are designed to be temporary and reconfigurable, with dispersion, redundancy, deception, and rapid reconstitution (ADP 6-0, 4-67–4-68). Essential functions and critical data are replicated across nodes so that losing one does not stop C2 (ADP 6-0, 4-77). Continuous communication can let the enemy detect and target leaders, which delegation helps avoid (FM 3-0, 8-12).

Application (by analogy): A capable intruder goes after the defender's EDR console, SIEM, identity provider, and incident chat, because owning them blinds and misleads the response. Map these as your C2 nodes, find the single points of failure (one IdP admin group, one war room, one ticketing system), keep a pre-staged temporary workspace that does not share their identity or network, and replicate the contact list, playbooks, asset inventory, and evidence store. Keep the response quiet in channels the attacker may watch. In a business, the same test applies to decision power concentrated in one executive or one office. All of this stays inside your own systems; deception is a concept here, not a tool against anyone else. See references/c2-resilience.md, and defense-in-depth for the wider defensive design.

## 9. Keep commanding when the systems degrade

Degraded environments include hostile action in cyberspace and space, lack of network resources, and physical conditions created by electromagnetic warfare, adverse weather, or protective equipment; the degradation may not be technological (ADP 6-0, 4-92). Commanders do not rely too heavily on technology; personnel are trained in continuous operations, maintaining the COP, manual information sharing, staff integration and crosstalk, manual running estimates, and C2 node battle drills (ADP 6-0, 4-93). A primary, alternate, contingency, and emergency (PACE) plan provides redundancy; an alternate or contingency method must not rely on the primary, and most units hold one plan toward higher and one toward subordinates (ADP 6-0, 4-94). Even under severely degraded conditions, forces continue to decide and act in the absence of orders, when orders no longer fit, or when unforeseen opportunities arise (ADP 6-0, 4-95). Forces should "assume intermittent rather than continuous connectivity" (FM 3-0, 8-23); shared understanding decays during long outages (FM 3-0, 8-24); and "the senior leader able to communicate must be ready to take charge" (FM 3-0, 8-26).

Sun Tzu notes that controlling a large force is a matter of dividing it and of signs and signals (Sunzi V.1–2).

Application (by analogy): Assume that email, chat, and single sign-on will be unavailable or compromised during a serious incident. Write a PACE plan for the response team in which no fallback uses the same identity provider, one toward leadership and one toward responders. Print the contact list and the intent. Drill a response with the main collaboration tool turned off, and agree that whoever can still reach the most responders takes charge until the incident commander is back.

## 10. Plan for long incidents: continuity and structure

A sleep plan delegates authority to the second in command at set times, because lack of sleep impairs judgment (ADP 6-0, 4-23). Succession of command is specified (ADP 6-0, 4-24), and the second in command stays informed of changes to the commander's visualization and intent so as to assume command at any time (ADP 6-0, 4-25). Span of control does not exceed the commander's ability to command, and it is narrower in fluid situations (ADP 6-0, 4-87); more layers slow information, while flattening widens the span, so commanders balance width and depth (ADP 6-0, 4-88). Commanders task-organize around standing teams where possible (ADP 6-0, 4-90) and do not change the task organization during operations unless the benefits clearly outweigh the costs (ADP 6-0, 4-91).

Application (by analogy): Name a deputy incident commander on day one, brief them on every change of intent, and hand over on a schedule rather than when someone collapses. Keep the number of people reporting directly to the incident commander small, and build workstreams from teams that already work together. Resist reorganizing the response in the middle of containment; reorganize at a phase change. The items in section 4 that cannot be delegated still come back to the incident commander when they return.

## 11. Work with partners and keep stakeholders informed

Doctrine separates command from support and coordination. Designating a support relationship conveys priorities but does not give authority to organize and employ the supporting force (FM 3-0, B-18). Coordinating authority can require consultation but "does not have the authority to compel agreement" (FM 3-0, B-23); in joint planning, a coordinating authority receives no added command authority and convenes forums to plan, assess, and recommend changes (JP 5-0, II-11–II-12). Without a formal command structure, commanders may need to build consensus (JP 5-0, I-26). On the communication side, "trust cannot be built after a crisis occurs" (ADP 3-13, 5-24), and "Other sources will fill an information vacuum" left by leaders who do not communicate (ADP 3-13, 5-50).

Application (by analogy): An MSSP, an IR retainer, a cloud provider, or another business unit is rarely under your command. Write down which relationship each one has, what the contract actually lets you direct, and who settles disputes. A CISO often holds only coordinating authority and has to work through consensus and escalation. See references/partners-and-stakeholders.md for the relationships and for crisis communication.

## 12. Put people where their qualities fit

Musashi compares the general to a master carpenter, who knows the standards of the realm, the province, and the house, and who assigns timber by its quality: straight and knot-free wood for visible pillars, strong wood with a few knots for inner pillars (Go Rin no Sho, Earth: 兵法の道大工にたとへたる事). Sun Tzu advises treating soldiers with humanity while keeping them under firm discipline, and enforcing commands consistently in training (Sunzi IX.43–44).

ADP 3-13 makes information protection every member's task, including discipline in personal media accounts, in operations and at home station (ADP 3-13, 2-69–2-70).

Application (by analogy): Assign roles in an incident by what each person does well, not by title: the calm communicator to the executive bridge, the meticulous one to evidence, the fast one to containment. Make the information discipline rules part of everyone's job at all times, including what not to post on personal accounts.

## 13. In Japanese organizations, know which tradition you are starting from

The Imperial Japanese Army had its own statement of command, the 指揮の要訣 (essentials of command). Its 1926 draft field manual required firm control of subordinate units, timely and appropriate orders under a clear intent, and wide latitude for independent action by immediate subordinate commanders; only in this way, it said, could the force act on the commander's intent, respond to ever-changing situations, and not miss its chances (Sento Koyo Soan, art. 6). The same manual called obscurity and unforeseeable change the normal state of the battlefield, so that seizing the moment depended on the independent judgement of the troops, guided by the superior's intent (Sento Koyo Soan, Koryo art. 5). The 1929 manual kept the first half of the statement but dropped the clause that gave its reason (Sento Koyo, art. 3), and the 1938 manual repeated the 1929 text (Sakusen Yomurei, art. 5).

The 1968 GSDF field manual brought the statement back, replacing "independent action" with "room for discretion", asking for control kept to the necessary minimum, and adding a second item on firm control through good leadership, accurate awareness of the current situation, and supervision of execution; its companion commentary said this did not mean leaving matters to subordinates (Higuchi 2023a). Higuchi reads the 1968 version as resting on the premise that the course of battle can be predicted, and so closer to essentials of management than to delegation (Higuchi 2023a). Comparing it with Boyd's command theory, he argues that centralized and decentralized command need differently trained units, that an organization cannot switch between them when communications fail, and that it should set its way of command by the event that matters most to it (Higuchi 2023b). These are the views of one officer, published by the GSDF Training Evaluation Research and Development Command as personal views (Higuchi 2023a).

Set this beside ADP 6-0: the 1926 reasoning, uncertainty as the normal state and initiative to seize fleeting opportunities, is close to mission command's (ADP 6-0, 1-37, 1-81). Higuchi's point that units cannot switch to decentralized command only when communications fail sits uneasily with treating mission command as the answer to degraded environments (ADP 6-0, 4-95); both agree that the capacity has to be built before it is needed (ADP 6-0, 1-53–1-56).

Application (by analogy): Before introducing delegation in a Japanese company or SOC, ask which premise the organization actually holds: that incidents and markets can be predicted and managed by plan, or that they cannot. An organization trained on approval chains that is told to "use discretion" tends to produce centralized command with looser control, not mission command. Design command for the event that matters most (a major incident or a market shock), not for routine administration, and rehearse it before it is needed. See references/japanese-command-tradition.md.

## Output

When you use this skill, return:

1. A check of the seven principles, with gaps
2. A commander's intent (purpose, key tasks with their purpose, end state)
3. A delegation table: who decides what, for how long, and what stays with leadership
4. Limits on initiative and on underwriting mistakes, and how accumulating risk is reported
5. CCIRs tied to decisions, a rule for exceptional information, and EEFIs
6. How analytics or AI outputs are used and who owns the decision
7. A map of your own C2 nodes, their single points of failure, and a PACE plan that does not depend on a single system
8. A continuity plan for long incidents (deputy, handovers, span of control)
9. The relationship with each partner or vendor, and a stakeholder communication plan
10. For a Japanese organization, which premise about predictability it holds and what that means for delegation

Mark doctrinal and classical statements with their source, and mark each application as "Application (by analogy)".

## Related skills

- initiative-and-tempo: why decentralization matters for tempo
- campaign-design: to connect intent with the campaign's end state and unity of effort with partners
- defense-in-depth: for the defensive actions being delegated and for protecting the systems your response depends on
- planning-and-decision: for assumptions, courses of action, risk decisions, decision support, running estimates, and assessment plans
- security-team-leadership and scarce-capability-operations (military-sciences-skills): for leadership research and for allocating scarce capability

## Source

- Headquarters, Department of the Army. ADP 6-0 *Command and Control* (7 July 2026); ADP 3-13 *Information* (27 November 2023); FM 3-0 *Operations* (21 March 2025). Approved for public release; distribution is unlimited.
- Joint Chiefs of Staff. JP 5-0 *Joint Planning* (1 December 2020). Cited by page. Approved for public release; distribution is unlimited.
- 陸軍省『戦闘綱要草案』(1926), 『戦闘綱要』(1929), 『作戦要務令 綱領、総則及第一部』(1938). Public domain. National Diet Library Digital Collections, PIDs 917148, 1457979, 1438366 (internet-public); cited by article.
- 樋口俊作「『指揮の要訣』に見る陸上自衛隊の指揮の出発点 －『指揮の要訣』100年を迎えて－」(Higuchi 2023a, posted 12 September 2023) and 「同 その2 －ジョン・ボイドの指揮理論－」(Higuchi 2023b, posted 28 September 2023), 陸上自衛隊教育訓練研究本部「記事等」. The author's personal views. The 1968 野外令第1部 (NDL PID 2527259, p. 13; available through the NDL transmission service) is cited as quoted there.
- Sun Tzu, *The Art of War*, translated by Lionel Giles (1910). Public domain.
- 宮本武蔵『五輪書』. Public domain. Checked against 国民思想叢書 必要篇 (1931), National Diet Library Digital Collections.
- The applications to cybersecurity and business are this repository's own analogies, not statements of the sources.
