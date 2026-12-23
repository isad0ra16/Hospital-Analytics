"""Guarantee that data, secrets and temporary files can never be committed.

Uses ``git check-ignore`` so the real Git behavior is tested, not just the text of .gitignore.
"""

import shutil
import subprocess

import pytest

from hospital_analytics.config import project_root

ROOT = project_root()

pytestmark = pytest.mark.skipif(
    shutil.which("git") is None
    or not any((parent / ".git").exists() for parent in (ROOT, *ROOT.parents)),
    reason="requires a git checkout",
)


def is_ignored(relative_path: str) -> bool:
    result = subprocess.run(
        ["git", "check-ignore", "--no-index", "-q", relative_path],
        cwd=ROOT,
        check=False,
    )
    return result.returncode == 0


@pytest.mark.parametrize(
    "path",
    [
        "data/raw/RDRJ2401.dbc",
        "data/raw/RDRJ2401.dbf",
        "data/raw/RDRJ2401.parquet",
        "data/processed/sih_rj_2024_01.parquet",
        "data/processed/sih_rj_2024_01_tratado.parquet",
        "data/processed/some_export.csv",
        "data/reference/incoming/CADGERRJ.dbf",
        "data/reference/incoming/STRJ2401.dbc",
        "data/reference/incoming/TabelaUnificada_202401_v2402072029.zip",
        "data/reference/incoming/municipios_ibge.json",
        "data/reference/incoming/RJ_municip.cnv",
        "data/reference/incoming/TP_PFPJ.CNV",
        "data/reference/incoming/Estabelecimento.def",
        "data/reference/sigtap_procedimento.parquet",
        "data/powerbi/fato_registro_aih.csv",
        "reports/audit/audit_rdrj2401.json",
        "reports/analysis/analysis.json",
        "reports/reference/diagnostico_referencias.json",
        "data/powerbi/dim_estabelecimento.csv",
        "outra_pasta/RDRJ2401.dbc",
        "powerbi/HospitalAnalytics.pbix",
        "powerbi/HospitalAnalytics.SemanticModel/.pbi/cache.abf",
        "powerbi/HospitalAnalytics.SemanticModel/.pbi/localSettings.json",
        "analysis.duckdb",
        ".env",
        ".env.local",
        ".venv/bin/python",
        ".ipynb_checkpoints/x.ipynb",
        "src/hospital_analytics/__pycache__/config.cpython-313.pyc",
    ],
)
def test_sensitive_or_bulky_paths_are_ignored(path):
    assert is_ignored(path), f"{path} would be committed"


@pytest.mark.parametrize(
    "path",
    [
        "data/raw/.gitkeep",
        "data/processed/.gitkeep",
        "data/README.md",
        "data/MANIFEST.json",
        "config/params.yaml",
        "pyproject.toml",
        "uv.lock",
        "src/hospital_analytics/config.py",
        "src/hospital_analytics/sql/audit/repeated_aih.sql",
        "reports/powerbi/medidas_referencia.json",
        "powerbi/HospitalAnalytics.pbip",
        "powerbi/HospitalAnalytics.SemanticModel/.pbi/editorSettings.json",
        "powerbi/HospitalAnalytics.SemanticModel/definition/model.tmdl",
    ],
)
def test_project_files_are_not_ignored(path):
    assert not is_ignored(path), f"{path} is wrongly ignored"


@pytest.mark.parametrize(
    "path",
    [
        "powerbi/HospitalAnalytics.pbip",
        "docs/powerbi/medidas.dax",
        "reports/audit/audit_rdrj2401.md",
    ],
)
def test_generated_text_files_are_checked_out_with_lf(path):
    """Generators write LF; a CRLF checkout would make regenerated files look modified."""
    result = subprocess.run(
        ["git", "check-attr", "eol", "--", path],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    assert result.stdout.strip().endswith("eol: lf"), result.stdout
