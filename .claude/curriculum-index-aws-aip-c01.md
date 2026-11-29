# Curriculum Index: AWS Certified Generative AI Developer - Professional (AIP-C01)

**Status:** DRAFT, built November 28, 2026 from the official exam guide. Chapter placement below is what the course home lists; the owner reviews and LOCKS it before Unit 1 is authored. Once locked, this file is the authoritative source for unit, module and chapter placement, and a conflicting request gets flagged with a one-line fix, not absorbed.
**Exam version:** AIP-C01. The guide carries no version number or document history; the PDF's only date is its 2026 copyright line. Read on November 28, 2026.
**Source of truth:** Official AWS exam guide:
https://docs.aws.amazon.com/aws-certification/latest/ai-professional-01/ai-professional-01.html
(one page per domain: `ai-professional-01-domain1.html` to `-domain5.html`; in-scope services: `aip-01-in-scope-services.html`; PDF: https://docs.aws.amazon.com/pdfs/aws-certification/latest/ai-professional-01/ai-professional-01.pdf)
Exam page: https://aws.amazon.com/certification/certified-generative-ai-developer-professional/
(Re-read the guide before each unit: it is under a year old and AWS edits these pages in place.)

**Exam facts:** 75 questions (65 scored, 10 unscored and unidentified), 180 minutes, multiple choice and multiple response, scaled score 100 to 1,000 with 750 to pass, compensatory scoring (pass overall, not per domain), USD 300, Pearson VUE test center or online proctored, offered in English, Japanese, Korean and Simplified Chinese. Target candidate: 2 or more years building production applications on AWS or with open-source technologies, general AI/ML or data engineering experience, 1 year of hands-on GenAI implementation. Out of scope per the guide: model development and training, advanced ML techniques, data engineering and feature engineering.

**Structure:** 5 units mirroring the 5 official domains, 20 modules mirroring the 20 task statements (Module 1.1 is Task 1.1), 96 chapters, continuous numbering. This is the three-level model MLA-C02 and SAA-C03 use: the course index.html nests `modules:[...]` inside each unit, and cover eyebrows read "Unit N · Module N.M · Chapter NN". 10 trade-off lessons are flagged (TO). Engine: v2 with case-study bookends.

**Skill numbering:** The guide numbers its own skills (Skill 1.1.1 to Skill 5.2.5), so the ids below are the official ones. All 98 skills are covered. The default is one chapter per skill; a skill that bundles two decisions is split across two chapters, and skills that restate one another are taught once:

- Split: 1.2.4 (Ch 7 and 8), 2.3.5 (Ch 43 and 44), 3.1.1 (Ch 54 and 55), 3.1.2 (Ch 54 and 56), 3.1.3 (Ch 57 and 58), 3.2.1 (Ch 61 and 62), 3.2.2 (Ch 63 and 64).
- Merged: 1.4.1 with 1.5.3 (one vector store choice), 2.5.1 into 2.4.2 and 2.4.3 (streaming and retries at the API layer), 4.1.3 with 4.2.3 and 4.2.5 (throughput and capacity), 4.3.1 with 4.3.3 (observability), 5.1.2 with 5.1.8 (evaluation and its reporting), 5.1.4 with 5.1.9 (quality gates and deployment validation), 5.2.3 with 5.2.5 (prompt troubleshooting).

**Chapter allocation vs weight:**

| Unit | Official domain | Weight | Modules | Chapters | Share |
|---|---|---|---|---|---|
| 1 | Foundation Model Integration, Data Management, and Compliance | 31% | 6 | 28 (1 to 28) | 29.2% |
| 2 | Implementation and Integration | 26% | 5 | 25 (29 to 53) | 26.0% |
| 3 | AI Safety, Security, and Governance | 20% | 4 | 19 (54 to 72) | 19.8% |
| 4 | Operational Efficiency and Optimization for GenAI Applications | 12% | 3 | 13 (73 to 85) | 13.5% |
| 5 | Testing, Validation, and Troubleshooting | 11% | 2 | 11 (86 to 96) | 11.5% |

Every unit sits within two points of its official weight.

---

## Case-study bookends (carried over from the October 2026 script draft, NOT yet locked)

**Company:** Tessera Mutual, an insurer whose claims volume surges when a wildfire or ice storm hits. Protagonist: Dana Okafor, the GenAI developer hired to build a claims assistant. Standalone to this course (no shared universe).

Why it fits: regulated personal data from chapter 1 (Domain 3 threads through everything), policy documents that go stale dangerously (retrieval and vector store freshness), a legacy claims system to integrate with, an agent whose actions touch money and need human approval, two jurisdictions, and a surge night that multiplies cost and latency (Domain 4).

**Open flag for the owner:** the Context Engineer Associate course already uses Larkspur Mutual, a property and casualty insurer, and the repo rule is never to reuse another course's company. Tessera is a different company but the same industry and the same "Mutual" name shape. Confirm Tessera or pick one of the alternatives discussed in October (airline disruption desk, aircraft maintenance copilot, game studio live-ops) before Chapter 1 is authored. Chapter titles and scopes below are company-neutral, so the choice changes no placement.

Each chapter opens with a case-file card (the situation and the decision the chapter answers) and closes with a decision card. Teaching cards are unchanged.

---

## Unit 1: Foundation Model Integration, Data Management, and Compliance (31%)

Eyebrow: `Unit 1 · FM Integration & Data`

### Module 1.1: Analyze requirements and design GenAI solutions

1. **Designing a GenAI Architecture from Business Needs and Constraints** (1.1.1)
   Turning requirements into an architecture: which FM, which integration pattern, which deployment strategy.
2. **Proving It First: Proof of Concept on Amazon Bedrock** (1.1.2)
   What a proof of concept must measure (feasibility, performance, business value) before full-scale deployment.
3. **Standard Components and the Generative AI Lens** (1.1.3)
   Reusable technical components, the AWS Well-Architected Framework and the AWS WA Tool Generative AI Lens.

### Module 1.2: Select and configure FMs

4. **Choosing a Foundation Model: Benchmarks, Capabilities, Limits** (1.2.1)
   Matching a model to the use case with performance benchmarks, capability analysis and known limitations.
5. **Switching Models Without Code Changes** (1.2.2)
   Dynamic model selection and provider switching behind AWS Lambda, Amazon API Gateway and AWS AppConfig.
6. **Staying Up: Cross-Region Inference, Circuit Breakers, Graceful Degradation** (1.2.3)
   Resilient FM access during service disruptions, including Step Functions circuit breakers and cross-Region options.
7. **Deploying Customized Models: Fine-Tuned Models, LoRA and Adapters** (1.2.4)
   Serving domain-specific fine-tuned models on Amazon SageMaker AI and parameter-efficient adaptation at deployment.
8. **Model Lifecycle: Registry Versions, Automated Pipelines, Rollback, Retirement** (1.2.4)
   SageMaker Model Registry versioning, automated update pipelines, rollback for failed deployments, retiring and replacing models.

### Module 1.3: Implement data validation and processing pipelines for FM consumption

9. **Validating Data Before It Reaches the Model** (1.3.1)
   Data quality workflows with AWS Glue Data Quality, SageMaker Data Wrangler, custom Lambda checks and CloudWatch metrics.
10. **Multimodal Pipelines: Text, Image, Audio and Tabular Data** (1.3.2)
   Processing each data type for FM consumption with Bedrock multimodal models, SageMaker Processing and Amazon Transcribe.
11. **Formatting Inference Input: Bedrock Requests, Endpoints, Conversations** (1.3.3)
   Model-specific request formats: JSON for Amazon Bedrock APIs, structured input for SageMaker AI endpoints, conversation turns for dialog.
12. **Improving Input Quality: Reformatting, Entity Extraction, Normalization** (1.3.4)
   Cleaning input with Amazon Bedrock, Amazon Comprehend and Lambda so responses are more consistent.

### Module 1.4: Design and implement vector store solutions

13. **Choosing a Vector Store: Knowledge Bases vs OpenSearch Service vs Aurora pgvector (TO)** (1.4.1, 1.5.3)
   Managed Amazon Bedrock Knowledge Bases, Amazon OpenSearch Service, Amazon Aurora with pgvector, and metadata stores beside them: the signal that picks each.
14. **Metadata Frameworks for Precise Retrieval** (1.4.2)
   S3 object metadata, custom attributes and tagging systems that sharpen search precision and context.
15. **Vector Search at Scale: Sharding, Multi-Index, Hierarchical Indexing** (1.4.3)
   High-performance vector architectures on OpenSearch for large or multi-domain corpora.
16. **Connecting Enterprise Sources: Document Systems, Knowledge Bases, Wikis** (1.4.4)
   Integration components that bring document management systems and internal wikis into a GenAI application.
17. **Keeping the Vector Store Current: Incremental Updates and Change Detection** (1.4.5)
   Incremental updates, real-time change detection, automated synchronization and scheduled refresh pipelines.

### Module 1.5: Design retrieval mechanisms for FM augmentation

18. **Chunking Strategies: Fixed-Size vs Hierarchical (TO)** (1.5.1)
   Amazon Bedrock chunking options, fixed-size chunking in Lambda, and hierarchical chunking that follows document structure.
19. **Choosing an Embedding Model: Dimensions, Domain Fit, Batch Generation** (1.5.2)
   Selecting and configuring Amazon Bedrock embedding models and generating embeddings in batches.
20. **Hybrid Search and Reranking** (1.5.4)
   Combining keyword and vector search, and using Amazon Bedrock reranker models to lift relevance.
21. **Query Handling: Expansion, Decomposition, Transformation** (1.5.5)
   Rewriting the question before retrieval with Amazon Bedrock, Lambda and Step Functions.
22. **Standard Retrieval Interfaces: Function Calling and MCP Clients** (1.5.6)
   Consistent access to vector search through function calling, Model Context Protocol clients and standard API patterns.

### Module 1.6: Implement prompt engineering strategies and governance for FM interactions

23. **Instruction Frameworks: Roles, Templates and Guardrails** (1.6.1)
   Controlling behaviour and output format with Amazon Bedrock Prompt Management role definitions, Guardrails and template configuration.
24. **Conversation Context: History, Intent and Clarification** (1.6.2)
   DynamoDB conversation history, Amazon Comprehend intent recognition and Step Functions clarification workflows.
25. **Prompt Management and Governance: Versions, Approvals, Audit** (1.6.3)
   Parameterized templates and approval workflows in Prompt Management, S3 template repositories, CloudTrail and CloudWatch Logs.
26. **Prompt Quality Assurance: Expected Outputs, Edge Cases, Regression** (1.6.4)
   Automated prompt tests with Lambda, Step Functions and CloudWatch before a prompt change ships.
27. **Iterative Prompt Refinement: Structure, Output Formats, Chain of Thought** (1.6.5)
   Structured input components, output format specifications, chain-of-thought instructions and feedback loops.
28. **Complex Prompt Systems: Chains, Branches and Reusable Components in Amazon Bedrock Flows** (1.6.6)
   Sequential prompt chains, conditional branching and pre- and post-processing steps (the guide's Amazon Bedrock Prompt Flows).

## Unit 2: Implementation and Integration (26%)

Eyebrow: `Unit 2 · Implementation`

### Module 2.1: Implement agentic AI solutions and tool integrations

29. **Agent Memory and State** (2.1.1)
   Autonomous systems that remember: memory and state management with Strands Agents, AWS Agent Squad and MCP.
30. **Structured Reasoning: ReAct and Chain of Thought with Step Functions** (2.1.2)
   Breaking a complex problem into reasoning and action steps an FM can follow.
31. **Safeguarded Agent Workflows: Stopping Conditions, Timeouts, Boundaries** (2.1.3)
   Step Functions stopping conditions, Lambda timeouts, IAM resource boundaries and circuit breakers for agents.
32. **Coordinating Multiple Models: Specialists, Ensembles, Selection Frameworks** (2.1.4)
   Specialized FMs per task, custom aggregation logic for ensembles and model selection frameworks.
33. **Human in the Loop: Review, Approval and Feedback** (2.1.5)
   Step Functions review and approval processes, API Gateway feedback collection and human augmentation patterns.
34. **Reliable Tool Integrations: Function Definitions, Validation, Error Handling** (2.1.6)
   Standardized function definitions, custom behaviours through the Strands API, Lambda parameter validation and error handling.
35. **Hosting MCP Servers: Lambda vs Amazon ECS (TO)** (2.1.7)
   Stateless lightweight tools on Lambda against complex tools on Amazon ECS, with MCP client libraries for consistent access.

### Module 2.2: Implement model deployment strategies

36. **On-Demand vs Provisioned Throughput vs SageMaker AI Endpoints (TO)** (2.2.1)
   Picking a deployment path from application needs and performance requirements, including hybrid solutions.
37. **Deploying LLMs in Containers: Memory, GPU and Token Capacity** (2.2.2)
   Why LLM deployment differs from traditional ML: container patterns, model loading strategies and token processing capacity.
38. **Right-Sizing Models and Model Cascading** (2.2.3)
   Smaller pre-trained models for specific tasks and API-based cascading that sends routine queries to cheaper models.

### Module 2.3: Design and implement enterprise integration architectures

39. **Connecting FMs to Legacy Systems: APIs, Events, Data Synchronization** (2.3.1)
   API-based integration, event-driven loose coupling and data synchronization patterns for existing enterprise systems.
40. **Adding GenAI to Existing Applications: API Gateway, Webhooks, EventBridge** (2.3.2)
   Microservice integration through API Gateway, Lambda webhook handlers and Amazon EventBridge.
41. **Secure Access Frameworks: Federation, Role-Based Access, Least Privilege** (2.3.3)
   Identity federation between FM services and enterprise systems, role-based access to models and data, least-privilege API access.
42. **Cross-Environment AI: Outposts, Wavelength and Secure Routing** (2.3.4)
   Meeting data compliance across jurisdictions with on-premises integration, edge deployment and secure cloud to on-premises routing.
43. **CI/CD for GenAI Components: Pipelines, Security Scans, Rollback** (2.3.5)
   AWS CodePipeline and AWS CodeBuild with automated testing, security scans and rollback support for GenAI components.
44. **GenAI Gateway Architecture: One Controlled Path to Every Model** (2.3.5)
   A centralized abstraction layer with observability and control mechanisms for secure, compliant consumption.

### Module 2.4: Implement FM API integrations

45. **Synchronous vs Asynchronous FM Invocation (TO)** (2.4.1)
   Synchronous Amazon Bedrock API calls from any compute environment against SDK plus Amazon SQS asynchronous processing, and request validation at API Gateway.
46. **Streaming Responses: Bedrock Streaming APIs, WebSockets, Server-Sent Events** (2.4.2, 2.5.1)
   Incremental response delivery to the client, including streaming and chunked transfer through API Gateway.
47. **Resilient FM Calls: Backoff, Rate Limits, Fallbacks, Tracing** (2.4.3, 2.5.1)
   SDK exponential backoff, API Gateway rate limiting, retry strategies for model timeouts, graceful fallback and AWS X-Ray across service boundaries.
48. **Model Routing: Static Configuration vs Dynamic Content-Based Routing (TO)** (2.4.4)
   Routing in application code, Step Functions routing to specialized FMs, metric-based intelligent routing and API Gateway request transformations.

### Module 2.5: Implement application integration patterns and development tools

49. **Accessible AI Interfaces: Amplify, OpenAPI and No-Code Flows** (2.5.2)
   AWS Amplify UI components, API-first development with OpenAPI specifications and no-code workflow builders.
50. **Business System Enhancements: CRM, Document Processing, Bedrock Data Automation** (2.5.3)
   Lambda for CRM enhancements, Step Functions for document processing and Amazon Bedrock Data Automation workflows.
51. **Developer Productivity with Amazon Q Developer** (2.5.4)
   Generating and refactoring code, API assistance, AI component testing and performance optimization.
52. **Orchestrating Advanced GenAI Apps: Agent Frameworks vs Step Functions vs Prompt Chaining (TO)** (2.5.5)
   Strands Agents and AWS Agent Squad, Step Functions agent design patterns and Amazon Bedrock prompt chaining: when each fits.
53. **Troubleshooting Efficiency: Logs Insights, X-Ray and Error Pattern Recognition** (2.5.6)
   Analysing prompts and responses with CloudWatch Logs Insights, tracing FM API calls, and GenAI-specific error patterns.

## Unit 3: AI Safety, Security, and Governance (20%)

Eyebrow: `Unit 3 · Safety & Governance`

### Module 3.1: Implement input and output safety controls

54. **Amazon Bedrock Guardrails: What Each Policy Blocks** (3.1.1, 3.1.2)
   Configuring a guardrail to filter harmful inputs and responses, and what a guardrail does not cover.
55. **Custom Moderation Workflows and Real-Time Input Validation** (3.1.1)
   Step Functions and Lambda moderation workflows for inputs a managed guardrail cannot judge.
56. **Output Safety: Toxicity Evaluation and Deterministic Text-to-SQL** (3.1.2)
   Specialized FM evaluations for content moderation and toxicity, and text-to-SQL when the answer must be deterministic.
57. **Reducing Hallucinations: Grounding, Fact-Checking and Confidence Scoring** (3.1.3)
   Grounding responses in Amazon Bedrock Knowledge Bases, semantic similarity checks and confidence scores for verification.
58. **Enforcing Structured Output with JSON Schema** (3.1.3)
   Schema-constrained outputs that downstream systems can validate and trust.
59. **Defense in Depth: Layering Pre-Processing, Guardrails and Post-Processing** (3.1.4)
   Amazon Comprehend pre-filters, model-based guardrails, Lambda post-processing validation and API Gateway response filtering.
60. **Prompt Injection and Jailbreaks: Detection, Sanitization, Adversarial Testing** (3.1.5)
   Detection mechanisms, input sanitization, safety classifiers and automated adversarial testing workflows.

### Module 3.2: Implement data security and privacy controls

61. **Network Isolation for FM Workloads: VPC Endpoints** (3.2.1)
   Keeping FM traffic on private networks and off the public internet.
62. **Data Access Control: IAM Policies, Lake Formation and Access Monitoring** (3.2.1)
   Secure data access patterns, granular access with AWS Lake Formation and CloudWatch monitoring of data access.
63. **Detecting PII: Amazon Comprehend vs Amazon Macie (TO)** (3.2.2)
   PII in text passing through an application against sensitive data at rest in Amazon S3.
64. **Bedrock Data Privacy and Retention: Native Protections and S3 Lifecycle** (3.2.2)
   Amazon Bedrock native data privacy features, guardrail output filtering and S3 Lifecycle retention policies.
65. **Masking and Anonymization Without Losing Utility** (3.2.3)
   Data masking, Comprehend PII detection and anonymization strategies that keep the FM useful.

### Module 3.3: Implement AI governance and compliance mechanisms

66. **Compliance Frameworks: Model Cards, Lineage and Decision Logs** (3.3.1)
   Programmatic model cards in SageMaker AI, AWS Glue lineage tracking, metadata tagging and CloudWatch decision logs.
67. **Data Source Tracking: Glue Data Catalog, Attribution and CloudTrail** (3.3.2)
   Registering data sources, attributing sources in generated content and audit logging.
68. **Organizational Governance: Policies, Regulation and Responsible AI** (3.3.3)
   Governance frameworks that keep FM implementations aligned with organizational policy and regulatory requirements.
69. **Continuous Governance Monitoring: Misuse, Drift, Redaction and Remediation** (3.3.4)
   Automated detection of misuse, drift and policy violations, bias drift monitoring, alerting, token-level redaction and response logging.

### Module 3.4: Implement responsible AI principles

70. **Transparent AI: Reasoning Displays, Source Evidence and Agent Traces** (3.4.1)
   User-facing explanations, confidence metrics, source attribution and Amazon Bedrock agent tracing.
71. **Fairness Evaluations: Metrics, A/B Tests and LLM-as-a-Judge** (3.4.2)
   Fairness metrics in CloudWatch, systematic A/B testing of prompts and automated model evaluations with a judge model.
72. **Policy-Compliant Systems: Guardrails, Model Cards and Automated Checks** (3.4.3)
   Guardrails built from policy requirements, model cards documenting FM limitations and Lambda compliance checks.

## Unit 4: Operational Efficiency and Optimization for GenAI Applications (12%)

Eyebrow: `Unit 4 · Optimization`

### Module 4.1: Implement cost optimization and resource efficiency strategies

73. **Token Efficiency: Estimation, Context Pruning, Response Limits** (4.1.1)
   Token tracking, context window optimization, prompt compression and response size controls.
74. **Cost-Effective Model Selection: Tiering by Query Complexity** (4.1.2)
   Cost-capability trade-off evaluation, tiered FM usage and price-to-performance measurement.
75. **Throughput and Capacity: Batching, Provisioned Throughput, Auto Scaling** (4.1.3, 4.2.3, 4.2.5)
   Capacity planning for token processing, batch inference, concurrent invocation management and scaling tuned to GenAI traffic.
76. **Caching: Prompt Caching vs Semantic Caching vs Edge Caching (TO)** (4.1.4)
   Avoiding unnecessary FM invocations: prompt caching, semantic caching, deterministic request hashing and edge caching.

### Module 4.2: Optimize application performance

77. **Latency vs Cost: Streaming, Parallel Requests, Latency-Optimized Models (TO)** (4.2.1)
   Pre-computation, latency-optimized Amazon Bedrock models, parallel requests, response streaming and benchmarking.
78. **Retrieval Performance: Index Optimization, Query Preprocessing, Custom Scoring** (4.2.2)
   Faster and more relevant retrieval through index tuning and hybrid search with custom scoring.
79. **Inference Parameters: Temperature, Top-k and Top-p** (4.2.4)
   Model-specific parameter configuration and A/B testing to confirm an improvement.
80. **Profiling GenAI Workflows: Where the Latency Goes** (4.2.6)
   API call profiling, vector query optimization, LLM-specific latency reduction and efficient service communication.

### Module 4.3: Implement monitoring systems for GenAI applications

81. **Observability for FM Applications: Metrics, Traces and Dashboards** (4.3.1, 4.3.3)
   Operational metrics, FM interaction tracing, business impact dashboards, compliance monitoring and audit logging.
82. **GenAI Monitoring: Token Usage, Invocation Logs and Anomaly Detection** (4.3.2)
   CloudWatch tracking of tokens and response quality, Amazon Bedrock Model Invocation Logs, token burst and cost anomaly detection.
83. **Tool and Agent Observability** (4.3.4)
   Call pattern tracking, tool calling observability, multi-agent coordination tracking and usage baselines.
84. **Operating a Vector Store: Monitoring, Index Optimization, Data Quality** (4.3.5)
   Performance monitoring for vector databases, automated index optimization routines and data quality validation.
85. **GenAI Failure Modes: Golden Datasets, Output Diffing, Reasoning Path Tracing** (4.3.6)
   Troubleshooting frameworks for failures traditional ML systems do not have, such as hallucination and logical errors.

## Unit 5: Testing, Validation, and Troubleshooting (11%)

Eyebrow: `Unit 5 · Testing & Troubleshooting`

### Module 5.1: Implement evaluation systems for GenAI

86. **Evaluation Metrics: Relevance, Factual Accuracy, Consistency, Fluency** (5.1.1)
   Assessing FM output quality beyond traditional ML evaluation.
87. **Model Evaluations in Amazon Bedrock: A/B Tests, Canaries and Comparison Reports** (5.1.2, 5.1.8)
   Systematic and multi-model evaluation, cost-performance analysis, and reporting results to stakeholders.
88. **User-Centered Evaluation: Feedback, Ratings and Annotation** (5.1.3)
   Feedback interfaces, rating systems and annotation workflows that keep improving responses.
89. **Quality Gates and Deployment Validation** (5.1.4, 5.1.9)
   Continuous evaluation, regression testing, automated quality gates, synthetic user workflows and checks for hallucination rate and semantic drift.
90. **RAG Evaluation and LLM-as-a-Judge** (5.1.5)
   Evaluating a RAG system from several perspectives with automated judging and human feedback.
91. **Retrieval Quality Testing: Relevance, Context Match, Latency** (5.1.6)
   Relevance scoring, context matching verification and retrieval latency measurement.
92. **Agent Evaluation: Task Completion, Tool Use and Reasoning Quality** (5.1.7)
   Task completion rates, tool usage effectiveness, Amazon Bedrock agent evaluations and multi-step reasoning quality.

### Module 5.2: Troubleshoot GenAI applications

93. **Context Window Overflow and Truncation** (5.2.1)
   Diagnosing overflow, dynamic chunking, prompt design fixes and truncation error analysis.
94. **FM API Integration Errors: Logging, Request Validation, Response Analysis** (5.2.2)
   Finding and fixing API integration problems specific to GenAI services.
95. **Troubleshooting Prompts: Testing, Version Comparison, Format Drift** (5.2.3, 5.2.5)
   Prompt testing frameworks, version comparison, CloudWatch Logs and X-Ray prompt observability, schema validation for format inconsistencies.
96. **Troubleshooting Retrieval: Embeddings, Drift, Chunking, Search Performance** (5.2.4)
   Response relevance analysis, embedding quality diagnostics, drift monitoring, vectorization and chunking remediation.

---

## Coverage matrix

Every official skill and the chapter or chapters that teach it.

| Skill | Chapters |
|---|---|
| 1.1.1 | 1 |
| 1.1.2 | 2 |
| 1.1.3 | 3 |
| 1.2.1 | 4 |
| 1.2.2 | 5 |
| 1.2.3 | 6 |
| 1.2.4 | 7, 8 |
| 1.3.1 | 9 |
| 1.3.2 | 10 |
| 1.3.3 | 11 |
| 1.3.4 | 12 |
| 1.4.1 | 13 |
| 1.4.2 | 14 |
| 1.4.3 | 15 |
| 1.4.4 | 16 |
| 1.4.5 | 17 |
| 1.5.1 | 18 |
| 1.5.2 | 19 |
| 1.5.3 | 13 |
| 1.5.4 | 20 |
| 1.5.5 | 21 |
| 1.5.6 | 22 |
| 1.6.1 | 23 |
| 1.6.2 | 24 |
| 1.6.3 | 25 |
| 1.6.4 | 26 |
| 1.6.5 | 27 |
| 1.6.6 | 28 |
| 2.1.1 | 29 |
| 2.1.2 | 30 |
| 2.1.3 | 31 |
| 2.1.4 | 32 |
| 2.1.5 | 33 |
| 2.1.6 | 34 |
| 2.1.7 | 35 |
| 2.2.1 | 36 |
| 2.2.2 | 37 |
| 2.2.3 | 38 |
| 2.3.1 | 39 |
| 2.3.2 | 40 |
| 2.3.3 | 41 |
| 2.3.4 | 42 |
| 2.3.5 | 43, 44 |
| 2.4.1 | 45 |
| 2.4.2 | 46 |
| 2.4.3 | 47 |
| 2.4.4 | 48 |
| 2.5.1 | 46, 47 |
| 2.5.2 | 49 |
| 2.5.3 | 50 |
| 2.5.4 | 51 |
| 2.5.5 | 52 |
| 2.5.6 | 53 |
| 3.1.1 | 54, 55 |
| 3.1.2 | 54, 56 |
| 3.1.3 | 57, 58 |
| 3.1.4 | 59 |
| 3.1.5 | 60 |
| 3.2.1 | 61, 62 |
| 3.2.2 | 63, 64 |
| 3.2.3 | 65 |
| 3.3.1 | 66 |
| 3.3.2 | 67 |
| 3.3.3 | 68 |
| 3.3.4 | 69 |
| 3.4.1 | 70 |
| 3.4.2 | 71 |
| 3.4.3 | 72 |
| 4.1.1 | 73 |
| 4.1.2 | 74 |
| 4.1.3 | 75 |
| 4.1.4 | 76 |
| 4.2.1 | 77 |
| 4.2.2 | 78 |
| 4.2.3 | 75 |
| 4.2.4 | 79 |
| 4.2.5 | 75 |
| 4.2.6 | 80 |
| 4.3.1 | 81 |
| 4.3.2 | 82 |
| 4.3.3 | 81 |
| 4.3.4 | 83 |
| 4.3.5 | 84 |
| 4.3.6 | 85 |
| 5.1.1 | 86 |
| 5.1.2 | 87 |
| 5.1.3 | 88 |
| 5.1.4 | 89 |
| 5.1.5 | 90 |
| 5.1.6 | 91 |
| 5.1.7 | 92 |
| 5.1.8 | 87 |
| 5.1.9 | 89 |
| 5.2.1 | 93 |
| 5.2.2 | 94 |
| 5.2.3 | 95 |
| 5.2.4 | 96 |
| 5.2.5 | 95 |

## Practice exams (planned)

Prefix `aip-practice-exam-NN.html`. 01 to 05 are the unit exams, one question per chapter (28, 25, 19, 13 and 11 questions); 06 to 08 are three sealed full mocks of 65 questions sampled at the official 31/26/20/12/11 weights (20/17/13/8/7 per domain), with multiple-response items and their own scenarios, never the case-study company. The mocks are a sealed pool: never reuse their questions in the unit exams and never draw them into drills.
