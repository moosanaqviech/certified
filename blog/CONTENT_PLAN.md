# Certified Blog Content Plan

This file is the source of truth the daily automation reads before writing
anything. It answers two questions: what's already published, and what's
next.

**Setup state:** the "Published" column below has been reconciled against the
actual site. Published posts are the `.html` pages in the `blog/` folder;
the Filename column records the published page for each covered topic. The
automation keeps this column updated after each run.

## How the automation uses this file

1. Reads the target topic list below.
2. Cross-checks against what's actually published (`.html` posts in `blog/`).
3. Picks the highest-priority row where Published = No.
4. Writes that post as a publish-ready `blog/<slug>.html` (from
   `blog/POST_TEMPLATE.html`), adds it to `sitemap.xml`, then flips Published
   to Yes and fills in the filename.

Priority order is top-to-bottom within each certification block. Between
certifications, prefer whichever certification currently has fewer published
posts (keeps coverage balanced rather than exhausting one cert's list
first).

The "study plan and prep time" row sits at priority 3 in every block, right
behind the pillar guide and the domains-or-format post. That format is the
strongest search performer on the site, so each certification should get one
early rather than after its whole cluster is written. The two posts above it
stay first because the study-plan post links into both.

Note on the Filename column: published posts are `.html` files in the
`blog/` folder, so filenames here point to those `blog/`-prefixed pages.

---

## Databricks Data Engineer Associate

| Priority | Topic | Search Intent | Published | Filename |
|---|---|---|---|---|
| 1 | Databricks Data Engineer Associate exam cost, format and question types | "what's on the databricks data engineer associate exam" | Yes | blog/databricks-data-engineer-associate-exam-cost-format-registration.html |
| 2 | Complete Databricks Data Engineer Associate certification guide (pillar) | "databricks data engineer associate certification guide" | Yes | blog/databricks-data-engineer-associate-certification-guide.html |
| 3 | Lakeflow Spark Declarative Pipelines vs the old Delta Live Tables name | "delta live tables renamed" / "what happened to DLT" | Yes | blog/lakeflow-declarative-pipelines-vs-delta-live-tables.html |
| 4 | Databricks Data Engineer Associate vs Professional: which to take first | "associate vs professional databricks data engineer" | Yes | blog/databricks-data-engineer-associate-vs-professional.html |
| 5 | Study plan and prep time for the Databricks Data Engineer Associate exam | "databricks data engineer associate study plan" / "how long to prepare" | Yes | blog/how-long-to-prepare-databricks-data-engineer-associate.html |
| 6 | Medallion architecture explained: bronze, silver and gold layers | "medallion architecture bronze silver gold" | Yes | blog/medallion-architecture-explained-bronze-silver-gold.html |
| 7 | Liquid Clustering vs partitioning and Z-Order: what Databricks recommends now | "liquid clustering vs partitioning" | Yes | blog/liquid-clustering-vs-partitioning-z-order.html |
| 8 | Common mistakes on the Databricks Data Engineer Associate exam | "databricks data engineer exam tips" | Yes | blog/common-mistakes-databricks-data-engineer-associate-exam.html |
| 9 | Is the Databricks Data Engineer Associate certification worth it in 2026 | "is databricks certification worth it" | Yes | blog/is-databricks-data-engineer-associate-worth-it-2026.html |
| 10 | Unity Catalog vs AWS Lake Formation: governing a lakehouse on Databricks vs AWS (cross-cert: links DE Associate and Professional to SAA-C03 chapter 56 and DEA-C01) | "unity catalog vs lake formation" | Yes | blog/unity-catalog-vs-aws-lake-formation.html |
| 11 | Auto Loader schema inference and evolution: modes, hints and the rescued data column (deep dive, chapter 07, linked from its final card) | "auto loader schema evolution" | Yes | blog/auto-loader-schema-evolution-rescued-data.html |
| 12 | Unity Catalog row filters and column masks: SQL, privileges and pitfalls (deep dive, chapter 34, linked from its final card) | "unity catalog row filter column mask" | Yes | blog/unity-catalog-row-filters-column-masks.html |

## Databricks Data Engineer Professional

