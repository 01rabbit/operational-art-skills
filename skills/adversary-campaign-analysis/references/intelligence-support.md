# Intelligence support to adversary campaign analysis

This reference expands section 10 of SKILL.md. It covers the intelligence process, product categories, analytic standards, the line between machine processing and human judgment, intelligence support to protection, and oversight, all from ADP 2-0 (1 October 2026) unless marked otherwise. Collection is described at the level of requirements and oversight only.

## 1. The process and its feedback loop

The intelligence process steps are plan and direct, collect, process and exploit, analyze and produce, disseminate and integrate, and evaluate and provide feedback. They overlap, occur simultaneously rather than strictly in sequence, and recur as the mission demands (ADP 2-0, 4-4).

| Step | Doctrine (short) | Application (by analogy) |
|---|---|---|
| Plan and direct | Determine and prioritize intelligence requirements, prepare collection and production plans, and issue requests (ADP 2-0, 4-5); collaboration enriches analysis and brings in different points of view (ADP 2-0, 4-7) | Start from the questions leadership needs answered, ranked, not from the feeds you happen to have |
| Collect | Review all available collection assets and inventory their capabilities against requirements (ADP 2-0, 4-8); sensors are in constant receive mode and their data still needs processing and analysis, with data validation and cross-cueing (ADP 2-0, 4-9); tasking collection assets is the commander's authority, usually delegated to operations, and the intelligence staff informs requirements but does not task assets (ADP 2-0, 4-10) | List what your logs, EDR, and partners can actually answer. The CTI team states requirements; the owners of systems decide telemetry changes |
| Process and exploit | Processing may integrate AI/ML to structure and refine raw data (ADP 2-0, 4-13); information must be evaluated and corroborated for reliability, validity, and relevance, but time-sensitive information must reach the commander quickly when the mission dictates (ADP 2-0, 4-14) | Automate parsing and enrichment, but mark which items are corroborated and which are not |
| Analyze and produce | Predictive analysis identifies threat activities and trends; indicators for each threat course of action, threat characteristics, and threat models form the basis of analysis (ADP 2-0, 4-16). "A timely, accurate answer that meets the commander's requirements is better than a more detailed answer that is late" (ADP 2-0, 4-18 note) | Tie every indicator to a hypothesized course of action. Send the short accurate answer before the incident decision, not the full report after it |
| Disseminate and integrate | Plan the intelligence architecture so products reach higher, adjacent, and subordinate echelons; consider latency and bandwidth (ADP 2-0, 4-20); the plan includes provisions for sharing with partners (ADP 2-0, 4-21) | Decide in advance who receives what, through which channel, including ISACs and vendors, and what still works if email is compromised |
| Evaluate and provide feedback | Assessments help redirect collection and identify threat deception and denial efforts (ADP 2-0, 4-24); assessing collection requires knowledge of threat doctrine, patterns, and projected courses of action (ADP 2-0, 4-25); feedback on disseminated products informs later collection (ADP 2-0, 4-11) | Ask consumers whether a product changed a decision, and retire feeds that never do |

## 2. Product categories

Intelligence products generally fall into eight overlapping categories (ADP 2-0, 3-3). Three map most directly onto CTI:

- Warning intelligence detects and reports time-sensitive information that forewarns of hostile actions, and for the Army includes the threat's use of new capabilities or first use of significant existing capabilities, tactics, or courses of action (ADP 2-0, 3-3).
- Current intelligence gives concise, objective reporting on the current situation, where "current" is relative to the decision maker's time sensitivity (ADP 2-0, 3-3).
- Estimative intelligence describes capabilities and intentions and forecasts "the full range of alternative future situations in relative order of probability" (ADP 2-0, 3-3).

Application (by analogy): A first sighting of a technique against your sector is warning; the weekly brief is current; the annual threat outlook for the board, or a forecast of how a competitor will respond to your product launch, is estimative and should present alternatives in order of probability rather than one story.

