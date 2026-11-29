Cert Config: AWS Certified Generative AI Developer - Professional (AIP-C01)

Per-certification settings so the frozen engine rules stay generic. Pairs with
curriculum-index-aws-aip-c01.md (the chapter placement, LOCKED 28 Nov 2026
against the official exam guide).

## Identity

    Badge text: "AWS GenAI Developer Professional"
    Course folder: aws-generative-ai-developer-professional/
    Course id: aws-aip (not yet registered in gate.ts or _shared.mjs; decide
      the price and the free unit before Unit 1 ships). Catalog id, when the
      course enters catalog.json: aws-aip-c01 (never rename it afterwards).
    Difficulty: Professional (the first AWS Professional course)
    Standard blurb: Bite-sized, visual lessons for the AWS Certified
      Generative AI Developer - Professional exam, built to teach the
      production judgment the exam rewards: grounding foundation models in
      your data, wiring agents and APIs, and keeping the result safe,
      governed, fast and affordable.
    Exam guide version: AIP-C01. The guide has no version number or document
      history; the PDF is dated only by its 2026 copyright line. Read from
      the official pages on 28 Nov 2026.
    Questions: 75 in all, 65 scored and 10 unscored (unidentified). Multiple
      choice (one of four) and multiple response (two or more of five or
      more, all required for credit).
    Time: 180 minutes
    Pace: 2.4 minutes per question (180 / 75), so a 65-question mock runs
      156 minutes. Unit exams use the house 2 minutes per question
      (aip-practice-exam-01: 28 questions, 56 minutes). The full mocks run
      at the real exam's pace, the owner's decision (28 Nov 2026): 65
      questions in 156 minutes, and the practice hub's timed custom
      sessions use 144 seconds a question to match.
    Pass threshold: scaled 750 of 1,000, compensatory (overall, not per
      domain). A scaled score is not a percentage: use 75% as our own
      practice target, labelled as our guidance; 85% or more on full mocks
      is the recommended readiness bar.
    Cost: USD 300
    Delivery: Pearson VUE test center or online proctored. English,
      Japanese, Korean and Simplified Chinese.
    Prerequisite: none required. Recommended: 2 or more years building
      production applications on AWS or with open-source technologies,
      general AI/ML or data engineering experience, 1 year of hands-on GenAI
      implementation.
    Out of scope per the guide: model development and training, advanced ML
      techniques, data engineering and feature engineering. Chapters 7 and 8
      teach deploying and managing customized models, not training them.

## File naming

    Lessons: lesson-NN-name.html, numbered 01-96 per the curriculum index.
    Practice exams: aip-practice-exam-NN.html. 01 to 05 are the unit exams,
      06 to 08 the sealed full mocks.
    All files live in aws-generative-ai-developer-professional/.

## Terminology rules

Current official names only. Where a name changed after the guide was
written, teach the current name and state the guide's name once.

    Verified 28 Nov 2026:
    Flows: "Amazon Bedrock Flows". The guide says "Amazon Bedrock Prompt
      Flows"; AWS renamed it at general availability on 22 Nov 2024. Say
      "the guide's Prompt Flows" once, in Ch 28.
    SageMaker: "Amazon SageMaker AI", as the guide writes it.
    Transcription: "Amazon Transcribe" (Skill 1.3.2 says "AWS Transcribe",
      which is a slip in the guide).
    Guide spellings to keep: "Amazon Bedrock Knowledge Bases", "Amazon
      Bedrock Guardrails", "Amazon Bedrock Prompt Management", "Amazon
      Bedrock Data Automation", "Amazon Bedrock AgentCore", "Strands
      Agents", "AWS Agent Squad", "Model Context Protocol (MCP)", "Amazon Q
      Developer", "Amazon Bedrock Cross-Region Inference".

    Repo-wide carry-overs (see .claude/CLAUDE.md):
    Amazon SageMaker Model Monitor, Amazon SageMaker Clarify and Amazon
      Augmented AI are all on this exam's in-scope list and all closed to
      new customers. Name each status once and let no question hinge on
      them; teach the practice (drift monitoring, subgroup analysis, human
      review) instead.
    "Amazon Quick" is the docs title the in-scope list also uses.

    NOT yet verified; check the current docs before the chapter that names
    each one, and record the result here:
    Evaluations: the docs say "Amazon Bedrock evaluations" (model evaluation
      jobs: automatic, model as a judge, human workers; RAG evaluations for
      knowledge bases). The guide says "Amazon Bedrock Model Evaluations".
      Checked 28 Nov 2026 for Ch 2; re-check for Ch 87.
    The guardrail policy names, Ch 54.
    The current Bedrock embedding model line-up (the guide names Amazon
      Titan embeddings), Ch 19.
    Whether "AWS Agent Squad" is still the current name and status, Ch 29.
    "AWS Chatbot" and "Kiro" as they appear on the in-scope list.
    Which Bedrock features the guide's "latency-optimized models" and
      "prompt caching" map to today, Ch 76 and 77.