| Priority | Topic | Search Intent | Published | Filename |
|---|---|---|---|---|
| 1 | What's new on the Databricks Data Engineer Professional exam vs Associate | "databricks professional exam difficulty" | Yes | blog/databricks-data-engineer-professional-exam-topics.html |
| 2 | Complete Databricks Data Engineer Professional certification guide (pillar) | "databricks data engineer professional certification guide" | Yes | blog/databricks-data-engineer-professional-certification-guide.html |
| 3 | Databricks Professional exam: performance tuning and optimization topics explained | "databricks professional performance tuning exam" | Yes | blog/databricks-professional-performance-tuning-optimization-exam.html |
| 4 | How long to prepare for the Databricks Data Engineer Professional exam | "databricks professional study time" | Yes | blog/how-long-to-prepare-databricks-data-engineer-professional.html |
| 5 | How to tell if you are ready for the Databricks DE Professional exam (readiness quiz support) | "am I ready for the databricks professional exam" | Yes | blog/am-i-ready-databricks-data-engineer-professional-exam.html |
| 6 | Liquid Clustering and predictive optimization for the Databricks DE Professional exam | "liquid clustering predictive optimization databricks professional" | Yes | blog/liquid-clustering-predictive-optimization-databricks-professional.html |

## Databricks Data Analyst Associate

| Priority | Topic | Search Intent | Published | Filename |
|---|---|---|---|---|
| 1 | Complete Databricks Data Analyst Associate certification guide (pillar) | "databricks data analyst associate certification guide" | Yes | blog/databricks-data-analyst-associate-certification-guide.html |
| 2 | Data Analyst Associate exam guide breakdown: the nine sections and their objectives | "databricks data analyst associate exam sections" | Yes | blog/databricks-data-analyst-associate-exam-sections-objectives.html |
| 3 | Study plan and prep time for the Databricks Data Analyst Associate exam | "databricks data analyst associate study plan" / "how long to prepare" | Yes | blog/how-long-to-prepare-databricks-data-analyst-associate.html |
| 4 | Managed vs external tables in Unity Catalog (trade-off, chapter 03) | "managed vs external tables databricks" | Yes | blog/managed-vs-external-tables-unity-catalog.html |
| 5 | Streaming tables vs materialized views in Databricks SQL (trade-off, chapter 14) | "streaming table vs materialized view databricks" | Yes | blog/streaming-tables-vs-materialized-views-databricks-sql.html |
| 6 | Star schema vs snowflake vs data vault on the lakehouse (trade-off, chapter 39) | "star schema vs snowflake vs data vault databricks" | Yes | blog/star-schema-vs-snowflake-vs-data-vault-lakehouse.html |
| 7 | COPY INTO vs Auto Loader vs UI upload: the five ways data gets into Databricks (trade-off, chapter 09) | "copy into vs auto loader" | Yes | blog/copy-into-vs-auto-loader-vs-upload-databricks-ingestion.html |
| 8 | Genie spaces for the Data Analyst exam: components, trusted assets, benchmarks and the 2026 Genie Agent rename | "databricks genie space exam" | Yes | blog/genie-spaces-databricks-data-analyst-exam.html |

## Databricks Spark Developer Associate

| Priority | Topic | Search Intent | Published | Filename |
|---|---|---|---|---|
| 1 | Complete Databricks Spark Developer Associate certification guide (pillar) | "databricks spark developer associate certification guide" | Yes | blog/databricks-spark-developer-associate-certification-guide.html |
| 2 | Spark Developer Associate exam guide breakdown: the seven sections and their official weights | "databricks spark associate exam sections" | Yes | blog/databricks-spark-developer-associate-exam-sections-weights.html |
| 3 | Study plan and prep time for the Databricks Spark Developer Associate exam | "databricks spark associate study plan" / "how long to prepare" | Yes | blog/how-long-to-prepare-databricks-spark-developer-associate.html |
| 4 | How to tell if you are ready for the Spark Developer Associate exam (readiness quiz support) | "am I ready for the databricks spark exam" | Yes | blog/am-i-ready-databricks-spark-developer-associate-exam.html |
| 5 | repartition vs coalesce in PySpark (trade-off, chapter 29) | "repartition vs coalesce" | Yes | blog/repartition-vs-coalesce-spark.html |
| 6 | Broadcast hash join vs sort-merge join (trade-off, chapter 28) | "broadcast join vs sort merge join spark" | Yes | blog/broadcast-hash-join-vs-sort-merge-join-spark.html |
| 7 | Structured Streaming output modes: append vs update vs complete (trade-off, chapter 34) | "spark streaming output modes" | Yes | blog/spark-structured-streaming-output-modes-append-update-complete.html |
| 8 | Spark deploy modes: local vs client vs cluster (trade-off, chapter 38) | "spark client vs cluster mode" | Yes | blog/spark-deploy-modes-local-client-cluster.html |

