"""Lesson 05: a small pre-launch responsible-AI audit."""

QUESTIONS = {
    "privacy": "Does the system avoid unnecessary personal data?",
    "fairness": "Was performance checked for different user groups?",
    "transparency": "Does the user know an AI system is involved?",
    "human_review": "Can a person review an important decision?",
    "verification": "Can factual outputs be checked against a source?",
}


def audit(answers: dict[str, bool]) -> dict:
    missing = [key for key in QUESTIONS if not answers.get(key, False)]
    return {
        "ready": not missing,
        "passed": len(QUESTIONS) - len(missing),
        "total": len(QUESTIONS),
        "missing_controls": missing,
        "decision": "review required" if missing else "baseline checks passed",
    }


if __name__ == "__main__":
    print(audit({"privacy": True, "fairness": False, "transparency": True, "human_review": True, "verification": True}))
