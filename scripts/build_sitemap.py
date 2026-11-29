#!/usr/bin/env python3
"""Regenerate sitemap.xml from what is actually on disk.

Run from the repo root: python3 scripts/build_sitemap.py [--check]

The sitemap had drifted: whole courses were missing because entries were
added by hand as pages shipped. Deriving it from disk keeps it honest.

What gets included, and the two rules that are easy to get wrong:

1. Paywalled pages stay OUT. The edge gate in netlify/edge-functions/gate.ts
   frees each paid course's Unit 1 and gates the rest, so a gated lesson would
   answer a crawler with the paywall, not the lesson. Only the free stems of a
   paid course belong here. FREE_STEMS below mirrors that gate: if the gate's
   free set changes, change it here too.
2. Only known content folders are walked, so /unlock (noindex), the Google
   site-verification file, and the authoring templates under .claude/ are
   excluded by construction. A new content folder has to be added to this
   script before its pages ship.

URL forms follow what each page already declares: blog posts, readiness
quizzes and practice hubs are served at clean extensionless URLs (matching
their canonical tags), lessons and exams keep .html, and a course home is its
bare folder.
"""

import argparse
import os
import re
import subprocess
import sys

BASE = "https://certify.courses"

# Courses the edge gate charges for, with the stems it leaves free.
# Mirrors COURSES[].free in netlify/edge-functions/gate.ts.
FREE_STEMS = {
    "databricks-data-engineer-associate": {
        "lesson-01-lakehouse",
        "lesson-02-delta-lake",
        "lesson-03-unity-catalog",
        "lesson-04-compute-cost",
        "practice-exam-01",
    },
    "databricks-data-engineer-professional": {
        "lesson-01-dabs-project-structure",
        "lesson-02-libraries-and-dependencies",
        "lesson-03-python-and-pandas-udfs",
        "lesson-04-production-pipelines",
        "lesson-05-automating-jobs",
        "lesson-06-streaming-tables-vs-materialized-views",
        "lesson-07-cdc-apply-changes",
        "lesson-08-structured-streaming-vs-lakeflow",
        "lesson-09-control-flow-task-config",
        "lesson-10-testing-pipelines",
        "pro-practice-exam-01",
    },
    "databricks-machine-learning-associate": {
        "lesson-01-databricks-ml-workspace",
        "lesson-02-databricks-runtime-ml",
        "lesson-03-automl",
        "lesson-04-reading-automl-output",
        "lesson-05-unity-catalog-for-ml",
        "lesson-06-feature-engineering-unity-catalog",
        "lesson-07-online-vs-offline-feature-tables",
        "lesson-08-mlflow-tracking",
        "lesson-09-mlflow-models",
        "lesson-10-mlflow-model-registry-unity-catalog",
        "lesson-11-best-run-mlflow-client-api",
        "lesson-31-mlops-strategy",
        "lesson-32-promoting-code-vs-models",
        "ml-practice-exam-01",
    },
    "databricks-generative-ai-engineer-associate": {
        "lesson-01-databricks-genai-stack",
        "lesson-02-business-goal-to-pipeline-spec",
        "lesson-03-choosing-the-model-task",
        "lesson-04-prompts-specific-format",
        "lesson-05-chain-components",
        "lesson-06-tools-for-multi-stage-reasoning",
        "lesson-07-agent-bricks",
        "lesson-08-sourcing-documents",
        "lesson-09-extracting-content",
        "lesson-10-filtering-extraneous-content",
        "lesson-11-chunking-strategy",
        "lesson-12-advanced-chunking-retrieval",
        "lesson-13-chunks-to-delta-tables",
        "lesson-14-measuring-retrieval",
        "lesson-15-re-ranking",
        "genai-practice-exam-01",
    },
    "databricks-data-analyst-associate": {
        "lesson-01-data-intelligence-platform",
        "lesson-02-catalog-explorer-objects",
        "lesson-03-managed-vs-external-tables",
        "lesson-04-certified-tables-lineage-access",
        "lesson-05-databricks-marketplace",
        "lesson-06-certified-datasets",
        "lesson-07-tags-and-lineage",
        "lesson-08-cleaning-data-in-sql",
        "lesson-09-five-ways-in",
        "lesson-10-upload-a-file",
        "da-practice-exam-01",
    },
    "databricks-apache-spark-developer-associate": {
        "lesson-01-why-spark",
        "lesson-02-cluster-anatomy",
        "lesson-03-dataframes-datasets-sparksession",
        "lesson-04-caching-and-storage-levels",
        "lesson-05-executor-memory-and-gc",
        "lesson-06-execution-hierarchy",
        "lesson-07-partitions-and-shuffles",
        "lesson-08-transformations-actions-lazy-evaluation",
        "lesson-09-spark-modules",
        "spark-practice-exam-01",
    },
    "aws-data-engineer-associate": {
        "lesson-01-streaming-vs-batch-ingestion",
        "lesson-02-kinesis-data-streams",
        "lesson-03-kinesis-data-streams-vs-msk",
        "lesson-04-amazon-data-firehose",
        "lesson-05-managed-service-apache-flink",
        "lesson-06-batch-ingestion-sources",
        "lesson-07-aws-glue-for-etl",
        "lesson-08-aws-glue-vs-emr",
        "lesson-09-transforming-data-in-redshift",
        "lesson-10-step-functions-vs-mwaa",
        "lesson-11-event-driven-eventbridge",
        "lesson-12-iac-and-cicd",
        "lesson-13-lambda-for-data-processing",
        "lesson-37-llms-in-data-processing-bedrock",
        "aws-practice-exam-01",
    },
    "aws-machine-learning-engineer-associate-mla-c02": {
        "lesson-01-data-formats",
        "lesson-02-storage-decisions",
        "lesson-03-streaming-ingestion-transformation",
        "lesson-04-merging-sources-troubleshooting",
        "lesson-05-vector-databases",
        "lesson-06-ingesting-multimodal-data",
        "lesson-07-sagemaker-feature-store",
        "lesson-08-feature-engineering",
        "lesson-09-encoding-features",
        "lesson-10-transformation-tools",
        "lesson-11-embedding-models",
        "lesson-12-text-pre-processing",
        "lesson-13-preparing-documents-for-rag",
        "lesson-14-masking-redaction-anonymization",
        "lesson-15-preparing-data-for-fm-customization",
        "lesson-16-cleaning-data",
        "lesson-17-data-quality-validation",
        "lesson-18-labeling-annotation",
        "lesson-19-bias-metrics-class-imbalance",
        "lesson-20-validating-ai-training-data",
        "mla-c02-practice-exam-01",
    },
    "aws-cloud-practitioner": {
        "lesson-01-aws-cloud-value-proposition",
        "lesson-02-global-infrastructure-benefits",
        "lesson-03-high-availability-elasticity-agility",
        "lesson-04-well-architected-pillars",
        "lesson-05-telling-pillars-apart",
        "lesson-06-cloud-adoption-framework",
        "lesson-07-migration-strategies-7rs",
        "lesson-08-migration-tools",
        "lesson-09-fixed-vs-variable-costs",
        "lesson-10-byol-vs-license-included",
        "lesson-11-rightsizing",
        "lesson-12-automation-economies-of-scale",
        "clf-practice-exam-01",
    },
    "aws-ai-practitioner": {
        "lesson-01-ai-ml-genai-agentic-ai",
        "lesson-02-models-training-inference",
        "lesson-03-inference-types",
        "lesson-04-data-types",
        "lesson-05-learning-types",
        "lesson-06-when-ai-adds-value",
        "lesson-07-regression-classification-clustering",
        "lesson-08-real-world-ai-applications",
        "lesson-09-aws-managed-ai-services",
        "lesson-10-traditional-ml-vs-foundation-models",
        "lesson-11-ml-pipeline-aws-services",
        "lesson-12-model-sources-and-hosting",
        "lesson-13-mlops-fundamentals",
        "lesson-14-model-and-business-metrics",
        "aif-practice-exam-01",
    },
    "aws-solutions-architect-associate": {
        "lesson-01-global-infrastructure",
        "lesson-02-root-and-iam-users",
        "lesson-03-authorization-model",
        "lesson-04-roles-sts-cross-account",
        "lesson-05-multi-account-strategy",
        "lesson-06-resource-vs-identity-policies",
        "lesson-07-directory-federation",
        "lesson-08-network-segmentation",
        "lesson-09-routing-and-egress",
        "lesson-10-security-groups-vs-nacls",
        "lesson-11-vpc-endpoints",
        "lesson-12-perimeter-protection",
        "lesson-13-secrets-manager-vs-parameter-store",
        "lesson-14-amazon-cognito",
        "lesson-15-threat-detection",
        "lesson-16-secure-external-connections",
        "lesson-17-compliance-requirements",
        "lesson-18-kms-encryption-at-rest",
        "lesson-19-encryption-in-transit",
        "lesson-20-kms-key-policies",
        "lesson-21-backups-and-replication",
        "lesson-22-s3-data-protection-policies",
        "lesson-23-key-rotation-cert-renewal",
        "saa-practice-exam-01",
    },
}

