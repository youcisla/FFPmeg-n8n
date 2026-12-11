"""Model-assisted shot rubric with provenance and human calibration (P5-2).

An evaluation may recommend, flag or rank a candidate; it can never approve one. Only a
human approval record (shot_state.approve_shot) can do that. Calibration compares an
evaluator against human labels and gates whether its signal may be trusted for triage.
"""

import hashlib
import json

CRITERIA = ("prompt_fidelity", "continuity", "composition", "motion_quality", "artifacts")
PROVENANCE = ("evaluator", "model", "prompt_sha256")
MIN_CONFIDENCE = 0.6
PASS_SCORE = 3


class EvaluationError(ValueError):
    pass


def _score(value, label):
    if isinstance(value, bool) or not isinstance(value, int) or not 1 <= value <= 5:
        raise EvaluationError(label + " must be an integer 1..5")


def _confidence(value, label):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise EvaluationError(label + " must be a number")
    if not 0.0 <= float(value) <= 1.0:
        raise EvaluationError(label + " must be within 0..1")


def validate(evaluation):
    if not isinstance(evaluation, dict):
        raise EvaluationError("evaluation must be an object")
    missing = [key for key in PROVENANCE + ("scores",) if key not in evaluation]
    if missing:
        raise EvaluationError("evaluation missing: " + ", ".join(missing))
    for key in PROVENANCE:
        if not str(evaluation[key]).strip():
            raise EvaluationError(key + " must be a non-empty string")
    scores = evaluation["scores"]
    if not isinstance(scores, dict) or set(scores) != set(CRITERIA):
        raise EvaluationError("scores must cover exactly: " + ", ".join(CRITERIA))
    for criterion in CRITERIA:
        entry = scores[criterion]
        if not isinstance(entry, dict):
            raise EvaluationError(criterion + " must be an object")
        if set(entry) != {"score", "confidence", "rationale"}:
            raise EvaluationError(criterion + " needs score, confidence, rationale")
        _score(entry["score"], criterion + ".score")
        _confidence(entry["confidence"], criterion + ".confidence")
        if not str(entry["rationale"]).strip():
            raise EvaluationError(criterion + ".rationale must be a non-empty string")
    return evaluation


def suggestion(evaluation):
    """Triage only: flag low scores or low confidence. Requires human review, always."""
    validate(evaluation)
    reasons = []
    for criterion in CRITERIA:
        entry = evaluation["scores"][criterion]
        if entry["score"] <= 2:
            reasons.append(f"{criterion} scored {entry['score']}")
        if entry["confidence"] < MIN_CONFIDENCE:
            reasons.append(f"{criterion} confidence {entry['confidence']}")
    return {
        "recommendation": "flag" if reasons else "pass_to_human",
        "requires_human": True,
        "reasons": reasons,
    }


def calibrate(samples, min_samples=8, min_agreement=0.75):
    """Measure an evaluator against human pass/fail labels per criterion.

    A sample is {"evaluation": <valid evaluation>, "human": {criterion: "pass"|"fail"}}.
    """
    if len(samples) < min_samples:
        raise EvaluationError(
            f"calibration needs at least {min_samples} labellable samples, got {len(samples)}")
    agree = 0
    total = 0
    for index, sample in enumerate(samples):
        evaluation = validate(sample.get("evaluation"))
        human = sample.get("human")
        if not isinstance(human, dict) or set(human) != set(CRITERIA):
            raise EvaluationError(f"sample {index}: human labels must cover every criterion")
        for criterion in CRITERIA:
            label = human[criterion]
            if label not in ("pass", "fail"):
                raise EvaluationError(f"sample {index}: {criterion} label must be pass or fail")
            predicted = "pass" if evaluation["scores"][criterion]["score"] >= PASS_SCORE \
                else "fail"
            agree += int(predicted == label)
            total += 1
    agreement = agree / total
    return {
        "samples": len(samples),
        "agreement": round(agreement, 4),
        "passed": agreement >= min_agreement,
        "min_agreement": min_agreement,
    }


def evaluation_sha256(evaluation):
    """Stable identity for an evaluation so a review record can cite the exact one used."""
    validate(evaluation)
    canonical = json.dumps(evaluation, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf8")).hexdigest()
