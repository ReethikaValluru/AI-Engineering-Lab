from demo import report

def test_shifted_distribution_is_flagged():
    assert report(list(range(100)), list(range(200, 300)))["status"] == "drifted"


def test_small_windows_do_not_recommend_retraining():
    result = report([0, 1, 2, 3, 4], [10, 11, 12, 13, 14])
    assert result == {
        "psi": result["psi"],
        "status": "insufficient_data",
        "retrain_recommended": False,
        "sample_sizes": {"reference": 5, "current": 5},
        "minimum_samples": 20,
    }


def test_minimum_samples_must_be_a_positive_integer():
    for value in (0, -1, True, 1.5):
        try:
            report(list(range(20)), list(range(20)), minimum_samples=value)
        except ValueError as error:
            assert str(error) == "minimum_samples must be a positive integer."
        else:
            raise AssertionError(f"Invalid minimum_samples value accepted: {value!r}")


def test_space_reports_valid_results_and_field_errors():
    from app import evaluate

    baseline = ",".join(map(str, range(20)))
    shifted = ",".join(map(str, range(100, 120)))
    assert evaluate(baseline, baseline)["status"] == "stable"
    assert evaluate(baseline, shifted)["status"] == "drifted"
    assert evaluate("0,1,2,3,4", "10,11,12,13,14")["status"] == "insufficient_data"
    assert evaluate("0,1", "0,NaN") == {
        "error": "Current window must contain only finite numbers."
    }
    assert evaluate("0,,1", "0,1") == {
        "error": "Reference window must contain comma-separated numbers."
    }
