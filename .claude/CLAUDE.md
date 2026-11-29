# CLAUDE.md - Certified (certification exam prep app)

Mobile-first static site of interactive lessons and timed practice exams,
deployed on Netlify. Live courses: Databricks DE Associate (complete) and
Databricks DE Professional (complete, see curriculum-index-de-professional.md
for unit/chapter placement and eyebrow labels).
Complete: AWS Data Engineer Associate (DEA-C01) (see
curriculum-index-aws-dea-c01.md, the authoritative source for unit/chapter
placement; the index is LOCKED against exam guide version 1.1 (12 Dec 2025),
verified 27 Sep 2026 from the official PDF. All 40 chapters are live:
chapters 1 to 36 are the original syllabus and chapters 37 to 40 are the gap
chapters that cover the eight skills version 1.1 added (Bedrock LLM calls in
a pipeline, vector stores and HNSW vs IVF, SageMaker Unified Studio and
SageMaker Catalog, data sharing patterns); they keep their numbers and are
placed at the end of Units 1, 2, 2 and 4 respectively, so play order inside a
unit is not strictly numeric. The five `aws-practice-exam-NN.html` exams carry
one question per chapter in scope, 14/25/33/40/40, and exams 04 and 05 each
add a seven-question Domain 4 drill extension (one per chapter 31 to 36 and
40) so the hub's Security and Governance drills have 28 questions: 47
questions and 94 minutes each. Two sealed full-length
mocks (`mock-exam-01` and `02`: 65 questions, 130 minutes, five select-two
items each, sampled at the 34/26/22/18 domain weights, their own scenarios)
are listed in the course home's "Full-length mock exams" section and are the
hub's Full mock pool.)
Complete: Databricks Data Analyst Associate (see
curriculum-index-databricks-data-analyst-associate.md and
cert-config-databricks-data-analyst-associate.md; the index is LOCKED,
verified against the official 30 Oct 2025 exam guide PDF on 28 Sep 2026: 9
units, 43 chapters, one per objective. All 43 chapters and the four section
exams (da-practice-exam-01 for Units 1 to 3, 02 for Unit 4, 03 for Units 5
and 6, 04 for Units 7 to 9; 43 questions in all) are live, as are the three
full mocks (da-practice-exam-05 to 07: 45 questions, 90 minutes, one per
chapter plus two extra Unit 4 items, new scenarios each, listed in the
course home's "Full-length mock exams" section; 178 questions in all). The
mocks are a sealed pool: never reuse their questions in the section exams
and never draw them into drills. The course launched free, is now paid
(Units 1 to 3 free through their practice exam, $9.99 unlock), has no
readiness quiz (deliberately, as for GenAI: the guide publishes no domain
weights and the frozen readiness engine prints "% of exam" under every bar;
the hub's Readiness check, weighted by objective count, covers it), and has
a practice hub at practice/databricks-da-associate
(see the practice hubs paragraph below). Exam guide names come first, with
the 2026 docs renames mentioned once each, see the cert config. Its blog
cluster is complete: eight posts listed in the Data Analyst Associate block
of blog/CONTENT_PLAN.md.)
Complete: Databricks Machine Learning Associate (see
curriculum-index-databricks-ml-associate.md and
cert-config-databricks-ml-associate.md; the index is LOCKED, verified against
the official 1 Mar 2025 exam guide PDF. All 38 chapters are live and cover
all 48 objectives: chapters 01 to 30 are the original syllabus and 31 to 38
are the gap chapters, placed inside Units 1 to 3 by objective, so play order
inside a unit is not strictly numeric. Six ml-practice-exam-NN.html exams
are live: 01 to 03 are cumulative section exams (Section 1; Sections 1 and
2; Sections 1 to 3, with 18, 27 and 42 questions, one per objective), 06 is
the Section 4 (Model Deployment) exam and Unit 4's practice test (18
questions, three per objective, 36 minutes), and 04 and 05 are full mocks
(48 questions, 90 minutes, one per objective, their own scenarios), listed in
the course home's "Full-length mock exams" section; 213 questions in all
with the readiness quiz. Exams map to objectives, not chapters: the
real exam is 48 scored questions against 48 objectives. The course is paid
(Unit 1 free, $9.99 unlock) and has a practice hub at
practice/databricks-ml-associate.)
Complete: Databricks Generative AI Engineer Associate (see
curriculum-index-databricks-genai-associate.md and
cert-config-databricks-genai-associate.md; the index is LOCKED, re-verified
against the official 18 Mar 2026 exam guide PDF on 12 Aug 2026. All 55
chapters across 6 units are live and cover all 56 objectives, and all seven
genai-practice-exam-NN.html exams (01-07) are live. Exams map to objectives
and SAMPLE them: the real exam is 45 scored questions against 56 objectives,
so one full mock cannot cover them all. No public readiness quiz, by
decision (7 Nov 2026): the guide publishes no domain weights and the frozen
readiness engine prints "% of exam" under every bar, so a quiz would
misstate the guide; the practice hub's Readiness check, labelled "% of
objectives", covers it.)
Complete: Databricks Certified Associate Developer for Apache Spark (see
curriculum-index-databricks-spark-developer-associate.md and
cert-config-databricks-spark-developer-associate.md; the index is LOCKED,
verified against the official 30 Oct 2025 exam guide PDF on 5 Oct 2026: 7
units mirroring the seven weighted sections (20/20/30/10/10/5/5, official),
40 chapters, one per objective with bundled objectives split. 45 single-answer
questions, 90 minutes, Python only, no select-two items. The course lives in
`databricks-apache-spark-developer-associate/` and is paid from launch (course
id spark-assoc, $9.99, Unit 1 free through spark-practice-exam-01, registered
in gate.ts, _shared.mjs and build_sitemap.py). All 40 chapters (Units 1 to
7) are live on the v2 template, plus all three section exams: Unit 1
(spark-practice-exam-01, 9 questions, 18 minutes), Units 2 to 3
(spark-practice-exam-02, 19 questions, 38 minutes) and Units 4 to 7
(spark-practice-exam-03, 12 questions, 24 minutes; 40 questions in all, one
per chapter). Chapter 40, the last chapter, closes Unit 7, so its NAV.next
is spark-practice-exam-03 ("Practice test"); Chapters 32, 36 and 38 close
Units 4 to 6 and point at the next chapter, since those units share exam 03. Multi-line code blocks
carry an inline white-space:pre (the shell does not keep newlines; see the
cert config). Exams use the
`spark-practice-exam-NN.html` prefix: 01 to 03 are the section exams (Unit 1;
Units 2 to 3; Units 4 to 7) and 04 to 06 are the three full mocks (45
single-answer questions, 90 minutes, sampled at the official weights as
9/9/13/5/4/3/2 per unit, their own scenarios: retail, IoT and finance, media,
logistics and healthcare), listed in the course home's "Full-length mock
exams" section; 175 questions in all. The mocks are a sealed pool: never
reuse their questions in the section exams and never draw them into drills.
The practice hub is practice/databricks-spark-associate (see the practice
hubs paragraph below). A public readiness quiz lives at
ready/databricks-spark-associate (12 new questions, five clusters re-grouped
from the seven sections: 20/20/30/10/20, counts 2/2/3/2/3); the hub keeps its
own weighted draw from the section exams. Its blog cluster is complete: eight
posts listed in the Spark Developer Associate block of blog/CONTENT_PLAN.md,
with the pillar guide and the quiz linked from the catalog row. The catalog
row, catalog.json entry, pricing row and footer links are live.)
Complete: AWS Certified AI Practitioner (AIF-C01) (see
curriculum-index-aws-aif-c01.md and cert-config-aws-aif-c01.md; the index is
LOCKED on 11 Oct 2026 against the official exam guide PDF version 1.1 dated
30 Apr 2026: 58 chapters across 5 units covering all 69 objectives, the first
Foundational-tier course (difficulty badge `difficulty-badge--foundational`).
The course lives in `aws-ai-practitioner/` with the `aif-practice-exam-NN.html`
exam prefix and is built on the v2 template. Units 1 and 2 are live: chapters
01 to 28 plus their section exams, aif-practice-exam-01 (Unit 1, chapters 1 to
14) and 02 (Unit 2, chapters 15 to 28), 14 questions and 28 minutes each, one
per chapter, headers citing chapter and objective, a few select-two items, 70%
practice target. Chapters 14 and 28 close their units, so their NAV.next is
the unit's exam ("Practice test"). Unit 3 is live too: chapters 29 to 43
(FM selection, inference parameters, RAG, vector stores, the customization
ladder, prompt engineering, training and fine-tuning data, evaluation and
business metrics) and aif-practice-exam-03 (15 questions, 30 minutes, three
select-two items); chapter 43 closes the unit, so its NAV.next is exam 03.
Units 4 and 5 are live too: chapters 44 to 51 (responsible AI) and 52 to 58
(security, compliance and governance), so all 58 chapters are live, plus
aif-practice-exam-04 (Units 4 and 5, chapters 44 to 58: 15 questions, 30
minutes, three select-two items; 58 section-exam questions in all).
Chapter 58, the last chapter, closes Unit 5, so its NAV.next is exam 04
("Practice test"); chapter 51 closes Unit 4 and points at chapter 52,
since Units 4 and 5 share exam 04.
Three sealed full mocks are live too (aif-practice-exam-05 to 07: 50
questions, 90 minutes, five select-two items each, sampled at the
10/12/14/7/7 domain counts, one objective per question so that the three
together reach all 69 objectives; their own scenarios: retail and finance,
health and public sector, media, travel and industry), listed in the course
home's "Full-length mock exams" section; 208 questions in all. The mocks are
a sealed pool: never reuse their questions in the section exams and never
draw them into drills. A public readiness quiz lives at ready/aws-aif-c01
(12 new questions, five domains at the official 20/24/28/14/14 weights,
counts 2/3/3/2/2, scenarios reused from none of the seven exams), linked
from the catalog row, the pillar guide and the study plan post. The course
home lists all 58 chapters and its
Practice toggle links the hub at practice/aws-aif-c01 (see the practice hubs
paragraph below). Paid from launch: course id aws-aif, $9.99, Unit 1 free through
aif-practice-exam-01, registered in gate.ts, _shared.mjs and build_sitemap.py;
checkout needs the Netlify env var STRIPE_PRICE_AWS_AIF set to a $9.99 Stripe
Price. The engine has no ordering or matching question types; the course
home says so.
Amazon SageMaker Model Monitor is closed to new customers (30 Jul 2026), so no
question should hinge on it. The same holds for Amazon SageMaker Clarify and
Amazon Augmented AI (A2I), both closed to new customers per their AWS docs
pages (checked 14 Oct 2026): lessons name Clarify with that status, A2I not
at all, and teach the practices (subgroup analysis, human review) instead.)
Complete: AWS Certified Cloud Practitioner (CLF-C02) (see
curriculum-index-aws-clf-c02.md and cert-config-aws-clf-c02.md; the index is
LOCKED on 20 Nov 2026 against the official exam guide PDF version 1.3 dated
29 Oct 2026: 4 units, 64 chapters covering all 88 skills (skill ids are ours,
in guide order, frozen), the second Foundational-tier course. There is no
CLF-C03: third-party pages that say so are wrong, the official guide is
CLF-C02. The course lives in `aws-cloud-practitioner/` with the
`clf-practice-exam-NN.html` prefix (01 to 04 unit exams, 05 to 07 sealed
50-question, 90-minute mocks) and course id `aws-clf`; catalog
id `aws-clf-c02` (never rename it). Unit 1 is live (20 Nov 2026): chapters 01
to 12 on the v2 template (Cloud Concepts; 09 and 10 are TO), accents cloud
sky #a0c4ec (Ch 01 to 06) and aqua #3cf2f2 (Ch 07 to 12), every data-step
element with an inline pointer-events:none, plus clf-practice-exam-01 (12
questions, 24 minutes, 70% practice target, select-two items on Ch 04 and
07). Chapter 12 closes Unit 1, so its NAV.next is clf-practice-exam-01
("Practice test"). Unit 2 is live too (20 Nov 2026): chapters 13 to 28
(Security and Compliance; 15 and 20 are TO) in steel slate #bcc8d8, with
rose #fc447c on the threat chapters 18 and 26, plus clf-practice-exam-02
(16 questions, 32 minutes, select-two items on Ch 14, 18 and 22); chapter
28's NAV.next is clf-practice-exam-02. Lessons name AWS Security Hub and
AWS Security Hub CSPM once each, and teach the current root-only task list
(changing the support plan is no longer root-only). Unit 3 is live too
(20 Nov 2026): chapters 29 to 55 (Cloud Technology and Services; 31, 36,
37, 40, 45, 47, 49, 50 and 54 are TO) in six bands (teal 29-34, coral
35-39, violet 40-43, blue 44-47, leaf 48-51, magenta 52-55), plus
clf-practice-exam-03 (27 questions, 54 minutes, select-two items on Ch
38, 49 and 53; letters 6/6/6/6); chapter 55's NAV.next is
clf-practice-exam-03. Lessons name the docs titles AWS Quick and Amazon
WorkSpaces Applications once each, state Amazon Q's status once, and never
quote a Lambda timeout. Unit 4 is live too (20 Nov 2026): chapters 56 to 64
(Billing, Pricing, and Support; 56, 59 and 61 are TO) in lime #acf868
(56-60) and mint #a4e8bc (61-64), plus clf-practice-exam-04 (9 questions,
18 minutes, one select-two item on Ch 58; letters 2/2/2/2); chapter 64, the
last chapter of the course, closes Unit 4, so its NAV.next is
clf-practice-exam-04 ("Practice test"). All 64 chapters and the four unit
exams (64 questions) are live, and so are the three sealed full mocks
(20 Nov 2026): clf-practice-exam-05 to 07, 50 questions in 90 minutes,
12/15/17/6 by domain, five select-two items each, headers `/* QN · Ch NN
- name · Skill x */`, their own scenarios (05 retail and financial
services, 06 healthcare and public sector, 07 media, travel and
manufacturing), chapters allocated so the three together reach all 64 and
no chapter repeats a correct answer across mocks, listed in the course
home's "Full-length mock exams" section; 214 questions in all. The mocks
are a sealed pool: never reuse their questions in the unit exams and never
draw them into drills. The practice hub is live at practice/aws-clf-c02
(see the practice hubs paragraph below), linked from the course home's
Learn / Practice toggle, the catalog row, the practice index and the
footer's Practice column. The catalog row shows "Live now" (64 chapters,
214 questions, 3 mocks). A public readiness quiz lives at
ready/aws-clf-c02 (12 new questions, four domains at the official
24/30/34/12 weights, counts 3/4/4/1, scenarios reused from none of the
seven exams), linked from the catalog row's "Am I ready?", the pillar guide
and the study plan post. No lesson or question quotes a price, discount percentage
or support response time. Paid from launch: $9.99, Unit 1 free through
clf-practice-exam-01, registered in gate.ts, _shared.mjs, build_sitemap.py
and catalog.json; checkout needs the Netlify env var STRIPE_PRICE_AWS_CLF set
to a $9.99 Stripe Price before Unit 2 ships. The root catalog row reads "In
progress"; the course home's Practice tab is disabled ("Soon") until the hub
at practice/aws-clf-c02 exists. The exam guide still names AWS Application
Migration Service (docs: AWS Transform MGN), AWS Migration Hub and AWS
Application Discovery Service (both closed to new customers): lessons name
each status once and no question hinges on the closed services. Support plan
names follow guide 1.3 and the AWS Support page: Basic Support, AWS Business
Support+, AWS Enterprise Support, AWS Unified Operations. Its seven-post blog
cluster (blog/CONTENT_PLAN.md) now points at the course home. validate.py
requires every exam's CHAPTERS.list to mirror all chapters with a `file:` in
UNITS, so regenerate the list in each live CLF exam when a unit ships (free
stays 1 to 12).)
Complete: Databricks Certified Context Engineer Associate (see
curriculum-index-databricks-context-engineer-associate.md and
cert-config-databricks-context-engineer-associate.md; the index is LOCKED,
verified against the official 29 Jul 2026 exam guide on 6 Nov 2026: 7 units
mirroring the seven weighted sections (16/9/20/18/13/11/13, official), 48
chapters covering all 45 objectives, v2 template, one case-study company
(Larkspur Mutual) bookending every lesson. The course lives in
`databricks-context-engineer-associate/` with the `ctx-practice-exam-NN.html`
prefix: 01 to 07 are the unit exams (one per unit, one question per chapter,
48 in all; each unit's last chapter points at its exam) and 08 to 10 are the
three sealed full mocks (45 questions, 90 minutes, weighted like the real
exam, a few select-two items, headers read `/* QN - Ch N */`), listed in the
course home's "Full-length mock exams" section; 183 questions in all. The
mocks are a sealed pool: never reuse their questions in the unit exams and
never draw them into drills. Course id `ctx-assoc`; the course is FREE at
launch (every chapter in each exam's CHAPTERS.free, not registered in gate.ts
or _shared.mjs, catalog row "Free, every unit open at launch"); gating it
later means adding it to gate.ts and _shared.mjs, narrowing every free list
(exams, readiness quiz, hub FREE_CHAPTERS) and flipping the hub's SOURCES to
free:false past the free unit. The practice hub is
practice/databricks-context-associate (see the practice hubs paragraph
below). A public readiness quiz lives at ready/databricks-context-associate
(12 new questions, none at Larkspur, five clusters re-grouped from the seven
sections: Foundations and Instructions 25, Retrieval 20, Memory 18, Tools 13,
Compaction and Multi-Agent 24, counts 3/2/2/2/3). The pillar guide is
blog/databricks-context-engineer-associate-certification-guide; the rest of
its eight-post cluster is queued in blog/CONTENT_PLAN.md. Terminology follows
the guide: "Databricks AI Search" and "Genie space", each docs rename named
once, see the cert config.)
Complete: Databricks Certified Machine Learning Professional (see
curriculum-index-databricks-ml-professional.md and
cert-config-databricks-ml-professional.md; the index is LOCKED on 15 Nov 2026,
verified against the official 30 Sep 2025 exam guide PDF: 6 units and 52
chapters covering all 47 objectives, v2 template, one case-study company
(Fernway Market) bookending every lesson. Units 1 to 3 split Section 1 (Model
Development, 44%) along its sub-headings, Units 4 and 5 split Section 2
(MLOps, 44%), Unit 6 is Section 3 (Model Deployment, 12%). The course lives
in `databricks-machine-learning-professional/` with the
`mlp-practice-exam-NN.html` prefix (01 to 06 unit exams, 07 to 09 sealed
59-question, 120-minute mocks) and course id `ml-pro`. Unit 1 is live
(15 Nov 2026): chapters 01 to 08 on the v2 template in the ember Unit 1
palette (Spark ML fit, pipelines, feature transformers, estimator choice,
05 CrossValidator vs TrainValidationSplit (TO), evaluators and metrics,
batch and streaming scoring, 08 Spark ML vs single-node inference (TO)),
plus mlp-practice-exam-01 (8 questions, one per chapter, 16 minutes, 70%
practice target, CHAPTERS table with course "ml-pro" and every chapter in
free while the course is unpriced). Chapter 08 closes Unit 1, so its
NAV.next is mlp-practice-exam-01 ("Practice test"). Unit 2 is live too
(15 Nov 2026), in the aqua Unit 2 palette: 09 Spark ML vs pandas UDFs and
function APIs, 10 group-specific training with applyInPandas and MLflow
child runs, 11 group-specific inference (load once per group, router
pyfunc through spark_udf), 12 Optuna with MlflowStorage and
MlflowSparkStudy, 13 Ray Tune on setup_ray_cluster with MLflow, 14
vertical vs horizontal scaling (TO), 15 data vs model parallelism (TO),
16 Ray vs Spark (TO), plus mlp-practice-exam-02 (8 questions, 16
minutes); chapter 16's NAV.next is mlp-practice-exam-02. Unit 3 is live
too (15 Nov 2026), in the lilac Unit 3 palette: 17 nested runs, 18 custom
metrics, params, artifacts and tags, 19 custom PyFunc with request-time
features, 20 point-in-time lookups (timeseries_columns,
timestamp_lookup_key, lookback_window), 21 Feature Engineering client
pipelines (create_table, write_table merge, scheduled jobs), 22 Online
Feature Stores (create_online_store, publish_table modes; legacy online
tables named once as retired), 23 streaming features (streaming
write_table, CONTINUOUS publish), 24 on-demand features (UC Python UDF via
FeatureFunction) and Feature Serving endpoints, plus mlp-practice-exam-03
(8 questions, 16 minutes); chapter 24's NAV.next is mlp-practice-exam-03. Unit 4 is live too
(15 Nov 2026), in the lime Unit 4 palette: 25 the deploy-code lifecycle
pipeline (dev, staging, prod; PR unit tests, staging integration tests,
release branch; Challenger and Champion), 26 deploy code vs deploy models
(TO), 27 mapping Databricks features to lifecycle activities, 28 model
versions and aliases in Unity Catalog (stages named once as legacy), 29
unit testing notebook functions with pytest, 30 which tests run where, 31
end-to-end integration tests and selective re-runs, 32 notebooks vs Python
modules (TO), 33 scalable ML environments (workspace and catalog per
environment, read-only prod for dev), 34 Declarative Automation Bundles
(formerly Databricks Asset Bundles, named once), plus mlp-practice-exam-04
(10 questions, 20 minutes); chapter 34's NAV.next is mlp-practice-exam-04. Unit 5 is live too
(15 Nov 2026), in the rose Unit 5 palette: 35 triggering retraining (SQL
alert plus webhook, schedule first), 36 selecting the top model (log loss
for threshold actions), 37 numerical vs categorical drift tests (TO), 38
profile types (TO; data profiling named once as formerly Lakehouse
Monitoring), 39 building a monitor with w.data_quality.create_monitor
(quality_monitors named as deprecated), 40 monitoring pipeline anatomy,
41 baseline vs consecutive drift (TO), 42 drift alerts and alert fatigue,
43 performance trends from AI Gateway-enabled inference tables, 44 custom
metrics, 45 slicing and granularity, 46 endpoint health metrics, plus
mlp-practice-exam-05 (12 questions, 24 minutes); chapter 46's NAV.next is
mlp-practice-exam-05. Unit 6 is live too (15 Nov 2026), in the mint Unit 6
palette: 47 blue-green vs canary (TO), 48 served entities and traffic
split, 49 scaling a high-traffic endpoint (provisioned concurrency = QPS x
execution time, route optimization at creation, OAuth only), 50
registering custom PyFunc models with artifacts and code_paths, 51
deploying with the Deployments SDK vs REST API vs UI, 52 querying with
REST vs the Deployments SDK predict, plus mlp-practice-exam-06 (6
questions, 12 minutes); chapter 52, the last chapter, closes Unit 6, so its
NAV.next is mlp-practice-exam-06 ("Practice test"). All 52 chapters and
the six unit exams are live (52 questions), and so are the three sealed
full mocks (15 Nov 2026): mlp-practice-exam-07 to 09, 59 single-answer
questions each in 120 minutes, 9/9/8/11/15/7 by unit (44/44/12 by
section), every chapter at least once per mock, headers read
`/* QN - Ch N */`, their own scenarios (07 bank and insurer, 08 clinics
and utility, 09 streaming, airline and freight), listed in the course
home's "Full-length mock exams" section; 229 questions in all. The mocks
are a sealed pool: never reuse their questions in the unit exams and never
draw them into drills. The practice hub is live at
practice/databricks-ml-professional (see the practice hubs paragraph
below), linked from the course home's Learn / Practice toggle, the root
catalog row, the practice index and the footer's Practice column. The
course is content-complete and linked site-wide (15 Nov 2026): a root
catalog row with the "Live now" badge (52 chapters, 229 questions, 3
mocks; rerun build_catalog.py when a count changes), catalog.json entry
`databricks-mlp` (never rename it), the footer's Courses column, a free row
on /pricing, and OPEN_COURSES in build_sitemap.py, so every page ships in
the sitemap while the course is free. Register it in gate.ts and
_shared.mjs, and move it from OPEN_COURSES to FREE_STEMS, once it is
priced. Its blog cluster has five posts (16 Nov 2026), listed in the Machine
Learning Professional block of blog/CONTENT_PLAN.md, with the pillar guide
blog/databricks-machine-learning-professional-certification-guide linked
from the catalog row. validate.py requires every exam's CHAPTERS.list to mirror all
chapters that have a `file:` in UNITS, so regenerate the list in each live
exam when a unit ships.
Terminology teaches the current product names (data profiling, Online
Feature Stores, Declarative Automation Bundles) and names each guide-era
name once, see the cert config.)
Complete: AWS Certified Generative AI Developer - Professional (AIP-C01)
(see curriculum-index-aws-aip-c01.md and cert-config-aws-aip-c01.md; the
index is LOCKED on 28 Nov 2026 against the official exam guide pages: 5 units
mirroring the five weighted domains (31/26/20/12/11, official), 20 modules
mirroring the 20 task statements (the MLA-C02 three-level model) and 96
chapters covering all 98 guide skills (skill ids are the guide's own), 10 of
them TO. The first AWS Professional course, v2 template, one case-study
company (Tessera Mutual, an insurer; protagonist Dana Okafor) bookending
every lesson. Unit 1 is live (28 Nov 2026): chapters 01 to 28 in the teal
Unit 1 palette (Module 1.1 architecture and proof of concept, 01 to 03; 1.2
model selection, switching, resilience, customized models and lifecycle, 04
to 08; 1.3 data validation, multimodal pipelines, input formatting and
quality, 09 to 12; 1.4 vector stores (13 TO), metadata, scale, enterprise
sources and sync, 13 to 17; 1.5 chunking (18 TO), embeddings, hybrid search
and reranking, query handling, function calling and MCP, 18 to 22; 1.6
instruction frameworks, conversation context, prompt governance, prompt QA,
refinement and Amazon Bedrock Flows, 23 to 28), every data-step element with
an inline pointer-events:none, plus aip-practice-exam-01 (28 questions, one
per chapter, 56 minutes at the house 2 minutes per question, 75% practice
target, three select-two items on Ch 13, 20 and 25, CHAPTERS table with
course "aws-aip" and free 1 to 28). Chapter 28 closes Unit 1, so its NAV.next
is aip-practice-exam-01 ("Practice test"). validate.py requires every exam's
CHAPTERS.list to mirror all chapters with a `file:` in UNITS, so regenerate
the list in each live AIP exam when a unit ships. Unit 2 is live too (28 Nov 2026): chapters 29 to
53 in the indigo Unit 2 palette (Module 2.1 agents: memory, ReAct, safeguards,
multi-model, human in the loop, tools, 35 MCP on Lambda vs ECS (TO); 2.2
deployment: 36 on-demand vs reserved vs SageMaker AI (TO), LLM containers,
cascading; 2.3 integration: legacy systems, existing apps, federation,
Outposts and Wavelength, CI/CD, GenAI gateway; 2.4 invocation: 45 sync vs
async (TO), streaming, resilient calls, 48 static vs dynamic routing (TO);
2.5 interfaces and tooling: Amplify AI kit and OpenAPI, Bedrock Data
Automation, 51 Amazon Q Developer (status named once, Kiro taught), 52
agents vs Step Functions vs prompt chaining (TO), troubleshooting), plus
aip-practice-exam-02 (25 questions, 50 minutes, select-two items on Ch 33,
40 and 47); chapter 53's NAV.next is aip-practice-exam-02. Unit 3 is live too (29 Nov 2026): chapters 54 to 72
in the crimson Unit 3 palette (Module 3.1 safety: guardrail policies, custom
moderation, toxicity and text-to-SQL, grounding, structured outputs, defense
in depth, prompt injection; 3.2 data security: VPC endpoints, Lake
Formation, 63 Comprehend vs Macie (TO), Bedrock privacy and retention,
masking; 3.3 governance: model cards and lineage, source tracking,
organizational policy, continuous monitoring; 3.4 transparency: traces,
fairness evaluations, policy-compliant systems), plus aip-practice-exam-03
(19 questions, 38 minutes, select-two items on Ch 58, 64 and 69); chapter
72's NAV.next is aip-practice-exam-03. Units 4 and 5 are live too (29 Nov 2026), so all 96
chapters are live: chapters 73 to 85 in the lime Unit 4 palette (tokens, model
tiering, capacity, 76 prompt vs semantic vs edge caching (TO), 77 latency vs
cost (TO), retrieval performance, inference parameters, profiling,
observability, invocation logs and anomalies, agent observability, vector
store operations, failure modes) and 86 to 96 in the magenta Unit 5 palette
(evaluation metrics, Bedrock evaluations and canaries, user feedback, quality
gates, RAG evaluation, retrieval testing, agent evaluation with AgentCore
Evaluations, context overflow, API errors, prompt and retrieval
troubleshooting), plus aip-practice-exam-04 (13 questions, 26 minutes,
select-two on Ch 75, 80 and 83) and 05 (11 questions, 22 minutes,
select-two on Ch 89 and 94); 96 unit-exam questions in all. Chapters 85 and
96 point at exams 04 and 05. The three sealed full mocks are live too (28 Nov 2026):
aip-practice-exam-06 to 08, 65 questions in 156 minutes (the real exam's
2.4 minutes a question, the owner's decision), 75% practice target,
20/17/13/8/7 by domain, five select-two items each, headers `/* QN · Ch NN
- name · Skill x */`, their own scenarios (06 retail and banking, 07
healthcare and public sector, 08 media, travel and manufacturing; never
Tessera Mutual), chapters allocated so the three together reach all 96,
listed in the course home's "Full-length mock exams" section; 291 questions
in all. The mocks are a sealed pool: never reuse their questions in the
unit exams and never draw them into drills. The practice hub is live at
practice/aws-aip-c01 (see the practice hubs paragraph below), linked from
the course home's Learn / Practice toggle, the root catalog row, the
practice index and the footer's Practice column. A public readiness quiz
lives at ready/aws-aip-c01 (12 new questions, five domains at the official
31/26/20/12/11 weights, counts 4/3/2/2/1, scenarios reused from none of the
eight exams and none at Tessera Mutual), linked from the catalog row's "Am
I ready?". The course is content-complete and linked site-wide (28 Nov
2026): a root catalog row with the "Live now" badge (96 chapters, 291
questions, 3 mocks; rerun build_catalog.py when a count changes),
catalog.json entry `aws-aip-c01` (never rename it), the footer's Courses
and Practice columns, a free row on /pricing, and OPEN_COURSES in
build_sitemap.py. It is FREE at launch, the owner's decision: every chapter
in each exam's CHAPTERS.free, FREE_UNITS 99 on the course home, every hub
source free:true, not registered in gate.ts or _shared.mjs; gating it later
means adding it to gate.ts and _shared.mjs, moving it from OPEN_COURSES to
FREE_STEMS, narrowing every free list (exams, readiness quiz, hub
FREE_CHAPTERS) and flipping the hub's SOURCES to free:false past the free
unit. Its blog cluster has four posts (29 Nov 2026), listed in the AIP-C01
block of blog/CONTENT_PLAN.md with five more queued, and the pillar guide
blog/aws-generative-ai-developer-professional-aip-c01-certification-guide is
linked from the catalog row ("Read the guide"). Exam prefix `aip-practice-exam-NN.html` (01 to 05 unit
exams, 06 to 08 sealed mocks), course id `aws-aip`, catalog id
`aws-aip-c01`. The guide says "Amazon Bedrock Prompt Flows": teach "Amazon
Bedrock Flows" and name the old name once. Never borrow cast or systems
from Larkspur Mutual, the Context Engineer course's insurer.)
In progress: AWS Certified Solutions Architect Associate (SAA-C03) (see
curriculum-index-aws-saa-c03.md and cert-config-aws-saa-c03.md; the index is
LOCKED on 21 Oct 2026 against the official SAA-C03 exam guide PDF: 89
chapters across 4 units and 14 modules, the MLA-C02 three-level model. The
mapping is one chapter per guide skill (79) plus 10 K-anchored chapters for
exam-critical knowledge items; K and S ids are ours, in guide order, and
frozen. Unit 1 is complete: Modules 1.1 to 1.3 (chapters 01 to 23) are
live on the v2 template and wired into the course home: 1.1 is identity and
access (01 to 07), 1.2 is workload and network security (08 segmentation,
09 routing and egress, 10 security groups vs NACLs (TO), 11 VPC endpoints
(TO), 12 WAF, Shield, Firewall Manager and Network Firewall, 13 Secrets
Manager vs Parameter Store (TO), 14 Cognito, 15 threat detection, 16 VPN and
Direct Connect (TO)), 1.3 is data security (17 compliance services, 18 KMS
at rest, 19 TLS and ACM in transit, 20 key policies and grants, 21 backups
and replication, 22 S3 data protection policies, 23 key rotation and
certificate renewal). Module 2.1 is live too (24 architecture styles (TO), 25
scaling strategies (TO), 26 SQS, 27 SQS vs SNS vs EventBridge vs Amazon MQ
(TO), 28 containers (TO), 29 Lambda, 30 API Gateway, 31 Step Functions, 32
managed AI services) and Module 2.2 (33 immutable infrastructure, 34 HA
across AZs and Regions, 35 Route 53, 36 availability metrics, 37 single
points of failure, 38 data durability, 39 DR strategies (TO), 40 legacy
reliability), so Unit 2 is complete. Module 3.1 is live too (41 storage
performance: EBS volume types, instance store, S3 throughput, FSx for
Lustre; 42 object vs file vs block (TO)), as is Module 3.2 (43 decoupling
for scale, 44 EC2 Auto Scaling policies, 45 EC2 instance types, 46 Lambda
memory and Fargate task size) and Module 3.3 (47 read replicas, 48
database architectures, 49 MySQL vs PostgreSQL and RDS vs Aurora (TO), 50
database types (TO), 51 caching strategies and DAX (TO)) and Module 3.4
(52 peering vs Transit Gateway vs PrivateLink (TO), 53 CIDR planning, IPv6
and subnet sizing, 54 placement groups, Local Zones, Wavelength and
Outposts, 55 ALB vs NLB vs GWLB (TO)) and Module 3.5 (56 data lake with
Glue Data Catalog and Lake Formation, 57 Kinesis Data Streams vs Firehose
vs MSK (TO), 58 DataSync vs Transfer Family vs Data Transfer Terminal
(TO), 59 Amazon Quick on Athena, Redshift and OpenSearch, 60 Glue vs EMR
vs Batch (TO), 61 ingestion frequency, buffering and entry points, 62 CSV
to Parquet), so Unit 3 is complete. The Unit 3 practice exam is live:
saa-practice-exam-03 (22 questions, one per chapter 41 to 62, 44 minutes,
72% pass, three select-two items on Ch 44, 50 and 57), linked from the Unit
3 test row, and Chapter 62's NAV points at it ("Practice test"). The Unit 2
practice exam is live:
saa-practice-exam-02 (17 questions, one per chapter 24 to 40, 34 minutes,
72% pass, three select-two items on Ch 27, 34 and 37), linked from the Unit
2 test row, and Chapter 40's NAV points at it ("Practice test"). Module
4.1 is live too (63 cost visibility, 64 batch uploads and Requester Pays,
65 storage sizing, 66 lowest-cost transfer, 67 storage auto scaling, 68 S3
lifecycles, 69 backup and archival, 70 Storage Gateway vs DataSync vs
Transfer Family (TO), 71 S3 storage classes (TO), 72 S3 vs EFS vs FSx vs
EBS (TO)), as is Module 4.2 (73 purchasing options (TO), 74 scaling for
cost and EC2 hibernation, 75 Lambda vs Fargate vs EC2 (TO), 76
availability by workload class, 77 instance family for cost, 78
right-sizing with Compute Optimizer) and Module 4.3 (79 database backup
and retention, 80 DynamoDB vs RDS, serverless vs provisioned (TO), 81
columnar and time-series data, 82 DMS homogeneous vs heterogeneous
(TO)) and Module 4.4 (83 NAT for cost (TO), 84 Direct Connect vs VPN vs
internet for cost (TO), 85 routing to minimize transfer costs, 86
CloudFront vs Global Accelerator (TO), 87 network optimization review,
88 throttling strategy, 89 bandwidth allocation), so all 89 chapters are
live and Unit 4 is complete. The Unit 4 practice exam is live too:
saa-practice-exam-04 (27 questions, one per chapter 63 to 89, 54
minutes, 72% pass, three select-two items on Ch 68, 73 and 85), linked
from the Unit 4 test row, and Chapter 89, the last chapter of the course,
points at it ("Practice test"). All four unit exams are live, and so are the
three sealed full mocks (saa-practice-exam-05 to 07: 65 questions, 130
minutes, 72% pass, 20/17/15/13 by domain, five select-two items each,
their own scenarios: retail and financial services, healthcare and media,
logistics, gaming and public sector; chapters sampled so the three
together reach all 89), linked from the course home's "Full-length mock
exams" section; 284 exam questions in all. The mocks are a sealed pool:
never reuse their questions in the unit exams and never draw them into
drills. The course is content-complete and shows "Live now" on the
root catalog (with "Read the guide", "Am I ready?", Practice and "Start
learning" links). A public readiness quiz lives at ready/aws-saa-c03 (12
new questions, four domains at the official 30/26/24/20 weights, counts
4/3/3/2, scenarios reused from none of the seven exams), linked from the
catalog row, the pillar guide and the study plan post; its practice hub
is live at practice/aws-saa-c03 (see the practice hubs paragraph below),
linked from the course home's Learn / Practice toggle, the practice index
and the site footer. It is paid from launch: course id aws-saa, $14.99,
Unit 1 free through saa-practice-exam-01, registered in gate.ts,
_shared.mjs, build_sitemap.py and catalog.json (1 Nov 2026); checkout needs
the Netlify env var STRIPE_PRICE_AWS_SAA set to a $14.99 Stripe Price. The Unit 1
practice exam is live too: saa-practice-exam-01 (23 questions, one per
chapter, 46 minutes, 72% pass, three select-two items on Ch 05, 12 and 21,
CHAPTERS table with course "aws-saa" and free 1 to 23), linked from the Unit
1 test row, and Chapter 23's NAV points at it ("Practice test"). validate.py requires every exam's
`CHAPTERS.list` to mirror all chapters that have a `file:` in UNITS, so
when a module ships, regenerate the list in each live SAA exam (free stays
1 to 23). Every
`data-step` element in these lessons carries an inline
`pointer-events:none`: the frozen v2 engine's `.step-on` sets
`pointer-events:auto`, which beats the hidden card's `none`, so a revealed
step element on a later card can sit over a quiz choice and swallow the
tap. Keep the inline style on new SAA lessons. Folder
`aws-solutions-architect-associate/`, exam
prefix `saa-practice-exam-NN.html` (01 to 04 unit exams, 05 to 07 sealed
65-question mocks), course id aws-saa. Accents are per module band,
listed in the cert config. Snowball Edge and vault-based Amazon Glacier are
closed to new customers: lessons teach AWS Data Transfer Terminal and the S3
Glacier storage classes instead.)

## Books pilot (separate engine, not a certification course)

`books/` holds a pilot for micro-learning on non-fiction books. It is a
different product on a different engine and none of the lesson, exam or
practice-hub rules in this file apply to it, except the hard rules on em
dashes and SVG art. All four engine milestones are built (21 Nov 2026):

- `books/engine/book-engine.v1.js` and `.css` are ONE shared engine loaded by
  every book lesson (the "no shared JS" rule belongs to the cert engines).
  Fixes there reach every lesson, so keep them backward compatible; a breaking
  change ships as `book-engine.v2.js`. Card types today: cover, concept, case,
  compare, scene, video, dialogue (two or three characters, one speech bubble
  per tap), timeline (dated events, one per tap), figure (one big number),
  evolve (one diagram that changes with each tap, see below),
  explorable (a slider driving a live chart), simulate (coins, dice or drift,
  run in batches), choice (single, or `select: N`), predict, sort, bucket,
  estimate (a number within a tolerance), label (place names on a drawing),
  spot (tap the wrong line of a worked solution), reflect, commit, done. The layout is one column on a phone and two panes (art beside
  text) from 900px. The engine sends GA4 events (lesson_start, card_view,
  answer, lesson_complete) carrying ids and right or wrong only, never the
  learner's written text.
- A video card is optional (at most one per lesson, 30 to 60 seconds, and the
  next card must ask the learner to act on it). It never gates Continue and
  loads nothing until the poster is tapped. Three hosts, each taking a
  portrait and a landscape source: `host: "youtube"` is the normal one (the
  sources are 11-character video ids, embedded from youtube-nocookie.com,
  `captions: "youtube"` or `"burned-in"`); `host: "file"` takes .mp4 or .webm
  URLs and a .vtt captions file (or burned-in captions), played in a plain
  `<video>`; `host: "drive"` takes Google Drive file ids and is a stopgap
  only, because Drive's player is landscape on phones whatever the clip's
  shape. Every video card needs a poster image per shape under the book's
  `media/` folder and a transcript. The sample lesson plays two labelled
  placeholder clips from `books/meditations/media/` with `host: "file"`
  until real clips are on YouTube.
- Real clip recipe: upload the vertical and the wide cut to YouTube as two
  videos (the vertical one becomes a Short, which embeds fine), set each to
  Public or Unlisted with embedding allowed (Private cannot be embedded), add
  captions there or burn them in, then put the two ids in the card's
  `sources` and replace its posters and transcript.
- What goes inside a clip (22 Nov 2026): `.claude/explainer-video-spec.md`.
  Animated-maths explainer style (dark backdrop, one colour per quantity from
  the book's variable table, morphs not cuts, puzzle before notation), built
  in Manim Community, with Cee (the brand C with eyes and the gold check as
  its hand, no mouth, never speaks) as the only character. Never use
  3Blue1Brown's pi creatures, code or clips, or remake their scenes.
  Cee's poses and the Manim helper live in `books/_shared/video/`. First real
  clip (22 Nov 2026): infinite-powers-v2 lesson 1, card `principle-clip`
  (the Infinity Principle, 43 s, captions burned in, narrated with the
  Kokoro `af_heart` text-to-speech voice via video-src/narrate.py),
  served from `media/` with `host: "file"` until it is uploaded to YouTube.
- Evolve card (22 Nov 2026): `"type": "evolve"` with `title`, `look`,
  `alt`, an optional `label` and 3 to 7 `stages`, each `{text, art?,
  audio?}`. One tap per stage; every stage's SVG shares one viewBox. The
  engine animates between stages from attributes on top-level shapes: the
  same `data-k` in two stages moves and scales the shape into its new place,
  `data-into="k"` shrinks a leaving shape into the next stage's k,
  `data-from="k"` grows an arriving shape out of the previous stage's k,
  `data-draw` draws an arriving line, anything else fades. A stage without
  art is a text-only beat that keeps the last picture, so the next picture
  grows out of it. `audio` is per-stage narration, played only after the
  learner turns narration on (remembered under `books.v1.sound`). The
  validator checks the stage count, the shared viewBox, unique keys per
  stage and that every from or into names a key in the nearest stage with
  art. Reference: infinite-powers-v2 lesson 1, card `principle` (Kokoro
  narration in `media/principle-N.mp3`). It was prototyped as a standalone
  page from a pacing pattern the owner liked in another app; the look and
  content are ours.
- Diagrams and interactive cards (24 Nov 2026): `.claude/book-diagram-spec.md`
  is the book counterpart of the anatomy spec. It sets the canvas (320 x 190,
  340 x 292 in evolve stages), colour roles from palette variables, step-build
  and evolve planning, and a seven-pattern library (anatomy, flow, graph,
  comparison, tree, cycle, scale) with skeletons. Put `data-pattern` on an SVG
  and `validate_book.py` enforces the canvas, a minimum font size of 9,
  palette-variable colours, a text limit per pattern and the anatomy label
  column. It is also the authoring reference for the five interactive cards
  (explorable, estimate, simulate, label, spot): lesson data stays code-free
  (maths expressions parsed by the engine, built-in simulation models), and
  the validator checks every expression, name, target and tolerance.
  Estimate, label, spot and an explorable with a goal count as questions.
  `books/card-lab/` is the unlinked, noindex test bed that uses every one;
  drive it in a phone browser after any engine change to those cards.
- Idea course dropped (24 Nov 2026): `books/chance/`, six original lessons
  on probability with no source, was deleted at the owner's request. With
  nothing to anchor them (no book, textbook or syllabus deciding scope, order
  and what matters) the lessons read as abstract, disconnected facts with
  scenarios invented as props. Rule: no book course without a source. A book
  course follows its book; an idea course needs a textbook, popular book or
  published syllabus behind it (the relaxed sourcing rules apply), the way
  Certified follows the exam guide.
- A scene card is an isometric SVG built in steps. Its `model` field is
  reserved for true 3D in a later engine; v1 shows `art` or the `fallback`.
- Spaced review: finishing a lesson puts its `review: true` cards in box 1 of
  five (gaps of 1, 3, 7, 16 and 35 days; right moves up one box, wrong goes
  back to box 1, right in box 5 retires the card). `books/review/` (its logic
  is `books/engine/book-review.v1.js`) builds a session of up to 8 due cards
  in sessionStorage and opens each card's lesson with `?review=1`, where the
  lesson engine shows just that card and hands on. A reviewable card may carry
  `variants` (other wordings of the same question); review prefers one the
  learner has not seen. A commit card is asked about once, a week later.
- Each book home (`books/<book-id>/index.html`) lists its lessons as static
  HTML and loads `books/engine/book-home.v1.js`, which marks each idea not
  started, in progress, settling or mastered (every review card in box 3 or
  higher) and offers the notes export and clear-data controls. The lesson
  links there must match `book.json`; the validator checks them. A new book
  is also added by hand to the list in `books/review/index.html`.
- Lessons open from a local file, but folder links (the book home, the review
  page) need a web server: test those with `python3 -m http.server`.
- Variety rules (22 Nov 2026), for a book whose `book.json` sets
  `"variety": true`: every card with art names its `look` (diagram,
  illustration, comic, portrait or map), each lesson uses at least three
  visual formats (the looks, plus dialogue, timeline, figure, compare, scene
  and video cards), and no two neighbouring lessons open with the same card
  type. Lessons no longer need a case card before the first concept; they
  need one concrete card (case, dialogue, timeline or scene) somewhere. Vary
  the lesson shape: story-led, puzzle-led, timeline-led, debate-led or
  application-led.
- A card's type class is `be-t-<type>`; component classes are `be-<name>`.
  Keep the two apart: a card typed `bucket` once collided with `.be-bucket`.
- A lesson is `books/<book-id>/lesson-NN-name.html`, copied from
  `.claude/book-lesson-shell.html`, with its data as inline JSON (no script,
  no HTML outside a card's `art` SVG). Card ids are permanent: saved progress
  and review history point at them. Lesson order lives only in the book's
  `book.json`; lessons carry no next or previous links.
- `python3 scripts/validate_book.py books/<book-id>` must pass before a lesson
  ships (12 to 20 cards, never more than five cards in a row with nothing to
  do, every answer option explained, the first question by card 5, one
  reflect card, two review cards, two step builds, palette matching
  `book.json`, and exactly one commit card on the book's last lesson only).
  Loosened for variety (24 Nov 2026), because lessons had all started to
  look alike: practice is at least a fifth of each lesson and a third across
  the whole book, so a lesson can be mostly visual; a lesson with three or
  more questions mixes at least two kinds (choice, predict, sort, bucket);
  with `"mix": true` in `book.json` no kind may be more than half of a
  lesson's questions (new books set it; older books predate it); and in
  `"variety"` books no two lessons within three of each other open with the
  same card type. Vary where the first question lands and how lessons open
  (puzzle, story, number, evolve diagram).
- Progress is browser-only, under `books.v1.progress.<book-id>`,
  `books.v1.notes.<book-id>` and `books.v1.review`. Reflection text never
  leaves the device.
- Sourcing (owner's decision, relaxed 24 Nov 2026; replaces the strict 21 Nov
  rules): the owner accepts grey areas, so lessons may lean on a book as
  closely as a commercial summary app does. No publisher or author is
  contacted. Allowed for any book, in copyright or not: follow its structure
  and order, one lesson per part or chapter; retell its arguments, examples,
  stories, case studies and historical anecdotes; use its terms and coined
  phrases; quote short passages (a sentence or a few, credited, as many as a
  lesson needs); redraw its charts and diagrams in our own art from the same
  facts and data; re-enact its stories in a video card; show the cover as a
  small thumbnail to identify the book. The only lines kept: no long verbatim
  passages or line-by-line paraphrase of whole pages (write in our own
  words), no scans or copies of the book's figures, photos or illustrations,
  and the book's text is never committed (the repo deploys publicly). Name
  the book and author plainly. Set `rights.tier` to `original` (or
  `public-domain`, `licensed`) and say in `rights.note` what was used.
- First real book (22 Nov 2026): `books/infinite-powers/`, a six-lesson
  companion to *Infinite Powers* by Steven Strogatz (in copyright, so
  `rights.tier` is `original`): 01 slice it thin, 02 curves are straight up
  close, 03 how fast right now (the derivative), 04 adding up the slivers (the
  integral), 05 two questions one answer (the fundamental theorem), 06 rules
  of change (differential equations; it carries the commit card). 13 cards
  each, 15 in lesson 6, no video cards, lesson 1 marked free. The lessons
  teach the mathematics with our own scenarios (a pond, a cyclist, a bath, a
  rumour, cooling tea) and step-built graph diagrams; the only things taken
  from the book are its title, its author and the term "Infinity Principle",
  credited once in lesson 1 (written under the old strict rules, which is
  why it reads far from the book). Navy and cyan palette, set in its `book.json`.
- Rebuild in progress (22 Nov 2026): the owner judged the six-lesson version
  too far from the book, so `books/infinite-powers-v2/` is a part-by-part
  summary written from the book's text (2019 Houghton Mifflin Harcourt
  edition): one lesson per part, thirteen in all (Introduction, chapters 1 to
  11, Conclusion). Lessons 1 to 3 (Introduction, 1 Infinity, 2 The Man Who
  Harnessed Infinity) are built as a checkpoint for the owner; the other ten
  are not written. It follows the relaxed sourcing rules above. Its `book.json` sets
  `"variety": true` and `"partial": true` (the validator then skips the
  commit-card rule, since an unfinished book has no last lesson). When all
  thirteen exist, the folder replaces `books/infinite-powers/`, `partial` is
  removed and lesson 13 carries the commit card. The book's text is never
  committed: the repo is deployed publicly.
- Second real book (24 Nov 2026): `books/ten-equations/`, a chapter-by-chapter
  companion to *The Ten Equations that Rule the World* by David Sumpter
  (Allen Lane, 2020), written from the book's EPUB under the relaxed sourcing
  rules (the text stays in the scratchpad, never the repo). Ten lessons
  planned, one per equation, the Introduction (TEN, data, model, nonsense)
  folded into lesson 1. Each lesson follows one arc: the book's own dilemma
  as the hook, its story carried through, an evolve card that builds the
  equation, an interactive card that reproduces the book's own numbers, and
  the author's "use it too" advice. Lesson 1 (the betting equation, 19
  cards, free) is built as the owner's checkpoint: Jan and Marius at the 2018
  World Cup, the equation 1/(1 + αx^β) with α = 1.16, β = 1.25 fitted to 284
  matches, a slider on the long-shot bias (the equation and the odds agree
  near x = 0.55), the 2014 table, Colombia v Japan and a 3% edge season.
  The book has small slips (Black Wednesday for 1987, 17 for 24 times the
  signal in chapter 3, an endnote's "at least 5 interviews"); lessons state
  the corrected figure. Leave out the sensitive asides in chapters 9 and 10.
  `book.json` sets `variety`, `mix` and `partial`. The simulate card's `bets`
  model (a running profit line, "New season" keeps old runs faint) was added
  to the engine for it.
- First topic course (24 Nov 2026): `books/internet/`, "How the internet
  works", adapted from *Computer Networks: A Systems Approach* by Larry
  Peterson and Bruce Davie, which is openly licensed CC BY 4.0 (source
  cloned from github.com/SystemsApproach/book; `rights.tier` is `licensed`).
  CC BY needs attribution, so every lesson's cover lead and the book home
  credit the book, authors and licence, and `rights.note` lists the changes.
  One lesson so far, from Chapter 1 (Foundation), 19 cards: the 17-message
  click, an evolve card that builds a network from one link to clouds of
  clouds, multiplexing, three kinds of failure, channels, an encapsulation
  evolve card, the hourglass, the layers, the 25 MB image, a bandwidth slider
  (1 MB at 1 Gbps and 100 ms RTT gives 74.1 Mbps), the delay x bandwidth
  table and jitter. The sockets section is left out (it is for programmers),
  and the chapter's 75 Mbps uncompressed-video figure is not used (its own
  numbers give about 60). The textbook is for computer science students, so
  later lessons keep to its order and examples but leave out the deep
  technical sections. The No Starch book *How the Internet Really Works* was
  the first choice but needs an EPUB from the owner.
- The pilot is unlinked, carries `<meta name="robots" content="noindex">` and
  is not in `sitemap.xml`, the root catalog or `catalog.json`. Keep it that
  way until launch. `books/meditations/` is a two-lesson sample book: its
  rights status and its claims about the text are not yet reviewed.

## Site structure

Root `index.html` is the multi-course catalog page (vendor list, links out to
each course). Each course lives in its own top-level folder and has its own
`index.html` acting as that course's home:

- `databricks-data-engineer-associate/` - lessons + practice exams for the
  live Associate course.
- `databricks-data-engineer-professional/` - lessons + practice exams for the
  live Professional course.
- AWS Data Engineer Associate (DEA-C01) lessons/exams live in a sibling
  `aws-data-engineer-associate/` folder (see curriculum-index-aws-dea-c01.md).
  Chapters 1 to 36 were built on the v1 lesson template (no `NAV` block,
  no step builds); chapters 37 to 40 are v2. A new or rewritten DEA lesson
  uses v2.
- Databricks Machine Learning Associate lessons/exams go in a sibling
  `databricks-machine-learning-associate/` folder as they're authored (see
  curriculum-index-databricks-ml-associate.md). Exam files use the
  `ml-practice-exam-NN.html` prefix.
- Databricks Generative AI Engineer Associate lessons/exams go in a sibling
  `databricks-generative-ai-engineer-associate/` folder as they're authored
  (see curriculum-index-databricks-genai-associate.md). Exam files use the
  `genai-practice-exam-NN.html` prefix.
- Databricks Data Analyst Associate lessons/exams go in a sibling
  `databricks-data-analyst-associate/` folder as they're authored (see
  curriculum-index-databricks-data-analyst-associate.md). Exam files use
  the `da-practice-exam-NN.html` prefix. Lessons are built on the v2
  template (NAV, step builds, animated covers); the course home lists every
  chapter and shows unauthored ones as "Coming soon".
- AWS Machine Learning Engineer Associate (MLA-C02, delivery from 29 Sep
  2026) lives in `aws-machine-learning-engineer-associate-mla-c02/` (see
  curriculum-index-aws-mla-c02.md, DRAFT: chapter placement derived from the
  official exam guide, not yet locked). The index has a third level between
  unit and chapter: each unit is split into modules that mirror the exam
  guide's task statements (Module 1.1 is Task Statement 1.1), the course
  index.html nests `modules:[...]` inside each unit, and cover eyebrows read
  "Unit N · Module N.M · Chapter NN". MLA-C02 is COMPLETE: all 76 chapters
  across Units 1 to 4 are live (Unit 1 chapters 01 to 20, Unit 2 chapters
  21 to 39, Unit 3 chapters 40 to 59, Unit 4 chapters 60 to 76), and each
  of the four units has its own practice exam (mla-c02-practice-exam-01
  through 04), plus three full-length 65-question mock exams
  (mla-c02-practice-exam-05 through 07, each 130 minutes, sampling all four
  domains at the 28/24/24/24 weighting, surfaced in a separate "Full-length
  mock exams" section of the course index). The course and its exams are now
  content-complete (see cert-config-aws-mla-c02.md for the badge,
  terminology, and palette registry). A public readiness quiz lives at
  ready/aws-mla-c02 (12 new questions, four domains at the official
  28/24/24/24 weights, counts 3/3/3/3, scenarios reused from none of the
  seven exams), linked from the catalog row, the pillar guide and the
  study plan post. The last chapter of the course (76)
  carries `next` pointing at the Unit 4 practice exam. The practice exams
  use the `mla-c02-practice-exam-NN.html` prefix.
  The previous exam version, MLA-C01, was RETIRED on 27 Sep 2026 (last
  English sitting 28 Sep 2026, no lesson ever authored): its folder is
  deleted and `/aws-machine-learning-engineer-associate-mla-c01/*` 301s to
  the MLA-C02 course in `_redirects`. curriculum-index-aws-mla-c01.md is
  kept for the record only. The MLA-C01 blog posts stay (they are exam
  content, and the vs-MLA-C02 post explains the switch).

Practice hubs (the course-level Practice face, spec in
`.claude/practice-hub-spec.md`) live in the root `practice/` folder, one file
per cert slug (`practice/databricks-de-associate.html`, served at
`/practice/databricks-de-associate`). A hub reads its course's existing exam
and readiness payloads at runtime (never edits them) and keeps progress in
localStorage under `certify.practice.<cert-slug>`. The course home links to
it through the Learn / Practice toggle; the hub's Learn segment links back to
the course home. DE Associate, DE Professional, ML Associate, AWS DEA-C01
(`practice/aws-dea-c01.html`), GenAI Engineer Associate
(`practice/databricks-genai-associate.html`), Data Analyst Associate
(`practice/databricks-da-associate.html`), Spark Developer Associate
(`practice/databricks-spark-associate.html`), AWS MLA-C02
(`practice/aws-mla-c02.html`), AWS AIF-C01 (`practice/aws-aif-c01.html`),
AWS SAA-C03 (`practice/aws-saa-c03.html`), Context Engineer Associate
(`practice/databricks-context-associate.html`), AWS CLF-C02
(`practice/aws-clf-c02.html`), ML Professional
(`practice/databricks-ml-professional.html`) and AWS AIP-C01
(`practice/aws-aip-c01.html`) have hubs, so every live course has one.
The Associate hub's Full mock mode runs the course's sealed `mock-exam-NN.html`
files as timed 90-minute sessions; the Professional hub runs its two sealed
mocks (`mock-exam-01` and `02`: 59 questions, 120 minutes, sampled at the ten
section weights) the same way; the ML Associate hub uses the two
existing full mocks (`ml-practice-exam-04` and `05`, one question per
objective, their own scenarios) as its mock pool and drills from exams 01 to
03 plus the Section 4 exam `ml-practice-exam-06`, so all four sections have a
drill pool. The
DEA-C01 hub drills from all five `aws-practice-exam-NN.html` files (the
readiness quiz tags questions `d1` to `d4` by domain; the hub's `DOMAINS`
table maps chapter ranges to domains, and the gap chapters 37 to 40 are
listed there as second ranges) and runs the course's two sealed 65-question,
130-minute mocks as its Full mock pool. The GenAI
Engineer Associate hub drills from the four section exams
(`genai-practice-exam-01` to `04`, tagged to a section by each question's
`Q# · Ch NN` header), uses the three full mocks (`05` to `07`, 45 questions,
90 minutes) as its mock pool, and, having no `/ready` diagnostic, runs its
Readiness check as a weighted 12-question draw from the section exams. Its
bar weights are derived from objective counts (the guide publishes none), so
they read "% of objectives", never "% of exam". The Data Analyst Associate
hub is a clone of the GenAI hub with the same mechanics: drills from the four
section exams (`da-practice-exam-01` to `04`, tagged by each question's
`Ch NN` header), the three full mocks (`05` to `07`) as its mock pool, a
weighted 12-question Readiness check drawn from the section exams, and nine
bars weighted by objective count (the guide publishes no weights). The MLA-C02
hub is the same clone in the AWS cerulean palette: it drills from the four
unit exams (`mla-c02-practice-exam-01` to `04`, one unit per domain, tagged
by each question's `Ch NN` header against the chapter ranges 1-20, 21-39,
40-59, 60-76), uses the three full mocks (`05` to `07`, 65 questions, 130
minutes) as its mock pool, runs a weighted 12-question Readiness check from
the unit exams, and its four bars carry the official 28/24/24/24 weights, so
they read "% of exam". Its pass target is 72, matching the course's exams.
The Spark Developer Associate hub is the same clone in the Databricks
palette: it drills from the three section exams (`spark-practice-exam-01` to
`03`, tagged by each question's `Ch NN` header against the chapter ranges
1-9, 10-15, 16-28, 29-32, 33-36, 37-38, 39-40, one per official section),
uses the three full mocks (`04` to `06`, 45 questions, 90 minutes) as its
mock pool, runs a weighted 12-question Readiness check from the section
exams, and its seven bars carry the official 20/20/30/10/10/5/5 weights, so
they read "% of exam". Its pass target is 70 (our practice target; the guide
publishes no cut score). The AWS AIF-C01 hub is the MLA-C02 clone in the same AWS
cerulean palette: it drills from the four section exams
(`aif-practice-exam-01` to `04`, tagged by each question's `Ch NN` header
against the chapter ranges 1-14, 15-28, 29-43, 44-51, 52-58, one per
domain, so exam 04 feeds two domains), uses the three full mocks (`05` to
`07`, 50 questions, 90 minutes) as its mock pool, runs a weighted
12-question Readiness check from the section exams, and its five bars carry
the official 20/24/28/14/14 weights, so they read "% of exam". Its pass
target is 70 (our practice target; the real exam reports a scaled 700 of
1,000). The AWS SAA-C03 hub is the MLA-C02 clone in the same AWS cerulean
palette: it drills from the four unit exams (`saa-practice-exam-01` to
`04`, tagged by each question's `Ch NN` header against the chapter ranges
1-23, 24-40, 41-62, 63-89, one per domain), uses the three sealed mocks
(`05` to `07`, 65 questions, 130 minutes) as its mock pool, runs a
weighted 12-question Readiness check from the unit exams, and its four
bars carry the official 30/26/24/20 weights, so they read "% of exam".
Its course id is `aws-saa` (the course home's and the exams' id) and its
pass target is 72, matching the course's exams. The AWS CLF-C02 hub is the
AIF-C01 clone in the same palette: it drills from the four unit exams
(`clf-practice-exam-01` to `04`, tagged by each question's `Q# · Ch NN`
header against the chapter ranges 1-12, 13-28, 29-55, 56-64, one per
domain), uses the three sealed mocks (`05` to `07`, 50 questions, 90
minutes) as its mock pool, runs a weighted 12-question Readiness check from
the unit exams, and its four bars carry the official 24/30/34/12 weights, so
they read "% of exam". Its course id is `aws-clf`, its pass target is 70
(our practice target; the real exam reports a scaled 700 of 1,000), and
FREE_CHAPTERS is 1 to 12. The Context Engineer
Associate hub is the Spark clone in the Databricks palette: it drills from the
seven unit exams (`ctx-practice-exam-01` to `07`, tagged by each question's
`Ch NN` header against the chapter ranges 1-8, 9-13, 14-23, 24-31, 32-37,
38-42, 43-48, one per official section), uses the three sealed mocks (`08` to
`10`, 45 questions, 90 minutes; the hub adds one header regex for their
`QN - Ch N` form) as its mock pool, runs a weighted 12-question Readiness
check from the unit exams, and its seven bars carry the official
16/9/20/18/13/11/13 weights, so they read "% of exam". Its pass target is 70
(our practice target; the guide publishes no cut score). Every source is
free:true while the course is free. The ML Professional hub is the same
clone: it drills from the six unit exams (`mlp-practice-exam-01` to `06`,
tagged by each question's `Ch NN` header against the chapter ranges 1-8,
9-16, 17-24, 25-34, 35-46, 47-52, one bar per course unit), uses the three
sealed mocks (`07` to `09`, 59 questions, 120 minutes, the same `QN - Ch N`
headers) as its mock pool, and runs a weighted 12-question Readiness check
from the unit exams. The guide publishes only section weights (44/44/12),
so the unit weights 15/15/14/20/24/12 split each section by chapter count
and the bars read "about N% of exam". Its course id is `ml-pro`, its pass
target is 70 (our practice target; the guide publishes no cut score), and
every source is free:true while the course is unpriced. The AWS AIP-C01 hub is the CLF-C02
clone in the same palette: it drills from the five unit exams
(`aip-practice-exam-01` to `05`, tagged by each question's `Q# · Ch NN`
header against the chapter ranges 1-28, 29-53, 54-72, 73-85, 86-96, one
per domain), uses the three sealed mocks (`06` to `08`, 65 questions, 156
minutes) as its mock pool, runs a weighted 12-question Readiness check from
the unit exams, and its five bars carry the official 31/26/20/12/11
weights, so they read "% of exam". Its course id is `aws-aip`, its pass
target is 75 (our practice target; the real exam reports a scaled 750 of
1,000), SEC_PER_Q is 144 (the real exam's pace), FREE_CHAPTERS is 1 to 96
and every source is free:true while the course is unpriced.

## Author identity and trust pages

The author is visible site-wide. `assets/author-card.js` renders the shared
author partial (photo `assets/moosa.jpg`, name, title line, link to `/about`)
into any element carrying `data-author-card` (`data-variant="byline"` for the
smaller blog form); the site has no include mechanism, so this JS block is the
partial. The Person entity (`https://certify.courses/about#moosa`, sameAs
LinkedIn and both store listings) is the `author` on every blog Article and
every course-home Course schema, and the paid course homes also carry a
Product/Offer with that course's own price. Root-level trust pages are served
extensionless (see `CLEAN_ROOT` in `scripts/check_seo.py`): `/about` (first
person allowed), `/how-lessons-are-made` (process page, errata, and the
Netlify "report-question" form that the practice hubs deep-link with
`?course=&q=&text=`), and `/pricing` (per-course table plus FAQ; never a
single sitewide price, use "from $9.99" where a summary is needed).

Question reports: the `report-question` form is a Netlify Form, so every
submission is stored in the Netlify dashboard (Forms, report-question) and
also emailed to the owner by `netlify/functions/submission-created.mjs`.
Netlify runs a function with that exact name after each verified form
submission, so the filename is the trigger: never rename it and never give it
a `config.path`. It sends through the Resend HTTP API with plain `fetch` (no
dependency), ignores forms other than `report-question`, and sets the
reporter's email as Reply-To when one was left. It reads three Netlify env
vars: `RESEND_API_KEY` (secret), `REPORT_EMAIL_TO` (the owner's inbox,
comma-separated allowed) and `REPORT_EMAIL_FROM` (a sender on a
Resend-verified domain; if unset it falls back to Resend's onboarding sender,
which only delivers to the Resend account owner). With the key or recipient
unset it no-ops and the dashboard copy still exists. If a new form is added,
keep it out of this function or branch on `form_name`. Delivery failures show
in the Netlify function logs for `submission-created`.
`/practice/` lists the hubs. Nav everywhere is Courses, Practice, How it's
made, Blog, About; the structured footer is generated from one template and
must stay identical across the pages that carry it. Lessons, exams, blog post
bodies and course marketing copy stay third person.

## Brand mark and icons

The brand mark is the app icon's serif C (Fraunces) in lavender with a flat
gold check (`#d9a441`, the same gold as every action). Sources and outputs
live in `assets/`: `logo-mark.svg` (glyph only, used inline in every header
and in the site footer next to the wordmark), `icon.svg` (rounded tile, the
SVG favicon), the PNG favicons, `apple-touch-icon.png`, the manifest icons,
`og-image.png` (the default share image, 1200 by 630), and
`app-icon-1024.png` (full-bleed square for the store listings, so the app
icon can be updated to the gold check). Root-level `favicon.ico` and
`site.webmanifest` complete the set. Every page and all five page templates
carry the same head block (SVG and PNG favicon, apple-touch-icon, manifest,
theme-color) plus `og:image` wherever `og:title` exists, so pages authored
from a template inherit them. `scripts/build_brand_assets.py` regenerates
everything from the font (one-off tooling: fontTools, the variable Fraunces
package, Playwright, Pillow); the committed SVGs are the source of truth and
nothing on the site depends on the script.

Blog posts and comparison/guide pages (the SEO content, e.g.
`databricks-data-engineer-associate-certification-guide.html`) live in the
`blog/` folder regardless of which course they're about; do not move them
into a course folder. They are served at clean `/blog/<slug>` URLs, and the
daily automation writes new posts there (see `blog/CONTENT_PLAN.md` and
`blog/BLOG_STYLE_GUIDE.md`). Any link from a root-level page into a lesson or
exam must be prefixed with that course's folder
(`databricks-data-engineer-associate/lesson-01-lakehouse.html`, not
`lesson-01-lakehouse.html`).

Deep dives: a lesson may close with a "Go deeper" block on its final card
(an `<a data-deeper href="../blog/<slug>">`, payload only, engine untouched)
linking a blog post that holds what a card cannot: full code, every option
the exam tests, privileges and limits. Piloted on DE Associate chapters 07
(Auto Loader schema evolution), 12 (broadcast vs sort-merge join) and 34
(row filters and column masks). Most chapters need none: a post that only
covers the chapter's ground again is not a deep dive. The bar, the block
markup and the post shape are under "Deep dives" in blog/BLOG_STYLE_GUIDE.md.
`scripts/check_deep_dives.py` (CI, `guard-seo`) fails a link whose post is
missing, not in `sitemap.xml`, or does not link back to the lesson.

## URL forms: link to the canonical form, always

Netlify serves one file at several URLs: `x.html` answers 200 at both
`/x.html` and `/x`, and `dir/index.html` answers at `/dir/`, `/dir` and
`/dir/index.html`. Nothing redirects between those forms, so a link to the
wrong one gets that duplicate crawled and filed under "Alternate page with
proper canonical tag" in Search Console. Every page therefore declares one
self-referencing `<link rel="canonical">`, and every internal link must use
that same form:

| Page | Canonical URL | Link to it as |
| --- | --- | --- |
| root catalog | `/` | `../` or `./`, never `index.html` |
| course home | `/<course>/` | `<course>/`, never `<course>/index.html` |
| blog post | `/blog/<slug>` | `<slug>` from `blog/`, `blog/<slug>` from root |
| readiness quiz | `/ready/<slug>` | `ready/<slug>`, no `.html` |
| practice hub | `/practice/<slug>` | `practice/<slug>`, no `.html` |
| lesson or exam | `/<course>/<file>.html` | keeps `.html` |
| legal page | `/legal/<file>.html` | keeps `.html` |

Lessons and exams keep `.html` because their course index `UNITS` array,
their `NAV` blocks, the legacy `_redirects` targets and `sitemap.xml` all use
that form. `python3 scripts/check_seo.py` fails any page missing a canonical
or linking to a non-canonical form, and runs in CI as `guard-seo`.

## Mobile app signal: `?app=1`

The iOS and Android app is a Capacitor WebView that loads the live site, so
pages render exactly as on the web. The app appends `?app=1` to every URL it
opens. The root catalog, course homes and practice hubs carry a small
`<head>` script that
reads that flag, remembers it in `sessionStorage` under `cc_app` for the rest
of the WebView session, and adds `in-app` to `<html>`; their CSS hides the
site top bar with `.in-app .topbar{display:none}` (the catalog hides its
`.site-header` the same way). The readiness quizzes'
`isApp()` reads the same flag to suppress lead events inside the app. A new
course home or hub must carry both the detector and the hide rule (copy them
from an existing course index.html). Lessons and exams are frozen engines and
have no top bar, so they need nothing.

## Architecture: frozen engines, injected payloads

Lessons and exams are standalone HTML files built from frozen templates.
NEVER edit anything below the `ENGINE` marker in either template or in any
generated file. Never edit the `<style>` block of the test template.

- **Lessons** (`lesson-template.html`): copy template, then touch exactly two
  zones: the 5 palette vars in `:root` (`--bg`, `--bg-tint`, `--accent`,
  `--accent-glow` at ~0.12 alpha, `--accent-ink`), and the payload between
  the `LESSON PAYLOAD - BEGIN / END` markers (the `NAV` block, the `A` SVG
  object, and the `cards` array). Also set the `<title>`. Extra named palette colors are
  allowed when SVGs in `A` reference them. The shell CSS ends with a
  `@media (min-width: 900px)` block (present in both lesson templates and
  every shipped lesson) that widens the phone column to 860px, lets art grow
  to 640px (capped by viewport height) and steps the type up one size, so
  SVG labels drawn at phone size stay legible on a desktop. It is part of the
  shell, never per-lesson: change it in the templates and re-apply the same
  block to every lesson so all of them keep rendering identically.
- **Exams** (`test-template.html`): copy template, replace only the payload
  between the `EXAM PAYLOAD - BEGIN / END` markers (`E` config + `QUESTIONS`
  array). Exams keep the gold palette; no per-exam palettes.

Chapter links (one approved, additive exception to the frozen engines):
`test-template.html` and `readiness-template.html` carry a `refLink` hook
in the engine. A question may carry an optional `ref: { chapter: N }` (N is
the course index `UNITS` id); when the payload also defines a `CHAPTERS`
table (`course`, `base`, `free`, `list:{ N:[file, title] }`, mirroring
`UNITS` and the gate.ts free set), the post-submit review shows "Review:
Chapter N" under the explanation, opening the lesson in a new tab with
`?back=<quiz path>&tab=1`. Questions without `ref` render as before. Every
live course is tagged (DE Associate was the pilot): all exams, all mocks,
every readiness quiz and every practice hub (each hub
keeps its own `CHAPTERS` and `FREE_CHAPTERS`, links in drills right after
the answer and in the Readiness and Full mock review only, snapshots the
session so the lesson's "Back to quiz" restores it, and buckets a question
into a section by its `Ch NN` header, else its `ref`). Every lesson
carries a "Back to quiz" bar that shows only with `?back=`. A new exam
question carries `ref` (its `Ch NN` header chapter) and a new exam payload
the course's `CHAPTERS` table; a new lesson keeps the bar (copy it from a
neighbor). The per-course tag reviews are `claude/*-refs-review.csv`. The legacy
`cc_ui` value `1` unlocks de-assoc only, as in gate.ts.
`scripts/validate.py` checks every ref and table. Inline recall checks are
not tagged.

Read lesson-authoring-guide.md and test-authoring-guide.md before authoring
anything. They define card shapes, helper classes, and question rules.

## Lesson animation (required)

Every lesson MUST use both kinds of motion the frozen v2 engine supports. A
lesson that ships with only the base `.reveal` entrance stagger is incomplete
and should be revised, not accepted. Both live in the payload only (the `cards`
array and the `A` SVG strings); never touch the engine to add them.

1. **Step-sequenced card builds.** On cards where a concept assembles in stages
   (a diagram that builds up, points that land one at a time, a before/after,
   an ordered pipeline), give the card a `steps: N` field and tag the staged
   elements `data-step="1"` .. `data-step="N"`. The engine reveals one step per
   tap, so the idea is paced instead of dumped at once. Use step builds on the
   cards that teach a process or a build (target at least 2 to 3 step cards per
   lesson); a pure recall or single-point card can stay static.
   `scripts/validate.py` enforces the contract: data-step values must cover
   1..N with no gaps and none over N, and caption containers use `.stepcaps`
   (append) or `.stepcap-swap` (swap). `data-step="0"` is caption-only.

2. **Animated cover art.** The cover SVG must actually move, not sit static.
   Define CSS `@keyframes` inside the SVG's own `<style>` block (referencing
   palette vars) and drive a looping or reveal motion that illustrates the
   chapter's concept. Illustration-grade effort still goes on the cover only;
   inner-card SVGs may animate via step builds but do not need their own loops.

Reduced motion and no SMIL: wrap every payload animation (cover keyframes and
any inner looping motion) in `@media (prefers-reduced-motion: reduce)` so it
stops for that setting, matching how the engine guards its own motion. Never
use SMIL (`<animate>`, `<animateTransform>`, `<animateMotion>`): the v2 engine
and the validator forbid it, and only CSS keyframes are covered by the
reduced-motion guard.

## Anatomy cards (locked pattern, 22 Nov 2026)

For a "what is inside this thing, and what does each part do" concept (a VPC,
a Delta table, a Spark executor, a serving endpoint), use an anatomy card: the
object cut open in flat palette-var art, 3 to 7 labels outside the drawing in
one right-hand column, each a name plus "(what it does)" with one straight
leader line whose dot lands on that exact part, name coloured by the part's
family, revealed one label per tap. Spec and copy-paste skeleton:
`.claude/anatomy-card-spec.md`; reference: card 3 of
`aws-solutions-architect-associate/lesson-08-network-segmentation.html`. Put
`data-pattern="anatomy"` on the SVG: `scripts/validate.py` then enforces the
272x200 canvas, the label count and column, the sans-serif fallback, inline
`pointer-events:none` on step groups and grid-stacked swap captions.

## Hard rules for all generated content

- NO em dashes anywhere (content, options, explanations, commit messages).
  Use colons, commas, parentheses, or periods.
- SVG art: static string literals only, meaning no nested template
  interpolation (backtick parity failures), NOT "no motion": the string is
  static while the animation is CSS keyframes inside the SVG's own `<style>`
  (see "Lesson animation" above, which requires an animated cover). viewBox
  around 0 0 320 200. Use palette vars for stroke/fill so art recolors with
  the theme. Gradient stops MUST use style form:
  <stop style="stop-color:var(--x)"/>, never the attribute form
  stop-color="var(--x)" (WebKit and the iOS shell do not resolve var() in
  presentation attributes). Illustration-grade effort goes on the cover
  only; see the cover-art triage in the authoring skill.
- Quiz cards: exactly one `data-correct="true"` per card, plus a `.feedback`
  block. Final card carries `last: true`.
- Every lesson carries a `NAV` block at the top of its payload. The final
  card's footer reads "Chapter catalog" (always `index.html`) and "Next
  chapter", which points at the next chapter in that course's index.html
  `UNITS` order, or at the unit's practice exam when the chapter closes a
  unit, or is `null` on the last chapter of a course (the footer then
  collapses to a single "Back to catalog"). `NAV` duplicates ordering data
  index.html owns, so reordering chapters means updating both;
  `scripts/validate.py` fails any lesson that has drifted from its index.
- Lessons: 8 to 12 cards, target 9. A second quiz card is required at 11
  or more cards. Chapters exceeding 12 cards should be split, not extended.
- Trade-off lessons (flagged TO in the index) follow the fixed pattern:
  shared ground, one card per option, side-by-side comparison table,
  decision-signal card, two quiz cards testing opposite directions.
- Exam questions: scenario-based, single best answer, 4 options, plausible
  distractors, one question per chapter in scope with a `/* Ch NN - name */`
  comment header, 2 minutes per question, `explain` covers why correct is
  right AND why the top distractor is wrong. Correct letters spread evenly
  across A/B/C/D, never three identical in a row.
- DE Professional terminology (Nov 2025 syllabus): say "Lakeflow Spark
  Declarative Pipelines", never "Delta Live Tables" or "DLT". Liquid
  Clustering is the recommended layout approach; partitioning and Z-Order
  appear only as the contrast case.
- DEA-C01 terminology: say "Amazon Data Firehose", never "Kinesis Data
  Firehose"; say "Amazon Managed Service for Apache Flink", never "Kinesis
  Data Analytics". Both renames are cosmetic only (API/CLI/IAM/CloudWatch
  identifiers kept the pre-rename names), so IAM policy, CLI, and SDK
  examples should use the retained identifiers even while prose uses the
  current service name.
- GenAI Engineer Associate terminology (18 Mar 2026 guide): say "Mosaic AI
  Vector Search", "Mosaic AI Agent Framework", "Mosaic AI Gateway" (short
  form "AI Gateway"), "Foundation Model APIs", "Agent Bricks" (Knowledge
  Assistant, Multiagent Supervisor, Information Extraction), "Genie Spaces",
  and "Models in Unity Catalog". Prompts are promoted with MLflow prompt
  versions and aliases, never by branch merge. The full list is in
  cert-config-databricks-genai-associate.md.

## Workflow per lesson or exam

1. Read the curriculum index entry for unit, chapter number, and title.
   If the request conflicts with the index, flag it and propose a one-line fix.
2. Pick a palette tied to the concept's domain; check it against accent
   colors already used in neighboring lessons and explain the choice.
3. Copy the template to the new file, inject palette + payload.
4. Run `python scripts/validate.py <file>` and fix anything it reports
   before presenting the result.
5. Wire the file into that course's own index.html (quicklink + card href),
   e.g. `databricks-data-engineer-associate/index.html` for Associate content.
   Never wire it into the root `index.html`, that page is the cross-course
   catalog and doesn't list individual lessons.

File naming: `lesson-NN-name.html` (each course numbers its own chapters
starting at 01, per that course's curriculum index). Practice exams:
`practice-exam-NN.html` for Associate, `pro-practice-exam-NN.html` for
Professional, `aws-practice-exam-NN.html` for AWS Data Engineer Associate,
`ml-practice-exam-NN.html` for ML Associate, `genai-practice-exam-NN.html`
for Generative AI Engineer Associate, `da-practice-exam-NN.html` for Data
Analyst Associate.
Sealed full-length mocks use `mock-exam-NN.html` (DE Associate has 01 and
02: 45 questions, 90 minutes; DE Professional has 01 and 02: 59 questions,
120 minutes; DEA-C01 has 01 and 02: 65 questions, 130 minutes; each sampled
across the sections at the official weights and generated from the frozen
test template). Their questions are a
sealed pool: never reuse them in unit exams and never draw them into the
Practice hub's drills; the hub's Full mock mode is the only thing that reads
them besides the exam page itself.

## Revisions

Prefer targeted edits (single card, single question, single value) over
regenerating a file. Drop-in replacement blocks over full rewrites.

## Deployment

Netlify static hosting; pushing to main deploys. Do not add build steps,
bundlers, or shared JS imports: every lesson and exam must work as a
standalone file opened locally.

App catalog: `catalog.json` (root, served at /catalog.json) is the course
list the mobile app renders. Its hand-edited keys (id, vendor, track,
exam_code, lesson_url, lessons_total, status, units) stay hand-edited, and
never rename an id: the app keys learner progress by it. The display fields
(questions_total, mocks_total, level, last_verified, icon, practice_url,
ready_url, guide_url, price, price_note) are filled by
`python3 scripts/build_catalog.py` from the root catalog page's cert rows,
and accent and ink from the vendor tile colours in style.css
(`.cert-logo--<vendor>`), so when a row or a tile colour changes, re-run it.
Each display field is optional and omitted when the row shows no value; a
row's chapter count must equal lessons_total or the script fails. Course
order is one rule everywhere a full course list appears (the catalog rows,
catalog.json, the /pricing table, the /practice/ index and the footer's
Courses and Practice columns): vendor, then track with related courses
adjacent, then level (Foundational, Associate, Professional). Insert a new
course next to its track, never append it; the script writes catalog.json's
certs in the page's row order. The `guard-catalog` workflow runs it with `--check`
and validates against `catalog.schema.json`
(additionalProperties false, so a new key needs a schema entry first).

Analytics: every page carries two tags in `<head>`, above the `ENGINE`
marker: Google Analytics 4 (`gtag.js`, measurement id `G-GBFP6K89Q6`) and
the Cloudflare Web Analytics beacon (before `</head>`). Both live in all four
`.claude/` page templates (`lesson-template.html`, `lesson-template-v2.html`,
`test-template.html`, `readiness-template.html`) and in `blog/POST_TEMPLATE.html`,
so pages authored from a template inherit them with no manual step. Keep both
tags in the templates: dropping either silently un-instruments every page
authored afterward. Google Search Console is verified site-wide by the
root-level `googleef9aef6f3bc362a7.html` file, so no per-page tag is needed.

Do not redirect the old Netlify subdomain to the apex domain. The
`alreadycertified.netlify.app` subdomain must resolve on its own and must
never be forwarded to `certify.courses`, so `_redirects` and `netlify.toml`
must not contain a host redirect from that subdomain. (`certify.courses`
must also not be set as Netlify's primary domain, since that forces the same
redirect from the dashboard; that part is not enforceable in code.) The
`guard-redirects` GitHub Actions check fails any change that reintroduces a
subdomain host redirect.

## Search engine submission: sitemap for Google, IndexNow for Bing

Two channels, and they cover different engines. Google only reads
`sitemap.xml` (regenerate it with `python3 scripts/build_sitemap.py` when
pages ship). Bing, Yandex, Seznam and Naver also accept a push: the
`indexnow` GitHub Actions workflow POSTs changed URLs to IndexNow on every
push to main that touches a `.html` file or `sitemap.xml`, so a new blog post
gets crawled in hours instead of whenever the sitemap is next read.

Ownership is proved by `c76872b850255d58b2badb72e9eef50a.txt` at the repo
root, served at `https://certify.courses/<key>.txt`. The key is public by
design (it only proves that whoever submits URLs can also publish files on
the host), so it is committed rather than kept in a GitHub secret and the
workflow needs no configuration. Do not delete or rename that file without
also changing its contents to match: `scripts/indexnow.py` refuses to run
unless exactly one root-level `<key>.txt` exists and contains its own key.

`scripts/indexnow.py` only ever submits URLs that appear in `sitemap.xml`,
which is what keeps paywalled lessons and non-canonical URL forms out of the
submission. It maps changed files to URLs through `check_seo.py`'s
`canonical_for()`, so the three scripts share one set of URL rules. Useful
invocations: `--changed --dry-run` to preview what a push would send,
`--all` to resubmit the whole site (also available as the `all` scope on the
workflow's manual run), `--url <URL>` for a single page.
