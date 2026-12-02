---
name: mission-command
description: Use when deciding how much to delegate and how to give direction, such as writing intent for an incident response, designing SOC or CSIRT escalation and approval rules, setting critical information requirements for leadership, planning command when communications are degraded, or decentralizing a business unit, using the mission command doctrine of ADP 6-0, Sun Tzu, and Go Rin no Sho.
---

# Mission command

ADP 6-0 defines mission command as "the Army's approach to command and control that empowers subordinate decision making and decentralized execution appropriate to the situation" (ADP 6-0, 1-37). It rests on the view that war is chaotic and uncertain, that no plan covers every possibility, and that "No single person is ever sufficiently informed to make every important decision" (ADP 6-0, 1-37). The 2026 edition calls the doctrinal answer to operating with degraded communications mission command itself (ADP 6-0, 4-95).

This skill applies mission command to security operations and to businesses. Doctrine and classics are stated as they are; applications are marked "Application (by analogy)".

## When to use it

- Writing the commander's intent for an incident or a security campaign
- Deciding what analysts and responders may do without approval
- Setting what leadership must be told immediately (critical information requirements)
- Planning how to keep working when email, chat, or the identity system is down
- Moving decisions closer to the people who see the situation, in a SOC or in a business

The security-team-leadership skill in military-sciences-skills covers leadership research and team dynamics, and scarce-capability-operations covers centralizing scarce capability. This skill focuses on the mechanics of direction and delegation.

## 1. Use the seven principles as a checklist for readiness

Mission command is enabled by seven principles: competence, mutual trust, shared understanding, commander's intent, mission orders, disciplined initiative, and risk acceptance (ADP 6-0, 1-49).

- Competence: commanders assess subordinates' competence, and that assessment sets how much trust they can extend (ADP 6-0, 1-50).
- Mutual trust: built over time through shared experience; there are few shortcuts (ADP 6-0, 1-53–1-56). A basic level of trust can also come from a common doctrine and language (ADP 6-0, 1-57).
- Shared understanding: "Collaboration is more than coordination" (ADP 6-0, 1-60); commanders may learn from the most junior subordinate (ADP 6-0, 1-61); "understanding what outcome to achieve is more important than agreement on how to achieve it" (ADP 6-0, 1-63).
- Commander's intent, mission orders, disciplined initiative, and risk acceptance: see sections 2–5.

Application (by analogy): Before decentralizing a SOC or an incident response team, check each principle honestly. If competence is uneven, delegate by person, not by role. If trust is low, build it in exercises before a real incident. A common playbook vocabulary across shifts and partners is a cheap way to raise baseline trust.

## 2. Write intent that survives when the plan does not

The commander's intent is a clear and concise expression of the purpose of an operation and the desired objectives and military end state (ADP 6-0, 1-64). It nests within the intent two levels up (ADP 6-0, 1-64), must be easy to remember and understood two echelons down (ADP 6-0, 1-65), and includes the purpose, key tasks, and end state (ADP 6-0, 1-66–1-68). Key tasks are what the force as a whole must do, and subordinates fall back on them when the concept of operations no longer fits (ADP 6-0, 1-67). Commanders write their own intent and deliver it in person when possible (ADP 6-0, 1-69).

Application (by analogy): An incident intent might read: "Purpose: keep customer payments running and stop data leaving. Key tasks: protect the payment system and the backup environment; preserve evidence; keep regulators informed on time. End state: attacker access removed, payments uninterrupted, notification obligations met." With this, a responder at 3 a.m. can decide whether to cut off a server without calling anyone.

## 3. Issue mission orders, not scripts

Mission orders "emphasize to subordinates the results to be attained, not how they are to achieve them" (ADP 6-0, 1-71). They are not a separate type of order but a way of writing orders (ADP 6-0, 1-71 note). They never repeat what standard operating procedures already cover (ADP 6-0, 1-73), and the level of detail depends on the situation; some phases need tight control (ADP 6-0, 1-74). Using mission orders does not remove supervision; commanders remain responsible (ADP 6-0, 1-76).

Sun Tzu lists three ways a ruler brings misfortune on an army: ordering advances or retreats it cannot carry out, governing an army like a kingdom, and placing officers without regard to circumstances (Sunzi III.12–15). Among his five essentials for victory is military capacity that is "not interfered with by the sovereign" (Sunzi III.17).

Application (by analogy): A tasking such as "reimage these 40 hosts by Friday" is a script. "Remove the attacker from the finance network by Friday; the payment servers must stay online" is a mission order. Executives who direct technical steps during an incident without knowing what the team can do are, in Sun Tzu's terms, hobbling the army. Agree in advance which decisions belong to leadership and which to the responders.

## 4. Set the level of control on purpose

Commanders give subordinates "the greatest freedom of action equal to the level of acceptable risk" (ADP 6-0, 1-47). Factors include the mission variables, the integration required, constraints from higher, risk, legal and ethical ambiguity, rules of engagement, cohesion, training, trust, and shared understanding (ADP 6-0, 1-47). Operations that need close synchronization, such as a breach or an air assault, need tighter control; a pursuit offers more room for initiative (ADP 6-0, 1-48). Commanders delegate authority but cannot delegate responsibility (ADP 6-0, 1-43), and they identify decisions that only they can make (ADP 6-0, 1-41).

