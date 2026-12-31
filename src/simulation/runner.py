
from src.algorithms.round_robin import round_robin


def run_simulation(processes, time_quantum):
    """
    Điều phối mô phỏng thuật toán Round Robin.

    Args:
        processes: Danh sách tiến trình đầu vào.
        time_quantum: Khoảng thời gian CPU tối đa mỗi lượt.

    Returns:
        Dictionary chứa Gantt Chart, kết quả từng tiến trình
        và Summary của mô phỏng.
    """

    if not processes:
        raise ValueError("Process list cannot be empty")

    if (
        not isinstance(time_quantum, int)
        or isinstance(time_quantum, bool)
        or time_quantum <= 0
    ):
        raise ValueError("Time Quantum must be a positive integer")

    gantt_chart, process_results = round_robin(
        processes,
        time_quantum
    )

    process_count = len(process_results)

    summary = {
        "ProcessCount": process_count,
        "TimeQuantum": time_quantum,
        "AverageWaitingTime": (
            sum(p["WaitingTime"] for p in process_results)
            / process_count
        ),
        "AverageTurnaroundTime": (
            sum(p["TurnaroundTime"] for p in process_results)
            / process_count
        ),
        "AverageResponseTime": (
            sum(p["ResponseTime"] for p in process_results)
            / process_count
        )
    }

    return {
        "gantt_chart": gantt_chart,
        "process_results": process_results,
        "summary": summary
    }
