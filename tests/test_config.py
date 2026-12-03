from jadebot.config import Config


def test_web_host_defaults_to_loopback_and_accepts_explicit_bind(monkeypatch):
    for key, value in {
        "TWITCH_BOT_USERNAME": "fixture-bot",
        "TWITCH_OAUTH_TOKEN": "fixture-token",
        "TWITCH_CLIENT_ID": "fixture-client",
        "BROADCASTER_USER_ID": "101",
        "BOT_USER_ID": "102",
    }.items():
        monkeypatch.setenv(key, value)

    monkeypatch.delenv("WEB_HOST", raising=False)
    assert Config.from_env().web_host == "127.0.0.1"

    monkeypatch.setenv("WEB_HOST", "192.0.2.10")
    assert Config.from_env().web_host == "192.0.2.10"
