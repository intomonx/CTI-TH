"""Pure v4 path and banner checks; no intelligence certification."""
from pathlib import PurePosixPath

DRAFT_BANNERS = (
    "PROVISIONAL — EXTERNAL VERIFICATION PENDING",
    "RESEARCH DRAFT — EXTERNAL VERIFICATION PENDING",
)


def report_path_ok(value):
    if not isinstance(value, str) or "\\" in value or "\x00" in value:
        return False
    p = PurePosixPath(value)
    return (not p.is_absolute() and p.as_posix() == value
            and p.parent.as_posix() in {"reports", "drafts/reports"}
            and p.suffix == ".md" and p.name not in {"README.md", "index.md"})


def draft_banner_ok(value, body):
    if not report_path_ok(value) or not isinstance(body, str):
        return False
    if PurePosixPath(value).parent.as_posix() != "drafts/reports":
        return True  # legacy paths are tracked separately; never infer readiness
    return any(b in "\n".join(body.splitlines()[:8]) for b in DRAFT_BANNERS)
