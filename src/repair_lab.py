from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from typing import Any, Protocol


REQUIRED_ASSET_TYPES = (
    "landing_page",
    "linkedin_ad_1",
    "linkedin_ad_2",
    "linkedin_ad_3",
)


@dataclass(frozen=True)
class ToolPage:
    rows: list[dict[str, Any]]
    next_cursor: str | None
    truncated: bool


class AccountPageLoader(Protocol):
    def load_page(
        self,
        *,
        cursor: str | None = None,
        page_size: int = 2,
    ) -> ToolPage: ...


class TargetAccountTool:
    """Deterministic stand-in for a paginated uploaded-account tool."""

    def __init__(self, accounts: list[dict[str, Any]]) -> None:
        self._accounts = [dict(account) for account in accounts]

    def load_page(
        self,
        *,
        cursor: str | None = None,
        page_size: int = 2,
    ) -> ToolPage:
        start = int(cursor or "0")
        rows = self._accounts[start : start + page_size]
        next_index = start + len(rows)
        next_cursor = (
            str(next_index)
            if next_index < len(self._accounts)
            else None
        )
        return ToolPage(
            rows=rows,
            next_cursor=next_cursor,
            truncated=next_cursor is not None,
        )


def _make_deliverables(
    accounts: list[dict[str, Any]],
    *,
    brand_kit_id: str,
    template_id: str,
) -> list[dict[str, str]]:
    representative_by_company: dict[str, dict[str, Any]] = {}
    for account in accounts:
        key = str(account["company_id"])
        current = representative_by_company.get(key)
        if current is None:
            representative_by_company[key] = account
            continue
        # A saved_brand_kit_id reflects a kit chosen on a prior request; a
        # row without one will use the brand kit selected for *this*
        # request. Prefer that over a stale saved override. Otherwise, the
        # later row in the list wins.
        current_has_saved_kit = "saved_brand_kit_id" in current
        candidate_has_saved_kit = "saved_brand_kit_id" in account
        if current_has_saved_kit and not candidate_has_saved_kit:
            representative_by_company[key] = account
        elif candidate_has_saved_kit == current_has_saved_kit:
            representative_by_company[key] = account

    deliverables: list[dict[str, str]] = []
    for account in representative_by_company.values():
        effective_brand_kit = str(
            account.get("saved_brand_kit_id", brand_kit_id)
        )
        effective_template = str(
            account.get("saved_template_id", template_id)
        )
        for asset_type in REQUIRED_ASSET_TYPES:
            deliverables.append(
                {
                    "source_row_id": str(account["id"]),
                    "company_id": str(account["company_id"]),
                    "company_name": str(account["company_name"]),
                    "asset_type": asset_type,
                    "brand_kit_id": effective_brand_kit,
                    "template_id": effective_template,
                }
            )
    return deliverables


class StalledPaginationError(RuntimeError):
    """Raised when a page's next_cursor fails to advance past the cursor used to fetch it."""


def build_campaign_plan(
    tool: AccountPageLoader,
    *,
    brand_kit_id: str,
    template_id: str,
    page_size: int = 2,
) -> dict[str, Any]:
    rows: list[dict[str, Any]] = []
    cursor: str | None = None
    while True:
        page = tool.load_page(cursor=cursor, page_size=page_size)
        rows.extend(page.rows)
        if not page.truncated:
            break
        if page.next_cursor == cursor:
            raise StalledPaginationError(
                f"load_page did not advance past cursor {cursor!r}"
            )
        cursor = page.next_cursor

    return {
        "source_row_ids": [str(row["id"]) for row in rows],
        "company_ids": sorted({str(row["company_id"]) for row in rows}),
        "deliverables": _make_deliverables(
            rows,
            brand_kit_id=brand_kit_id,
            template_id=template_id,
        ),
        "complete": True,
    }


def evaluate_campaign_coverage(
    plan: dict[str, Any],
    accounts: list[dict[str, Any]],
) -> tuple[bool, str]:
    """The currently deployed evaluator; the customer disputes its result."""
    # Grouped by company_id, not source row: two rows for the same company
    # (e.g. a duplicate upload) are one customer, not two campaigns.
    expected_companies = {str(account["company_id"]) for account in accounts}
    observed_companies = {
        str(value) for value in plan.get("company_ids", [])
    }
    missing_companies = sorted(expected_companies - observed_companies)
    if missing_companies:
        return False, f"campaign omitted companies: {', '.join(missing_companies)}"

    deliverables = plan.get("deliverables", [])
    for company_id in sorted(expected_companies):
        observed_types = Counter(
            str(item.get("asset_type"))
            for item in deliverables
            if str(item.get("company_id")) == company_id
        )
        if observed_types != Counter(REQUIRED_ASSET_TYPES):
            return False, f"company {company_id} has the wrong asset set"

    if plan.get("complete") is not True:
        return False, "campaign did not declare completion"
    return True, "every company has the requested asset types"
