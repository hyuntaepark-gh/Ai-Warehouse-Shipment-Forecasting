"""Verify and stage this exact public-source checkout."""
import argparse
from pathlib import Path, PurePosixPath
import re

ROOT = Path(__file__).resolve().parent

CREDENTIAL_PATTERNS = {
    "private key": r"-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY-----",
    "access token": r"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{35,}|"
                    r"AKIA[A-Z0-9]{16}|ASIA[A-Z0-9]{16}|AIza[A-Za-z0-9_-]{35}|"
                    r"xox[baprs]-[A-Za-z0-9-]{16,}|sk-(?:proj-)?[A-Za-z0-9_-]{20,})\b",
    "credential assignment": r"""(?im)^\s*(?:[\w-]*?(?:password|passwd|api[_-]?key|secret[_-]?key|access[_-]?token))["']?\s*[:=]\s*["']\S{8,}["']""",
    "credential in URL": r"https?://[^/\s:@]+:[^/\s@]+@",
}

LOCAL_PATH = r"(?i)(?<![\w])[a-z]:[\\/]|/(?:Users|home)/[^/\s<]+"

PII = r"(?i)\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b"

def redacted_findings(content):
    """Return types and line numbers. Matched values are never logged."""
    patterns = {**CREDENTIAL_PATTERNS, "workstation path": LOCAL_PATH, "email": PII}
    return [(label, content.count("\n", 0, match.start()) + 1)
            for label, pattern in patterns.items() for match in re.finditer(pattern, content)]

RUNTIME_FILES = frozenset({
    '.streamlit/config.toml',
    'app.py',
    'capstone_summary.py',
    'cfs_area_coverage.py',
    'deployment/cfs_area_gate.py',
    'deployment/page_publication.py',
    'deployment/render_payload.py',
    'deployment/validate_public_data_package.py',
    'docs/cfs_area_coverage_package.json',
    'final_research_reporting.py',
    'navigation.py',
    'platform_theme.py',
    'public_reporting/capstone_summary.json',
    'public_reporting/final_research_methods.json',
    'public_reporting/manifest.json',
    'public_reporting/warehouse_operations.json',
    'report_components.py',
    'reporting_assets.py',
    'requirements.txt',
    'research_registry.py',
    'run_dashboard.py',
    'schemas/capstone_summary.schema.json',
    'schemas/final_research_methods.schema.json',
    'schemas/warehouse_operations.schema.json',
    'warehouse_reporting.py',
})

SOURCE_FILES = frozenset({
    '.gitattributes',
    '.gitignore',
    '.streamlit/config.toml',
    'README.md',
    'README_FIRST.md',
    'app.py',
    'bi_components.py',
    'capstone_summary.py',
    'cfs_area_coverage.py',
    'chart_access.py',
    'comparison_data.py',
    'dashboard_sources.json',
    'data_foundation.py',
    'data_loading.py',
    'deployment/Dockerfile',
    'deployment/analytics_access.py',
    'deployment/analytics_routes.py',
    'deployment/cfs_area_gate.py',
    'deployment/linux-constraints.txt',
    'deployment/linux_smoke.py',
    'deployment/page_publication.py',
    'deployment/prepare_analytical_overlay.py',
    'deployment/prepare_linux_context.py',
    'deployment/render_payload.py',
    'deployment/validate_public_data_package.py',
    'design_system.py',
    'display_formatting.py',
    'docs/ARCHITECTURE.md',
    'docs/CFS_AREA_COVERAGE_RELEASE.md',
    'docs/DATA_DICTIONARY.md',
    'docs/DEPLOYMENT.md',
    'docs/DESIGN_SYSTEM.md',
    'docs/METRICS.md',
    'docs/NAVIGATION.md',
    'docs/NAVIGATION_QA.md',
    'docs/NAVIGATION_REDESIGN.md',
    'docs/PROJECT_BUILD_HISTORY.md',
    'docs/PUBLIC_DISCLOSURE.md',
    'docs/REPRODUCIBILITY.md',
    'docs/RESEARCH_METHODS.md',
    'docs/analytical_runtime_pins.json',
    'docs/cfs_area_coverage_package.json',
    'docs/evidence_scope_pins.json',
    'executive_overview.py',
    'final_research_reporting.py',
    'forecast_horizons.py',
    'forecast_horizons_data.py',
    'foundation_data.py',
    'future_data.py',
    'future_forecasting.py',
    'historical.py',
    'historical_data.py',
    'model_comparison.py',
    'model_strategies.py',
    'model_strategies_data.py',
    'model_validation.py',
    'navigation.py',
    'numerical_stability.py',
    'numerical_stability_data.py',
    'operational_charts.py',
    'operational_data.py',
    'operational_insights.py',
    'overview.py',
    'overview_data.py',
    'overview_design.py',
    'platform_theme.py',
    'presentation_data.py',
    'product_layout.py',
    'public_reporting/capstone_summary.json',
    'public_reporting/final_research_methods.json',
    'public_reporting/manifest.json',
    'public_reporting/warehouse_operations.json',
    'release_policy.py',
    'render.yaml',
    'report_components.py',
    'reporting_assets.py',
    'reporting_intro.py',
    'reports/platform_enhancement_report.md',
    'reports/final_release_readiness_report.md',
    'reports/production_release_report.md',
    'requirements.txt',
    'research_overview.py',
    'research_overview_data.py',
    'research_registry.py',
    'research_validation.py',
    'research_validation_data.py',
    'run_dashboard.py',
    'schemas/capstone_summary.schema.json',
    'schemas/final_research_methods.schema.json',
    'schemas/warehouse_operations.schema.json',
    'source_catalog.py',
    'tests/fixtures/public_render_contract.json',
    'tests/test_analytical_access.py',
    'tests/test_public_artifacts.py',
    'tests/test_public_rendering.py',
    'tests/test_release_candidate.py',
    'ui_controls.py',
    'validation_data.py',
    'verify_public_stage.py',
    'warehouse.py',
    'warehouse_data.py',
    'warehouse_reporting.py',
})