## Databricks Generative AI Engineer Associate

| Priority | Topic | Search Intent | Published | Filename |
|---|---|---|---|---|
| 1 | Complete Databricks Generative AI Engineer Associate certification guide (pillar) | "databricks generative ai engineer associate certification guide" | Yes | blog/databricks-generative-ai-engineer-associate-certification-guide.html |
| 2 | Databricks Generative AI Engineer Associate exam cost, format and question types | "what's on the databricks generative ai engineer exam" | Yes | blog/databricks-generative-ai-engineer-associate-exam-cost-format-question-types.html |
| 3 | Study plan and prep time for the Databricks Generative AI Engineer Associate exam | "databricks genai engineer study plan" / "how long to prepare" | Yes | blog/how-long-to-prepare-databricks-generative-ai-engineer-associate.html |
| 4 | Mosaic AI Vector Search and RAG for the GenAI Engineer exam explained | "mosaic ai vector search rag exam" | Yes | blog/mosaic-ai-vector-search-rag-genai-engineer-exam.html |
| 5 | Mosaic AI Agent Framework and Agent Bricks for the GenAI Engineer exam | "mosaic ai agent framework exam" | Yes | blog/mosaic-ai-agent-framework-agent-bricks-genai-engineer-exam.html |
| 6 | Is the Databricks Generative AI Engineer Associate certification worth it in 2026 | "is databricks genai engineer certification worth it" | Yes | blog/is-databricks-generative-ai-engineer-associate-worth-it-2026.html |
| 7 | Mosaic AI Gateway and Foundation Model APIs for the GenAI Engineer exam | "mosaic ai gateway foundation model apis exam" | Yes | blog/mosaic-ai-gateway-foundation-model-apis-genai-engineer-exam.html |
| 8 | Mosaic AI Vector Search in Python: create, query and filter an index (deep dive, chapter 33, linked from its final card) | "databricks vector search similarity_search filters" | Yes | blog/mosaic-ai-vector-search-similarity-search-filters.html |
| 9 | Databricks agent authentication: declared resources, on-behalf-of-user and secrets (deep dive, chapter 36, linked from its final card) | "databricks agent on behalf of user authentication" | Yes | blog/databricks-agent-authentication-resources-on-behalf-of-user.html |
| 10 | Build, log and deploy a Databricks agent: ResponsesAgent to agents.deploy() (deep dive, chapter 25, linked from its final card) | "databricks responsesagent deploy agent" | Yes | blog/mosaic-ai-agent-framework-responses-agent-deploy.html |
| 11 | Batch inference with ai_query(): every argument, structured output and error handling (deep dive, chapter 37, linked from its final card) | "databricks ai_query batch inference" | Yes | blog/databricks-ai-query-batch-inference.html |
| 12 | MLflow Prompt Registry on Databricks: register, version, alias and load a prompt (deep dive, chapter 40, linked from its final card) | "mlflow prompt registry alias" | Yes | blog/mlflow-prompt-registry-databricks.html |
| 13 | Custom scorers and mlflow.genai.evaluate(): evaluating an agent from its traces (deep dive, chapters 49 and 50, linked from both final cards) | "mlflow genai evaluate custom scorer" | Yes | blog/mlflow-genai-evaluate-custom-scorers.html |
| 14 | Mosaic AI Gateway: rate limits, usage tables and inference tables, with queries (deep dive, chapter 54, linked from its final card) | "databricks ai gateway rate limit usage table" | Yes | blog/databricks-ai-gateway-rate-limits-usage-inference-tables.html |

## AWS Certified Data Engineer Associate (DEA-C01)

