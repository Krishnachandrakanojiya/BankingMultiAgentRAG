import argparse
import asyncio
import json

from app.orchestration.banking_orchestrator import (
    EnhancedBankingSequentialOrchestration
)


async def run_demo():
    orchestrator = EnhancedBankingSequentialOrchestration()

    query = (
        "Customer wants a home renovation loan and has a recent high-value "
        "international transaction. Analyze fraud, loan eligibility, risk, "
        "and support needs."
    )

    report = await orchestrator.process_query(
        customer_id="CUST1001",
        query=query
    )

    print("\nENHANCED BANKING MULTI-AGENT RAG SYSTEM")
    print("=" * 70)
    print(json.dumps(report.model_dump(mode="json"), indent=2))


async def run_test():
    test_queries = [
        "Check fraud risk for recent international transaction.",
        "Evaluate loan eligibility for premium customer.",
        "Customer has an issue with card transaction.",
        "Analyze overall risk and compliance for loan request."
    ]

    for index, query in enumerate(test_queries, start=1):
        orchestrator = EnhancedBankingSequentialOrchestration()

        print(f"\nTEST CASE {index}")
        print("-" * 70)

        report = await orchestrator.process_query(
            customer_id="CUST1001",
            query=query
        )

        print("Executive Summary:", report.executive_summary)
        print("Activated Agents:", report.activated_agents)
        print("Final Recommendation:", report.final_recommendation)
        print("Total Processing Time:", report.total_processing_time_seconds)


async def run_all():
    await run_demo()
    await run_test()


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--demo",
        action="store_true",
        help="Run demo banking analysis"
    )

    parser.add_argument(
        "--test",
        action="store_true",
        help="Run test banking scenarios"
    )

    parser.add_argument(
        "--all",
        action="store_true",
        help="Run demo and test scenarios"
    )

    args = parser.parse_args()

    if args.demo:
        asyncio.run(run_demo())
    elif args.test:
        asyncio.run(run_test())
    elif args.all:
        asyncio.run(run_all())
    else:
        asyncio.run(run_demo())


if __name__ == "__main__":
    main()