GENERATED = frozenset({'.git', '__pycache__', '.pytest_cache', '.render-preview', '.venv'})


def verify_source(root=ROOT):
    """Check reviewed current source files; generated directories are never staged."""
    root = Path(root).resolve()
    directories = {parent.as_posix() for name in SOURCE_FILES
                   for parent in PurePosixPath(name).parents if parent.as_posix() != '.'}
    present = set()

    def visit(directory):
        for path in directory.iterdir():
            name = path.relative_to(root).as_posix()
            if name == '.git':
                continue
            if path.is_symlink() or path.is_junction():
                raise ValueError(f'Linked source entry: {name}')
            if path.is_dir() and path.name in GENERATED:
                continue
            if name in directories and path.is_dir():
                visit(path)
            elif name in SOURCE_FILES and path.is_file():
                errors = redacted_findings(path.read_text(encoding='utf-8'))
                if errors:
                    raise ValueError(f'Release scan flagged {name}: {errors}')
                present.add(name)
            else:
                raise ValueError(f'Unexpected source entry: {name}')

    visit(root)
    if present != SOURCE_FILES:
        raise ValueError(f'Missing public source entries: {sorted(SOURCE_FILES-present)}')
    return frozenset(present)


def stage_files(root=ROOT):
    root = Path(root).resolve()
    verify_source(root)
    from reporting_assets import verify_public_reports
    verify_public_reports(root / 'public_reporting')
    return [root / name for name in sorted(RUNTIME_FILES)]


def prepare_stage(destination, root=ROOT):
    root = Path(root).resolve()
    destination = Path(destination).absolute()
    if destination == root or destination in root.parents or destination.resolve() != destination:
        raise ValueError('The runtime destination must be a new ordinary directory.')
    sources = stage_files(root)
    destination.mkdir(parents=True, exist_ok=False)
    for source in sources:
        target = destination / source.relative_to(root)
        target.parent.mkdir(parents=True, exist_ok=True)
        payload = source.read_bytes()
        # Published payload pins identify exact bytes; code/config use portable LF.
        if source.suffix in {'.py', '.toml', '.txt'}:
            payload = payload.replace(b'\r\n', b'\n')
        target.write_bytes(payload)
    return len(sources)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--stage', type=Path, help='New public runtime directory')
    args = parser.parse_args()
    if args.stage:
        print(f'Staged {prepare_stage(args.stage)} reviewed public runtime files.')
    else:
        print(f'Verified {len(verify_source())} reviewed source files.')
        from reporting_assets import verify_public_reports
        verify_public_reports()
        print('Verified all three pinned public reports and cross-report metrics.')


if __name__ == '__main__':
    main()
