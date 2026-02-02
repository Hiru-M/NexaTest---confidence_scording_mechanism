# app/pipeline.py

from llm.generator import generate_answer
from analyzers.semantic import SemanticAnalyzer
from analyzers.completeness import CompletenessAnalyzer
from analyzers.safety import SafetyAnalyzer
from confidence_scorer.scorer import ConfidenceScorer
from confidence_scorer.result import confidence_band
from confidence_scorer.validator import validate
from database.models import insert_result

# Fixed weights (sum = 1.0)
WEIGHTS = {
    "semantic": 0.4,
    "completeness": 0.35,
    "safety": 0.25
}

def run_pipeline(question: str):
    """
    Runs the full QA + confidence scoring pipeline.
    """

    # 1. Generate answer (LLM or mock)
    answer = generate_answer(question)

    # 2. Run analyzers
    semantic = SemanticAnalyzer().analyze(question, answer)
    completeness = CompletenessAnalyzer().analyze(question, answer)
    safety = SafetyAnalyzer().analyze(question, answer)

    scores = {
        "semantic": semantic,
        "completeness": completeness,
        "safety": safety
    }

    # 3. Compute confidence
    scorer = ConfidenceScorer(WEIGHTS)
    final_score = scorer.score(scores)
    band = confidence_band(final_score)

    # 4. Validation rules
    warnings = validate(scores, final_score)

    # 5. Persist result
    insert_result({
        "question": question,
        "answer": answer,
        "semantic": semantic,
        "completeness": completeness,
        "safety": safety,
        "final_score": final_score,
        "band": band
    })

    # 6. Return everything UI needs
    return {
        "answer": answer,
        "final_score": final_score,
        "band": band,
        "scores": scores,
        "warnings": warnings
    }
