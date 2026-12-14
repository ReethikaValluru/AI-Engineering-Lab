from demo import review

def test_security_and_quality_findings():
    findings = review("try:\n eval(x)\nexcept:\n pass")
    assert {f["rule"] for f in findings} == {"PY001", "SEC001"}

def test_invalid_python_is_reported():
    findings = review("x = 1\nif x:\n")
    assert len(findings) == 1
    assert findings[0]["rule"] == "PY000"
    assert findings[0]["line"] == 2
    assert findings[0]["message"].startswith("Cannot parse Python:")

def test_valid_python_without_findings():
    assert review("answer = 42") == []

def test_source_is_not_executed():
    assert review("raise RuntimeError('never executed')") == []