| Priority | Topic | Search Intent | Published | Filename |
|---|---|---|---|---|
| 1 | AWS Data Engineer Associate (DEA-C01) exam guide breakdown: domains and weighting | "DEA-C01 exam domains" | Yes | blog/aws-dea-c01-exam-guide-domains-weighting.html |
| 2 | Amazon Data Firehose and Managed Service for Apache Flink: the renames AWS made | "kinesis firehose renamed" / "kinesis data analytics renamed" | Yes | blog/amazon-data-firehose-managed-flink-renamed.html |
| 3 | Kinesis Data Streams vs Amazon Data Firehose vs Managed Flink: which to use when | "kinesis vs firehose vs flink" | Yes | blog/kinesis-data-streams-vs-firehose-vs-managed-flink.html |
| 4 | AWS Schema Conversion Tool (SCT): current status and what replaced it | "is aws sct deprecated" | Yes | blog/aws-schema-conversion-tool-sct-status.html |
| 5 | DEA-C01 vs Databricks Data Engineer certifications: how they compare | "aws vs databricks data engineer certification" | Yes | blog/aws-vs-databricks-data-engineer-certification.html |
| 6 | How to study for the AWS Data Engineer Associate exam as a Databricks-certified engineer | "AWS data engineer cert for databricks users" | Yes | blog/study-aws-data-engineer-associate-as-databricks-engineer.html |
| 7 | How to tell if you are ready for the AWS Data Engineer Associate exam (readiness quiz support) | "am I ready for the AWS data engineer exam" | Yes | blog/am-i-ready-aws-data-engineer-associate-exam.html |
| 8 | Study plan and prep time for the AWS Data Engineer Associate exam | "DEA-C01 study plan" / "how long to prepare" | Yes | blog/how-long-to-prepare-aws-data-engineer-associate.html |

## AWS Certified Machine Learning Engineer Associate (MLA-C01 / MLA-C02)

| Priority | Topic | Search Intent | Published | Filename |
|---|---|---|---|---|
| 1 | Complete AWS Machine Learning Engineer Associate (MLA-C01) certification guide (pillar) | "aws machine learning engineer associate certification guide" | Yes | blog/aws-machine-learning-engineer-associate-mla-c01-certification-guide.html |
| 2 | MLA-C01 exam guide breakdown: domains and weighting | "MLA-C01 exam domains" | Yes | blog/mla-c01-exam-guide-domains-weighting.html |
| 3 | Study plan and prep time for the AWS Machine Learning Engineer Associate exam | "MLA-C01 study plan" / "how long to prepare" | Yes | blog/how-long-to-prepare-aws-machine-learning-engineer-associate.html |
| 4 | AWS Machine Learning Engineer Associate exam cost, format and question types | "what's on the MLA-C01 exam" | Yes | blog/mla-c01-exam-cost-format-question-types.html |
| 5 | Amazon SageMaker for the MLA-C01 exam: what you actually need to know | "sagemaker for MLA-C01 exam" | Yes | blog/sagemaker-mla-c01-exam.html |
| 6 | Study plan and prep time for the updated AWS Machine Learning Engineer Associate exam (MLA-C02: beta, new GenAI and FM scope, 28/24/24/24 weights) | "MLA-C02 study plan" / "how long to prepare for MLA-C02" | Yes | blog/how-long-to-prepare-aws-machine-learning-engineer-associate-mla-c02.html |
| 7 | MLA-C01 vs AWS AI Practitioner (AIF-C01): which AWS ML cert to take | "aws ai practitioner vs machine learning engineer" | Yes | blog/aws-ai-practitioner-vs-machine-learning-engineer-associate.html |
| 8 | Is the AWS Machine Learning Engineer Associate certification worth it in 2026 | "is aws machine learning engineer cert worth it" | Yes | blog/is-aws-machine-learning-engineer-associate-worth-it-2026.html |
| 9 | Complete AWS Machine Learning Engineer Associate (MLA-C02) certification guide (pillar) | "aws machine learning engineer associate mla-c02 certification guide" | Yes | blog/aws-machine-learning-engineer-associate-mla-c02-certification-guide.html |
| 10 | MLA-C02 exam guide breakdown: domains and weighting | "MLA-C02 exam domains" | Yes | blog/mla-c02-exam-guide-domains-weighting.html |
| 11 | AWS Machine Learning Engineer Associate exam cost, format and question types (MLA-C02) | "what's on the MLA-C02 exam" | Yes | blog/mla-c02-exam-cost-format-question-types.html |
| 12 | MLA-C01 vs MLA-C02: what changes on 29 Sep 2026 and which version to take | "mla-c01 vs mla-c02" / "mla-c02 changes" | Yes | blog/mla-c01-vs-mla-c02.html |
| 13 | Amazon SageMaker AI for the MLA-C02 exam: what you actually need to know (replaces the MLA-C01-era SageMaker post for the current exam) | "sagemaker for MLA-C02 exam" | Yes | blog/sagemaker-ai-mla-c02-exam.html |

