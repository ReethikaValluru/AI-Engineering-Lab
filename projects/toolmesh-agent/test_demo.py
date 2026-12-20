import pytest
from demo import Agent, Tool

def test_high_risk_tool_is_blocked():
    agent = Agent([Tool("send", lambda: True, risk="high")])
    with pytest.raises(PermissionError): agent.call("send")
    assert agent.trace[-1]["status"] == "blocked"


def test_failed_handler_is_traced_and_exception_propagates():
    def fail():
        raise ValueError("synthetic failure")

    agent = Agent([Tool("lookup", fail)])
    with pytest.raises(ValueError, match="synthetic failure"):
        agent.call("lookup")
    assert agent.trace == [
        {"tool": "lookup", "status": "error", "error_type": "ValueError"}
    ]


def test_successful_handler_retains_result_and_trace():
    agent = Agent([Tool("lookup", lambda query: query.upper())])
    assert agent.call("lookup", query="book") == "BOOK"
    assert agent.trace == [
        {"tool": "lookup", "arguments": {"query": "book"}, "status": "ok"}
    ]
