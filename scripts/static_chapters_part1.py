"""
Textbook-grade Static_DNA Chapters — Part 1 (Polity, Economy, Geography & Environment).
Written in standard UPSC/APSC reference style (Laxmikanth, NCERT, Ramesh Singh,
GC Leong, Shankar IAS) with everyday-life intuition, exact provisions,
comparisons, Prelims traps, and Mains analytical frameworks.
"""

CHAPTERS_PART_1 = [
    # =========================================================================
    # POLITY & CONSTITUTION (9 Chapters)
    # =========================================================================
    {
        "id": "S_POL_FR_PREVENTIVE",
        "subj": "Static Polity",
        "pillar": "Constitutional Framework & Rights",
        "cluster": "Fundamental Rights & Personal Liberty",
        "staticType": "articles",
        "title": "Fundamental Rights (Art. 21–22) & Preventive Detention (NSA / UAPA)",
        "ncert": "M. Laxmikanth — Ch. 8 (Fundamental Rights) · NCERT Class 11 Indian Constitution at Work — Ch. 2",
        "keywords": ["national security act", "preventive detention", "article 22", "article 21", "habeas corpus", "uapa", "personal liberty", "detention", "fundamental right"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "Punitive vs. Preventive Detention: Normal arrest (punitive detention) happens AFTER a person commits a crime and faces trial. Preventive detention locks someone up BEFORE any crime is committed, based solely on executive suspicion that they might threaten public order or national security.",
                    "Everyday Analogy: Think of punitive detention as issuing a challan after someone jumps a red light, whereas preventive detention is seizing someone's car keys beforehand because the police strongly suspect they plan to drive dangerously—hence strict constitutional guardrails are essential to prevent abuse.",
                    "Right to Life (Article 21): Guarantees not merely animal existence, but life with human dignity—covering privacy (Puttaswamy), clean environment, livelihood, speedy trial, and shelter."
                ]
            },
            {
                "heading": "Constitutional Architecture (Articles 21 & 22)",
                "bullets": [
                    "Article 21: 'No person shall be deprived of his life or personal liberty except according to procedure established by law.' Available to BOTH citizens and foreigners.",
                    "A.K. Gopalan (1950) vs. Maneka Gandhi (1978): Gopalan read Art. 21 narrowly (any validly enacted law suffices). Maneka Gandhi revolutionized Indian law by introducing substantive 'Due Process'—any law curbing liberty must be 'fair, just, and reasonable' and pass the Golden Triangle test (Articles 14, 19, and 21).",
                    "Article 22(1)–(2) (Ordinary Arrest Safeguards): Right to be informed of grounds of arrest, right to consult a lawyer, and mandatory production before a Magistrate within 24 hours (excluding travel time).",
                    "Article 22(3)–(7) (Preventive Detention Exceptions): Explicitly denies Art. 22(1)–(2) rights to preventive detainees, but requires: (i) max 3 months detention unless an Advisory Board of High Court-qualified judges approves extension; (ii) earliest communication of grounds (except facts against public interest); (iii) earliest opportunity to make a representation."
                ]
            },
            {
                "heading": "National Security Act (NSA), 1980 & Statutory Provisions",
                "bullets": [
                    "Empowering Authority: Both Central and State Governments (and District Magistrates / Police Commissioners when authorized) can issue preventive detention orders.",
                    "Grounds: Preventing acts prejudicial to defence of India, foreign relations, security of India/State, maintenance of public order, or maintenance of essential supplies and services.",
                    "Duration & Review: Maximum detention is 12 months (can be revoked/modified earlier). Grounds must ordinarily be communicated within 5 days (up to 15 days in exceptional cases with written reasons). Detainee has NO right to legal counsel before the Advisory Board.",
                    "Legislative Competence (7th Schedule): Parliament has exclusive power over preventive detention for Defence, Foreign Affairs, and Security of India (Union List); both Parliament and States share power for State Security, Public Order, and Essential Supplies (Concurrent List)."
                ]
            },
            {
                "heading": "Prelims Traps & Key Distinctions",
                "bullets": [
                    "Trap 1 — 'Public Order' vs. 'Law and Order': The Supreme Court (Ram Manohar Lohia case) clarified that 'Law and Order' is the widest circle (e.g., an individual assault); 'Public Order' affects the community at large; 'Security of State' is the innermost circle. Ordinary crimes CANNOT be used to invoke NSA.",
                    "Trap 2 — 44th Amendment (1978): Attempted to shorten maximum preventive detention without Advisory Board approval from 3 months to 2 months, but this specific provision was NEVER notified into force—so 3 months still applies!",
                    "Trap 3 — Availability to Non-Citizens: Articles 14, 20, 21, 21A, 22, 23, 24, 25–28 apply to BOTH citizens and foreigners (except enemy aliens under Art. 22(3))."
                ]
            },
            {
                "heading": "Mains Analytical Dimensions",
                "bullets": [
                    "Constitutional Tension: Balances collective security (preventing riots, terrorism, hoarding) against individual liberty and protection from arbitrary executive overreach.",
                    "Judicial Safeguards: High Courts and Supreme Court regularly quash NSA orders via Writ of Habeas Corpus (Art. 226/32) when authorities apply it mechanically to suppress dissent or ordinary criminal cases.",
                    "Way Forward: Strict judicial scrutiny of subjective satisfaction, mandatory compensation for unlawful detention, and clear statutory demarcation between routine policing and national security threats."
                ]
            }
        ]
    },
    {
        "id": "S_POL_DELIMITATION",
        "subj": "Static Polity",
        "pillar": "Constitutional Framework & Rights",
        "cluster": "Parliament, Elections & Delimitation",
        "staticType": "articles",
        "title": "Delimitation, Seat Allocation & Women's Reservation (Art. 81, 82, 170, 334A)",
        "ncert": "M. Laxmikanth — Ch. 23 (Parliament) & Ch. 73 (Elections) · NCERT Class 11 Indian Constitution at Work — Ch. 3",
        "keywords": ["delimitation", "article 82", "article 81", "article 170", "article 334a", "women's reservation", "106th amendment", "131st amendment", "132nd amendment", "gerrymandering"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "What is Delimitation? Literally the act of fixing limits/boundaries of territorial constituencies for Lok Sabha and State Assemblies so that every citizen's vote carries roughly equal weight ('One Person, One Vote, One Value').",
                    "Everyday Analogy: Imagine two classrooms sharing 10 school prefects. If Classroom A grows from 30 to 90 students while Classroom B stays at 30, keeping 5 prefects each means Classroom B students have 3× the voting power. Delimitation redraws representation after every Census—but in India, it triggers a sharp federal dilemma because southern/smaller states controlled population growth faster than northern states.",
                    "Gerrymandering: Politically motivated redrawing of constituency boundaries to unfairly favour a ruling party—India prevents this by vesting delimitation in an independent, statutory Delimitation Commission."
                ]
            },
            {
                "heading": "Constitutional Articles & Evolution of the Seat Freeze",
                "bullets": [
                    "Article 81 & 170: Fix maximum composition of Lok Sabha (550 elected: 530 States + 20 UTs) and State Assemblies (60 to 500, with exemptions for smaller states like Sikkim/Goa/Mizoram) and require uniform population-to-seat ratio.",
                    "Article 82 & 327: Mandate readjustment of seats and constituency boundaries after every Census through a Delimitation Act enacted by Parliament.",
                    "42nd Amendment (1976): Froze inter-state Lok Sabha seat allocation at 1971 Census levels until 2000 so states implementing family planning wouldn't lose parliamentary clout.",
                    "84th Amendment (2001): Extended the inter-state seat freeze until the first Census taken after 2026 (while allowing internal boundary redrawing).",
                    "87th Amendment (2003): Permitted redrawing of constituencies WITHIN states based on the 2001 Census without changing total seats allotted to each state.",
                    "106th Amendment Act (2023) / Article 334A (Nari Shakti Vandan Adhiniyam): Reserves 1/3rd (33%) of seats for women in Lok Sabha, State Assemblies, and Delhi Assembly (including 1/3rd within SC/ST quotas under Art. 330/332), effective AFTER the next Census and delimitation exercise for a 15-year sunset period."
                ]
            },
            {
                "heading": "Delimitation Commission: Structure & Powers",
                "bullets": [
                    "Constituted 4 times in India: 1952, 1963, 1973, and 2002 (plus a separate J&K Delimitation Commission in 2020–22).",
                    "Composition: Headed by a retired Supreme Court Judge, with the Chief Election Commissioner (or nominee) and respective State Election Commissioners as ex-officio members.",
                    "Finality of Orders (Article 329): Orders of the Delimitation Commission have the force of law and CANNOT be challenged in any court of law; even Parliament/State Legislatures cannot modify them once laid before the House."
                ]
            },
            {
                "heading": "Prelims Traps & Key Distinctions",
                "bullets": [
                    "Trap 1 — Constitutional vs. Statutory: Delimitation is mandated by the Constitution (Art. 82), but the Delimitation Commission itself is a STATUTORY body created by an Act of Parliament.",
                    "Trap 2 — Women's Reservation Scope: Article 334A applies to Lok Sabha, State Legislative Assemblies, and NCT of Delhi—it does NOT apply to Rajya Sabha or State Legislative Councils!",
                    "Trap 3 — Special Amendment Ratification (Art. 368): Changes affecting representation of States in Parliament require a Special Majority in Parliament PLUS ratification by at least half of State Legislatures (14 of 28)."
                ]
            },
            {
                "heading": "Mains Analytical Dimensions",
                "bullets": [
                    "Federal Equity vs. Democratic Equality: Pure population-based delimitation rewards higher fertility states (UP, Bihar) and reduces political share of demographically stabilized states (Tamil Nadu, Kerala, Assam's indigenous regions).",
                    "Possible Solutions: Expanding total Lok Sabha seats while freezing inter-state percentage shares, empowering Rajya Sabha with equal state representation, or using composite indices weighting governance/fertility stabilization."
                ]
            }
        ]
    },
    {
        "id": "S_POL_PARLIAMENT_ANTIDEF",
        "subj": "Static Polity",
        "pillar": "Constitutional Framework & Rights",
        "cluster": "Parliament, Elections & Delimitation",
        "staticType": "articles",
        "title": "Parliamentary System, Lawmaking, Anti-Defection (10th Schedule) & Whips",
        "ncert": "M. Laxmikanth — Ch. 23 (Parliament) & Ch. 66 (Anti-Defection Law) · NCERT Class 11 Indian Constitution at Work — Ch. 5",
        "keywords": ["anti-defection", "tenth schedule", "10th schedule", "whip", "52nd amendment", "kihoto hollohan", "speaker", "parliament", "money bill", "finance bill", "privilege", "session"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "Why a Parliamentary System? India chose the Westminster model where the Executive (PM & Council of Ministers) is drawn from and collectively responsible to the Legislature (Lok Sabha, Art. 75), prioritizing daily accountability over strict separation of powers.",
                    "Why Anti-Defection Law? In the 1960s–70s, 'Aaya Ram, Gaya Ram' horse-trading toppled elected governments overnight. The Tenth Schedule locks legislators to the party ticket on which voters elected them.",
                    "What is a Whip? Derived from fox-hunting ('whipper-in'), a party Whip acts as floor manager issuing 1-line (informational), 2-line (attendance), or 3-line (mandatory vote as directed—violating it triggers disqualification!) directives."
                ]
            },
            {
                "heading": "Tenth Schedule & Key Constitutional Provisions",
                "bullets": [
                    "52nd Amendment (1985): Inserted the Tenth Schedule. Disqualification applies if a member: (a) voluntarily gives up party membership (even without formal resignation—inferred from conduct); (b) votes/abstains contrary to party whip without prior permission (unless condoned within 15 days).",
                    "Independent & Nominated Members: An Independent MP/MLA is disqualified if they join ANY political party later. A Nominated member may join a party within 6 months of taking seat, but NOT after 6 months.",
                    "91st Amendment (2003): Abolished the 1/3rd 'split' loophole and capped Council of Ministers at 15% of Lok Sabha/Assembly strength. Only a 'merger' of at least 2/3rd of the legislature party is now exempt.",
                    "Money Bill (Art. 110) vs. Financial Bill (Art. 117): A Money Bill deals ONLY with Art. 110 matters (taxation, Consolidated Fund, borrowing), needs President's prior recommendation, can be introduced ONLY in Lok Sabha, and Rajya Sabha can hold it for at most 14 days with NO joint sitting."
                ]
            },
            {
                "heading": "Landmark Supreme Court Doctrines",
                "bullets": [
                    "Kihoto Hollohan Case (1992): Upheld the Tenth Schedule; held that the Presiding Officer (Speaker/Chairman) acts as a 'Tribunal' when deciding disqualification, so their decision IS subject to Judicial Review (Art. 226/136) on grounds of mala fides, perversity, or violation of natural justice—but courts cannot intervene BEFORE the Speaker decides.",
                    "Keisham Meghachandra Singh Case (2020): Directed Speakers to decide disqualification petitions within a reasonable period (normally 3 months) and suggested Parliament create an independent tribunal headed by a retired judge."
                ]
            },
            {
                "heading": "Prelims Traps & Key Distinctions",
                "bullets": [
                    "Trap 1 — Whip Is NOT in the Constitution: Neither the Constitution nor the Rules of Procedure of Parliament mention the office of 'Whip'—it is based on parliamentary convention!",
                    "Trap 2 — Presidential Elections & Whips: Parties CANNOT issue binding whips in Presidential or Vice-Presidential elections (secret ballot), nor in Rajya Sabha elections (though open ballot applies in RS polls, violating party preference doesn't trigger 10th Schedule disqualification per Kuldip Nayar case).",
                    "Trap 3 — Speaker's Exemption: A Presiding Officer (Speaker/Deputy Speaker) who resigns from their party to remain impartial and rejoins after leaving office is EXEMPT from disqualification."
                ]
            },
            {
                "heading": "Mains Analytical Dimensions",
                "bullets": [
                    "Criticism of Anti-Defection Law: Reduces MPs to 'rubber stamps' of party high commands, stifling honest policy debate on ordinary bills.",
                    "Reforms Suggested (Dinesh Goswami & Law Commission): Limit binding whips ONLY to No-Confidence Motions and Money Bills (where government survival is at stake), and transfer disqualification decisions from partisan Speakers to the President/Governor acting on ECI advice (like Art. 103)."
                ]
            }
        ]
    },
    {
        "id": "S_POL_FEDERALISM_ART3",
        "subj": "Static Polity",
        "pillar": "Constitutional Framework & Rights",
        "cluster": "Federalism, States & Governor",
        "staticType": "articles",
        "title": "Federalism, Article 3 (State Reorganisation), Governor (Art. 200) & Centre–State Ties",
        "ncert": "M. Laxmikanth — Ch. 5 (Union & Territory), Ch. 14–15 (Centre–State) & Ch. 30 (Governor) · NCERT Class 11 — Ch. 7",
        "keywords": ["article 3", "renaming", "governor", "article 200", "article 356", "federalism", "inter-state", "statehood", "president's rule", "seventh schedule", "cooperative federalism"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "Why 'Indestructible Union of Destructible States' (Article 1)? Unlike the USA (where independent states voluntarily formed a federation and cannot be split without their consent), India's Union came first—giving the Centre flexibility to reorganize states linguistically or administratively without breaking national unity.",
                    "Everyday Analogy: Think of Indian federalism like a family business with branch offices: each branch (State) runs daily operations independently (police, agriculture, public health), while headquarters (Union) handles defence, currency, and foreign policy—and can split or rename a branch if needed.",
                    "Asymmetric Federalism: Not all states have identical powers—special provisions under Articles 371A–J (e.g., Nagaland, Assam, Mizoram) and the Sixth Schedule protect indigenous customs and local governance."
                ]
            },
            {
                "heading": "Key Constitutional Provisions",
                "bullets": [
                    "Article 3 (Formation/Renaming of States): Parliament can form a new state, alter area/boundaries, or rename a state via a SIMPLE MAJORITY (not Art. 368!). Two conditions: (i) Prior recommendation of the President; (ii) President must refer the bill to the concerned State Legislature for its views within a specified time—though Parliament is NOT bound by those views.",
                    "Seventh Schedule (Art. 246): Union List (~100 items), State List (~61 items), Concurrent List (~52 items). Residuary powers (e.g., cyber law, AI regulation) vest exclusively in Parliament (Art. 248).",
                    "Governor's Role in Bills (Art. 200 & 201): Four choices—(1) give assent, (2) withhold assent, (3) return a non-money bill for reconsideration (must assent if passed again!), or (4) reserve the bill for the President (mandatory if it endangers High Court powers). Supreme Court (State of Punjab 2023 / TN 2025) held Governors cannot sit indefinitely on bills ('as soon as possible').",
                    "President's Rule (Art. 356) & S.R. Bommai Case (1994): Proclamations are subject to judicial review; floor test on the Assembly floor is the ONLY valid test of majority; Assembly cannot be dissolved before Parliamentary approval."
                ]
            },
            {
                "heading": "Prelims Traps & Key Distinctions",
                "bullets": [
                    "Trap 1 — Article 2 vs. Article 3: Article 2 deals with admission/establishment of NEW states that were NOT part of the Union of India (e.g., Sikkim in 1975). Article 3 deals with internal readjustment/renaming of EXISTING states.",
                    "Trap 2 — Ceding Territory (Berubari Union Case, 1960): Parliament CANNOT cede Indian territory to a foreign country under Article 3—it requires a formal Constitutional Amendment under Article 368 (e.g., 100th Amendment for India–Bangladesh Land Boundary Agreement). However, settling a boundary dispute without ceding territory can be done by executive action.",
                    "Trap 3 — Inter-State Council (Art. 263): Constitutional body (established in 1990 on Sarkaria Commission recommendation), chaired by PM; whereas Zonal Councils are STATUTORY bodies (States Reorganisation Act, 1956), chaired by the Union Home Minister!"
                ]
            },
            {
                "heading": "Mains Analytical Dimensions",
                "bullets": [
                    "Friction Points: Governor–CM clashes over bill assent and university chancellorships, fiscal centralization (cesses & surcharges not shared with states), and centrally sponsored schemes shrinking state autonomy.",
                    "Commission Blueprints: Sarkaria (1988) & Punchhi (2010) Commissions recommended appointing eminent apolitical Governors in consultation with the CM, fixed 5-year tenure, and activating the Inter-State Council regularly."
                ]
            }
        ]
    },
    {
        "id": "S_POL_JUDICIARY",
        "subj": "Static Polity",
        "pillar": "Laws, Judiciary & Governance",
        "cluster": "Judiciary & Constitutional Bodies",
        "staticType": "institutions",
        "title": "Supreme Court, Judicial Review, Writs (Art. 32/226) & Basic Structure Doctrine",
        "ncert": "M. Laxmikanth — Ch. 26 (Supreme Court) & Ch. 27 (Judicial Review) · NCERT Class 11 — Ch. 6",
        "keywords": ["supreme court", "high court", "collegium", "judicial review", "basic structure", "tribunal", "article 142", "article 32", "article 226", "constitutional morality", "writ", "bail"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "Integrated & Independent Judiciary: Unlike the US (separate federal and state courts), India has a single integrated pyramid (Supreme Court → High Courts → Subordinate Courts) enforcing both Union and State laws.",
                    "Everyday Analogy: Think of the Constitution as the rulebook of a game, Parliament/Executive as the players, and the Supreme Court as the neutral referee. 'Judicial Review' is the referee blowing the whistle whenever a law violates the rulebook; 'Basic Structure' ensures players cannot rewrite the rulebook to fire the referee or cancel elections.",
                    "Constitutional Morality (B.R. Ambedkar / Navtej Johar case): Fidelity to core constitutional values (equality, liberty, fraternity, secularism) even when they run counter to popular or majoritarian social sentiment."
                ]
            },
            {
                "heading": "Writs, Jurisdictions & Landmark Doctrines",
                "bullets": [
                    "Five Writs (Art. 32 — 'Heart & Soul of Constitution' per Ambedkar, & Art. 226): Habeas Corpus ('produce the body' — against illegal detention, even private); Mandamus ('we command' — public duty); Prohibition (stop lower court exceeding jurisdiction); Certiorari (quash lower court/tribunal order); Quo Warranto ('by what authority' — challenge usurpation of public office).",
                    "Collegium System (Judges Cases): Evolved through 2nd Judges (1993) and 3rd Judges (1998) cases—CJI + 4 senior-most SC judges recommend SC appointments (CJI + 2 for HCs). NJAC (99th Amendment) was struck down in 4th Judges Case (2015) as violating judicial independence.",
                    "Article 142: Grants Supreme Court extraordinary power to pass any decree necessary for doing 'complete justice' (used in Ayodhya, Bhopal Gas, Electoral Bonds, Chandigarh Mayoral Polls).",
                    "Basic Structure Doctrine (Kesavananda Bharati, 1973): Parliament can amend any part of the Constitution under Art. 368 (including Fundamental Rights), EXCEPT its 'Basic Structure' (Supremacy of Constitution, Secularism, Federalism, Judicial Review, Free & Fair Elections, Separation of Powers)."
                ]
            },
            {
                "heading": "Prelims Traps & Key Distinctions",
                "bullets": [
                    "Trap 1 — Art. 226 is WIDER than Art. 32: Supreme Court (Art. 32) can issue writs ONLY for Fundamental Rights, and cannot refuse a valid FR petition (Art. 32 itself is an FR!). High Courts (Art. 226) can issue writs for BOTH Fundamental Rights AND ordinary legal rights, though discretionary.",
                    "Trap 2 — Tribunals (Art. 323A & 323B, 42nd Amendment): Art. 323A (Administrative Tribunals like CAT) can be established ONLY by Parliament. Art. 323B (tax, land, elections, etc.) can be created by BOTH Parliament and State Legislatures. Under L. Chandra Kumar (1997), tribunal orders remain subject to High Court division-bench review.",
                    "Trap 3 — 'Judicial Review' Phrase: The exact phrase 'Judicial Review' does NOT appear in the Constitution, though it flows directly from Articles 13, 32, 131–136, and 226."
                ]
            },
            {
                "heading": "Mains Analytical Dimensions",
                "bullets": [
                    "Pendency & Access: Over 5 crore pending cases across Indian courts; high undertrial population (~75% of prisoners) demands fast-track courts, e-Courts Phase III, and mediation (Mediation Act 2023).",
                    "Judicial Activism vs. Overreach: PILs expanded rights (right to food, clean air), but courts must respect Separation of Powers (Art. 50) and avoid micromanaging executive policy."
                ]
            }
        ]
    },
    {
        "id": "S_POL_CONST_BODIES",
        "subj": "Static Polity",
        "pillar": "Laws, Judiciary & Governance",
        "cluster": "Judiciary & Constitutional Bodies",
        "staticType": "institutions",
        "title": "Constitutional Bodies: ECI (Art. 324), CAG (Art. 148), Finance Commission (Art. 280) & UPSC",
        "ncert": "M. Laxmikanth — Part VII (Constitutional Bodies) · NCERT Class 11 Indian Constitution at Work — Ch. 3",
        "keywords": ["election commission", "article 324", "evm", "vvpat", "cag", "article 148", "finance commission", "article 280", "upsc", "nhrc", "lokpal", "cvc", "cbi"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "Why Independent Constitutional Bodies? Democracy needs neutral umpires insulated from the ruling party of the day: an umpire to run elections (ECI), an auditor to check how your taxes are spent (CAG), a referee to divide taxes fairly between Centre & States (Finance Commission), and a merit gatekeeper for civil servants (UPSC).",
                    "Constitutional vs. Statutory vs. Executive Bodies: Constitutional bodies derive authority directly from the Constitution (harder to weaken); Statutory bodies are created by an Act of Parliament (SEBI, NHRC, Lokpal, CVC, NGT); Executive bodies are created by Cabinet resolution (NITI Aayog, Law Commission)."
                ]
            },
            {
                "heading": "Core Architecture of the Big Four",
                "bullets": [
                    "Election Commission of India (Art. 324): Multi-member body (CEC + 2 ECs, equal voting power). Conducts Parliament, State Legislature, President & VP elections (NOT Panchayat/Municipal elections—those are run by State Election Commissions!). Under the 2023 Act, appointed by President on recommendation of PM + Union Minister + Leader of Opposition in Lok Sabha.",
                    "Comptroller & Auditor General (Art. 148–151): Audits Consolidated/Contingency/Public Accounts of Union & States (post-facto auditor in India, NOT a real-time comptroller like the UK!). Removed like a Supreme Court Judge; ineligible for further government office.",
                    "Finance Commission (Art. 280): Quasi-judicial body constituted every 5 years (currently 16th FC headed by Arvind Panagariya). Recommends vertical devolution (Centre→States, 41% under 15th FC) and horizontal formula (income distance, population 2011, area, forest/ecology, demographic performance, tax effort). Recommendations are ADVISORY, not legally binding.",
                    "UPSC (Art. 315–323): Watchdog of merit system; Chairman & members hold 6-year term or till age 65; removed by President ONLY after Supreme Court inquiry for misbehaviour."
                ]
            },
            {
                "heading": "Prelims Traps & Key Distinctions",
                "bullets": [
                    "Trap 1 — Removal Security: CEC has SC-judge-level removal security; other ECs can be removed by President on recommendation of the CEC.",
                    "Trap 2 — CBI's Legal Status: CBI is NOT a constitutional body and NOT even created by a dedicated CBI Act—it derives powers from the Delhi Special Police Establishment (DSPE) Act, 1946, and requires State consent ('general' or 'case-specific') under Section 6!",
                    "Trap 3 — NHRC & Lokpal: Both are STATUTORY bodies (Protection of Human Rights Act 1993; Lokpal & Lokayuktas Act 2013), NOT constitutional bodies."
                ]
            }
        ]
    },
    {
        "id": "S_POL_LOCAL_BODIES",
        "subj": "Static Polity",
        "pillar": "Laws, Judiciary & Governance",
        "cluster": "Local Governance & Administration",
        "staticType": "articles",
        "title": "Local Self-Government: Panchayati Raj (73rd) & Urban Local Bodies (74th Amendment)",
        "ncert": "M. Laxmikanth — Ch. 38–39 (Panchayati Raj & Municipalities) · NCERT Class 11 Indian Constitution at Work — Ch. 8",
        "keywords": ["74th amendment", "73rd amendment", "municipal", "mayor", "panchayat", "urban local", "gram sabha", "12th schedule", "11th schedule", "pesa"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "Principle of Subsidiarity: Decisions should be taken at the lowest level closest to citizens—fixing a streetlight, cleaning drains, or running a village school shouldn't wait for Delhi or Dispur!",
                    "Everyday Reality: Whenever you complain about waterlogging, garbage pickup, property tax, or building permits in a city, you are dealing with the 3rd tier of federalism—Urban Local Bodies (ULBs).",
                    "Direct vs. Indirectly Elected Mayors: Many Indian cities have indirectly elected ceremonial Mayors (1-year term) while real executive power sits with the state-appointed IAS Municipal Commissioner—creating an accountability gap."
                ]
            },
            {
                "heading": "Constitutional Framework (73rd & 74th Amendments, 1992)",
                "bullets": [
                    "73rd Amendment (Part IX, Art. 243–243O, 11th Schedule — 29 Subjects): Mandates Gram Sabha (all registered voters of a village), 3-tier PRIs (Village, Intermediate, District; intermediate optional if state population <20 lakh), 5-year term, mandatory elections within 6 months of dissolution.",
                    "74th Amendment (Part IXA, Art. 243P–243ZG, 12th Schedule — 18 Subjects): Creates Nagar Panchayats (transitional), Municipal Councils (smaller urban), and Municipal Corporations (larger urban), plus Ward Committees & District/Metropolitan Planning Committees (Art. 243ZD/ZE).",
                    "Reservations: Mandatory SC/ST reservation proportional to population, and at least 1/3rd seats (including Chairpersons) reserved for women (20+ states including Assam have raised women's reservation in local bodies to 50%!).",
                    "PESA Act, 1996: Extends Part IX with modifications to Fifth Schedule tribal areas, empowering Gram Sabhas over minor forest produce, minor minerals, and land alienation."
                ]
            },
            {
                "heading": "Prelims Traps & Key Distinctions",
                "bullets": [
                    "Trap 1 — Compulsory vs. Voluntary Provisions: Direct election of members, 5-year term, 1/3rd women's quota, State Election Commission, and State Finance Commission are COMPULSORY. Reservation for OBCs, direct election of Village Sarpanch/Mayor, and actual devolution of 29/18 subjects are VOLUNTARY (left to State Legislatures!).",
                    "Trap 2 — Exempt Areas: 73rd Amendment does NOT apply to Nagaland, Meghalaya, Mizoram, and Sixth Schedule areas of Assam, Tripura, and Manipur hill areas.",
                    "Trap 3 — Minimum Age: 21 years to contest Panchayat/Municipal elections (compared to 25 for Lok Sabha/Assembly and 30 for Rajya Sabha/Council)."
                ]
            },
            {
                "heading": "Mains Analytical Dimensions",
                "bullets": [
                    "The '3Fs' Bottleneck: States have devolved Functions on paper without matching Funds (ULBs rely heavily on state grants; own-source property tax collection is weak) and Functionaries (staff remain under state departments).",
                    "Reform Agenda: Directly elected Mayors with 5-year fixed terms and executive authority, municipal bonds for urban infra, GIS-based property tax mapping, and empowering Gram Sabhas/Area Sabhas."
                ]
            }
        ]
    },
    {
        "id": "S_POL_AMENDMENT_MAJ",
        "subj": "Static Polity",
        "pillar": "Constitutional Framework & Rights",
        "cluster": "Parliament, Elections & Delimitation",
        "staticType": "articles",
        "title": "Constitutional Amendment Process (Article 368) & Types of Majorities",
        "ncert": "M. Laxmikanth — Ch. 11 (Amendment of the Constitution) · NCERT Class 11 — Ch. 9",
        "keywords": ["article 368", "special majority", "constitutional amendment", "ratification", "simple majority", "24th amendment", "amendment bill"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "A 'Living Document': If a constitution is too rigid (like the US), it breaks under social change; if too flexible (like the UK), a temporary majority can erase rights. India blends rigidity and flexibility via three pathways.",
                    "Everyday Analogy: Changing house chore schedules needs a quick family vote (Simple Majority); renovating a structural wall needs almost everyone's agreement (Special Majority); changing the building's shared ownership rules needs neighbouring flats to agree too (Special Majority + 50% State Ratification)."
                ]
            },
            {
                "heading": "Three Types of Amendments & Procedure",
                "bullets": [
                    "1. Simple Majority (OUTSIDE Art. 368): >50% of members present & voting. Used for Art. 2 & 3 (new states/renaming), Abolition/Creation of Legislative Councils (Art. 169), 5th & 6th Schedule changes, Citizenship, Parliamentary privileges.",
                    "2. Special Majority of Parliament (Art. 368): Majority of TOTAL membership of each House (>50%) PLUS 2/3rd of members present and voting. Used for Fundamental Rights, DPSPs, and most other articles.",
                    "3. Special Majority + Ratification by >=50% State Legislatures (by simple majority): Required for federal provisions—Presidential election (Art. 54–55), Union/State executive extent, Supreme Court & High Courts, 7th Schedule lists, GST Council, representation of States in Parliament, and Article 368 itself."
                ]
            },
            {
                "heading": "Prelims Traps & Key Distinctions",
                "bullets": [
                    "Trap 1 — No Joint Sitting: There is NO provision for a Joint Sitting (Art. 108) to resolve a deadlock on a Constitutional Amendment Bill—each House must pass it separately!",
                    "Trap 2 — President MUST Give Assent: Under the 24th Amendment Act (1971), the President can neither withhold assent nor return a Constitutional Amendment Bill for reconsideration.",
                    "Trap 3 — Initiation: Can be introduced in EITHER House (Lok Sabha or Rajya Sabha), by a Minister OR a Private Member, and requires NO prior permission of the President. State Legislatures CANNOT initiate a Constitutional Amendment."
                ]
            }
        ]
    },
    {
        "id": "S_POL_SOCIAL_GOVERNANCE",
        "subj": "Static Polity",
        "pillar": "Laws, Judiciary & Governance",
        "cluster": "Social Justice, Policing & Welfare",
        "staticType": "acts",
        "title": "Social Justice, Juvenile Justice (2015), Police Reforms & Citizen-Centric Governance",
        "ncert": "M. Laxmikanth — Governance & Public Policy · NCERT Class 12 Indian Society",
        "keywords": ["juvenile justice", "cara", "child welfare committee", "police reform", "prakash singh", "road accidents", "good samaritan", "disability", "rpwd", "bns", "bnss", "citizen charter", "rti", "governance"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "Welfare State Mandate (Part IV — DPSPs): Articles 38, 39, 39A, 41, and 47 direct the state to protect vulnerable groups—children, persons with disabilities, workers, and accident victims—translating constitutional idealism into everyday safety nets.",
                    "Reformative vs. Retributive Justice: Criminal law balances punishing offenders with rehabilitating minors whose cognitive maturity is still developing—this is the core philosophy behind the Juvenile Justice framework."
                ]
            },
            {
                "heading": "Core Statutory Frameworks in News",
                "bullets": [
                    "Juvenile Justice (Care & Protection of Children) Act, 2015: Defines a child as <18 years; divides into (1) Children in Need of Care & Protection → Child Welfare Committees (CWCs) in each district, and (2) Children in Conflict with Law → Juvenile Justice Boards (JJBs). For heinous offences (min. 7 yrs imprisonment) by 16–18 year olds, JJB conducts a preliminary assessment of mental/physical capacity to decide adult trial.",
                    "CARA (Central Adoption Resource Authority): Statutory body under Ministry of Women & Child Development regulating domestic & inter-country adoptions (2021 Amendment shifted adoption orders from courts to District Magistrates to clear backlogs).",
                    "Good Samaritan Protection (Motor Vehicles Amendment Act, 2019 & Rah-Veer): Legally shields bystanders who rush road-accident victims to hospitals within the 'Golden Hour' from police harassment or civil/criminal liability.",
                    "Prakash Singh Guidelines (2006) on Police Reforms: 7 Supreme Court directives—State Security Commission, merit-based DGP selection with 2-year minimum tenure, separating investigation from law-and-order policing, Police Establishment Board, and Police Complaints Authorities."
                ]
            },
            {
                "heading": "Prelims Traps & Mains Framework",
                "bullets": [
                    "Trap 1 — Police Is a State Subject: Entry 2 of the State List (7th Schedule), which is why nationwide adoption of Prakash Singh reforms remains uneven across states.",
                    "Trap 2 — RPwD Act, 2016: Expanded recognized benchmark disabilities from 7 to 21 conditions and raised quota in government jobs from 3% to 4% (and 5% in higher education).",
                    "Mains Angle: Shift from reactive, scheme-siloed administration to preventive, rights-based governance using Direct Benefit Transfers (JAM Trinity), social audits, and Grievance Redressal (CPGRAMS)."
                ]
            }
        ]
    },

    # =========================================================================
    # ECONOMY (7 Chapters)
    # =========================================================================
    {
        "id": "S_ECO_RBI_MONETARY",
        "subj": "Static Economy",
        "pillar": "Monetary, Banking & Fiscal Core",
        "cluster": "RBI, Inflation & Banking",
        "staticType": "institutions",
        "title": "RBI Monetary Policy: Repo, CRR, SLR, OMO, MPC & How Rates Affect Daily Life",
        "ncert": "NCERT Class 12 Macroeconomics — Ch. 3 (Money and Banking) · Vivek Singh / Ramesh Singh — Ch. 2",
        "keywords": ["rbi", "monetary policy", "crr", "slr", "repo rate", "mpc", "liquidity", "reverse repo", "sdf", "msf", "open market"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "How RBI Touches Your Wallet: Think of the economy like a car and money supply like fuel. When prices rise too fast (inflation), RBI raises the Repo Rate ('Hawkish / Tight policy')—making home loans, car EMIs, and business loans costlier so people spend less and prices cool down. When growth slows, RBI cuts rates ('Dovish / Accommodative policy') so borrowing gets cheaper and factories hire more.",
                    "Why Reserve Ratios Exist: When you deposit ₹100 in a bank, the bank lends most of it out—creating new money (Money Multiplier). CRR and SLR keep a mandatory safety cushion so banks don't run dry or overheat credit."
                ]
            },
            {
                "heading": "Quantitative & Qualitative Monetary Instruments",
                "bullets": [
                    "Repo Rate (Policy Rate): Interest rate at which commercial banks borrow overnight/short-term funds from RBI against government securities (G-Secs). Reverse Repo / Standing Deposit Facility (SDF — collateral-free!) is the floor where banks park surplus cash with RBI; Marginal Standing Facility (MSF) is the emergency ceiling (+0.25% above Repo).",
                    "Cash Reserve Ratio (CRR): Percentage of Net Demand and Time Liabilities (NDTL) banks must park as CASH with RBI. Earns ZERO interest! Lowering CRR (or relaxing daily minimum maintenance, e.g., 99% → 90%) gives banks immediate liquidity flexibility.",
                    "Statutory Liquidity Ratio (SLR): Percentage of NDTL banks must maintain themselves in liquid assets (cash, gold, approved G-Secs)—earns interest and creates a captive market for government bonds.",
                    "Open Market Operations (OMO): RBI buys G-Secs to INJECT rupees into the economy, or sells G-Secs to ABSORB excess liquidity.",
                    "Monetary Policy Committee (MPC, est. 2016 under RBI Act, 1934): 6 members (3 RBI officials led by Governor + 3 Government-appointed external experts). Meets at least 4 times/year (usually bi-monthly) to keep CPI inflation at 4% ± 2% (2%–6%)."
                ]
            },
            {
                "heading": "Prelims Traps & Key Distinctions",
                "bullets": [
                    "Trap 1 — CRR vs. SLR: CRR is kept WITH RBI in cash only and earns NO interest; SLR is kept WITH the bank itself in cash/gold/G-Secs and earns interest.",
                    "Trap 2 — RBI Governor's Vote in MPC: The RBI Governor chairs the MPC and has a CASTING VOTE in case of a 3–3 tie (NOT a veto power!).",
                    "Trap 3 — Failure of Inflation Target: If CPI stays outside 2%–6% for THREE consecutive quarters, RBI must submit a written report to the Central Government explaining causes and remedial action."
                ]
            }
        ]
    },
    {
        "id": "S_ECO_INFLATION",
        "subj": "Static Economy",
        "pillar": "Monetary, Banking & Fiscal Core",
        "cluster": "RBI, Inflation & Banking",
        "staticType": "concepts",
        "title": "Inflation (CPI vs. WPI), Core Inflation, Stagflation & Cost of Living",
        "ncert": "NCERT Class 12 Macroeconomics — Ch. 2 & Ch. 3 · Ramesh Singh — Ch. 7 (Inflation)",
        "keywords": ["inflation", "cpi", "wpi", "deflation", "stagflation", "food inflation", "price rise", "consumer price"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "What is Inflation? A sustained rise in the general price level, meaning each ₹100 note buys fewer vegetables, fuel, or services than last year (erosion of purchasing power).",
                    "Demand-Pull vs. Cost-Push: 'Demand-Pull' = too much money chasing too few goods (festive boom, excess stimulus). 'Cost-Push' = rising input costs (crude oil spike, monsoon failure raising onion/tomato prices, higher wages). RBI rate hikes cool demand-pull inflation well, but CANNOT grow more tomatoes during a drought!",
                    "Who Gains & Who Loses? Debtors (borrowers) gain because they repay loans in cheaper future rupees; fixed-income savers, pensioners, and bondholders lose unless interest beats inflation."
                ]
            },
            {
                "heading": "CPI vs. WPI & Key Variants",
                "bullets": [
                    "CPI-Combined (Retail Inflation): Published monthly by NSO (MoSPI). Tracks goods AND SERVICES (education, healthcare, housing) at retail level; Food & Beverages carry ~45.86% weight! Used by RBI as its official nominal anchor.",
                    "WPI (Wholesale Price Index): Published by Office of Economic Adviser (Ministry of Commerce & Industry). Tracks ONLY GOODS (NO services!) at bulk/factory-gate level; Manufactured Products carry ~64.2% weight.",
                    "Headline vs. Core Inflation: Headline includes everything. Core Inflation strips out volatile Food and Fuel prices to reveal underlying persistent price pressure.",
                    "Stagflation vs. Disinflation vs. Deflation: Disinflation = inflation slowing down (e.g., 7% → 4%, prices still rise slower); Deflation = negative inflation (prices fall, depressing investment); Stagflation = deadly mix of high inflation + stagnant growth + high unemployment."
                ]
            },
            {
                "heading": "Prelims Traps & Mains Angle",
                "bullets": [
                    "Trap 1 — Services in WPI: WPI completely EXCLUDES services (housing rent, transport fares, tuition)—only CPI and GDP Deflator include services.",
                    "Trap 2 — GDP Deflator: Broadest inflation measure = (Nominal GDP / Real GDP) × 100, covering all domestically produced goods & services (excludes imports, unlike CPI).",
                    "Mains Balance: Fighting India's sticky food inflation requires supply-side reforms (cold chains, buffer stocks, climate-resilient seeds, e-NAM) alongside prudent RBI policy."
                ]
            }
        ]
    },
    {
        "id": "S_ECO_BUDGET_FISCAL",
        "subj": "Static Economy",
        "pillar": "Monetary, Banking & Fiscal Core",
        "cluster": "Fiscal Policy, Budget & Trade",
        "staticType": "concepts",
        "title": "Union Budget, Fiscal Policy, Deficits, FRBM & GST Council (Art. 279A)",
        "ncert": "NCERT Class 12 Macroeconomics — Ch. 5 (Government Budget) · Ramesh Singh — Ch. 17–18",
        "keywords": ["budget", "fiscal deficit", "revenue deficit", "primary deficit", "gst", "taxation", "frbm", "disinvestment", "subsidy", "finance bill", "cess"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "Revenue vs. Capital Expenditure: Imagine a household budget. Paying monthly electricity bills, groceries, and loan interest is Revenue Expenditure (recurring, builds no lasting asset). Buying a house or solar panels is Capital Expenditure (creates long-term assets/productive capacity). Healthy budgets compress Revenue Deficit and maximize Capex!",
                    "Why Fiscal Deficit Matters: Fiscal Deficit = Total Government Borrowing needed this year. Moderate borrowing for highways/railways crowds IN private investment; excessive borrowing for consumption crowds OUT private borrowers and fuels inflation."
                ]
            },
            {
                "heading": "Key Budget Accounts, Deficits & GST Architecture",
                "bullets": [
                    "Constitutional Basis: Article 112 ('Annual Financial Statement'—the word 'Budget' is NOT in the Constitution!). Consolidated Fund of India (Art. 266(1) — needs Parliamentary appropriation), Contingency Fund (Art. 267 — President's emergency imprest), Public Account (Art. 266(2) — provident funds/small savings, no Parliamentary vote needed).",
                    "Three Key Deficits: Revenue Deficit = Revenue Exp − Revenue Receipts; Fiscal Deficit = Total Exp − Total Non-Debt Receipts (equals net borrowing); Primary Deficit = Fiscal Deficit − Interest Payments (shows borrowing excluding past debt burden).",
                    "FRBM Act, 2003 (N.K. Singh Committee): Mandates fiscal discipline, medium-term debt-to-GDP glide path (Centre 40%, States 20%, Combined 60%), and prohibits direct RBI monetization of deficit (except via Escape Clause).",
                    "GST (101st Amendment, 2016 & Art. 279A): Destination-based, multi-stage indirect tax with Input Tax Credit (eliminating tax-on-tax cascading). GST Council chaired by Union Finance Minister: Centre holds 1/3rd voting weight, States hold 2/3rd; decisions need 3/4th majority (so neither Centre nor States alone can force a decision!)."
                ]
            },
            {
                "heading": "Prelims Traps & Key Distinctions",
                "bullets": [
                    "Trap 1 — Cess vs. Surcharge: Both go to the Centre and are NOT shared with States in the divisible tax pool (Art. 270). Cess is earmarked for a specific purpose (Health & Education Cess); Surcharge is a 'tax on tax' for general Union revenue.",
                    "Trap 2 — Items Outside GST: Alcohol for human consumption is constitutionally excluded; petroleum crude, petrol, diesel, ATF, and natural gas remain outside GST until the GST Council recommends a date.",
                    "Trap 3 — Progressive vs. Regressive Tax: Income tax is progressive (higher rate on higher income); indirect taxes like GST are regressive (a billionaire and a daily-wage worker pay the same tax on a soap bar)."
                ]
            }
        ]
    },
    {
        "id": "S_ECO_BANKING_UPI",
        "subj": "Static Economy",
        "pillar": "Monetary, Banking & Fiscal Core",
        "cluster": "RBI, Inflation & Banking",
        "staticType": "institutions",
        "title": "Banking Architecture, NPAs, Basel III, D-SIBs, NBFCs & Digital Payments (UPI)",
        "ncert": "NCERT Class 12 Macroeconomics — Ch. 3 · Vivek Singh — Banking & Financial Markets",
        "keywords": ["d-sib", "npa", "basel", "nbfc", "upi", "npci", "sebi", "bond", "capital market", "bank", "insolvency", "ibc", "cbdc"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "Banks vs. NBFCs: A Commercial Bank accepts your demand deposits (cheques/UPI), creates credit, and enjoys Deposit Insurance (DICGC up to ₹5 lakh). An NBFC (like Bajaj Finance or Muthoot) gives loans/finance but CANNOT accept demand deposits or issue cheques.",
                    "Why D-SIBs ('Too Big to Fail') Matter: If a small local bank fails, damage is localized. If SBI, HDFC Bank, or ICICI Bank fails, the entire payments and credit system freezes—so RBI forces D-SIBs to hold extra safety capital buffers."
                ]
            },
            {
                "heading": "Core Banking & Capital Market Frameworks",
                "bullets": [
                    "Non-Performing Asset (NPA): A loan whose principal or interest remains overdue for >90 days (for agri loans: 2 crop seasons for short-duration, 1 season for long-duration). Sub-standard → Doubtful → Loss assets.",
                    "Basel III Norms: International banking standards requiring higher Capital Adequacy Ratio (CAR = Capital / Risk-Weighted Assets; RBI requires 9% + 2.5% Capital Conservation Buffer = 11.5%) to withstand financial shocks.",
                    "Insolvency & Bankruptcy Code (IBC), 2016: Time-bound creditor-in-control resolution via NCLT (corporates) and IBBI regulator, replacing slow debtor-in-possession delays.",
                    "NPCI & UPI: NPCI (not-for-profit umbrella owned by banks under Payment & Settlement Systems Act, 2007) runs UPI, RuPay, IMPS, FASTag, and Bharat BillPay—forming the payments layer of India Stack."
                ]
            },
            {
                "heading": "Prelims Traps & Key Distinctions",
                "bullets": [
                    "Trap 1 — SEBI vs. RBI Jurisdiction: RBI regulates commercial banks, NBFCs, forex, and government bond markets; SEBI (statutory since 1992) regulates equity markets, mutual funds, corporate bonds, and commodity derivatives.",
                    "Trap 2 — Prompt Corrective Action (PCA): RBI's early-warning framework restricting risky lending/dividends by weak banks breaching capital, NPA, or leverage thresholds.",
                    "Trap 3 — CBDC (e-Rupee) vs. UPI: UPI moves commercial bank deposits digitally; e-Rupee (CBDC) is sovereign legal tender directly on RBI's balance sheet—digital cash!"
                ]
            }
        ]
    },
    {
        "id": "S_ECO_BOP_TRADE",
        "subj": "Static Economy",
        "pillar": "Monetary, Banking & Fiscal Core",
        "cluster": "Fiscal Policy, Budget & Trade",
        "staticType": "concepts",
        "title": "Balance of Payments (BoP), Exchange Rate, Forex Reserves, FDI vs. FPI & Tariffs",
        "ncert": "NCERT Class 12 Macroeconomics — Ch. 6 (Open Economy Macroeconomics)",
        "keywords": ["bop", "balance of payments", "current account", "fdi", "fpi", "forex", "rupee", "exchange rate", "tariff", "trade deficit", "export", "import", "neer", "reer"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "What is Balance of Payments? Think of India's annual international passbook recording every dollar flowing IN (software exports, remittances, foreign factories) and flowing OUT (crude oil imports, foreign travel, gold).",
                    "Depreciation vs. Devaluation: If market demand for dollars pushes ₹/$ from 82 to 86, that's Depreciation (market-driven). If a government deliberately lowers its fixed currency peg, that's Devaluation. A weaker rupee hurts importers (costlier petrol/phones) but helps exporters (IT firms, garment makers earn more rupees per dollar)."
                ]
            },
            {
                "heading": "BoP Accounts, Forex & Capital Flows",
                "bullets": [
                    "Current Account (Non-debt, recurring flows): Merchandise Trade (goods — India usually has a deficit due to crude oil/gold) + Invisibles (Services exports like IT/GCCs + Remittances where India is #1 globally + investment income).",
                    "Capital Account (Asset/liability changes): FDI (Foreign Direct Investment — >=10% equity, lasting management stake, stable), FPI/FII (<10% portfolio shares/bonds — 'hot money', volatile), ECBs (External Commercial Borrowings), NRI Deposits.",
                    "India's Forex Reserves (managed by RBI): Four components—(1) Foreign Currency Assets (largest), (2) Gold, (3) SDRs (IMF Special Drawing Rights), (4) Reserve Tranche Position with IMF.",
                    "NEER vs. REER: Nominal Effective Exchange Rate compares rupee against a basket of 40 trading-partner currencies; Real Effective Exchange Rate (REER) adjusts NEER for inflation differences—REER > 100 signals an overvalued rupee hurting export competitiveness."
                ]
            },
            {
                "heading": "Prelims Traps & Key Distinctions",
                "bullets": [
                    "Trap 1 — BoP Always Balances: Overall BoP deficit/surplus is offset by RBI adding to or drawing down Forex Reserves. A 'BoP Crisis' (like 1991) happens when Forex Reserves run too low to pay for imports.",
                    "Trap 2 — Tariff vs. Quota vs. Anti-Dumping: Tariff is a customs tax on imports; Quota caps physical quantity; Anti-Dumping Duty (WTO-permitted) counters predatory below-cost dumping by foreign exporters; Countervailing Duty offsets foreign government subsidies."
                ]
            }
        ]
    },
    {
        "id": "S_ECO_AGRI_MSP",
        "subj": "Static Economy",
        "pillar": "Real Economy, Agri & Infrastructure",
        "cluster": "Agriculture, MSP & Rural Economy",
        "staticType": "concepts",
        "title": "Agriculture, MSP (CACP / A2+FL / C2), Buffer Stocks (FCI) & Food Security (NFSA)",
        "ncert": "NCERT Class 11 Indian Economic Development — Ch. 2 & Ch. 6 · Ramesh Singh — Ch. 8",
        "keywords": ["msp", "minimum support price", "cacp", "rice", "wheat", "paddy", "agriculture", "fertiliser", "fertilizer", "fci", "pds", "food security", "farmer", "dairy", "crop"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "Why MSP Exists: Bumper harvests should make farmers rich—instead, market gluts crash mandi prices below production cost! Minimum Support Price acts as a guaranteed government floor price announced BEFORE sowing so farmers can invest confidently in seeds and fertilizers.",
                    "Everyday Food Chain: Farmers sell paddy/wheat to FCI at MSP → FCI stores Buffer Stocks → States distribute subsidized foodgrains via Ration Shops (PDS) under NFSA to ~81 crore citizens."
                ]
            },
            {
                "heading": "CACP Formula, Crop Coverage & WTO Angles",
                "bullets": [
                    "Who Sets MSP? Recommended by CACP (Commission for Agricultural Costs & Prices — attached office of Agriculture Ministry), finally approved by CCEA (Cabinet Committee on Economic Affairs, chaired by PM).",
                    "22+1 Mandated Crops: 14 Kharif + 6 Rabi + 2 commercial crops (copra, raw jute) get MSP; Sugarcane gets statutory FRP (Fair & Remunerative Price) payable by sugar mills.",
                    "Cost Definitions: A2 (actual cash/kind expenses on seeds, fertilizer, hired labour, fuel); A2+FL (A2 + imputed value of unpaid Family Labour — current MSP is >=1.5× A2+FL); C2 (A2+FL + imputed rent on owned land & interest on owned capital — demanded by Swaminathan Commission).",
                    "WTO Amber Box & Peace Clause: Public stockholding at administered MSP exceeds WTO's 10% de minimis limit (calculated on outdated 1986–88 reference prices!); India currently uses the Bali Peace Clause while seeking a permanent solution."
                ]
            },
            {
                "heading": "Prelims Traps & Mains Angle",
                "bullets": [
                    "Trap 1 — Statutory Status: MSP is an administrative policy (NOT legally guaranteed by statute), EXCEPT Sugarcane's FRP which is legally binding under the Sugarcane (Control) Order, 1966.",
                    "Trap 2 — Rice & Water Stress: Open-ended paddy/wheat procurement skewed cropping towards water-guzzling paddy in Punjab/Haryana, depleting groundwater and causing stubble burning—hence crop diversification towards pulses, oilseeds, and millets (Shree Anna) is vital."
                ]
            }
        ]
    },
    {
        "id": "S_ECO_GROWTH_INFRA",
        "subj": "Static Economy",
        "pillar": "Real Economy, Agri & Infrastructure",
        "cluster": "Infrastructure, Industry & Energy",
        "staticType": "acts",
        "title": "GDP/Growth, Middle-Income Trap, Infrastructure (Gati Shakti), PLI & Energy Transition",
        "ncert": "NCERT Class 11–12 Economics · Economic Survey Core Themes",
        "keywords": ["gdp", "middle-income", "pli", "gati shakti", "msme", "green hydrogen", "solar", "nuclear energy", "infrastructure", "logistics", "manufacturing", "critical mineral", "labour", "employment", "gig worker"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "GDP vs. GNP: GDP measures everything produced INSIDE India's borders (including a Korean Hyundai factory in Chennai). GNP measures everything produced by INDIAN nationals anywhere in the world (GDP + Net Factor Income from Abroad).",
                    "Middle-Income Trap: Countries grow fast from low to middle income using cheap labour and imported tech, but stall when wages rise—too expensive to compete with low-wage exporters, yet not innovative enough to rival advanced economies. Breaking out requires R&D, skilling, and manufacturing productivity!",
                    "Why Logistics Cost Matters: If moving goods from factory to port costs 13–14% of GDP (vs. 8% globally), Indian exports lose price competitiveness before leaving the harbour—which PM Gati Shakti targets."
                ]
            },
            {
                "heading": "Core Growth Policies & Structural Frameworks",
                "bullets": [
                    "PM Gati Shakti (2021): GIS-enabled National Master Plan integrating 16+ ministries (railways, highways, ports, aviation, power) to break infrastructure silos and cut logistics cost.",
                    "PLI (Production Linked Incentive) Schemes: 4%–6% incentives on INCREMENTAL sales over base year across 14 strategic sectors (electronics, pharma, solar PV, autos, ACC batteries, textiles) to build global manufacturing champions.",
                    "MSME Definition (Composite Criteria — Investment & Turnover, equal for Manufacturing & Services): Micro (<=₹1 Cr inv / <=₹5 Cr turnover), Small (<=₹10 Cr / <=₹50 Cr), Medium (<=₹50 Cr / <=₹250 Cr) [revised upward in recent budgets for scale].",
                    "Energy Transition & Critical Minerals: National Green Hydrogen Mission (electrolysing water using renewable power), Critical Minerals Mission (lithium, cobalt, rare earths for EVs/semiconductors), and Panchamrit targets (500 GW non-fossil by 2030; Net Zero by 2070)."
                ]
            },
            {
                "heading": "Prelims Traps & Mains Framework",
                "bullets": [
                    "Trap 1 — GVA vs. GDP: GDP at Market Prices = GVA at Basic Prices + Product Taxes − Product Subsidies.",
                    "Trap 2 — Demographic Dividend Window: Youth bulge becomes a dividend ONLY with female labour force participation (FLFPR), vocational skilling, health, and formal job creation—otherwise it risks becoming a demographic burden."
                ]
            }
        ]
    },

    # =========================================================================
    # GEOGRAPHY & ENVIRONMENT (6 Chapters)
    # =========================================================================
    {
        "id": "S_GEO_MONSOON_ENSO",
        "subj": "Static Geography",
        "pillar": "Physical Geography & Disasters",
        "cluster": "Climatology & Extreme Weather",
        "staticType": "concepts",
        "title": "Indian Monsoon Mechanism, El Niño / La Niña (ENSO), IOD & Western Disturbances",
        "ncert": "NCERT Class 11 India: Physical Environment — Ch. 4 (Climate) · GC Leong — Part II",
        "keywords": ["monsoon", "el nino", "la nina", "indian ocean dipole", "iod", "western disturbance", "jet stream", "itcz", "mjo", "rainfall"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "Why Monsoon Is Called India's 'Real Finance Minister': Over 50% of Indian farmland is rain-fed; a single 10% monsoon shortfall affects reservoir drinking water, hydroelectric power, rural incomes, and your monthly grocery inflation.",
                    "Everyday Analogy of Land–Sea Breeze at Continental Scale: In summer, land heats much faster than the ocean, creating low pressure over North India that sucks moist air off the Indian Ocean. Coriolis force deflects these southern trade winds rightward into the Southwest Monsoon!",
                    "Why Western Disturbances Matter in Winter: Extra-tropical cyclones born over the Mediterranean Sea ride the Subtropical Westerly Jet Stream into North India, bringing winter rain vital for Rabi wheat and snow for Himalayan glaciers."
                ]
            },
            {
                "heading": "Modern Monsoon Drivers & Teleconnections",
                "bullets": [
                    "Key Onset Engines: (1) Northward shift of ITCZ (Monsoon Trough) to Ganga plains; (2) Intense heating of Tibetan Plateau generating Tropical Easterly Jet (TEJ); (3) Mascarene High near Madagascar pushing cross-equatorial winds; (4) Withdrawal of Subtropical Westerly Jet north of Himalayas.",
                    "El Niño vs. La Niña (Pacific Ocean): Normally, trade winds push warm water west toward Australia/Indonesia, driving rising moist air. During El Niño, trade winds weaken and warm water pools near Peru—suppressing Indian monsoon rains (drought risk). La Niña intensifies normal cooling near Peru—bringing above-normal monsoon rains and floods.",
                    "Indian Ocean Dipole (IOD): Seesaw of sea-surface temperatures between Western Indian Ocean (Arabian Sea/Africa) and Eastern Indian Ocean (Indonesia). Positive IOD (warmer west) BOOSTS Indian monsoon and can offset El Niño!",
                    "Madden-Julian Oscillation (MJO): Eastward-moving 30–60 day pulse of clouds and rainfall across the tropics—causes 'active' and 'break' spells within a single monsoon season."
                ]
            },
            {
                "heading": "Prelims Traps & Key Distinctions",
                "bullets": [
                    "Trap 1 — Retreating Monsoon (Oct–Nov): Tamil Nadu's Coromandel Coast stays in the rain-shadow during SW Monsoon (June–Sep), and receives its bulk rainfall from the NORTHEAST Monsoon picking up moisture over the Bay of Bengal.",
                    "Trap 2 — Two Branches of SW Monsoon: Arabian Sea branch hits Western Ghats (heavy orographic rain on windward Konkan/Malabar, dry leeward Deccan); Bay of Bengal branch deflects off Arakan Yoma into Northeast India (Mawsynram/Cherrapunji) and moves west up the Ganga plains (rainfall decreases east → west)."
                ]
            }
        ]
    },
    {
        "id": "S_GEO_CYCLONES_AQI",
        "subj": "Static Geography",
        "pillar": "Physical Geography & Disasters",
        "cluster": "Climatology & Extreme Weather",
        "staticType": "concepts",
        "title": "Tropical Cyclones, Heatwaves, Cloudbursts & Urban Air Quality (AQI / GRAP)",
        "ncert": "NCERT Class 11 Fundamentals of Physical Geography — Ch. 10 · Shankar IAS — Pollution",
        "keywords": ["cyclone", "heatwave", "cloudburst", "aqi", "air pollution", "smog", "pm2.5", "grap", "urban heat", "ozone", "lightning"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "How a Tropical Cyclone Works: It is a giant heat engine fueled by warm ocean water (>27°C). Warm moist air spirals upward, releasing Latent Heat of Condensation that deepens the low-pressure eye and intensifies winds—which is why cyclones weaken rapidly once they hit land ('landfall', losing their warm-water fuel).",
                    "Why Winter Smog Traps North Indian Cities: In winter nights, cool dense air sinks beneath a lid of warmer air ('Temperature Inversion'), trapping vehicle exhaust, construction dust, and stubble smoke right at breathing level like a lid on a pot."
                ]
            },
            {
                "heading": "Scientific Criteria & Monitoring Frameworks",
                "bullets": [
                    "5 Conditions for Tropical Cyclones: (1) Sea surface temp >27°C; (2) Coriolis force (zero at Equator, so cyclones rarely form within 5°N–5°S!); (3) Low vertical wind shear; (4) Pre-existing weak low-pressure area; (5) Upper-level divergence. Bay of Bengal sees ~4× more cyclones than Arabian Sea (warmer, fresher river-fed surface water), though warming is rapidly increasing Arabian Sea intensity.",
                    "IMD Cloudburst Definition: >=100 mm (10 cm) rainfall within 1 hour over a localized area (~20–30 sq km), common in steep Himalayan valleys due to orographic lifting of moisture-laden clouds.",
                    "IMD Heatwave Criteria: Max temp >=40°C (plains), >=37°C (coastal), or >=30°C (hills), with departure of +4.5°C to +6.4°C above normal (Severe: >6.4°C or absolute >=47°C).",
                    "National Air Quality Index (NAQI): 6 colour-coded categories tracking 8 pollutants—PM10, PM2.5, NO2, SO2, CO, O3, NH3, and Pb (Note: CO2 is NOT in AQI!)."
                ]
            },
            {
                "heading": "Prelims Traps & Key Distinctions",
                "bullets": [
                    "Trap 1 — Cyclone Rotation: Anti-clockwise in Northern Hemisphere, Clockwise in Southern Hemisphere (Coriolis deflection).",
                    "Trap 2 — Good vs. Bad Ozone: Stratospheric ozone shields UV rays ('Good'); Tropospheric/ground-level ozone formed by sunlight reacting with NOx + VOCs is a secondary toxic pollutant ('Bad').",
                    "Trap 3 — Cyclone Naming: Managed by WMO/ESCAP Panel of 13 North Indian Ocean nations (each contributes 13 names used sequentially)."
                ]
            }
        ]
    },
    {
        "id": "S_GEO_HIMALAYA_DISASTER",
        "subj": "Static Geography",
        "pillar": "Physical Geography & Disasters",
        "cluster": "Physiography, Rivers & Disasters",
        "staticType": "places",
        "title": "Himalayan Physiography, River Systems, GLOFs, Landslides & Disaster Management",
        "ncert": "NCERT Class 11 India: Physical Environment — Ch. 2, Ch. 3 & Ch. 7",
        "keywords": ["glof", "glacier", "landslide", "earthquake", "volcano", "river", "basin", "ndma", "disaster", "tsunami", "groundwater", "erosion", "himalaya", "plate tectonics"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "Why the Himalayas Are Seismically & Ecologically Fragile: India's tectonic plate is STILL colliding northward into the Eurasian plate (~5 cm/year), pushing the young fold mountains up while building enormous fault stress—explaining why the entire Himalayan arc and Northeast India fall in Seismic Zone V (highest risk).",
                    "What is a GLOF? As glaciers melt from global warming, meltwater pools behind unstable dams of loose rock and ice ('moraine'). If an avalanche or cloudburst breaches that loose wall, millions of cubic metres of water and boulders surge downstream in minutes (e.g., Sikkim South Lhonak Lake 2023)."
                ]
            },
            {
                "heading": "Drainage, Physiography & NDMA Framework",
                "bullets": [
                    "Three Parallel Himalayan Ranges: Greater Himalayas (Himadri — crystalline core, avg 6,000m, glaciers), Lesser Himalayas (Himachal — Pir Panjal, Dhauladhar, hill stations), Outer Himalayas (Shiwaliks — unconsolidated sediments, Duns, highly landslide-prone).",
                    "Antecedent Rivers: Indus, Sutlej, and Brahmaputra are OLDER than the Himalayas—they kept cutting deep V-shaped gorges as the mountains rose around them!",
                    "Disaster Management Act, 2005: Shifted India from relief-centric to proactive preparedness (Sendai Framework). 3-tier institutional chain: NDMA (chaired by PM), SDMA (chaired by CM), DDMA (chaired by District Collector) + NDRF (specialized response force) + NIDM (training).",
                    "Earthquake Waves: P-waves (primary, longitudinal, travel through solids, liquids & gases); S-waves (secondary, transverse, ONLY solids—creating the S-wave shadow zone that proved Earth's outer core is liquid!); Surface L/R-waves cause maximum building destruction."
                ]
            },
            {
                "heading": "Prelims Traps & Mains Framework",
                "bullets": [
                    "Trap 1 — Richter vs. Mercalli Scale: Richter/Moment Magnitude measures ENERGY released (logarithmic, open-ended); Mercalli measures observed DAMAGE/intensity (I to XII).",
                    "Trap 2 — East vs. West Flowing Peninsular Rivers: Mahanadi, Godavari, Krishna, Kaveri flow east forming wide deltas into Bay of Bengal; Narmada & Tapi flow west through RIFT VALLEYS forming estuaries (no deltas) into Arabian Sea.",
                    "Mains Angle: Unplanned hill-slope road cutting, hydropower tunnelling, and floodplain encroachment turn natural hazards into man-made disasters—demanding carrying-capacity studies and Early Warning Systems."
                ]
            }
        ]
    },
    {
        "id": "S_GEO_BIODIVERSITY_WPA",
        "subj": "Static Geography",
        "pillar": "Biodiversity, Parks & Climate Treaties",
        "cluster": "Species, Wetlands & Protected Areas",
        "staticType": "places",
        "title": "Biodiversity: WPA (1972), National Parks vs. Sanctuaries vs. Biosphere Reserves & IUCN",
        "ncert": "NCERT Class 12 Biology — Ch. 15 · Shankar IAS Environment — Protected Area Network",
        "keywords": ["wildlife protection", "national park", "sanctuary", "biosphere", "iucn", "tiger", "elephant", "cheetah", "rhino", "turtle", "dolphin", "cites", "species", "biodiversity", "ntca"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "In-Situ vs. Ex-Situ Conservation: Protecting a tiger inside Kaziranga or Corbett is In-Situ ('on-site' — preserves the entire food web). Protecting seeds in a Svalbard seed bank or animals in a zoo/botanical garden is Ex-Situ ('off-site' — emergency backup).",
                    "Keystone vs. Umbrella vs. Indicator Species: A Keystone species (tiger, sea otter) holds the ecosystem balance together; saving an Umbrella species (tiger/elephant) automatically protects hundreds of smaller species sharing its habitat; Indicator species (lichens for SO2 air pollution, river dolphins for freshwater health) act like nature's health alarms."
                ]
            },
            {
                "heading": "Protected Area Comparisons & WPA (1972 / 2022 Amendment)",
                "bullets": [
                    "National Park vs. Wildlife Sanctuary (WPA 1972): National Park has stricter protection (NO private grazing, forestry, or land rights allowed; boundary change needs NBWL approval; protects entire ecosystem). Wildlife Sanctuary permits regulated grazing/community rights and can focus on a single species.",
                    "Biosphere Reserve (UNESCO MAB Programme): Larger landscape with 3 concentric zones—Core (strictly untouched), Buffer (research, eco-tourism, limited activity), and Transition (sustainable human settlements & farming). India has 18 Biosphere Reserves (12 in UNESCO WNBR).",
                    "Wildlife (Protection) Amendment Act, 2022: Reduced 6 Schedules to 4—Schedule I (highest animal protection), Schedule II (lesser animal protection), Schedule III (protected plants), Schedule IV (CITES specimens). Removed separate 'Vermin' Schedule V (Centre can still notify vermin).",
                    "IUCN Red List Categories: Extinct (EX) → Extinct in Wild (EW) → Critically Endangered (CR) → Endangered (EN) → Vulnerable (VU) → Near Threatened (NT) → Least Concern (LC). Only CR, EN, and VU are grouped as 'Threatened'."
                ]
            },
            {
                "heading": "Prelims Traps & Key Distinctions",
                "bullets": [
                    "Trap 1 — Who Notifies Parks & Reserves? Both State and Central Governments can notify National Parks & Sanctuaries under WPA 1972. Tiger Reserves are notified by States on recommendation of NTCA (statutory body chaired by Environment Minister).",
                    "Trap 2 — Eco-Sensitive Zones (ESZ): Notified under the Environment (Protection) Act, 1986 (NOT WPA 1972!) as 'shock absorbers' around Parks/Sanctuaries (SC mandated minimum 1 km ESZ where feasible).",
                    "Trap 3 — CITES vs. CMS: CITES regulates international TRADE in endangered wildlife; CMS (Bonn Convention) protects MIGRATORY species across borders."
                ]
            }
        ]
    },
    {
        "id": "S_GEO_WETLANDS_RAMSAR",
        "subj": "Static Geography",
        "pillar": "Biodiversity, Parks & Climate Treaties",
        "cluster": "Species, Wetlands & Protected Areas",
        "staticType": "places",
        "title": "Wetlands, Ramsar Convention (Montreux Record), Mangroves & Coral Ecosystems",
        "ncert": "Shankar IAS Environment — Aquatic Ecosystems · NCERT Class 12 Biology",
        "keywords": ["ramsar", "wetland", "montreux", "mangrove", "coral", "estuary", "lake", "beel", "mishti", "amrit dharohar"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "Why Wetlands Are 'Kidneys of the Landscape': Just as kidneys filter toxins from blood, wetlands trap heavy metals/sewage, recharge groundwater, and act like giant sponges absorbing monsoon floodwaters (which is why concreting over urban lakes causes instant city flooding!).",
                    "Mangroves as Natural Sea Walls: Salt-tolerant coastal trees with breathing roots (pneumatophores) and viviparous seeds that absorb cyclone storm surges, trap coastal silt, and store up to 4× more 'Blue Carbon' per hectare than terrestrial forests."
                ]
            },
            {
                "heading": "Ramsar Convention & Key Conservation Initiatives",
                "bullets": [
                    "Ramsar Convention (1971, Iran — came into force 1975): Only global treaty dedicated to a single ecosystem (wetlands), promoting 'wise use'. Covers natural and human-made wetlands (lakes, marshes, mangroves, coral reefs, reservoirs; excludes river channels & paddy fields in India's 2017 Wetlands Rules).",
                    "Montreux Record: Register of Ramsar sites where ecological character has changed or is threatened by pollution/encroachment. Indian sites currently on Montreux Record: Keoladeo National Park (Rajasthan) and Loktak Lake (Manipur) [Chilika was removed after successful restoration!].",
                    "Coral Bleaching: Corals live in symbiosis with colourful photosynthetic algae (zooxanthellae). Ocean warming/acidification makes corals expel zooxanthellae, turning white and starving if heat stress persists.",
                    "Indian Initiatives: MISHTI (Mangrove Initiative for Shoreline Habitats & Tangible Incomes) and Amrit Dharohar (promoting Ramsar wetland ecotourism & local livelihoods)."
                ]
            },
            {
                "heading": "Prelims Traps & Key Distinctions",
                "bullets": [
                    "Trap 1 — Ramsar Is NOT a UN Treaty: Although it collaborates closely with UNEP/UNESCO, Ramsar is an independent intergovernmental treaty.",
                    "Trap 2 — India's Wetlands Rules, 2017: Explicitly exclude river channels, paddy fields, human-made drinking water tanks, and aquaculture ponds from statutory notification."
                ]
            }
        ]
    },
    {
        "id": "S_GEO_CLIMATE_TREATIES",
        "subj": "Static Geography",
        "pillar": "Biodiversity, Parks & Climate Treaties",
        "cluster": "Climate Treaties & Carbon Mechanisms",
        "staticType": "acts",
        "title": "Climate Change Science, UNFCCC/COP, Paris Agreement, Carbon Markets & Biochar",
        "ncert": "Shankar IAS Environment — Climate Change & International Conventions · NCERT Class 12",
        "keywords": ["unfccc", "paris agreement", "cop", "carbon", "biochar", "net zero", "cbdr", "minamata", "basel", "stockholm convention", "plastic treaty", "loss and damage", "cbam"],
        "sections": [
            {
                "heading": "Concept & Everyday Intuition",
                "bullets": [
                    "Greenhouse Effect vs. Global Warming: Natural greenhouse gases (CO2, CH4, N2O, H2O vapour) act like a blanket keeping Earth at a livable ~15°C instead of −18°C. Burning fossil fuels thickens that blanket—trapping outgoing long-wave infrared heat and disrupting rainfall, glaciers, and oceans.",
                    "Carbon Credit & Carbon Market Analogy: Suppose Factory A is allowed 100 tons of CO2 emissions but installs solar power and emits only 70 tons—it earns 30 Carbon Credits (1 credit = 1 tonne CO2e) that it can sell to Factory B which struggled to cut emissions, rewarding cleaner tech financially.",
                    "Biochar: Heating crop residue (like paddy straw) in a low-oxygen kiln (pyrolysis at 400–700°C) turns smoky farm waste into stable porous charcoal that locks carbon in soil for centuries while boosting water retention and crop yields!"
                ]
            },
            {
                "heading": "Global Treaties & Climate Architecture",
                "bullets": [
                    "Rio Earth Summit (1992): Birthed 3 Rio Conventions—UNFCCC (Climate), CBD (Biodiversity — Kunming-Montreal 30×30 target), and UNCCD (Desertification).",
                    "Kyoto Protocol (1997) vs. Paris Agreement (2015): Kyoto imposed top-down legally binding emission cuts ONLY on developed (Annex I) nations under CBDR-RC. Paris adopted a bottom-up model where ALL countries submit Nationally Determined Contributions (NDCs) to hold warming well below 2°C (pursuing 1.5°C), plus Article 6 global carbon markets and Loss & Damage Fund (COP27/28).",
                    "India's Carbon Credit Trading Scheme (CCTS): Established under Energy Conservation (Amendment) Act, 2022, regulated by BEE (Bureau of Energy Efficiency) to prepare domestic industry for EU's Carbon Border Adjustment Mechanism (CBAM).",
                    "Key Chemical/Ozone Treaties: Montreal Protocol (1987 — Ozone ODS) + Kigali Amendment (phasing down HFCs, potent GHGs); Minamata Convention (Mercury); Basel (Transboundary Hazardous Waste); Rotterdam (PIC for hazardous chemicals); Stockholm (Persistent Organic Pollutants — POPs)."
                ]
            },
            {
                "heading": "Prelims Traps & Key Distinctions",
                "bullets": [
                    "Trap 1 — Global Warming Potential (GWP): Methane (CH4) has ~28–30× the 100-year warming potential of CO2 (though shorter atmospheric lifetime); HFCs and SF6 are thousands of times stronger!",
                    "Trap 2 — CBDR-RC (Common But Differentiated Responsibilities): Bedrock of India's climate diplomacy—developed nations caused historical emissions and must provide climate finance ($300B+ NCQG) and technology transfer."
                ]
            }
        ]
    },
]
