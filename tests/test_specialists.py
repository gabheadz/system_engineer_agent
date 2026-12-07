from system_engineer.specialists import PROMPTS_DIR, SPECIALISTS


def test_every_specialist_has_a_prompt_file():
    for stack, spec in SPECIALISTS.items():
        path = PROMPTS_DIR / spec.prompt_file
        assert path.is_file(), f"missing prompt for {stack}: {path}"


def test_angular_specialist_is_registered():
    spec = SPECIALISTS["angular"]
    assert spec.prompt_file == "angular.md"
    prompt = spec.system_prompt()
    assert "## Stack: Angular" in prompt
    assert "Mandatory workflow" in prompt