## 3. Uncertainty and analytic standards

Producing and integrating intelligence is an art, not an exact science, and there is always some uncertainty (ADP 2-0, 3-2). Products should, as much as possible, adhere to IC analytic standards such as ICD 203, which are valid at operational and tactical levels too (ADP 2-0, 3-6). Joint doctrine adds that intelligence products should be free from analytical error and organizational bias and should consider all reasonable alternative interpretations, and that red teams should be used in drafting them (JP 5-0, J-7).

Application (by analogy): State confidence and its basis, separate what was observed from what was inferred, and show the alternative you rejected and why. Have someone outside the authoring team challenge an attribution before it is published.

## 4. Multidiscipline intelligence and combat information

Multidiscipline intelligence integrates information from all relevant sources; it takes longer to produce but is more reliable and less susceptible to deception than single-source intelligence, and fusion consolidates, combines, and correlates information (ADP 2-0, 5-12). Intelligence is preferable when possible because analysis accounts for denial, deception, and disinformation, but combat information, too perishable to be processed first, is sometimes vital for immediate decisions (ADP 2-0, 1-15).

Application (by analogy): A live EDR alert during an intrusion is combat information: act on it within your own environment. Attribution, campaign assessment, and anything you will say publicly should rest on several independent sources, because a single feed is the easiest thing for an adversary to deceive. The tension with timeliness in section 1 is real; say which kind of product you are giving.

## 5. Where machines stop and human judgment starts

Processing, exploitation, and dissemination will increasingly rely on AI/ML to structure and fuse data; analysis and exploitation is enabled and accelerated by those tools, but critical thinking and contextual understanding fundamentally require human judgment (ADP 2-0, 1-5). Practitioners need data literacy, and data must be visible, accessible, understandable, linked, trustworthy, interoperable, and secure (ADP 2-0, 4-13 note). Exploitation uses human-machine teaming (ADP 2-0, 4-14).

Application (by analogy): Let an AI tool cluster reports, extract indicators, translate, and draft summaries. Keep judgments of intent, attribution, and what to tell leadership with a named analyst, and record which conclusions came from the tool. Treat the tool's inputs as data that an adversary can poison or manipulate.

## 6. Knowing how the threat sees you

The intelligence task of support to protection commits collection resources to understand the threat's sensing capabilities, targeting priorities, and objectives, so that the staff knows how the threat sees and understands friendly forces (ADP 2-0, Table 5-2). Joint doctrine likewise asks planners to envision how friendly forces and actions appear from the threat's viewpoint (JP 5-0, IV-24).

Application (by analogy): Review what your public footprint tells an attacker: exposed services, job postings that name your tools, leaked credentials reported to you, executives' public profiles. A competitor reads your hiring and patent filings the same way. Limit the review to your own assets and to information you may lawfully access.

## 7. Collaboration and reach

Collaboration is the central principle of conducting analysis across intelligence organizations (ADP 2-0, 1-29). Intelligence reach is proactive and rapid access to, support from, and collaboration with other units and agencies, unconstrained by geography, echelon, or command (ADP 2-0, 1-30).

Application (by analogy): Sector ISACs, CERTs, vendors' threat teams, and law enforcement liaison are your reach. Agree on sharing rules and formats before an incident.

## 8. Oversight

Intelligence operations adhere to regulations and directives implementing oversight, and commanders consult legal advisers about unclear areas (ADP 2-0, 2-15). Technical authorities are the applicable laws, policies, and regulations that guide intelligence work (ADP 2-0, 5-19), and technical authority and technical control "neither constitute nor bypass command authorities" (ADP 2-0, 5-22).

Application (by analogy): CTI, OSINT, employee monitoring, and competitive intelligence each have legal and privacy limits. Decide in advance who approves collection in gray areas, such as handling leaked data or researching a competitor's staff, and keep that approval with management and counsel rather than with the analyst who wants the data.
