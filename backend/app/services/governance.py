"""Configurable regulatory deadline helpers.

Defaults mirror general NIS2 framing for demos. Outputs are drafts only —
never transmit notices. Belgian/sector exceptions require human verification.
"""

from __future__ import annotations

from datetime import UTC, datetime, timedelta

from app.schemas.common import DeadlineAssessment, Framework

REFERENCE_URLS = {
    "nis2": [
        "https://eur-lex.europa.eu/eli/dir/2022/2555/oj",
        "https://ccb.belgium.be/",
        "https://www.enisa.europa.eu/",
    ],
    "cyfun": [
        "https://ccb.belgium.be/",
    ],
    "gdpr": [
        "https://eur-lex.europa.eu/eli/reg/2016/679/oj",
        "https://www.gegevensbeschermingsautoriteit.be/",
    ],
}

# Configurable demo defaults (hours / days from awareness or notification)
NIS2_EARLY_WARNING_HOURS = 24
NIS2_NOTIFICATION_HOURS = 72
NIS2_FINAL_REPORT_DAYS_AFTER_NOTIFICATION = 30
GDPR_AUTHORITY_HOURS_IF_RISK = 72


def assess_deadlines(
    framework: Framework,
    awareness_time: datetime,
    *,
    verification_date: str | None = None,
) -> DeadlineAssessment:
    if awareness_time.tzinfo is None:
        awareness_time = awareness_time.replace(tzinfo=UTC)

    verified = verification_date or datetime.now(UTC).date().isoformat()

    if framework == "nis2":
        early = awareness_time + timedelta(hours=NIS2_EARLY_WARNING_HOURS)
        notify = awareness_time + timedelta(hours=NIS2_NOTIFICATION_HOURS)
        final = notify + timedelta(days=NIS2_FINAL_REPORT_DAYS_AFTER_NOTIFICATION)
        return DeadlineAssessment(
            framework=framework,
            awareness_time=awareness_time,
            early_warning_deadline=early,
            notification_deadline=notify,
            final_report_deadline=final,
            notes=(
                "General NIS2-oriented demo clocks from awareness. "
                "Verify Belgian transposition and sector-specific exceptions before any real use. "
                "Draft only — do not transmit."
            ),
            reference_urls=REFERENCE_URLS["nis2"],
            verification_date=verified,
        )

    if framework == "gdpr":
        notify = awareness_time + timedelta(hours=GDPR_AUTHORITY_HOURS_IF_RISK)
        return DeadlineAssessment(
            framework=framework,
            awareness_time=awareness_time,
            early_warning_deadline=None,
            notification_deadline=notify,
            final_report_deadline=None,
            notes=(
                "Conditional GDPR authority notification framing (commonly 72h when required). "
                "Assess risk to rights/freedoms with DPO review. Distinct from NIS2. Draft only."
            ),
            reference_urls=REFERENCE_URLS["gdpr"],
            verification_date=verified,
        )

    # cyfun — control assessment support; no statutory incident clock in this helper
    return DeadlineAssessment(
        framework=framework,
        awareness_time=awareness_time,
        early_warning_deadline=None,
        notification_deadline=None,
        final_report_deadline=None,
        notes=(
            "Belgian CyberFundamentals (CyFun) supports control evidence mapping. "
            "No automatic incident filing deadlines are asserted here. Draft only."
        ),
        reference_urls=REFERENCE_URLS["cyfun"],
        verification_date=verified,
    )


INCIDENT_TRANSITIONS: dict[str, set[str]] = {
    "new": {"investigating", "closed"},
    "investigating": {"contained", "closed"},
    "contained": {"remediating", "closed"},
    "remediating": {"resolved", "closed"},
    "resolved": {"closed"},
    "closed": set(),
}


def can_transition(current: str, new_status: str) -> bool:
    return new_status in INCIDENT_TRANSITIONS.get(current, set())