## Databricks Machine Learning Associate

| Priority | Topic | Search Intent | Published | Filename |
|---|---|---|---|---|
| 1 | Complete Databricks Machine Learning Associate certification guide (pillar) | "databricks machine learning associate certification guide" | Yes | blog/databricks-machine-learning-associate-certification-guide.html |
| 2 | Databricks Machine Learning Associate exam cost, format and question types | "what's on the databricks ml associate exam" | Yes | blog/databricks-machine-learning-associate-exam-cost-format.html |
| 3 | Study plan and prep time for the Databricks Machine Learning Associate exam | "databricks ml associate study plan" / "how long to prepare" | Yes | blog/how-long-to-prepare-databricks-machine-learning-associate.html |
| 4 | MLflow for the Databricks Machine Learning Associate exam explained | "mlflow databricks ml associate exam" | Yes | blog/mlflow-databricks-machine-learning-associate-exam.html |
| 5 | AutoML and Feature Store on Databricks explained | "databricks automl feature store" | Yes | blog/databricks-automl-feature-store-explained.html |
| 6 | Databricks ML Associate vs Data Engineer Associate: which to take first | "databricks ml associate vs data engineer associate" | Yes | blog/databricks-ml-associate-vs-data-engineer-associate.html |
| 7 | Databricks ML Associate vs AWS Machine Learning Engineer Associate: how they compare | "databricks vs aws machine learning certification" | Yes | blog/databricks-ml-associate-vs-aws-machine-learning-engineer-associate.html |

## Databricks Machine Learning Professional

Course complete (52 chapters, 6 unit exams, 3 mocks, free at launch). Terminology follows
`.claude/cert-config-databricks-ml-professional.md`: data profiling (formerly Lakehouse
Monitoring), Online Feature Stores, Declarative Automation Bundles, aliases not stages. Never
state a cut score. Link the course and `../practice/databricks-ml-professional` where they
genuinely help; there is no readiness quiz.

| Priority | Topic | Search Intent | Published | Filename |
|---|---|---|---|---|
| 1 | Complete Databricks Machine Learning Professional certification guide (pillar) | "databricks machine learning professional certification guide" | Yes | blog/databricks-machine-learning-professional-certification-guide.html |
| 2 | Databricks Machine Learning Professional exam cost, format and question types | "what's on the databricks ml professional exam" | Yes | blog/databricks-machine-learning-professional-exam-cost-format.html |
| 3 | Study plan and prep time for the Databricks Machine Learning Professional exam | "databricks ml professional study plan" / "how long to prepare" | Yes | blog/how-long-to-prepare-databricks-machine-learning-professional.html |
| 4 | Databricks ML Associate vs Professional: which to take first | "databricks ml associate vs professional" | Yes | blog/databricks-machine-learning-associate-vs-professional.html |
| 5 | Deploy code vs deploy models: the two Databricks MLOps deployment patterns (trade-off, chapter 26) | "deploy code vs deploy models databricks" | Yes | blog/deploy-code-vs-deploy-models-databricks-mlops.html |

## Databricks Context Engineer Associate