# Free courses: every page ships. Empty since every live course gained an
# unlock; a new course that launches open goes here until it is gated.
OPEN_COURSES = [
    "databricks-context-engineer-associate",
    "databricks-machine-learning-professional",
    "aws-generative-ai-developer-professional",
]

COURSES = OPEN_COURSES + list(FREE_STEMS)

# Files inside a walked folder that are not pages.
EXCLUDE_FILES = {"blog/POST_TEMPLATE.html"}

PRIORITY = {"root": "1.0", "index": "0.9", "blog": "0.9", "quiz": "0.8", "page": "0.6"}


def require_full_history():
    """Fail loudly on a shallow clone rather than emitting wrong lastmod dates.

    git_date() reads each page's date from `git log -1` on that file. In a
    shallow clone (CI checkouts default to depth 1) almost every file has no
    commit in range, so every date silently collapses onto the fallback and
    --check fails on dates alone. Catch that here so the message names the
    real cause.
    """
    out = subprocess.run(
        ["git", "rev-parse", "--is-shallow-repository"],
        capture_output=True, text=True, check=False,
    ).stdout.strip()
    if out == "true":
        sys.exit(
            "refusing to run against a shallow clone: per-file lastmod dates\n"
            "would all collapse onto the head commit. Fetch full history\n"
            "(actions/checkout with fetch-depth: 0, or `git fetch --unshallow`)."
        )