Application (by analogy): Write a short delegation table. Containing a single workstation: analyst decides and reports. Disabling a privileged account: shift lead decides. Taking a customer-facing service offline: incident commander with business owner. Contacting police or regulators: designated executive. Tighten control for actions that must happen simultaneously, such as a coordinated eviction, and loosen it for hunting.

## 5. Expect disciplined initiative, and protect it

Disciplined initiative means following orders until they no longer fit the situation, then acting within the commander's intent and reporting when possible (ADP 6-0, 1-77). Subordinates must act in the absence of orders, when orders no longer apply, or when an opportunity or threat appears (ADP 6-0, 1-78). They weigh whether the benefit outweighs the risk of desynchronizing the whole, and whether the action furthers the intent (ADP 6-0, 1-80). "If doubt exists ... subordinates should act if they can do so within their commander's intent" (ADP 6-0, 1-81). Subordinates report what they intend to do and then act unless told otherwise (ADP 6-0, 1-90). Commanders build this by underwriting good-faith mistakes in training (ADP 6-0, 1-82).

Risk acceptance belongs with it: "Expecting to avoid all risk is unrealistic" (ADP 6-0, 1-86), and "Reasonably estimating and intentionally accepting risk is not gambling" (ADP 6-0, 1-87).

Application (by analogy): Adopt the "report intent, then act unless stopped" pattern for responders, with a short silence timer for time-critical containment. In exercises, reward reasonable decisions that turned out wrong; punishing them teaches people to wait for approval during real incidents.

## 6. Tie information requirements to decisions

A commander's critical information requirement is specific information "essential to facilitate timely decision making" and is directly tied to a decision (ADP 6-0, 2-77). Commanders keep the number small (ADP 6-0, 2-78). Priority intelligence requirements concern the enemy and environment; friendly force information requirements concern one's own forces (ADP 6-0, 2-79–2-80). Essential elements of friendly information describe what must be protected rather than collected, and they are the first step of operations security (ADP 6-0, 2-81).

Doctrine also distinguishes data, information, knowledge (tacit and explicit), and understanding; "Understanding is knowing enough about the situation to change it by applying action" (ADP 6-0, 2-15–2-20).

Application (by analogy): A security dashboard full of metrics is data. Ask leadership which decisions they expect to make (pay or not, notify or not, shut down a service or not) and define the few facts each decision needs. Those are your CCIRs; report them immediately and the rest on schedule. Write EEFIs too: for example, which incident details must not appear in chat channels the attacker may be reading.

## 7. Prepare to command with degraded systems

Doctrine warns against over-reliance on technology and asks that personnel be trained in analog and manual processes, including maintaining the common picture, manual information sharing, and command post battle drills (ADP 6-0, 4-93). A primary, alternate, contingency, and emergency (PACE) plan provides redundancy, and an alternate or contingency method must not rely on the primary (ADP 6-0, 4-94). In the end, the answer is mission command: forces keep deciding and acting without orders (ADP 6-0, 4-95).

Sun Tzu notes that controlling a large force is a matter of dividing it and of signs and signals (Sunzi V.1–2).

Application (by analogy): Assume that email, chat, and single sign-on will be unavailable or compromised during a serious incident. Write a PACE plan for the response team in which no fallback uses the same identity provider. Print the contact list and the intent. Drill a response with the main collaboration tool turned off.

## 8. Put people where their qualities fit

Musashi compares the general to a master carpenter, who knows the standards of the realm, the province, and the house, and who assigns timber by its quality: straight and knot-free wood for visible pillars, strong wood with a few knots for inner pillars (Go Rin no Sho, Earth: 兵法の道大工にたとへたる事). Sun Tzu advises treating soldiers with humanity while keeping them under firm discipline, and enforcing commands consistently in training (Sunzi IX.43–44).

ADP 3-13 makes information protection every member's task, including discipline in personal media accounts (ADP 3-13, 2-69–2-70).

Application (by analogy): Assign roles in an incident by what each person does well, not by title: the calm communicator to the executive bridge, the meticulous one to evidence, the fast one to containment. Make the information discipline rules part of everyone's job, including what not to post on personal accounts during an incident.

## Output

When you use this skill, return:

1. A check of the seven principles, with gaps
2. A commander's intent (purpose, key tasks, end state)
3. A delegation table: who decides what, and what stays with leadership
4. CCIRs tied to decisions, and EEFIs
5. A PACE plan that does not depend on a single system
6. How initiative will be trained and protected

Mark doctrinal and classical statements with their source, and mark each application as "Application (by analogy)".

## Related skills

- initiative-and-tempo: why decentralization matters for tempo
- campaign-design: to connect intent with the campaign's end state
- defense-in-depth: for the defensive actions being delegated
- security-team-leadership and scarce-capability-operations (military-sciences-skills): for leadership research and for allocating scarce capability

## Source

- Headquarters, Department of the Army. ADP 6-0 *Command and Control* (7 July 2026); ADP 3-13 *Information* (27 November 2023). Approved for public release; distribution is unlimited.
- Sun Tzu, *The Art of War*, translated by Lionel Giles (1910). Public domain.
- 宮本武蔵『五輪書』. Public domain. Checked against 国民思想叢書 必要篇 (1931), National Diet Library Digital Collections.
- The applications to cybersecurity and business are this repository's own analogies, not statements of the sources.
