# tests/test_grades.py — Student Grade Calculator Tests

import pytest
from grades import (
    validate_score,
    calculate_letter_grade,
    is_passing,
    calculate_average,
    calculate_gpa,
    calculate_scores_gpa,
    format_performance,
    get_student_summary,
)


# ── validate_score ───────────────────────────────────────────────────────────

def test_validate_score_accepts_valid_score() -> None:
    """A score inside the range is accepted."""
    validate_score(75.0)


def test_validate_score_accepts_range_limits() -> None:
    """Scores of exactly 0 and 100 are accepted."""
    validate_score(0)
    validate_score(100)


@pytest.mark.parametrize("score", [-0.1, 100.1])
def test_validate_score_out_of_range_raises(score: float) -> None:
    """Scores just outside the range raise ValueError."""
    with pytest.raises(ValueError, match="between 0 and 100"):
        validate_score(score)


# ── calculate_letter_grade ─────────────────────────────────────────────────

def test_calculate_letter_grade_A() -> None:
    """A score of 95 earns an A."""
    assert calculate_letter_grade(95) == "A"


def test_calculate_letter_grade_B() -> None:
    """A score of 85 earns a B."""
    assert calculate_letter_grade(85) == "B"


def test_calculate_letter_grade_F() -> None:
    """A score of 50 earns an F."""
    assert calculate_letter_grade(50) == "F"


def test_calculate_letter_grade_boundary_exactly_90() -> None:
    """A score of exactly 90 earns an A."""
    assert calculate_letter_grade(90) == "A"


def test_calculate_letter_grade_invalid_above_100() -> None:
    """A score above 100 raises ValueError."""
    with pytest.raises(ValueError):
        calculate_letter_grade(110)


def test_calculate_letter_grade_invalid_negative() -> None:
    """A negative score raises ValueError."""
    with pytest.raises(ValueError):
        calculate_letter_grade(-5)


@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (100, "A"), (89.9, "B"), (80, "B"), (79.9, "C"), (70, "C"),
        (69.9, "D"), (60, "D"), (59.9, "F"), (0, "F"),
    ],
)
def test_calculate_letter_grade_limits(score: float, expected: str) -> None:
    """Scores on each side of every threshold earn the right grade."""
    assert calculate_letter_grade(score) == expected


# ── is_passing ─────────────────────────────────────────────────────────────

def test_is_passing_above_threshold_returns_true() -> None:
    """A score well above 60 passes."""
    assert is_passing(75.0) is True


def test_is_passing_below_threshold_returns_false() -> None:
    """A score well below 60 does not pass."""
    assert is_passing(45.0) is False


def test_is_passing_boundary_exactly_60() -> None:
    """A score of exactly 60 passes."""
    assert is_passing(60.0) is True


def test_is_passing_boundary_just_below_60() -> None:
    """A score just below 60 does not pass."""
    assert is_passing(59.9) is False


def test_is_passing_minimum_and_maximum_scores() -> None:
    """The lowest and highest allowed scores are accepted."""
    assert is_passing(0) is False
    assert is_passing(100) is True


def test_is_passing_invalid_above_100_raises() -> None:
    """A score above 100 raises ValueError."""
    with pytest.raises(ValueError):
        is_passing(100.1)


def test_is_passing_invalid_negative_raises() -> None:
    """A negative score raises ValueError."""
    with pytest.raises(ValueError):
        is_passing(-1)


# ── calculate_average ──────────────────────────────────────────────────────

def test_calculate_average_returns_correct_value() -> None:
    """The average of several scores is correct."""
    assert calculate_average([80, 90, 70]) == 80.0


def test_calculate_average_single_score() -> None:
    """The average of one score is that score."""
    assert calculate_average([100]) == 100.0


def test_calculate_average_empty_list_raises() -> None:
    """An empty list raises ValueError."""
    with pytest.raises(ValueError):
        calculate_average([])


# ── calculate_gpa ──────────────────────────────────────────────────────────

def test_calculate_gpa_all_A() -> None:
    """All A grades give a 4.0 GPA."""
    assert calculate_gpa(["A", "A", "A"]) == 4.0


def test_calculate_gpa_mixed_grades() -> None:
    """Mixed grades give the average of their points."""
    assert calculate_gpa(["A", "B", "C"]) == 3.0


def test_calculate_gpa_empty_list_raises() -> None:
    """An empty list raises ValueError."""
    with pytest.raises(ValueError):
        calculate_gpa([])


def test_calculate_gpa_invalid_grade_raises() -> None:
    """An unknown letter grade raises ValueError."""
    with pytest.raises(ValueError):
        calculate_gpa(["A", "X", "B"])


# ── calculate_scores_gpa ─────────────────────────────────────────────────────

def test_calculate_scores_gpa_mixed_scores() -> None:
    """Scores are converted to letter grades and averaged."""
    assert calculate_scores_gpa([95, 85, 75]) == 3.0


def test_calculate_scores_gpa_rounds_to_two_decimals() -> None:
    """A GPA that does not divide evenly is rounded."""
    assert calculate_scores_gpa([95, 95, 85]) == 3.67


@pytest.mark.parametrize("scores", [[], [95, 101]])
def test_calculate_scores_gpa_invalid_raises(scores: list[float]) -> None:
    """Empty or out-of-range scores raise ValueError."""
    with pytest.raises(ValueError):
        calculate_scores_gpa(scores)


# ── format_performance ───────────────────────────────────────────────────────

def test_format_performance_multiple_scores() -> None:
    """Every line of the performance section is correct."""
    assert format_performance([90, 85, 92]) == (
        "  Scores:  [90, 85, 92]\n"
        "  Average: 89.0\n"
        "  Grade:   B\n"
        "  GPA:     3.67"
    )


def test_format_performance_single_score() -> None:
    """A single score is its own average."""
    assert "Average: 60.0\n  Grade:   D" in format_performance([60])


@pytest.mark.parametrize("scores", [[], [50, 101]])
def test_format_performance_invalid_raises(scores: list[float]) -> None:
    """Empty or out-of-range scores raise ValueError."""
    with pytest.raises(ValueError):
        format_performance(scores)


# ── get_student_summary ────────────────────────────────────────────────────

def test_get_student_summary_contains_name() -> None:
    """The summary includes the student's name."""
    result = get_student_summary("Alice", [90, 85, 92])
    assert "Alice" in result


def test_get_student_summary_blank_name_raises() -> None:
    """A blank name raises ValueError."""
    with pytest.raises(ValueError):
        get_student_summary("  ", [90, 85])


def test_get_student_summary_empty_scores_raises() -> None:
    """An empty scores list raises ValueError."""
    with pytest.raises(ValueError):
        get_student_summary("Bob", [])


def test_get_student_summary_single_score_full_output() -> None:
    """The whole report is correct for a single score."""
    assert get_student_summary("Bob", [75]) == (
        "Student Report\n"
        "  Name:    Bob\n"
        "  Scores:  [75]\n"
        "  Average: 75.0\n"
        "  Grade:   C\n"
        "  GPA:     2.0"
    )
