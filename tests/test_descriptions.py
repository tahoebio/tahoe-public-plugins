"""Human-facing manifest text: honest, sized for each host, no dataset names."""

import re

import pytest

from helpers import j
from scripts import common

FORBIDDEN = [
    j("Tahoe-", "100M"),
    j("Tahoe", "100M"),
    j("Cas", "pian"),
    j("Mam", "moth"),
    j("Yose", "mite"),
    j("Dep", "Map"),
    j("PR", "ISM"),
    j("NCI", "60"),
    j("LI", "NCS"),
    j("Data", "bricks"),
    j("inter", "nal"),
    "target discovery",
    "target deconvolution",
    "biomarker discovery",
    "responder stratification",
    "responder-stratification",
    "biomarker",
    "pharmacogenomic sensitivity",
    "dependencies",
    "viability",
    "IC50",
    "AUC",
]

CAPABILITIES = [
    "annotated mechanism classes",
    "baseline expression or driver-gene status",
    "genotype- or lineage-defined groups of cell lines",
    "relative depletion and cell-cycle effects per cell line across three doses",
]

DEFAULT_PROMPTS = [
    "Which MEK and RAF inhibitors are in Tahoe's data?",
    "In Tahoe's data, is Pitavastatin's stronger YAP suppression than "
    "Pravastatin's driven by greater on-target activity?",
    "Does binimetinib up- or down-regulate KRAS signaling in Tahoe's data?",
]


def _portable() -> dict:
    return common.load_json(common.plugin_dir() / "plugin.json")


def _claude() -> dict:
    return common.load_json(common.REPO_ROOT / common.CLAUDE_ADAPTER_REL)


def _interface() -> dict:
    return _portable()["extensions"]["com.openai"]["interface"]


def _human_text() -> list[str]:
    portable, claude, interface = _portable(), _claude(), _interface()
    texts = [portable["description"], claude["description"], *portable["keywords"]]
    texts += [v for v in interface.values() if isinstance(v, str)]
    texts += interface["defaultPrompt"]
    skill = (common.REPO_ROOT / common.SKILL_MD_REL).read_text(encoding="utf-8")
    texts.append(common.parse_frontmatter(skill)["description"])
    return texts


def test_descriptions_fit_each_directory_surface():
    portable, claude = _portable(), _claude()
    assert _interface()["longDescription"] == portable["description"]
    assert "For research, not patient treatment" in claude["description"]
    assert claude["keywords"] == portable["keywords"]


@pytest.mark.parametrize("word", FORBIDDEN)
def test_no_forbidden_term_in_manifest_text(word):
    pattern = re.compile(re.escape(word), re.IGNORECASE)
    assert [t for t in _human_text() if pattern.search(t)] == []


def test_interface_fields():
    interface = _interface()
    assert interface["displayName"] == _claude()["displayName"] == "Tara by Tahoe Labs"
    assert interface["shortDescription"] == "Explore drug-response data"
    assert interface["developerName"] == "Tahoe Labs"
    assert interface["category"] == "Scientific Research"
    assert interface["capabilities"] == ["Read"]
    assert interface["websiteURL"] == "https://tara.tahoebio.io/"
    assert interface["supportURL"] == (
        "https://github.com/tahoebio/tahoe-public-plugins/issues"
    )
    assert interface["privacyPolicyURL"] == "https://tara.tahoebio.io/privacy"
    assert interface["termsOfServiceURL"] == "https://tara.tahoebio.io/terms"
    assert interface["brandColor"] == "#082846"


def test_no_logo_fields_until_an_asset_exists():
    interface = _interface()
    assets = common.plugin_dir() / "assets"
    has_logo = any(p.suffix in {".png", ".svg"} for p in assets.glob("*"))
    if not has_logo:
        assert "logo" not in interface and "composerIcon" not in interface


def test_default_prompts_are_exactly_the_verified_three():
    assert _interface()["defaultPrompt"] == DEFAULT_PROMPTS


def test_interface_category_matches_marketplace():
    catalog = common.load_json(common.REPO_ROOT / common.CODEX_CATALOG_REL)
    assert _interface()["category"] == catalog["plugins"][0]["category"]


def test_keywords_drop_dataset_name():
    assert _portable()["keywords"] == [
        "single-cell",
        "perturbation",
        "drug-discovery",
        "gene-expression",
        "pathways",
        "mcp",
    ]


@pytest.mark.parametrize("phrase", CAPABILITIES)
def test_description_states_each_audited_capability(phrase):
    for manifest in (_portable(), _claude()):
        assert phrase in manifest["description"]


def test_skill_description_uses_the_audited_discovery_sentence():
    skill = (common.REPO_ROOT / common.SKILL_MD_REL).read_text(encoding="utf-8")
    assert common.parse_frontmatter(skill)["description"] == (
        "Read-only access to Tahoe's data through the Tahoe public tools. "
        "Use for drug-discovery analyses of large-scale single-cell perturbational "
        "transcriptomics: phenotypic profiling, mechanism-of-action inference, "
        "and pathway-response and cell-state analysis."
    )


SIGNATURES_SCOPE_CLAUSE = (
    "Where available, use a validated signature readout for a cancer process, "
    "with its evidence and caveats."
)


def test_manifest_text_states_the_signatures_panel_only_in_the_scope_clause():
    # Keep the panel scope explicit and avoid unsupported extra signature claims
    # elsewhere in the listing. This checks copy, not editorial approval.
    descriptions = {_portable()["description"], _claude()["description"]}
    for description in descriptions:
        assert description.count(SIGNATURES_SCOPE_CLAUSE) == 1, description
        assert description.lower().count("signature") == 1, description
    for text in _human_text():
        if text not in descriptions:
            assert "signature" not in text.lower(), text


def test_claude_adapter_names_the_author():
    assert _claude()["author"] == {"name": "Tahoe Labs"}
