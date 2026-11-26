import json
from pathlib import Path

from app.ingestion.index_knowledge import load_all_chunks
from app.rag.retriever import Retriever
from app.rag.keyword_retriever import KeywordRetriever
from app.rag.hybrid_retriever import HybridRetriever


DATASET_PATH = (
    Path(__file__).parent / "dataset.json"
)


def load_dataset():
    with open(
        DATASET_PATH,
        "r",
        encoding="utf-8"
    ) as file:
        return json.load(file)


def evaluate_mode(
    dataset,
    retriever,
    mode_name="Retrieval"
):
    # -----------------------------
    # Positive-query metrics
    # -----------------------------

    total_positive = 0

    hit_at_1_count = 0
    hit_at_3_count = 0

    reciprocal_ranks = []

    failed_positive_queries = []

    # -----------------------------
    # Negative-query metrics
    # -----------------------------

    total_negative = 0
    correct_refusals = 0

    failed_refusal_queries = []

    # -----------------------------
    # Header
    # -----------------------------

    print()
    print("=" * 70)
    print(mode_name)
    print("=" * 70)

    # ======================================================
    # EVALUATE DATASET
    # ======================================================

    for item in dataset:

        question = item["question"]

        expected_sources = item.get(
            "expected_sources",
            []
        )

        should_refuse = item.get(
            "should_refuse",
            False
        )

        # ----------------------------------
        # Retrieval
        # ----------------------------------

        retrieval_output = retriever.retrieve(
            question,
            limit=3
        )

        results = retrieval_output["results"]

        retrieved_sources = [
            result["metadata"]["source"]
            for result in results
        ]

        retrieved_scores = [
            result["score"]
            for result in results
        ]

        # ==================================================
        # NEGATIVE / REFUSAL QUESTIONS
        # ==================================================

        if should_refuse:

            total_negative += 1

            refused = len(results) == 0

            if refused:

                correct_refusals += 1

            else:

                failed_refusal_queries.append({
                    "id": item.get("id"),
                    "question": question,
                    "retrieved_sources":
                        retrieved_sources,
                    "scores":
                        retrieved_scores
                })

            # ----------------------------------
            # Per-query output
            # ----------------------------------

            print()
            print("-" * 70)

            print(
                "ID:",
                item.get("id", "N/A")
            )

            print(
                "Question:",
                question
            )

            print(
                "Expected:",
                "REFUSE"
            )

            print(
                "Retrieved:",
                retrieved_sources
            )

            if retrieved_scores:

                print(
                    "Scores:",
                    [
                        round(score, 4)
                        for score
                        in retrieved_scores
                    ]
                )

            print(
                "Result:",
                "PASS"
                if refused
                else "FAIL"
            )

            # Negative queries should not affect
            # Hit@K or MRR.
            continue

        # ==================================================
        # POSITIVE QUESTIONS
        # ==================================================

        total_positive += 1

        # -----------------------------
        # Hit@1
        # -----------------------------

        hit_at_1 = (
            len(retrieved_sources) > 0
            and retrieved_sources[0]
            in expected_sources
        )

        if hit_at_1:
            hit_at_1_count += 1

        # -----------------------------
        # Hit@3
        # -----------------------------

        hit_at_3 = any(
            source in expected_sources
            for source
            in retrieved_sources[:3]
        )

        if hit_at_3:
            hit_at_3_count += 1

        # -----------------------------
        # Reciprocal Rank
        # -----------------------------

        rank = None

        for index, source in enumerate(
            retrieved_sources,
            start=1
        ):

            if source in expected_sources:

                rank = index
                break

        reciprocal_rank = (
            1 / rank
            if rank is not None
            else 0
        )

        reciprocal_ranks.append(
            reciprocal_rank
        )

        # -----------------------------
        # Save positive failures
        # -----------------------------

        if not hit_at_3:

            failed_positive_queries.append({
                "id": item.get("id"),
                "question": question,
                "expected_sources":
                    expected_sources,
                "retrieved_sources":
                    retrieved_sources,
                "scores":
                    retrieved_scores
            })

        # -----------------------------
        # Per-query output
        # -----------------------------

        print()
        print("-" * 70)

        print(
            "ID:",
            item.get("id", "N/A")
        )

        print(
            "Question:",
            question
        )

        print(
            "Expected:",
            expected_sources
        )

        print(
            "Retrieved:",
            retrieved_sources
        )

        if retrieved_scores:

            print(
                "Scores:",
                [
                    round(score, 4)
                    for score
                    in retrieved_scores
                ]
            )

        print(
            "Hit@1:",
            "PASS"
            if hit_at_1
            else "FAIL"
        )

        print(
            "Hit@3:",
            "PASS"
            if hit_at_3
            else "FAIL"
        )

        print(
            "Rank:",
            rank
            if rank is not None
            else "Not Found"
        )

        print(
            "Reciprocal Rank:",
            f"{reciprocal_rank:.3f}"
        )

    # ======================================================
    # FINAL METRICS
    # ======================================================

    hit_at_1_rate = (
        hit_at_1_count
        / total_positive
        if total_positive
        else 0
    )

    hit_at_3_rate = (
        hit_at_3_count
        / total_positive
        if total_positive
        else 0
    )

    mrr = (
        sum(reciprocal_ranks)
        / len(reciprocal_ranks)
        if reciprocal_ranks
        else 0
    )

    refusal_accuracy = (
        correct_refusals
        / total_negative
        if total_negative
        else 0
    )

    # ======================================================
    # MODE SUMMARY
    # ======================================================

    print()
    print("=" * 70)
    print(f"{mode_name} - SUMMARY")
    print("=" * 70)

    print(
        f"Positive Questions: "
        f"{total_positive}"
    )

    print(
        f"Hit Rate@1: "
        f"{hit_at_1_rate:.2%}"
    )

    print(
        f"Hit Rate@3: "
        f"{hit_at_3_rate:.2%}"
    )

    print(
        f"MRR: "
        f"{mrr:.3f}"
    )

    print()

    print(
        f"Negative Questions: "
        f"{total_negative}"
    )

    print(
        f"Correct Refusals: "
        f"{correct_refusals}"
    )

    print(
        f"Refusal Accuracy: "
        f"{refusal_accuracy:.2%}"
    )

    # ======================================================
    # FAILED POSITIVE QUERIES
    # ======================================================

    if failed_positive_queries:

        print()
        print("=" * 70)
        print(
            f"FAILED RETRIEVAL QUERIES - "
            f"{mode_name}"
        )
        print("=" * 70)

        for failure in failed_positive_queries:

            print()

            print(
                "ID:",
                failure["id"]
            )

            print(
                "Question:",
                failure["question"]
            )

            print(
                "Expected:",
                failure["expected_sources"]
            )

            print(
                "Retrieved:",
                failure["retrieved_sources"]
            )

            print(
                "Scores:",
                [
                    round(score, 4)
                    for score
                    in failure["scores"]
                ]
            )

    # ======================================================
    # FAILED REFUSAL QUERIES
    # ======================================================

    if failed_refusal_queries:

        print()
        print("=" * 70)
        print(
            f"FAILED REFUSAL QUERIES - "
            f"{mode_name}"
        )
        print("=" * 70)

        for failure in failed_refusal_queries:

            print()

            print(
                "ID:",
                failure["id"]
            )

            print(
                "Question:",
                failure["question"]
            )

            print(
                "Retrieved:",
                failure["retrieved_sources"]
            )

            print(
                "Scores:",
                [
                    round(score, 4)
                    for score
                    in failure["scores"]
                ]
            )

    # ======================================================
    # RETURN RESULTS
    # ======================================================

    return {
        "mode": mode_name,
        "positive_questions":
            total_positive,
        "negative_questions":
            total_negative,
        "hit_at_1":
            hit_at_1_rate,
        "hit_at_3":
            hit_at_3_rate,
        "mrr":
            mrr,
        "refusal_accuracy":
            refusal_accuracy
    }


