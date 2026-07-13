#!/usr/bin/env python3
"""
Common Ground Delivery Cooperative — seed script
Platform cooperative for local food delivery in Portland, OR.
7 chairs · 35 workers · 3 business members · 8 active tasks · 4 pending decisions
"""
import json, sys, urllib.request, urllib.error
from datetime import datetime, timezone

API = "http://localhost:4000"
WS  = "default"
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
HDR = {"x-user-id": "operator", "x-workspace-id": WS,
       "x-user-role": "admin", "Content-Type": "application/json"}

def req(method, path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    r = urllib.request.Request(f"{API}{path}", data=data, headers=HDR, method=method)
    try:
        with urllib.request.urlopen(r, timeout=20) as resp:
            return resp.status, json.loads(resp.read())
    except urllib.error.HTTPError as e:
        msg = e.read().decode(errors="replace")
        print(f"  ERR {e.code} {method} {path}: {msg[:250]}", file=sys.stderr)
        return e.code, None

def post(path, body): return req("POST", path, body)[1]
def put(path, body):  return req("PUT",  path, body)[1]
def get(path):        return req("GET",  path)[1]
def ok(label):        print(f"  ✓  {label}")

print("═══════════════════════════════════════════════════════")
print("  Common Ground Delivery Cooperative — seeding")
print("═══════════════════════════════════════════════════════\n")

# ── Settings ──────────────────────────────────────────────────────────────────
put("/api/v1/settings", {
    "org_name": "Common Ground Delivery Cooperative",
    "governance_mode": "collective",
})
ok("settings")

# ── Business Profile ──────────────────────────────────────────────────────────
post("/api/v1/artifacts/business_profile", {"payload": {
    "org_id": WS,
    "org_name": "Common Ground Delivery Cooperative",
    "governance_mode": "collective",
    "description": (
        "Worker-owned platform cooperative providing local food and goods delivery "
        "across Portland. Business members — restaurants, producers, and local shops — "
        "participate for platform access at 6–8% versus the 25–30% extracted by corporate "
        "delivery platforms. All participants, delivery workers and local businesses alike, "
        "are members with equal voting rights. No participant class can accumulate power "
        "that diminishes the whole."
    ),
    "industry": "Platform Cooperative / Local Delivery",
    "primary_domain": "ops",
    "operating_since": "2021",
    "location": {
        "primary": "Portland, OR",
        "regions": ["Inner SE", "NE Portland", "North Portland", "Lloyd District", "Hawthorne"],
    },
    "size": {"headcount": 183, "member_count": 183},
    "external_systems": ["Stripe", "OpenStreetMap", "Twilio", "QuickBooks"],
    "created_at": NOW,
    "schema_version": "1.0",
}})
ok("business_profile")

# ── Objective Config ──────────────────────────────────────────────────────────
post("/api/v1/artifacts/objective_config", {"payload": {
    "org_id": WS,
    "schema_version": "1.0",
    "primary_objectives": [
        {
            "id": "obj-platform-independence",
            "description": "Complete cooperative-owned dispatch infrastructure by Q1 2027 — eliminating dependency on third-party platforms",
            "type": "sustainability",
            "priority": 1,
            "success_criteria": [
                "v3.0 marketplace app live for consumers and delivery members",
                "All dispatch routed through cooperative infrastructure",
                "Zero revenue paid to third-party platform intermediaries",
            ],
            "target_date": "2027-03-31",
        },
        {
            "id": "obj-member-growth",
            "description": "Grow to 300 delivery worker members and 25 business members across 3 zones by end of 2026",
            "type": "growth",
            "priority": 2,
            "success_criteria": [
                "300 active delivery worker members",
                "25 participating business members across 3 zones",
                "Net member retention above 90%",
            ],
            "target_date": "2026-12-31",
        },
        {
            "id": "obj-earnings-floor",
            "description": "Establish and maintain $28/hour effective earnings floor for all delivery members",
            "type": "mission",
            "priority": 3,
            "success_criteria": [
                "Earnings floor approved by full member vote",
                "Income smoothing fund capitalized at $50,000",
                "Monthly earnings transparency reports published to all members",
            ],
            "target_date": "2026-09-30",
        },
    ],
    "kpis": [
        {"id": "kpi-mrr",        "name": "Monthly Platform Revenue",        "current_value": 43200,  "target_value": 85000,  "unit": "USD",          "reporting_cadence": "monthly"},
        {"id": "kpi-members",    "name": "Active Members",                   "current_value": 183,    "target_value": 325,    "unit": "members",      "reporting_cadence": "monthly"},
        {"id": "kpi-deliveries", "name": "Monthly Deliveries",              "current_value": 4840,   "target_value": 9000,   "unit": "deliveries",   "reporting_cadence": "monthly"},
        {"id": "kpi-rate",       "name": "Avg Worker Effective Rate",        "current_value": 24.60,  "target_value": 28.00,  "unit": "USD/hr",       "reporting_cadence": "weekly"},
        {"id": "kpi-biz-saves",  "name": "Business Member Savings vs Platforms", "current_value": 47200,  "target_value": 90000,  "unit": "USD/month", "reporting_cadence": "monthly"},
    ],
    "constraints": [
        "No single business member may exceed 25% of cooperative delivery volume",
        "No individual delivery worker may exceed 15% of available dispatch hours in any zone",
        "Platform fee changes require full member vote — cannot be set by board alone",
        "Income smoothing fund withdrawals above $2,500 require Finance Chair approval",
        "All technology vendors evaluated for data sovereignty and worker privacy before adoption",
    ],
}})
ok("objective_config")

# ── Cadence Protocol ──────────────────────────────────────────────────────────
post("/api/v1/artifacts/cadence_protocol", {"payload": {
    "org_id": WS,
    "schema_version": "1.0",
    "daily": {
        "enabled": True,
        "run_at": "07:00",
        "timezone": "America/Los_Angeles",
        "delivery": ["crew-bridge"],
        "output": "pulse",
    },
    "weekly": {
        "enabled": True,
        "run_at": "08:00",
        "timezone": "America/Los_Angeles",
        "delivery": ["crew-bridge"],
        "run_on": "monday",
        "output": "brief",
        "chairs_included": [],
    },
    "monthly": {"enabled": True, "run_on_day": 1, "output": "review", "delivery": []},
}})
ok("cadence_protocol")

# ── Autonomy Policy ───────────────────────────────────────────────────────────
post("/api/v1/artifacts/autonomy_policy", {"payload": {
    "org_id": WS,
    "schema_version": "1.0",
    "autonomy_mode": "advisor",
    "execution_mode": "sim",
    "approval_thresholds": {
        "financial_spend_auto_limit": 250,
        "outreach_auto_limit": 0,
        "content_publish_requires_approval": True,
        "external_write_requires_approval": True,
    },
    "disabled_capabilities": [],
    "hr_agent_enabled": False,
    "per_person_analytics_enabled": False,
    "slack_dm_enabled": False,
    "slack_channel_whitelist": [],
    "risk_escalation_threshold": 35,
    "blast_radius_escalation_threshold": "medium",
}})
ok("autonomy_policy")

# ── Collective Config ─────────────────────────────────────────────────────────
post("/api/v1/artifacts/collective_config", {"payload": {
    "org_id": WS,
    "schema_version": "1.0",
    "membership": {
        "member_roles": ["member", "steward", "coordinator"],
        "quorum_threshold": 0.60,
        "active_member_count": 183,
    },
    "voting": {
        "standard_vote_duration_hours": 120,
        "urgent_vote_duration_hours": 24,
        "vote_method": "simple_majority",
        "supermajority_threshold": 0.67,
        "decisions_requiring_vote": [
            "member_admission",
            "member_suspension",
            "fee_structure_changes",
            "technology_investments_over_25000",
            "zone_expansion",
            "bylaw_amendments",
            "surplus_distribution",
            "income_smoothing_fund_creation",
            "anti_concentration_threshold_changes",
            "business_rate_changes",
        ],
        "decisions_requiring_consensus": [
            "cooperative_dissolution",
            "fundamental_governance_changes",
        ],
    },
    "contribution_tracking": {
        "enabled": True,
        "tracked_actions": ["vote", "approval", "meeting_attendance", "task_completion"],
    },
    "amendment_protocol": {
        "proposal_requires": "any_member",
        "notice_period_hours": 168,
        "amendment_vote_method": "supermajority",
    },
}})
ok("collective_config")

# ── Agent Blueprint — 7 chairs, 35 workers ───────────────────────────────────
post("/api/v1/artifacts/agent_blueprint", {"payload": {
    "org_id": WS,
    "schema_version": "1.0",
    "chairs": [

        # 1 — Platform Operations
        {
            "chair_id": "chair-platform-ops",
            "name": "Platform Operations Chair",
            "domain": "ops",
            "description": "Runs the day-to-day delivery platform — dispatch, zone coverage, scheduling, and route optimization. Serves delivery members and business members equally; neither side gets preferential routing.",
            "labor_commons_refs": [],
            "scope": {
                "owns": ["dispatch_coordination", "zone_management", "scheduling", "route_optimization", "peak_demand_management", "delivery_slot_allocation"],
                "refuses": ["member_compensation_policy", "business_contract_terms", "technology_architecture"],
                "escalates_to": ["chair-technology", "chair-finance"],
            },
            "worker_agents": [
                {"agent_id": "agent-dispatch",         "name": "Dispatch Coordinator",       "labor_commons_ref": None, "task_scope": ["Real-time job assignment to available delivery members", "Balance load equitably across zones and workers", "Monitor active deliveries and intervene on delays", "Escalate delivery failures to quality review"]},
                {"agent_id": "agent-zone-mgr",         "name": "Zone Coverage Manager",      "labor_commons_ref": None, "task_scope": ["Monitor delivery coverage across all active zones", "Identify coverage gaps and recruit available members", "Coordinate with business members on zone-specific demand patterns", "Report zone health metrics weekly"]},
                {"agent_id": "agent-scheduler",        "name": "Scheduling Optimizer",       "labor_commons_ref": None, "task_scope": ["Maintain member availability calendar", "Optimize shift assignments against demand forecasts", "Resolve scheduling conflicts between members", "Coordinate with business members on delivery windows"]},
                {"agent_id": "agent-demand-analyst",   "name": "Peak Demand Analyst",        "labor_commons_ref": None, "task_scope": ["Forecast demand spikes by zone, time, and season", "Recommend surge staffing plans", "Model impact of new business members on platform load", "Provide demand data to Finance Chair for rate-setting"]},
                {"agent_id": "agent-route-specialist", "name": "Route Efficiency Specialist", "labor_commons_ref": None, "task_scope": ["Analyze route data for efficiency improvements", "Coordinate with Technology Chair on algorithm updates", "Track per-delivery cost and time metrics", "Report route performance to delivery members monthly"]},
            ],
            "approval_required_for": ["zone_boundary_changes", "dispatch_algorithm_updates", "surge_pricing_adjustments"],
        },

        # 2 — Delivery Member Services
        {
            "chair_id": "chair-member-services",
            "name": "Delivery Member Services Chair",
            "domain": "hr",
            "description": "Supports the full lifecycle of delivery worker members — from application through onboarding, certification, earnings support, and advocacy. No delivery member faces platform dynamics alone.",
            "labor_commons_refs": [],
            "scope": {
                "owns": ["member_onboarding", "certification_management", "earnings_support", "member_advocacy", "wellness_programs", "standards_enforcement"],
                "refuses": ["business_member_relations", "platform_technology", "financial_policy"],
                "escalates_to": ["chair-legal", "chair-finance"],
            },
            "worker_agents": [
                {"agent_id": "agent-member-onboarding", "name": "Member Onboarding Specialist",   "labor_commons_ref": None, "task_scope": ["Guide delivery applicants through membership process", "Coordinate background checks and document verification", "Run orientation sessions for new delivery members", "Track onboarding completion and flag bottlenecks"]},
                {"agent_id": "agent-cert-mgr",          "name": "Certification & Training Manager", "labor_commons_ref": None, "task_scope": ["Manage food handler and safety certification pipeline", "Coordinate with business members on required certifications", "Track certification expiry and renewal for all members", "Develop training modules as service scope expands"]},
                {"agent_id": "agent-earnings-advisor",  "name": "Earnings & Income Advisor",       "labor_commons_ref": None, "task_scope": ["Help members understand earnings breakdown and rate structure", "Advise on tax obligations for cooperative member-workers", "Flag members at risk of falling below earnings floor", "Coordinate with Finance Chair on income smoothing fund access"]},
                {"agent_id": "agent-appeals-advocate",  "name": "Appeals & Standards Advocate",    "labor_commons_ref": None, "task_scope": ["Represent members in disputes with business members or consumers", "Manage rating appeals and reinstatement processes", "Monitor member ratings for bias or unfair patterns", "Escalate systemic issues to Legal Chair"]},
                {"agent_id": "agent-wellness",          "name": "Wellness & Support Coordinator",  "labor_commons_ref": None, "task_scope": ["Monitor member wellbeing signals — burnout, overwork, gaps", "Connect members with cooperative benefit resources", "Coordinate peer support and community check-ins", "Report wellness trends to Member Services Chair"]},
            ],
            "approval_required_for": ["new_member_cohort_admission", "member_suspension", "certification_requirement_changes"],
        },

        # 3 — Business Member Relations
        {
            "chair_id": "chair-business-relations",
            "name": "Business Member Relations Chair",
            "domain": "sales",
            "description": "Cultivates and supports participating local business members — restaurants, producers, and shops. Business members are worker-members too; this chair ensures they get full value from the cooperative while meeting obligations to the delivery members they depend on.",
            "labor_commons_refs": [],
            "scope": {
                "owns": ["business_member_onboarding", "participation_tier_management", "account_management", "partnership_development", "service_level_coordination"],
                "refuses": ["platform_fee_rate_setting", "delivery_worker_relations", "technology_decisions"],
                "escalates_to": ["chair-finance", "chair-legal"],
            },
            "worker_agents": [
                {"agent_id": "agent-biz-onboarding",      "name": "Business Onboarding Specialist",   "labor_commons_ref": None, "task_scope": ["Guide new business applicants through membership and setup", "Configure delivery zones, hours, and service parameters", "Coordinate POS and ordering system integrations", "Ensure business members understand cooperative governance obligations"]},
                {"agent_id": "agent-account-mgr",         "name": "Account Manager",                  "labor_commons_ref": None, "task_scope": ["Maintain active relationships with all business members", "Monitor satisfaction and platform utilization", "Identify expansion opportunities within existing accounts", "Flag at-risk accounts to Business Relations Chair"]},
                {"agent_id": "agent-partnership-advisor", "name": "Partnership & Contract Advisor",   "labor_commons_ref": None, "task_scope": ["Draft and advise on business participation agreements", "Advise on participation tier selection and fee implications", "Coordinate with Legal Chair on contract compliance", "Track renewals and initiate renegotiation proactively"]},
                {"agent_id": "agent-biz-liaison",         "name": "Local Market Liaison",             "labor_commons_ref": None, "task_scope": ["Represent cooperative at local business associations and markets", "Identify prospective business members in underserved zones", "Communicate cooperative value proposition vs. corporate platforms", "Gather business member feedback for platform improvements"]},
                {"agent_id": "agent-participation-coord", "name": "Participation Tier Coordinator",   "labor_commons_ref": None, "task_scope": ["Manage participation tier assignments and transitions", "Monitor business volume against anti-concentration thresholds", "Coordinate trial-tier businesses toward full membership", "Report concentration metrics to Governance Chair monthly"]},
            ],
            "approval_required_for": ["new_business_member_admission", "participation_tier_rate_changes", "business_member_suspension"],
        },

        # 4 — Finance & Distribution
        {
            "chair_id": "chair-finance",
            "name": "Finance & Distribution Chair",
            "domain": "finance",
            "description": "Manages the cooperative's full financial picture — earnings for delivery members, fees from business members, benefits pool, income smoothing fund, and collective treasury. All financials are transparent to every member.",
            "labor_commons_refs": [],
            "scope": {
                "owns": ["earnings_distribution", "fee_collection", "benefits_administration", "income_smoothing_fund", "treasury_management", "financial_reporting"],
                "refuses": ["platform_fee_rate_setting_policy", "earnings_floor_policy", "member_admission"],
                "escalates_to": ["member_vote"],
            },
            "worker_agents": [
                {"agent_id": "agent-earnings-dist",   "name": "Earnings Distribution Coordinator", "labor_commons_ref": None, "task_scope": ["Calculate and distribute weekly earnings to delivery members", "Apply cooperative fee structure and reserve deductions", "Reconcile earnings against delivery records", "Flag discrepancies immediately to Finance Chair"]},
                {"agent_id": "agent-benefits-mgr",    "name": "Benefits Pool Manager",             "labor_commons_ref": None, "task_scope": ["Administer collective health and accident insurance pool", "Track member enrollment and premium status", "Coordinate claims and benefit utilization", "Report pool health to Finance Chair monthly"]},
                {"agent_id": "agent-fee-analyst",     "name": "Fee Structure Analyst",             "labor_commons_ref": None, "task_scope": ["Model cooperative fee economics across all member tiers", "Benchmark cooperative rates against corporate platform rates", "Prepare fee savings reports for business members", "Advise on sustainable rate adjustments for member vote"]},
                {"agent_id": "agent-income-smoothing","name": "Income Smoothing Specialist",       "labor_commons_ref": None, "task_scope": ["Manage income smoothing fund applications and disbursements", "Monitor member earnings patterns for smoothing eligibility", "Model fund capitalization and long-term sustainability", "Coordinate with Earnings Advisor on member guidance"]},
                {"agent_id": "agent-treasury-mgr",    "name": "Cooperative Treasury Manager",     "labor_commons_ref": None, "task_scope": ["Maintain cooperative general ledger and reserve accounts", "Prepare monthly financial reports accessible to all members", "Coordinate quarterly surplus distribution calculations", "Ensure reserve ratios meet collectively-set policy thresholds"]},
            ],
            "approval_required_for": ["surplus_distribution", "benefits_contract_changes", "reserve_fund_withdrawals_over_5000", "fee_structure_changes"],
        },

        # 5 — Legal, Compliance & Standards
        {
            "chair_id": "chair-legal",
            "name": "Legal, Compliance & Standards Chair",
            "domain": "legal",
            "description": "Protects all members — delivery workers and business members — from legal risk, platform overreach, and regulatory exposure. Enforces anti-concentration standards. Ensures the cooperative remains compliant as the gig economy legal landscape evolves.",
            "labor_commons_refs": [],
            "scope": {
                "owns": ["worker_classification_monitoring", "platform_contract_review", "anti_concentration_enforcement", "regulatory_compliance", "member_dispute_resolution", "cooperative_bylaws"],
                "refuses": ["financial_decisions", "technology_architecture", "member_services"],
                "escalates_to": ["member_vote"],
            },
            "worker_agents": [
                {"agent_id": "agent-classification",   "name": "Worker Classification Monitor",         "labor_commons_ref": None, "task_scope": ["Monitor federal and state gig worker classification developments", "Assess cooperative structure for classification risk", "Prepare member advisories on relevant legal changes", "Coordinate with Regulatory Specialist on compliance posture"]},
                {"agent_id": "agent-contract-reviewer","name": "Platform Contract Reviewer",            "labor_commons_ref": None, "task_scope": ["Review all business member participation agreements", "Audit third-party technology vendor contracts for data and rights clauses", "Flag non-standard terms for Legal Chair review", "Maintain contract repository and renewal calendar"]},
                {"agent_id": "agent-anticonc-officer", "name": "Anti-Concentration Compliance Officer", "labor_commons_ref": None, "task_scope": ["Monitor business and worker volume against concentration thresholds", "Flag threshold breaches to Governance Chair and member vote queue", "Audit platform algorithm outputs for concentration patterns", "Maintain compliance log accessible to all members"]},
                {"agent_id": "agent-regulatory",       "name": "Regulatory & Licensing Specialist",    "labor_commons_ref": None, "task_scope": ["Maintain all required business, food handling, and transport licenses", "Track regulatory changes affecting cooperative operations", "Coordinate compliance filings and renewals", "Advise on new zone expansion regulatory requirements"]},
                {"agent_id": "agent-dispute-resolver", "name": "Member Dispute Resolver",              "labor_commons_ref": None, "task_scope": ["Facilitate resolution of disputes between delivery and business members", "Manage consumer complaint escalations", "Apply cooperative dispute resolution bylaws consistently", "Report dispute patterns to chairs for policy review"]},
            ],
            "approval_required_for": ["bylaw_amendments", "legal_action_initiation", "anti_concentration_threshold_changes", "data_sharing_agreements"],
        },

        # 6 — Platform Technology
        {
            "chair_id": "chair-technology",
            "name": "Platform Technology Chair",
            "domain": "it",
            "description": "Builds and maintains the cooperative's platform infrastructure — the marketplace app, dispatch system, payment rails, and data architecture. All technology decisions prioritize member data sovereignty, worker privacy, and platform independence from corporate intermediaries.",
            "labor_commons_refs": [],
            "scope": {
                "owns": ["marketplace_app", "dispatch_system", "payment_infrastructure", "data_platform", "api_integrations", "cybersecurity", "member_privacy"],
                "refuses": ["member_policy", "fee_rate_setting", "business_contract_terms"],
                "escalates_to": ["member_vote"],
            },
            "worker_agents": [
                {"agent_id": "agent-app-engineer",    "name": "Marketplace App Engineer",       "labor_commons_ref": None, "task_scope": ["Develop and maintain the consumer-facing delivery app", "Build and ship delivery member mobile experience", "Coordinate with Dispatch team on real-time features", "Manage app store releases and hotfixes"]},
                {"agent_id": "agent-dispatch-algo",   "name": "Dispatch Algorithm Specialist",  "labor_commons_ref": None, "task_scope": ["Develop and tune cooperative dispatch matching algorithm", "Audit algorithm for bias against any member group", "Coordinate algorithm updates with Platform Operations Chair", "Document algorithm behavior for full member transparency"]},
                {"agent_id": "agent-payment-rails",   "name": "Payment Rails Coordinator",      "labor_commons_ref": None, "task_scope": ["Maintain Stripe integration and payment processing pipeline", "Coordinate same-day earnings disbursement to delivery members", "Monitor payment failure rates and resolve processing issues", "Evaluate cooperative-owned payment infrastructure as platform scales"]},
                {"agent_id": "agent-data-analyst",    "name": "Data & Analytics Lead",          "labor_commons_ref": None, "task_scope": ["Maintain cooperative data warehouse and analytics platform", "Produce member-accessible earnings and delivery dashboards", "Analyze platform patterns for operational improvements", "Ensure all member data handled per cooperative data policy"]},
                {"agent_id": "agent-api-integration", "name": "API Integration Specialist",     "labor_commons_ref": None, "task_scope": ["Integrate business member POS and ordering systems", "Maintain mapping and routing API connections", "Evaluate new technology partnerships for cooperative alignment", "Document all external API dependencies and exit strategies"]},
            ],
            "approval_required_for": ["technology_investments_over_10000", "new_third_party_integrations", "algorithm_changes_affecting_earnings", "data_policy_changes"],
        },

        # 7 — Governance & Community
        {
            "chair_id": "chair-governance",
            "name": "Governance & Community Chair",
            "domain": "growth",
            "description": "Runs the cooperative's democratic processes, member communications, and community relationships. Ensures every member — delivery worker and local business alike — has a genuine and equal voice. Leads external advocacy for platform cooperative policy at the city and state level.",
            "labor_commons_refs": [],
            "scope": {
                "owns": ["member_voting", "democratic_process", "member_communications", "community_advocacy", "network_expansion", "policy_engagement", "concentration_monitoring_oversight"],
                "refuses": ["operational_decisions", "financial_management", "technology_decisions"],
                "escalates_to": ["member_vote"],
            },
            "worker_agents": [
                {"agent_id": "agent-democracy-coord", "name": "Democratic Process Coordinator", "labor_commons_ref": None, "task_scope": ["Administer all member votes and proposal processes", "Ensure quorum compliance and certify results", "Maintain voting records and publish to all members", "Coordinate proxy and remote voting accessibility for all member types"]},
                {"agent_id": "agent-comms-lead",      "name": "Member Communications Lead",    "labor_commons_ref": None, "task_scope": ["Publish weekly member newsletter and platform updates", "Coordinate communications from all chairs to full membership", "Manage member Signal group and comms infrastructure", "Ensure communications accessible across language groups"]},
                {"agent_id": "agent-outreach",        "name": "Community Outreach Specialist", "labor_commons_ref": None, "task_scope": ["Build relationships with Portland neighborhood associations", "Represent cooperative at community events and markets", "Connect prospective delivery worker members with onboarding", "Gather community feedback on cooperative service quality"]},
                {"agent_id": "agent-policy-advisor",  "name": "Policy & Advocacy Advisor",    "labor_commons_ref": None, "task_scope": ["Monitor gig economy legislation and regulatory developments", "Coordinate cooperative's positions on relevant policy", "Represent cooperative in platform cooperative coalitions nationally", "Prepare member briefings on policy affecting cooperative operations"]},
                {"agent_id": "agent-expansion-coord", "name": "Network Expansion Coordinator", "labor_commons_ref": None, "task_scope": ["Research new delivery zones for cooperative expansion", "Coordinate with Business and Member Services on zone readiness", "Model expansion economics for member vote preparation", "Liaise with other platform cooperatives on shared infrastructure"]},
            ],
            "approval_required_for": ["zone_expansion", "external_coalition_membership", "cooperative_public_statements", "new_service_vertical_launch"],
        },
    ],
}})
ok("agent_blueprint  — 7 chairs · 35 workers")

# ── Treasury Income ───────────────────────────────────────────────────────────
for entry in [
    {"source": "Member Dues — June 2026 (180 delivery members)",          "amount": 8100,  "currency": "USD", "description": "Monthly membership dues at $45/member — delivery worker members",                                           "period": "2026-06"},
    {"source": "Platform Coordination Fees — June 2026",                  "amount": 23400, "currency": "USD", "description": "7.5% cooperative coordination fee on $312,000 delivery volume processed through platform",               "period": "2026-06"},
    {"source": "Hawthorne Restaurant Group — Participation Fee",          "amount": 6200,  "currency": "USD", "description": "Business member participation fee — 4 restaurant locations, standard tier (vs $18k/mo on DoorDash)",     "period": "2026-06"},
    {"source": "East Portland Producers Market — Participation Fee",      "amount": 3100,  "currency": "USD", "description": "Business member participation fee — farmers market collective, seasonal tier",                             "period": "2026-06"},
    {"source": "Division Street Food Collective — Trial Participation",   "amount": 2400,  "currency": "USD", "description": "Business member trial participation — 7 restaurant locations, trial tier (8% rate)",                     "period": "2026-06"},
]:
    post("/api/v1/treasury/income", entry)
ok("treasury income  — 5 entries · $43,200 total")

post("/api/v1/treasury/distributions", {
    "totalAmount": 18500,
    "currency": "USD",
    "period": "2026-Q2",
    "members": [
        {"member_id": "m001", "member_name": "Collective Member Pool (183 members)", "amount": 18500}
    ],
    "reserveRateBps": 1200,
    "notes": "Q2 2026 surplus distribution — approved by member vote 2026-06-02. Equal per-member distribution: ~$101/member. One-member-one-vote governance applies regardless of member type.",
})
ok("Q2 surplus distribution")

# ── Billing Customers (business members) ─────────────────────────────────────
for c in [
    {"email": "ops@hawthornerestaurantgroup.com",    "name": "Hawthorne Restaurant Group",     "company": "Hawthorne Restaurant Group",     "status": "active", "mrr": 6200, "currency": "USD"},
    {"email": "market@eastportlandproducers.coop",   "name": "East Portland Producers Market", "company": "East Portland Producers Market", "status": "active", "mrr": 3100, "currency": "USD"},
    {"email": "hello@divisionstreetfood.com",        "name": "Division Street Food Collective","company": "Division Street Food Collective", "status": "trial",  "mrr": 2400, "currency": "USD"},
]:
    post("/api/v1/billing/customers", c)
ok("billing customers  — 3 business members")

for e in [
    {"eventName": "subscription_started", "customerId": "cust-hrg",  "amount": 6200, "currency": "USD", "metadata": {"customer_name": "Hawthorne Restaurant Group",     "tier": "standard", "locations": 4,  "vs_doordash_monthly": 18600}},
    {"eventName": "invoice_paid",          "customerId": "cust-hrg",  "amount": 6200, "currency": "USD", "metadata": {"period": "2026-06", "customer_name": "Hawthorne Restaurant Group"}},
    {"eventName": "subscription_started", "customerId": "cust-eppm", "amount": 3100, "currency": "USD", "metadata": {"customer_name": "East Portland Producers Market",  "tier": "seasonal"}},
    {"eventName": "invoice_paid",          "customerId": "cust-eppm", "amount": 3100, "currency": "USD", "metadata": {"period": "2026-06"}},
    {"eventName": "subscription_started", "customerId": "cust-dsfc", "amount": 2400, "currency": "USD", "metadata": {"customer_name": "Division Street Food Collective", "tier": "trial",    "locations": 7}},
    {"eventName": "invoice_paid",          "customerId": "cust-dsfc", "amount": 2400, "currency": "USD", "metadata": {"period": "2026-06"}},
]:
    post("/api/v1/billing/events", e)
ok("billing events")

# ── Pending Decisions (4 member votes) ───────────────────────────────────────
for a in [
    {
        "action_id": "action-q2-member-intake",
        "action_type": "member_admission",
        "summary": "Admit 26 new delivery worker applicants from Q2 intake. All 26 completed background checks, orientation, and food handler certification. Membership committee recommends unanimous admission. Full member vote required per bylaws — delivery workers and business members vote equally.",
        "risk_score": 15,
        "blast_radius": "low",
        "required_approvers": ["member_vote"],
        "details": {"chair": "chair-member-services", "applicant_count": 26, "action_type": "member_admission"},
    },
    {
        "action_id": "action-tech-v3-roadmap",
        "action_type": "budget_approval",
        "summary": "Approve Platform Technology v3.0 roadmap: $67,000 over 18 months. Deliverables: cooperative-owned dispatch infrastructure, real-time earnings dashboard, embedded tax estimation, and consumer-facing marketplace app. Eliminates $8,400/month in third-party platform dependency fees. Net positive at month 8. Full member vote required per $25k technology threshold.",
        "risk_score": 50,
        "blast_radius": "medium",
        "required_approvers": ["member_vote"],
        "details": {"chair": "chair-technology", "amount": 67000, "timeline_months": 18, "monthly_savings": 8400, "payback_month": 8, "action_type": "budget_approval"},
    },
    {
        "action_id": "action-dsfc-rate-request",
        "action_type": "policy_change",
        "summary": "Division Street Food Collective (trial member, 7 locations) requesting reduced platform rate from 8% to 6% based on 90-day volume commitment of 400+ deliveries/month. Per anti-concentration policy, individual business rate changes set precedent affecting all business members and require full member vote. Finance Chair notes the volume would make 6% sustainable.",
        "risk_score": 40,
        "blast_radius": "medium",
        "required_approvers": ["member_vote"],
        "details": {"chair": "chair-business-relations", "business_member": "Division Street Food Collective", "current_rate_pct": 8, "requested_rate_pct": 6, "volume_commitment": 400, "action_type": "policy_change"},
    },
    {
        "action_id": "action-income-smoothing-fund",
        "action_type": "budget_approval",
        "summary": "Establish income smoothing fund with $15,000 seed capital from Q2 surplus. Provides short-term income support to delivery members during low-demand periods — weather, seasonal dips, platform gaps. Finance Chair proposes: up to $300/week per member, 4-week maximum per calendar year, replenished from quarterly surplus.",
        "risk_score": 20,
        "blast_radius": "low",
        "required_approvers": ["member_vote"],
        "details": {"chair": "chair-finance", "seed_amount": 15000, "max_weekly_per_member": 300, "max_weeks_per_year": 4, "action_type": "budget_approval"},
    },
]:
    post("/api/v1/approvals", a)
ok("approvals  — 4 pending member votes")

# ── Active Worker Tasks (8) ───────────────────────────────────────────────────
for t in [
    ("agent-dispatch",         "Coordinating 23 delivery members across Saturday Portland Farmers Market zone — managing 340 active delivery slots across 6 vendor clusters. Peak window 10am–3pm. Two zone gaps flagged for backup coverage."),
    ("agent-biz-onboarding",   "Completing onboarding for Division Street Food Collective — configuring delivery zones, participation tier, and Square POS integration for 7 restaurant locations. Target: live July 15. Member vote on rate pending."),
    ("agent-fee-analyst",      "Preparing Q3 fee reconciliation report: business members saved $47,200 versus equivalent DoorDash/Uber Eats rates this quarter. Draft ready for Governance Chair to publish to full membership."),
    ("agent-cert-mgr",         "Running cohort 4 food handler certification — 14 delivery members pending completion before August 1 Hawthorne Restaurant Group contract activation. Two members need rescheduling; flagging to Member Services Chair."),
    ("agent-app-engineer",     "Deploying v2.4 hotfix — resolves GPS drift affecting 8% of deliveries in Lloyd District zone. Coordinating rollout window with Dispatch team to minimize active delivery disruption. ETA: tonight 11pm."),
    ("agent-classification",   "Monitoring Oregon SB 1317 gig worker classification bill — preparing member advisory on cooperative structure implications and any operational adjustments required before September legislative session."),
    ("agent-anticonc-officer", "Q2 concentration audit: Hawthorne Restaurant Group at 22.4% of delivery volume (threshold: 25%). Flagging for monitoring — one new business member admission in SE zone would reduce below 20%. Report ready for Governance Chair."),
    ("agent-democracy-coord",  "Preparing ballot for 4 pending member votes — Q2 intake admission, tech roadmap, DSFC rate request, income smoothing fund. Vote open date: July 1. Coordinating proxy access for 23 members on reduced activity status."),
]:
    post(f"/api/v1/workers/{t[0]}/task", {"description": t[1], "type": "task"})
ok("worker tasks  — 8 active")

# ── Verification ──────────────────────────────────────────────────────────────
print("\n─────────────────────────────────────────────────────")
print("  Verification")
print("─────────────────────────────────────────────────────")

bp = get("/api/v1/artifacts/business_profile/latest")
print(f"  business_profile : {bp.get('payload',{}).get('org_name','ERROR') if bp else 'ERROR'}")

ab = get("/api/v1/artifacts/agent_blueprint/latest")
chairs = ab.get("payload",{}).get("chairs",[]) if ab else []
workers_count = sum(len(c.get("worker_agents",[])) for c in chairs)
print(f"  agent_blueprint  : {len(chairs)} chairs · {workers_count} workers")

wr = get("/api/v1/workers")
ws = wr.get("workers",[]) if wr else []
active = [w for w in ws if w["status"]=="active"]
print(f"  workers          : {len(ws)} deployed · {len(active)} active")

ar = get("/api/v1/approvals?status=pending")
print(f"  approvals        : {len(ar.get('approvals',[]) if ar else [])} pending member votes")

m = get("/api/v1/billing/metrics")
print(f"  billing          : ${m.get('mrr',0):,}/mo MRR · {m.get('activeCustomers',0)} active business members" if m else "  billing          : error")

b = get("/api/v1/treasury/balance")
print(f"  treasury         : ${b.get('totalIncome',0):,} income · ${b.get('availableForDistribution',0):,} available" if b else "  treasury         : error")

print("\n═══════════════════════════════════════════════════════")
print("  Done.")
print("═══════════════════════════════════════════════════════\n")
