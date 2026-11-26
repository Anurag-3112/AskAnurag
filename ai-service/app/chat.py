
from app.rag import RAGPipeline
import json


def main():
    rag = RAGPipeline()

    print()
    print("=" * 50)
    print("AskAnurag")
    print("Ask me anything about Anurag Kumar.")
    print("Type 'exit' to quit.")
    print("=" * 50)

    while True:
        question = input("\nYou: ").strip()

        if question.lower() in ["exit", "quit"]:
            break

        if not question:
            continue

        try:
            result = rag.ask(question, developer_mode=True)

            print(
                f"\nAnuragAI: "
                f"{result.get('answer', 'No answer generated.')}"
            )

            sources = result.get("sources", [])

            if sources:
                print("\nSources:")

                for index, source in enumerate(sources, 1):
                    source_name = source.get("source", "Unknown")
                    page = source.get("page")
                    score = source.get("score")

                    metadata = []

                    if page is not None:
                        metadata.append(f"page={page}")

                    if score is not None:
                        metadata.append(f"score={score:.3f}")

                    details = ", ".join(metadata)

                    print(
                        f"{index}. {source_name}"
                        f" ({details})"
                        if details else
                        f"{index}. {source_name}"
                    )
            else:
                print("\nNo sources retrieved.")

            # Retrieval and generation debugging
            debug = result.get("debug")

            if debug:
                print("\n" + "=" * 50)
                print("DEBUG INFORMATION")
                print("=" * 50)

                print(
                    json.dumps(
                        debug,
                        indent=2,
                        ensure_ascii=False,
                        default=str
                    )
                )

        except Exception as e:
            print(f"\nError: {e}")


if __name__ == "__main__":
    main()
