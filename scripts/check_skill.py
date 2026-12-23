#!/usr/bin/env python3
"""Validate zhuge-ui skill structure, local references and visual assets."""

from pathlib import Path
import re
import sys


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    sys.exit(1)


SCREENSHOTS = (
    "00-inline-filter-list.png",
    "01-customer-list.png",
    "02-advanced-filter.png",
    "03-customer-drawer.png",
    "04-ticket-center.png",
    "05-ticket-template.png",
    "06-service-workbench.png",
    "07-ticket-drawer.png",
)


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    skill_file = root / "SKILL.md"

    if not skill_file.is_file():
        fail("SKILL.md is missing")

    text = skill_file.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        fail("SKILL.md must start with YAML frontmatter")

    parts = text.split("---", 2)
    if len(parts) < 3:
        fail("invalid YAML frontmatter")

    frontmatter = parts[1]
    name_match = re.search(r'^name:\s*["\']?([a-z0-9-]+)["\']?\s*$', frontmatter, re.M)
    if not name_match:
        fail("name must be lowercase letters, digits, and hyphens")

    name = name_match.group(1)
    if name != root.name:
        fail(f"name '{name}' does not match directory '{root.name}'")

    desc_match = re.search(r'^description:\s*["\']?(.+?)["\']?\s*$', frontmatter, re.M)
    if not desc_match or len(desc_match.group(1).strip()) < 20:
        fail("description is missing or too short")
    if len(desc_match.group(1).strip()) > 1024:
        fail("description exceeds 1024 characters")

    if not re.search(r"^agent_created:\s*true\s*$", frontmatter, re.M):
        fail("agent_created: true is required")

    version_match = re.search(r'^\s*version:\s*["\']?(\d+\.\d+\.\d+)["\']?\s*$', frontmatter, re.M)
    if not version_match:
        fail("metadata.version must use semantic versioning")

    references = sorted(set(re.findall(r"references/[A-Za-z0-9_./-]+\.md", text)))
    if not references:
        fail("no local references found")

    missing = [ref for ref in references if not (root / ref).is_file()]
    if missing:
        fail("missing references: " + ", ".join(missing))

    for required in ("assets", "scripts"):
        if not (root / required).is_dir():
            fail(f"{required}/ directory is missing")

    for required_file in (
        "references/design-tokens.md",
        "references/product-ui.md",
        "assets/screenshots/README.md",
        "assets/zhuge-page-sfc.vue",
        "assets/zhuge-global-shell.html",
        "references/global-shell.md",
    ):
        if not (root / required_file).is_file():
            fail(f"{required_file} is missing")

    product_ui = (root / "references" / "product-ui.md").read_text(encoding="utf-8")
    pagination_ref = (root / "references" / "overrides" / "pagination.md").read_text(encoding="utf-8")
    drawer_ref = (root / "references" / "overrides" / "el-drawer.md").read_text(encoding="utf-8")
    dark_ref = (root / "references" / "dark-theme.md").read_text(encoding="utf-8")
    design_tokens = (root / "references" / "design-tokens.md").read_text(encoding="utf-8")

    shell = (root / "assets" / "zhuge-global-shell.html").read_text(encoding="utf-8")
    global_shell_rule = (root / "references" / "global-shell.md").read_text(encoding="utf-8")
    if re.search(r"共\s*\d+\s*条\s*</b>|<b>\s*共\s*\d+\s*条", shell):
        fail("shell pagination total must be plain span, not bold")
    if "min-width: 1000px" not in shell:
        fail("shell body must enforce min-width: 1000px")
    # 诸葛盘 · 全局外壳：唯一权威模板，结构与资源完整性
    for shell_must in (
        "ZhugeShell", "#app-content", "data:font/woff2;base64,",
        "data:image/png;base64,", "#4C7943", "border-radius: 6px",
        "setPage", "setContent", "setTheme", "setActiveMenu", "getState",
    ):
        if shell_must not in shell:
            fail(f"zhuge-global-shell.html missing required shell feature: {shell_must}")
    for shell_token in ("诸葛盘", "K1测试租户", "营销通", "客户通", "服务通", "财务通",
                        "进销存", "建站工具", "我的站点", "选择模板"):
        if shell_token not in shell:
            fail(f"zhuge-global-shell.html missing real shell token: {shell_token}")
    if "border-bottom: none !important;" not in shell:
        fail("shell header-top must not add an extra horizontal line")
    if ".menu-filter::-webkit-scrollbar { display: none; }" not in shell:
        fail("shell menu area must have no visible scrollbar")
    if "height:42px;padding-top:0" in shell:
        fail("shell must not add a bottom collapse button (absent in the real system)")
    for rule_file, rule_text in (
        ("product-ui.md", product_ui),
        ("pagination.md", pagination_ref),
        ("design-tokens.md", design_tokens),
    ):
        if "不加粗" not in rule_text or "b" not in rule_text:
            fail(f"{rule_file} must forbid bold pagination total")

    if "普通 `<span>`" not in text or "<b>" not in text:
        fail("SKILL.md checklist must verify non-bold pagination total")
    # 全局外壳硬约束：唯一模板 + 只改菜单内容 + 其它原封不动
    if "zhuge-global-shell.html" not in text or "zhuge-global-shell.html" not in product_ui:
        fail("SKILL.md and product-ui.md must reference the authoritative global shell")
    if "zhuge-shell-preview.html" in text or "zhuge-shell-preview.html" in product_ui:
        fail("obsolete zhuge-shell-preview.html must not be referenced")
    for hard_rule in ("全局外壳硬约束", "references/global-shell.md", "原封不动",
                     "调整菜单展示的内容", "必须使用这个"):
        if hard_rule not in text:
            fail(f"SKILL.md missing global shell hard rule: {hard_rule}")
    for hard_rule in ("唯一权威来源", "唯一允许变更清单", "禁止清单", "1:1 校准基准",
                     "唯一插入点", "整体复用"):
        if hard_rule not in global_shell_rule and hard_rule not in text:
            fail(f"global-shell.md missing hard rule: {hard_rule}")
    if "输出形态" not in text or "独立 HTML" not in text:
        fail("SKILL.md must distinguish Vue SFC and standalone HTML output modes")
    for drawer_token in ("悬浮覆盖", "禁止并排", "drawer-mask", "94px"):
        if drawer_token not in drawer_ref:
            fail(f"el-drawer.md missing overlay rule: {drawer_token}")
    if "悬浮覆盖" not in product_ui or "el-drawer.md" not in text:
        fail("drawer overlay rule must be wired into product-ui.md and SKILL.md")
    for dark_token in ("darkAlgorithm", "#000000", "#141414", "#1f1f1f", "#424242", "#1668dc", "#65a9f3", "rgba(255,255,255,0.016)", "colorShadow", "el-table__footer-wrapper"):
        if dark_token not in dark_ref:
            fail(f"dark-theme.md missing Ant Design dark token: {dark_token}")
    if "dark-theme.md" not in text or "dark-theme.md" not in product_ui or "dark-theme.md" not in design_tokens:
        fail("dark-theme.md must be wired into SKILL.md, product-ui.md and design-tokens.md")
    if "二层抽屉" not in dark_ref or "二层抽屉" not in drawer_ref:
        fail("flat drawer interior rule (no nested frames/shadow) must be in dark-theme.md and el-drawer.md")
    if "沉一档" not in dark_ref or "#141414" not in dark_ref:
        fail("dark drawer vertical tab menu/content separation rule must be in dark-theme.md")
    for scroll_token in ("::-webkit-scrollbar", "#e6e8ea"):
        if scroll_token not in design_tokens:
            fail(f"design-tokens.md missing system scrollbar token: {scroll_token}")
    for scroll_token in ("::-webkit-scrollbar", "#292929", "#373737", "color-scheme: dark"):
        if scroll_token not in dark_ref:
            fail(f"dark-theme.md missing system scrollbar token: {scroll_token}")
    for shadow_token in ("--el-box-shadow-dark", "#00000014", "#0000001f", "#00000029", "rgba(0,0,0,0)"):
        if shadow_token not in dark_ref or shadow_token not in design_tokens:
            fail(f"system drawer shadow/mask token missing: {shadow_token}")

    for shell_component in ("HomeView.vue", "AsideMenu.vue", "HeaderRightInfo.vue"):
        if shell_component not in product_ui:
            fail(f"product-ui.md missing shell source: {shell_component}")
    if "禁止重造" not in product_ui and "禁止重写" not in product_ui:
        fail("product-ui.md must forbid rebuilding the global shell")
    if "HomeView.vue" not in text:
        fail("SKILL.md must reference the real shell source")

    shot_dir = root / "assets" / "screenshots"
    missing_shots = [s for s in SCREENSHOTS if not (shot_dir / s).is_file()]
    if missing_shots:
        fail("missing screenshots: " + ", ".join(missing_shots))

    empty_shots = [s for s in SCREENSHOTS if (shot_dir / s).stat().st_size < 10240]
    if empty_shots:
        fail("suspiciously small screenshots: " + ", ".join(empty_shots))

    print(f"PASS: {name} v{version_match.group(1)}")
    print(f"PASS: {len(references)} local references resolved")
    print(f"PASS: {len(SCREENSHOTS)} product screenshots present")
    print(f"PASS: design-tokens + screenshots index present")
    print(f"PASS: skill directory = {root}")


if __name__ == "__main__":
    main()
