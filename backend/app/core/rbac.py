from enum import Enum


class Role(str, Enum):
    CISO = "ciso"
    SOC_ANALYST = "soc_analyst"
    NETWORK_ENGINEER = "network_engineer"
    DEVSECOPS = "devsecops"
    APPLICATION_OWNER = "application_owner"
    RISK_MANAGER = "risk_manager"
    COMPLIANCE_OFFICER = "compliance_officer"
    DPO = "dpo"
    INTERNAL_AUDITOR = "internal_auditor"
    CIO = "cio"
    EXECUTIVE = "executive"
    ADMIN = "admin"


# Permission catalog — server-side enforcement only
PERMISSIONS: dict[str, set[Role]] = {
    "assets:read": set(Role),
    "assets:write": {
        Role.ADMIN,
        Role.CISO,
        Role.NETWORK_ENGINEER,
        Role.DEVSECOPS,
        Role.APPLICATION_OWNER,
    },
    "risks:read": {
        Role.ADMIN,
        Role.CISO,
        Role.RISK_MANAGER,
        Role.COMPLIANCE_OFFICER,
        Role.INTERNAL_AUDITOR,
        Role.CIO,
        Role.EXECUTIVE,
        Role.SOC_ANALYST,
        Role.DPO,
    },
    "risks:write": {Role.ADMIN, Role.CISO, Role.RISK_MANAGER},
    "alerts:read": {
        Role.ADMIN,
        Role.CISO,
        Role.SOC_ANALYST,
        Role.NETWORK_ENGINEER,
        Role.DEVSECOPS,
        Role.APPLICATION_OWNER,
    },
    "alerts:write": {Role.ADMIN, Role.CISO, Role.SOC_ANALYST},
    "incidents:read": set(Role),
    "incidents:write": {Role.ADMIN, Role.CISO, Role.SOC_ANALYST, Role.RISK_MANAGER},
    "governance:read": {
        Role.ADMIN,
        Role.CISO,
        Role.COMPLIANCE_OFFICER,
        Role.DPO,
        Role.INTERNAL_AUDITOR,
        Role.RISK_MANAGER,
        Role.CIO,
        Role.EXECUTIVE,
    },
    "mcp:invoke": {
        Role.ADMIN,
        Role.CISO,
        Role.SOC_ANALYST,
        Role.RISK_MANAGER,
        Role.COMPLIANCE_OFFICER,
    },
}


def role_has_permission(role: Role | str, permission: str) -> bool:
    allowed = PERMISSIONS.get(permission, set())
    if isinstance(role, str):
        role = Role(role)
    return role in allowed
