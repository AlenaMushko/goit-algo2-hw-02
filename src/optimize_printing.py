from typing import List, Dict
from dataclasses import dataclass

@dataclass
class PrintJob:
    id: str
    volume: float
    priority: int
    print_time: int

@dataclass
class PrinterConstraints:
    max_volume: float
    max_items: int

def optimize_printing(print_jobs: List[Dict], constraints: Dict) -> Dict:
    """
    optimize printing queue according to priorities and printer constraints.

    Args:
        print_jobs: list of printing jobs.
        constraints: printer constraints.

    Returns:
        dictionary with printing order and total time.
    """
    try:
        jobs = [PrintJob(**job) for job in print_jobs]
        printer = PrinterConstraints(**constraints)
    except TypeError as e:
        raise ValueError(f"invalid input data: {e}") from e

    sorted_jobs_by_priority = sorted(jobs, key=lambda job: job.priority)
    remaining_jobs = list(sorted_jobs_by_priority)

    print_order: List[str] = []
    total_time = 0

    while remaining_jobs:
        batch: List[PrintJob] = []
        batch_volume: float = 0
        
        current_job = remaining_jobs.pop(0)
        batch.append(current_job)
        batch_volume = current_job.volume
        print_order.append(current_job.id)

        while len(batch) < printer.max_items:
            if not remaining_jobs:
                break

            next_job = remaining_jobs.pop(0)
            if batch_volume + next_job.volume <= printer.max_volume:
                batch.append(next_job)
                batch_volume += next_job.volume
                print_order.append(next_job.id)
            else:
                remaining_jobs.insert(0, next_job)
                break

        total_time += max(job.print_time for job in batch)

    return {
        "print_order": print_order,
        "total_time": total_time,
    }
