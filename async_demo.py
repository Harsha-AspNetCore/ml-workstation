import asyncio
import time


async def call_model(question: str) -> str:
    """Stand in for a slow model call over the network."""
    await asyncio.sleep(2)
    return f"Answer to: {question}"


async def main() -> None:
    """Ask two questions at once, and time them."""
    start = time.perf_counter()
    answers = await asyncio.gather(
        call_model("What is a tensor?"),
        call_model("What is a gradient?"),
    )
    print(answers)
    print(f"{time.perf_counter() - start:.1f} seconds")


if __name__ == "__main__":
    asyncio.run(main())