## Recommended-vs-contrast stances

Draft stances, each to be confirmed against the docs when its chapter is
authored. They come from the guide's own framing, never from exam questions.

    Managed first: Amazon Bedrock Knowledge Bases, Guardrails, Prompt
      Management and Flows are the default; hand-built Lambda and Step
      Functions equivalents are for the cases the managed feature cannot
      express.
    Model choice: the smallest model that meets the quality bar, with
      cascading or routing for the hard queries. One large model for every
      request is the contrast.
    Safety: layered controls (pre-processing, guardrail, post-processing).
      A system prompt alone is the contrast.
    Grounding: retrieval plus verification before trusting an answer;
      structured output enforced by schema, not by asking nicely.
    Access: least privilege and private connectivity; broad model access
      over the public internet is the contrast.
    Evaluation: automated evaluation with a human sample and regression
      gates before deployment. Spot checks by eye are the contrast.

## Palette registry

Course home keeps the shared home theme in AWS orange; gold (#d9a441) stays
reserved for exams, and cerulean (#5aa9e6) stays clear.

Per-UNIT lesson accents, at least 50 degrees of hue apart. 164 accents
already ship, so every hue has a neighbour somewhere; none below matches a
shipped accent exactly. Before each unit's first lesson, re-check against the
lessons a learner meets next to it in THIS course. MLA-C02 and SAA-C03 moved
to per-module bands once a unit passed about 20 chapters; Units 1 and 2 may
want the same, decided when they are authored.

    Unit 1  teal     #5de5cc  (hue 169)  retrieved knowledge flowing into the model.
    Unit 2  indigo   #5d61e5  (hue 238)  wiring: APIs, agents and integration.
    Unit 3  crimson  #e55d6f  (hue 352)  the stop signal: safety and governance.
    Unit 4  lime     #aee55d  (hue 84)  efficiency, the green of a healthy dashboard.
    Unit 5  magenta  #e55de5  (hue 300)  the examiner's mark: evaluation and diagnosis.

Full five-variable blocks, ready to paste into a lesson's :root:

    Unit 1  --bg: #06110f;  --bg-tint: #103730;  --accent: #5de5cc;
            --accent-glow: rgba(93,229,204,0.12);  --accent-ink: #051e1a;
    Unit 2  --bg: #060611;  --bg-tint: #101137;  --accent: #5d61e5;
            --accent-glow: rgba(93,97,229,0.12);  --accent-ink: #05061e;
    Unit 3  --bg: #110607;  --bg-tint: #371015;  --accent: #e55d6f;
            --accent-glow: rgba(229,93,111,0.12);  --accent-ink: #1e0509;
    Unit 4  --bg: #0d1106;  --bg-tint: #283710;  --accent: #aee55d;
            --accent-glow: rgba(174,229,93,0.12);  --accent-ink: #141e05;
    Unit 5  --bg: #110611;  --bg-tint: #371037;  --accent: #e55de5;
            --accent-glow: rgba(229,93,229,0.12);  --accent-ink: #1e051e;

Trade-off lessons use their unit accent; the (TO) structure, not a distinct
color, marks them. Lessons add two named colours for diagrams: --cool
#9db4d6 (contrast) and --warm #f5c56b (caution, the second family).

## Case-study bookends

Company: Tessera Mutual, an insurer (protagonist Dana Okafor, the GenAI
developer building a claims assistant), locked with the index on 28 Nov
2026. Every lesson opens with a case-file card and closes with a decision
card; teaching cards are unchanged. Keep the cast and systems consistent:
claims adjusters asking policy questions, claims that arrive with photos,
policyholder personal data, two jurisdictions with their own data rules, a
claims system that predates the cloud, a wildfire or ice storm surge, and
(from Chapter 3) three more teams wanting assistants: underwriting, fraud
and customer service. Never borrow from Larkspur Mutual, the Context
Engineer course's insurer. The mocks never use the case-study company.

## Facts settled while authoring

    Generative AI Lens (publication date 19 Nov 2025): six lifecycle phases
      (scoping, model selection, customization, development, deployment,
      continuous improvement); scope is FMs on Amazon Bedrock or
      customer-managed models on Amazon SageMaker AI. The WA Tool user guide
      lists "Generative AI" in the Lens Catalog, while the lens's own page
      still describes importing it as a custom lens from GitHub: lessons say
      it is listed in the Lens Catalog and no question hinges on the import
      route.
    Bedrock inference names move fast (on-demand service tiers, a Reserved
      tier, Provisioned Throughput, batch, cross-Region inference profiles
      tied to a geography or global). Chapters 1 to 3 name only on-demand,
      batch, cross-Region inference and Provisioned Throughput, with no
      prices or discounts; re-check the tiers before Ch 36.
    Knowledge bases (checked Nov 2026): a managed knowledge base runs the
      vector storage for you and is the docs' recommended start; its
      connectors are S3, SharePoint, Confluence, Google Drive, OneDrive and
      Web Crawler, with daily, weekly or monthly sync. Its default chunking
      is fixed-size, 300 tokens, 20% overlap, and it does not support
      semantic chunking. S3 Vectors is a supported vector store; OpenSearch
      Serverless NextGen collections do not yet work with the Retrieve API.
      Hybrid search needs an OpenSearch Serverless store with a filterable
      text field. Rerank models: Amazon Rerank 1.0 and Cohere Rerank 3.5.
      Guardrails are not applied to retrieved knowledge base references.
    Titan Text Embeddings V2: 256, 512 or 1,024 dimensions (default 1,024),
      up to 8,192 tokens or 50,000 characters, English-optimized with
      multilingual support (cross-language queries sub-optimal).
    Amazon Comprehend topic modeling, event detection and prompt safety
      classification are closed to new customers from 30 Apr 2026: no Unit 3
      question may hinge on them. Custom classification and entity
      recognition remain available (endpoints bill until deleted).
    Amazon Bedrock Flows was renamed from Prompt Flows at GA (Nov 2024).
    Unit 2 checks (Nov 2026): Bedrock service tiers are Reserved, Priority,
      Standard (default) and Flex, chosen per request with service_tier;
      Reserved overflows to Standard; no prices or discounts in lessons.
      Lambda's maximum function timeout is now 30 minutes (quotas page),
      not 15: lessons say "30 minutes today" at most and no question
      hinges on the figure. API Gateway REST APIs stream responses since
      19 Nov 2025 (response transfer mode STREAM). SDK standard retry mode
      (3 attempts, backoff with jitter, retry quota) is the default.
      Amazon CodeGuru Security was discontinued 20 Nov 2025: pipelines use
      Amazon Inspector code security. Amazon Q Developer (named in skill
      2.5.4) closed to new accounts 15 May 2026; IDE plugins end support
      30 Apr 2027; successor Kiro. Ch 51 states this once and no question
      hinges on Q Developer. GPU instances on second-generation Outposts
      racks are "coming soon": no question hinges on Outposts GPU types.
      Agent Squad was formerly the Multi-Agent Orchestrator. AgentCore
      Memory: short-term events plus long-term strategies (semantic,
      summary, user preference, episodic).
    Unit 3 checks (Nov 2026): with InvokeModel, the prompt attack filter
      only evaluates content inside guardrail input tags. ApplyGuardrail
      checks any text (source INPUT or OUTPUT) without a model call.
      Structured outputs: outputConfig.textFormat json_schema in Converse,
      or strict tool use; JSON Schema Draft 2020-12 subset, additionalProperties
      false, select models. Bedrock does not train on or share prompts and
      completions; a data retention mode setting (none for zero retention)
      exists, and batch needs retention. Lineage is captured from Glue and
      Redshift into Amazon SageMaker Catalog (formerly DataZone). Bias drift
      is taught with paired-prompt evaluations and CloudWatch metrics, since
      Clarify and Model Monitor are closed to new customers. Comprehend PII
      detection and custom classification are fine to teach; no lesson relies
      on its closed prompt safety classification.
    Units 4 and 5 checks (Nov 2026): prompt caching uses cache checkpoints
      (cachePoint in Converse), default TTL 5 minutes, 1 hour on select
      models, cache reads billed lower; no prices in lessons.
      Latency-optimized inference (performanceConfig latency optimized) is
      in preview for select models: no question hinges on the model list.
      CloudWatch AWS/Bedrock metrics include Invocations, InvocationLatency,
      InvocationThrottles, InputTokenCount, OutputTokenCount,
      TimeToFirstToken (streaming only) and EstimatedTPMQuotaUsage. RAG
      evaluation: retrieve-only (context relevance, coverage) and
      retrieve-and-generate (correctness, completeness, faithfulness,
      citation precision and coverage); bring your own inference responses.
      AgentCore Evaluations GA 31 Mar 2026 (goal success rate, tool
      selection accuracy and more; online and on-demand).

## Source rules

Every card and question traces to the official AIP-C01 exam guide (scope)
plus official AWS documentation (behaviour, defaults, limits). No braindump
content, no third-party question banks.

    The guide's "for example" services are a floor, not a ceiling: a chapter
    teaches the skill, using the named services where they are still the
    current way to do it.

    Egress: WebFetch reached docs.aws.amazon.com and aws.amazon.com on 28
    Nov 2026. Never substitute recalled knowledge for a fetched page on a
    versioned claim: Bedrock features, quotas, model line-ups and names
    change month to month.

    Domain weights are the official ones (31/26/20/12/11). Skill ids (1.1.1
    to 5.2.5) are the guide's own.
