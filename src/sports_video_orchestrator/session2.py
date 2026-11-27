
import json
import asyncio
import time
from sports_video_orchestrator.session1 import Clip

async def analyze_clip(clip: Clip) -> dict:
    delay = clip.duration_sec/10
    await asyncio.sleep(delay)
    return {
        "id": clip.id,
        "status": "done",
        "simulated_sec": round(delay, 2),
    }
    
async def run_sequential(clips: list[Clip]) -> tuple[list[dict], float]:
    start = time.perf_counter()
    results = []
    for clip in clips:
        result = await analyze_clip(clip)
        results.append(result)
    end = time.perf_counter()
    return results, end - start

async def run_concurrent(clips: list[Clip]) -> tuple[list[dict], float]:
    start = time.perf_counter()
    tasks = [analyze_clip(clip) for clip in clips]
    results = await asyncio.gather(*tasks)
    end = time.perf_counter()
    return results, end - start
    


async def main() -> None:
    clips = [
        Clip("c1", 8.5, "pass"),
        Clip("c2", 12.0, "shot"),
        Clip("c3", 15.5, None),
        Clip("c4", 22.0, "tackle"),
        Clip("c5", 9.0, None),
    ]
    sequential_results, sequential_elapsed = await run_sequential(clips)
    concurrent_results, concurrent_elapsed = await run_concurrent(clips)

    print(f"Sequential: {sequential_elapsed:.2f}s")
    print(f"Concurrent: {concurrent_elapsed:.2f}s")
    print("Sequential results:", sequential_results)
    print("Concurrent results:", concurrent_results)
    
if __name__ == "__main__":
    asyncio.run(main())