def git_date(path):
    """Last commit date for a file, or None if git does not know it yet."""
    out = subprocess.run(
        ["git", "log", "-1", "--format=%cs", "--", path],
        capture_output=True, text=True, check=False,
    ).stdout.strip()
    return out or None


def collect():
    """Yield (loc, path, kind) for every page that belongs in the sitemap."""
    yield f"{BASE}/", "index.html", "root"

    # /app.html is a standalone root-level page (app-store landing / QR target),
    # not inside a walked content folder, so it is listed explicitly. Its sibling
    # /get.html is a noindex redirect stub and is deliberately kept out.
    yield f"{BASE}/app.html", "app.html", "page"

    # Root-level trust pages, served extensionless (mirrors CLEAN_ROOT in
    # scripts/check_seo.py).
    for name in ("about", "how-lessons-are-made", "pricing"):
        if os.path.exists(f"{name}.html"):
            yield f"{BASE}/{name}", f"{name}.html", "page"

    yield f"{BASE}/blog/", "blog/index.html", "index"
    for name in sorted(os.listdir("blog")):
        if not name.endswith(".html") or name == "index.html":
            continue
        if f"blog/{name}" in EXCLUDE_FILES:
            continue
        yield f"{BASE}/blog/{name[:-5]}", f"blog/{name}", "blog"

    for course in COURSES:
        yield f"{BASE}/{course}/", f"{course}/index.html", "index"
        free = FREE_STEMS.get(course)
        for name in sorted(os.listdir(course)):
            if not name.endswith(".html") or name == "index.html":
                continue
            stem = name[:-5]
            if free is not None and stem not in free:
                continue  # behind the paywall
            yield f"{BASE}/{course}/{name}", f"{course}/{name}", "page"

    for name in sorted(os.listdir("ready")):
        if name.endswith(".html"):
            yield f"{BASE}/ready/{name[:-5]}", f"ready/{name}", "quiz"

    # Practice hubs (one per cert, see .claude/practice-hub-spec.md). Free
    # course-level pages served extensionless, like the readiness quizzes.
    if os.path.isdir("practice"):
        if os.path.exists("practice/index.html"):
            yield f"{BASE}/practice/", "practice/index.html", "index"
        for name in sorted(os.listdir("practice")):
            if name.endswith(".html") and name != "index.html":
                yield f"{BASE}/practice/{name[:-5]}", f"practice/{name}", "quiz"

    for name in sorted(os.listdir("legal")):
        if name.endswith(".html"):
            yield f"{BASE}/legal/{name}", f"legal/{name}", "page"

    if os.path.isdir("press"):
        for name in sorted(os.listdir("press")):
            if name.endswith(".html"):
                yield f"{BASE}/press/{name}", f"press/{name}", "page"


def build():
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    seen, count = set(), 0
    for loc, path, kind in collect():
        if loc in seen:
            sys.exit(f"duplicate URL: {loc}")
        seen.add(loc)
        if not os.path.exists(path):
            sys.exit(f"missing file for {loc}: {path}")
        lastmod = git_date(path) or "2026-08-07"
        lines += ["  <url>", f"    <loc>{loc}</loc>",
                  f"    <lastmod>{lastmod}</lastmod>",
                  f"    <priority>{PRIORITY[kind]}</priority>", "  </url>"]
        count += 1
    lines.append("</urlset>")
    return "\n".join(lines) + "\n", count


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true",
                    help="exit non-zero if sitemap.xml is out of date")
    args = ap.parse_args()

    require_full_history()
    xml, count = build()
    current = open("sitemap.xml").read() if os.path.exists("sitemap.xml") else ""
    if args.check:
        if xml != current:
            print("sitemap.xml is out of date; run python3 scripts/build_sitemap.py")
            return 1
        print(f"sitemap.xml up to date ({count} URLs)")
        return 0

    open("sitemap.xml", "w").write(xml)
    before = len(re.findall(r"<loc>", current))
    print(f"wrote sitemap.xml: {count} URLs (was {before})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
