"""MIT open-source license status for life-entropy-fractal-plasticity."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class LicenseStatus:
    """MIT license status."""

    enforced: bool
    authorized: bool
    tier: str
    reason: str


def check_license(license_key: str | None = None) -> LicenseStatus:
    """Return MIT open-source authorization status."""
    _ = license_key
    return LicenseStatus(
        enforced=False,
        authorized=True,
        tier="mit-oss",
        reason="Open-source MIT license (all features enabled).",
    )