Course complete (48 chapters, 7 unit exams, 3 mocks, free at launch). Terminology follows
`.claude/cert-config-databricks-context-engineer-associate.md`: "Databricks AI Search" (the
docs' new name for Vector Search, mentioned once), "Genie space", "Lakebase", the four failure
modes in lower case. Link the course, `../practice/databricks-context-associate` and
`../ready/databricks-context-associate` where they genuinely help.

| Priority | Topic | Search Intent | Published | Filename |
|---|---|---|---|---|
| 1 | Complete Databricks Context Engineer Associate certification guide (pillar) | "databricks context engineer associate certification guide" | Yes | blog/databricks-context-engineer-associate-certification-guide.html |
| 2 | Databricks Context Engineer Associate exam cost, format and question types (multiple selection, unscored items) | "what's on the databricks context engineer exam" | No | |
| 3 | Study plan and prep time for the Databricks Context Engineer Associate exam | "databricks context engineer study plan" / "how long to prepare" | No | |
| 4 | Context poisoning, clash, distraction and confusion: the four failure modes on the Context Engineer exam | "context poisoning vs context clash" | No | |
| 5 | Databricks AI Search for agent retrieval: Delta Sync vs Direct Access, sync modes, hybrid search and reranking | "databricks ai search delta sync vs direct access" | No | |
| 6 | Agent memory on Databricks: session vs cross-session memory with Lakebase | "databricks agent memory lakebase" | No | |
| 7 | Databricks Context Engineer vs Generative AI Engineer Associate: which to take first | "databricks context engineer vs genai engineer" | No | |
| 8 | Is the Databricks Context Engineer Associate certification worth it in 2026 | "is databricks context engineer certification worth it" | No | |

## AWS Certified Cloud Practitioner (CLF-C02)

| Priority | Topic | Search Intent | Published | Filename |
|---|---|---|---|---|
| 1 | Complete AWS Cloud Practitioner (CLF-C02) certification guide (pillar) | "aws cloud practitioner certification guide" | Yes | blog/aws-cloud-practitioner-clf-c02-certification-guide.html |
| 2 | AWS Cloud Practitioner exam cost, format and question types | "what's on the AWS cloud practitioner exam" | Yes | blog/aws-cloud-practitioner-exam-cost-format-questions.html |
| 3 | Study plan and prep time for the AWS Cloud Practitioner exam | "cloud practitioner study plan" / "how long to prepare" | Yes | blog/how-long-to-prepare-aws-cloud-practitioner.html |
| 4 | Core AWS services to know for the CLF-C02 exam | "aws services for cloud practitioner exam" | Yes | blog/core-aws-services-clf-c02-exam.html |
| 5 | AWS pricing and billing concepts for the Cloud Practitioner exam | "aws pricing billing cloud practitioner" | Yes | blog/aws-pricing-billing-cloud-practitioner-exam.html |
| 6 | AWS Cloud Practitioner vs AI Practitioner (AIF-C01): which foundational cert first | "aws cloud practitioner vs ai practitioner" | Yes | blog/aws-cloud-practitioner-vs-ai-practitioner-which-first.html |
| 7 | Is the AWS Cloud Practitioner certification worth it as a first cert in 2026 | "is aws cloud practitioner worth it" | Yes | blog/is-aws-cloud-practitioner-worth-it-first-cert-2026.html |

## AWS Certified AI Practitioner (AIF-C01)

| Priority | Topic | Search Intent | Published | Filename |
|---|---|---|---|---|
| 1 | Complete AWS AI Practitioner (AIF-C01) certification guide (pillar) | "aws ai practitioner certification guide" | Yes | blog/aws-ai-practitioner-aif-c01-certification-guide.html |
| 2 | AIF-C01 exam guide breakdown: domains and weighting | "AIF-C01 exam domains" | Yes | blog/aif-c01-exam-guide-domains-weighting.html |
| 3 | Study plan and prep time for the AWS AI Practitioner exam | "AIF-C01 study plan" / "how long to prepare" | Yes | blog/how-long-to-prepare-aws-ai-practitioner.html |
| 4 | AWS AI Practitioner exam cost, format and question types | "what's on the AWS ai practitioner exam" | Yes | blog/aif-c01-exam-cost-format-question-types.html |
| 5 | Generative AI and Amazon Bedrock concepts for the AIF-C01 exam | "amazon bedrock generative ai exam" | Yes | blog/amazon-bedrock-generative-ai-aif-c01-exam.html |
| 6 | AWS AI Practitioner vs Cloud Practitioner (CLF-C02): which foundational cert first | "aws ai practitioner vs cloud practitioner" | Yes | blog/aws-cloud-practitioner-vs-ai-practitioner-which-first.html |
| 7 | AWS AI Practitioner vs Machine Learning Engineer Associate: foundational vs associate | "aif-c01 vs mla-c01" | Yes | blog/aws-ai-practitioner-vs-machine-learning-engineer-associate.html |
| 8 | Responsible AI for AIF-C01 now that SageMaker Clarify and A2I are closed to new customers (practices, Guardrails, Model Evaluations, Model Cards) | "sagemaker clarify closed" / "aif-c01 responsible ai" | Yes | blog/responsible-ai-aif-c01-exam-clarify-a2i-closed.html |
| 9 | RAG vs fine-tuning vs prompt engineering: the customization cost ladder for AIF-C01 (trade-off, chapter 33) | "rag vs fine tuning" / "aif-c01 customization" | Yes | blog/rag-vs-fine-tuning-vs-prompt-engineering-aif-c01.html |
| 10 | Is the AWS AI Practitioner (AIF-C01) certification worth it in 2026 | "is aws ai practitioner worth it" | Yes | blog/is-aws-ai-practitioner-worth-it-2026.html |

## AWS Certified Solutions Architect Associate (SAA-C03)

| Priority | Topic | Search Intent | Published | Filename |
|---|---|---|---|---|
| 1 | Complete AWS Solutions Architect Associate (SAA-C03) certification guide (pillar) | "aws solutions architect associate certification guide" | Yes | blog/aws-solutions-architect-associate-saa-c03-certification-guide.html |
| 2 | SAA-C03 exam guide breakdown: domains, weighting and the 14 task statements | "SAA-C03 exam domains" | Yes | blog/saa-c03-exam-guide-domains-weighting.html |
| 3 | Study plan and prep time for the AWS Solutions Architect Associate exam | "SAA-C03 study plan" / "how long to prepare" | Yes | blog/how-long-to-prepare-aws-solutions-architect-associate.html |
| 4 | AWS Solutions Architect Associate exam cost, format and question types | "what's on the SAA-C03 exam" | Yes | blog/saa-c03-exam-cost-format-question-types.html |
| 5 | Security groups vs network ACLs: stateful vs stateless (trade-off, chapter 10) | "security group vs nacl" | Yes | blog/security-groups-vs-network-acls.html |
| 6 | VPC gateway endpoints vs interface endpoints (AWS PrivateLink) (trade-off, chapter 11) | "gateway endpoint vs interface endpoint" | Yes | blog/vpc-gateway-endpoint-vs-interface-endpoint.html |
| 7 | AWS Secrets Manager vs Systems Manager Parameter Store (trade-off, chapter 13) | "secrets manager vs parameter store" | Yes | blog/secrets-manager-vs-parameter-store.html |
| 8 | Is the AWS Solutions Architect Associate (SAA-C03) certification worth it in 2026 | "is aws solutions architect associate worth it" | Yes | blog/is-aws-solutions-architect-associate-worth-it-2026.html |
| 9 | Which AWS certification first: a 2026 path across Cloud Practitioner, AI Practitioner, Solutions Architect, Data Engineer and ML Engineer (cross-cert hub: links the four AWS courses, their practice hubs and the Cloud Practitioner posts) | "which aws certification first" / "aws certification path 2026" | Yes | blog/which-aws-certification-first-2026.html |
| 10 | AWS disaster recovery strategies: backup and restore vs pilot light vs warm standby vs multi-site active/active (trade-off, chapter 39) | "pilot light vs warm standby" | Yes | blog/aws-disaster-recovery-strategies-pilot-light-warm-standby.html |
| 11 | SQS vs SNS vs EventBridge vs Amazon MQ: picking the right AWS messaging service (trade-off, chapter 27; also DEA-C01) | "sqs vs sns vs eventbridge" | Yes | blog/sqs-vs-sns-vs-eventbridge-vs-amazon-mq.html |

## AWS Certified Generative AI Developer - Professional (AIP-C01)

Course complete (96 chapters, 5 unit exams, 3 mocks at the real exam's 2.4 minutes a question, free at
launch). Facts from the official exam guide and exam page (checked 29 Nov 2026): 75 questions (65 scored,
10 unscored), 180 minutes, scaled 750 of 1,000, compensatory, US$300, five domains 31/26/20/12/11, 20 task
statements, 98 skills; out of scope: model training, advanced ML, data and feature engineering. Say
"Amazon Bedrock Flows" (the guide's "Prompt Flows" named once). Link the course,
`../practice/aws-aip-c01` and `../ready/aws-aip-c01` where they genuinely help.

| Priority | Topic | Search Intent | Published | Filename |
|---|---|---|---|---|
| 1 | Complete AWS Generative AI Developer Professional (AIP-C01) certification guide (pillar) | "aws generative ai developer professional certification guide" | Yes | blog/aws-generative-ai-developer-professional-aip-c01-certification-guide.html |
| 2 | AIP-C01 exam guide breakdown: five domains, weights and the 20 task statements | "AIP-C01 exam domains" | Yes | blog/aip-c01-exam-guide-domains-task-statements.html |
| 3 | Study plan and prep time for the AWS Generative AI Developer Professional exam | "AIP-C01 study plan" / "how long to prepare" | Yes | blog/how-long-to-prepare-aws-generative-ai-developer-professional.html |
| 4 | AWS AI Practitioner vs ML Engineer Associate vs GenAI Developer Professional: which AWS AI cert to take (cross-cert: AIF-C01, MLA-C02, AIP-C01) | "aws ai practitioner vs generative ai developer professional" | Yes | blog/aws-ai-practitioner-vs-ml-engineer-vs-generative-ai-developer-professional.html |
| 5 | AWS Generative AI Developer Professional exam cost, format and question types (multiple response, unscored items, 2.4 minutes a question) | "what's on the AIP-C01 exam" | No | |
| 6 | Choosing a vector store on AWS: Bedrock Knowledge Bases vs OpenSearch Service vs Aurora pgvector (trade-off, chapter 13) | "bedrock knowledge base vs opensearch vs pgvector" | No | |
| 7 | Prompt caching vs semantic caching vs edge caching for GenAI on AWS (trade-off, chapter 76) | "bedrock prompt caching vs semantic caching" | No | |
| 8 | Amazon Bedrock Guardrails policies explained for the AIP-C01 exam | "bedrock guardrails policies exam" | No | |
| 9 | Is the AWS Generative AI Developer Professional certification worth it in 2026 | "is aws generative ai developer professional worth it" | No | |

## Microsoft Azure Fundamentals (AZ-900)

| Priority | Topic | Search Intent | Published | Filename |
|---|---|---|---|---|
| 1 | Complete Microsoft Azure Fundamentals (AZ-900) certification guide (pillar) | "azure fundamentals certification guide" | Yes | blog/azure-fundamentals-az-900-certification-guide.html |
| 2 | Azure Fundamentals exam cost, format and question types | "what's on the AZ-900 exam" | Yes | blog/azure-fundamentals-az-900-exam-cost-format.html |
| 3 | Study plan and prep time for the Azure Fundamentals exam | "az-900 study plan" / "how long to prepare" | Yes | blog/how-long-to-prepare-azure-fundamentals-az-900.html |
| 4 | Core Azure services to know for the AZ-900 exam | "azure services for az-900 exam" | Yes | blog/core-azure-services-az-900-exam.html |
| 5 | Azure pricing, SLAs and governance concepts for the AZ-900 exam | "azure pricing sla governance az-900" | Yes | blog/azure-pricing-sla-governance-az-900-exam.html |
| 6 | AZ-900 vs AWS Cloud Practitioner: which cloud fundamentals cert to take | "az-900 vs aws cloud practitioner" | Yes | blog/az-900-vs-aws-cloud-practitioner.html |
| 7 | Is Azure Fundamentals worth it in 2026 | "is az-900 worth it" | Yes | blog/is-azure-fundamentals-az-900-worth-it-2026.html |

---

## Adding new topics

When you spot a new gap (new exam guide revision, a competitor ranking for
a term you're not covering, a question you keep getting asked), add a row
with the next priority number in the right certification's table rather
than editing the automation prompt itself.

## Sourcing reminder

Every claim in a post follows the same rule as lesson content: official
vendor docs and the official exam guide only. No exam dumps, no
third-party question banks, no unverified "I heard the pass rate is X."
If a fact can't be traced to an official source, the sentence gets
reworded to avoid the unverified specific rather than dropped from
consideration entirely.