def print_comparison(
    semantic,
    hybrid
):
    print()
    print("=" * 70)
    print("HYBRID RETRIEVAL EXPERIMENT")
    print("=" * 70)

    print(
        f"{'Metric':<22}"
        f"{'Semantic':>20}"
        f"{'Hybrid':>20}"
    )

    print("-" * 62)

    print(
        f"{'Hit@1':<22}"
        f"{semantic['hit_at_1']:>19.2%}"
        f"{hybrid['hit_at_1']:>20.2%}"
    )

    print(
        f"{'Hit@3':<22}"
        f"{semantic['hit_at_3']:>19.2%}"
        f"{hybrid['hit_at_3']:>20.2%}"
    )

    print(
        f"{'MRR':<22}"
        f"{semantic['mrr']:>20.3f}"
        f"{hybrid['mrr']:>20.3f}"
    )

    print(
        f"{'Refusal Accuracy':<22}"
        f"{semantic['refusal_accuracy']:>19.2%}"
        f"{hybrid['refusal_accuracy']:>20.2%}"
    )

    print("=" * 70)

    # ----------------------------------
    # Metric deltas
    # ----------------------------------

    print()
    print("CHANGE FROM SEMANTIC -> HYBRID")
    print("-" * 70)

    print(
        f"Hit@1: "
        f"{hybrid['hit_at_1'] - semantic['hit_at_1']:+.2%}"
    )

    print(
        f"Hit@3: "
        f"{hybrid['hit_at_3'] - semantic['hit_at_3']:+.2%}"
    )

    print(
        f"MRR: "
        f"{hybrid['mrr'] - semantic['mrr']:+.3f}"
    )

    print(
        f"Refusal Accuracy: "
        f"{hybrid['refusal_accuracy'] - semantic['refusal_accuracy']:+.2%}"
    )

    print("=" * 70)


def evaluate():
    dataset = load_dataset()

    print()
    print("=" * 70)
    print("AskAnurag Retrieval Evaluation")
    print("=" * 70)

    # ======================================================
    # EXPERIMENT 1:
    # Semantic / vector retrieval
    # ======================================================

    vector_retriever = Retriever()

    semantic_results = evaluate_mode(
        dataset=dataset,
        retriever=vector_retriever,
        mode_name="SEMANTIC SEARCH"
    )

    # ======================================================
    # EXPERIMENT 2:
    # Hybrid retrieval
    # ======================================================

    chunks = load_all_chunks()

    keyword_retriever = KeywordRetriever(chunks=chunks)

    hybrid_retriever = HybridRetriever(
        vector_retriever=vector_retriever,
        keyword_retriever=keyword_retriever
    )

    hybrid_results = evaluate_mode(
        dataset=dataset,
        retriever=hybrid_retriever,
        mode_name="HYBRID SEARCH"
    )

    # ======================================================
    # SIDE-BY-SIDE COMPARISON
    # ======================================================

    print_comparison(
        semantic_results,
        hybrid_results
    )


if __name__ == "__main__":
    evaluate()