from app import agent_cli


def test_main_prints_successful_agent_response(monkeypatch, capsys):
    monkeypatch.setattr(
        agent_cli,
        "run_system_agent",
        lambda: {"content": "Infrastructure looks healthy."},
    )

    assert agent_cli.main() == 0

    output = capsys.readouterr().out
    assert "Starting CloudOps Sentinel system investigation..." in output
    assert "Infrastructure looks healthy." in output


def test_main_returns_error_when_agent_fails(monkeypatch, capsys):
    monkeypatch.setattr(
        agent_cli,
        "run_system_agent",
        lambda: {
            "content": "Agent unavailable: check Ollama.",
            "error": "Connection refused",
        },
    )

    assert agent_cli.main() == 1

    captured = capsys.readouterr()
    assert "Agent unavailable: check Ollama." in captured.out
    assert "Connection refused" in captured.err
