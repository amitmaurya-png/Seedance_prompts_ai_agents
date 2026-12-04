"""Run a node's independent LLM calls at the same time.

    for scene, reply in run_parallel(ask_for_scene, scenes):
        ...  # handle each result as soon as its call finishes

Up to config.MAX_PARALLEL_CALLS calls run at once (1 = one after another, as
before). Results come back in the order the calls finish, on the calling
thread, so a node can write its checkpoint file after every call without two
threads ever writing it at the same time.

The threads copy the caller's context, so in LangSmith each call still shows up
under the node that made it.
"""

from collections.abc import Callable, Iterable, Iterator
from concurrent.futures import FIRST_COMPLETED, Future, wait

from langsmith.utils import ContextThreadPoolExecutor

from agent import config


def run_parallel[Item, Result](
    work: Callable[[Item], Result], items: Iterable[Item]
) -> Iterator[tuple[Item, Result]]:
    """Yield (item, work(item)) for every item, each as soon as it is done.

    If a call fails, the calls not yet started are cancelled and the error is
    raised once the running ones have finished.
    """
    items = list(items)
    workers = min(max(1, config.MAX_PARALLEL_CALLS), len(items))
    if workers <= 1:
        for item in items:
            yield item, work(item)
        return

    with ContextThreadPoolExecutor(max_workers=workers) as pool:
        running: dict[Future[Result], Item] = {pool.submit(work, item): item for item in items}
        try:
            while running:
                done, _ = wait(running, return_when=FIRST_COMPLETED)
                for future in done:
                    item = running.pop(future)
                    yield item, future.result()
        finally:
            for future in running:
                future.cancel()
