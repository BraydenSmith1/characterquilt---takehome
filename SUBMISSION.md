# Submission

- Transcript (file or link): find at raw transcript at: transcript/implementation-session-30e791ce.jsonl

- `make demo` output:
PYTHONPATH=src python3 demo.py
{
  "source_row_ids": [
    "row-101",
    "row-102",
    "row-103",
    "row-104",
    "row-105",
    "row-106"
  ],
  "company_ids": [
    "company-acme",
    "company-beacon",
    "company-cedar",
    "company-delta",
    "company-evergreen"
  ],
  "deliverables": [
    {
      "source_row_id": "row-101",
      "company_id": "company-acme",
      "company_name": "Acme Logistics",
      "asset_type": "landing_page",
      "brand_kit_id": "brand-kit-northstar",
      "template_id": "template-abm-campaign"
    },
    {
      "source_row_id": "row-101",
      "company_id": "company-acme",
      "company_name": "Acme Logistics",
      "asset_type": "linkedin_ad_1",
      "brand_kit_id": "brand-kit-northstar",
      "template_id": "template-abm-campaign"
    },
    {
      "source_row_id": "row-101",
      "company_id": "company-acme",
      "company_name": "Acme Logistics",
      "asset_type": "linkedin_ad_2",
      "brand_kit_id": "brand-kit-northstar",
      "template_id": "template-abm-campaign"
    },
    {
      "source_row_id": "row-101",
      "company_id": "company-acme",
      "company_name": "Acme Logistics",
      "asset_type": "linkedin_ad_3",
      "brand_kit_id": "brand-kit-northstar",
      "template_id": "template-abm-campaign"
    },
    {
      "source_row_id": "row-102",
      "company_id": "company-beacon",
      "company_name": "Beacon Health",
      "asset_type": "landing_page",
      "brand_kit_id": "brand-kit-northstar",
      "template_id": "template-abm-campaign"
    },
    {
      "source_row_id": "row-102",
      "company_id": "company-beacon",
      "company_name": "Beacon Health",
      "asset_type": "linkedin_ad_1",
      "brand_kit_id": "brand-kit-northstar",
      "template_id": "template-abm-campaign"
    },
    {
      "source_row_id": "row-102",
      "company_id": "company-beacon",
      "company_name": "Beacon Health",
      "asset_type": "linkedin_ad_2",
      "brand_kit_id": "brand-kit-northstar",
      "template_id": "template-abm-campaign"
    },
    {
      "source_row_id": "row-102",
      "company_id": "company-beacon",
      "company_name": "Beacon Health",
      "asset_type": "linkedin_ad_3",
      "brand_kit_id": "brand-kit-northstar",
      "template_id": "template-abm-campaign"
    },
    {
      "source_row_id": "row-103",
      "company_id": "company-cedar",
      "company_name": "Cedar Capital",
      "asset_type": "landing_page",
      "brand_kit_id": "brand-kit-northstar",
      "template_id": "template-abm-campaign"
    },
    {
      "source_row_id": "row-103",
      "company_id": "company-cedar",
      "company_name": "Cedar Capital",
      "asset_type": "linkedin_ad_1",
      "brand_kit_id": "brand-kit-northstar",
      "template_id": "template-abm-campaign"
    },
    {
      "source_row_id": "row-103",
      "company_id": "company-cedar",
      "company_name": "Cedar Capital",
      "asset_type": "linkedin_ad_2",
      "brand_kit_id": "brand-kit-northstar",
      "template_id": "template-abm-campaign"
    },
    {
      "source_row_id": "row-103",
      "company_id": "company-cedar",
      "company_name": "Cedar Capital",
      "asset_type": "linkedin_ad_3",
      "brand_kit_id": "brand-kit-northstar",
      "template_id": "template-abm-campaign"
    },
    {
      "source_row_id": "row-104",
      "company_id": "company-delta",
      "company_name": "Delta Works",
      "asset_type": "landing_page",
      "brand_kit_id": "brand-kit-northstar",
      "template_id": "template-abm-campaign"
    },
    {
      "source_row_id": "row-104",
      "company_id": "company-delta",
      "company_name": "Delta Works",
      "asset_type": "linkedin_ad_1",
      "brand_kit_id": "brand-kit-northstar",
      "template_id": "template-abm-campaign"
    },
    {
      "source_row_id": "row-104",
      "company_id": "company-delta",
      "company_name": "Delta Works",
      "asset_type": "linkedin_ad_2",
      "brand_kit_id": "brand-kit-northstar",
      "template_id": "template-abm-campaign"
    },
    {
      "source_row_id": "row-104",
      "company_id": "company-delta",
      "company_name": "Delta Works",
      "asset_type": "linkedin_ad_3",
      "brand_kit_id": "brand-kit-northstar",
      "template_id": "template-abm-campaign"
    },
    {
      "source_row_id": "row-105",
      "company_id": "company-evergreen",
      "company_name": "Evergreen Fitness",
      "asset_type": "landing_page",
      "brand_kit_id": "brand-kit-northstar",
      "template_id": "template-abm-campaign"
    },
    {
      "source_row_id": "row-105",
      "company_id": "company-evergreen",
      "company_name": "Evergreen Fitness",
      "asset_type": "linkedin_ad_1",
      "brand_kit_id": "brand-kit-northstar",
      "template_id": "template-abm-campaign"
    },
    {
      "source_row_id": "row-105",
      "company_id": "company-evergreen",
      "company_name": "Evergreen Fitness",
      "asset_type": "linkedin_ad_2",
      "brand_kit_id": "brand-kit-northstar",
      "template_id": "template-abm-campaign"
    },
    {
      "source_row_id": "row-105",
      "company_id": "company-evergreen",
      "company_name": "Evergreen Fitness",
      "asset_type": "linkedin_ad_3",
      "brand_kit_id": "brand-kit-northstar",
      "template_id": "template-abm-campaign"
    }
  ],
  "complete": true
}
EVAL PASS: every company has the requested asset types

- `make test` output:
PYTHONPATH=src python3 -m unittest discover -s tests -v
test_supplied_evaluator_accepts_the_published_plan (test_visible.SuppliedEvaluatorSmokeTest.test_supplied_evaluator_accepts_the_published_plan) ... ok

----------------------------------------------------------------------
Ran 1 test in 0.001s

OK

- Anything a reviewer should know before opening the repository: I spent at least an hour formulating my plan / roadmap. I butted right up to 120 minutes. 
