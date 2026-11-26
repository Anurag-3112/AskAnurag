
from app.rag.retriever import Retriever


def main():
    retriever = Retriever()

    print("=" * 55)
    print("AskAnurag - Retrieval Diagnostics")
    print("Type 'exit' to quit.")
    print("=" * 55)

    while True:
        query = input("\nAsk something: ").strip()

        if query.lower() in ["exit", "quit"]:
            break

        if not query:
            continue

        try:
            output = retriever.retrieve(query)

            results = output.get("results", [])

            print(f"\nQuery: {query}")
            print(f"Retrieved chunks: {len(results)}")
            print(
                f"Retrieval latency: "
                f"{output.get('retrieval_latency_ms')} ms"
            )

            if not results:
                print("\nNo relevant chunks found.")
                continue

            print("\nRetrieved chunks:")

            for index, result in enumerate(results, start=1):
                metadata = result.get("metadata", {})

                print(f"\n--- Result {index} ---")
                print(f"Score: {result.get('score')}")
                print(f"Source: {metadata.get('source')}")
                print(f"Project: {metadata.get('project')}")
                print(f"Section: {metadata.get('section')}")
                print(f"Document type: {metadata.get('document_type')}")
                print(f"Text:\n{result.get('text', '')}")
                print("-" * 55)

        except Exception as error:
            print(f"\nRetrieval error: {error}")


if __name__ == "__main__":
    main()
