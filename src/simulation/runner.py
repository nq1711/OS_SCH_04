
from src.algorithms.round_robin import round_robin

def run_simulation(processes, time_quantum):
    """
    Điều phối mô phỏng Round Robin.

    Args:
        processes: Danh sách tiến trình đầu vào.
        time_quantum: Khoảng thời gian CPU tối đa mỗi lượt.

    Returns:
        Dictionary chứa Gantt Chart và kết quả từng tiến trình.
    """

    if not processes:
        raise ValueError("Process list cannot be empty")

    if time_quantum <= 0:
        raise ValueError("Time Quantum must be greater than 0")

    gantt_chart, process_results = round_robin(
        processes,
        time_quantum
    )

    return {
        "gantt_chart": gantt_chart,
        "process_results": process_results
    }
