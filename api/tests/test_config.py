import shutil
from pathlib import Path

import pytest
from pydantic import ValidationError

from app.config_loader import load_config
from app.settings import CONFIG_DIR


def test_real_config_is_valid() -> None:
    assert len(load_config().models.agents) == 7


@pytest.mark.parametrize(
    ("file", "old", "new", "message"),
    [
        ("models.yaml", "  composer: writer\n", "", "agents without a tier"),
        ("models.yaml", "provider: groq", "provider: nope", "unknown provider"),
        ("models.yaml", "  paid:\n", "  payed:\n", "payed"),
        ("repos.yaml", "repos: []", "repos: [not-a-repo]", "pattern"),
        ("limits.yaml", "monthly_cap_usd: 0", "monthly_cap_usd: -1", "greater than"),
    ],
)
def test_bad_config_is_rejected(
    tmp_path: Path, file: str, old: str, new: str, message: str
) -> None:
    config_dir = tmp_path / "config"
    shutil.copytree(CONFIG_DIR, config_dir)
    path = config_dir / file
    text = path.read_text(encoding="utf-8")
    assert old in text
    path.write_text(text.replace(old, new), encoding="utf-8")
    with pytest.raises(ValidationError, match=message):
        load_config(config_dir)
