from lint_fail import get_env


def test_get_env_returns_default_when_missing(monkeypatch) -> None:
    monkeypatch.delenv("PULSEKIT_TEST_ENV", raising=False)
    assert get_env("PULSEKIT_TEST_ENV", "fallback") == "fallback"


def test_get_env_returns_value_when_set(monkeypatch) -> None:
    monkeypatch.setenv("PULSEKIT_TEST_ENV", "configured")
    assert get_env("PULSEKIT_TEST_ENV", "fallback") == "configured"
