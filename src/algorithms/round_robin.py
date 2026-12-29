
from collections import deque


def round_robin(processes, time_quantum):
    """
    Mô phỏng thuật toán Round Robin.

    processes: danh sách tiến trình, mỗi tiến trình gồm:
        ProcessID, ArrivalTime, BurstTime

    time_quantum: khoảng thời gian tối đa một tiến trình
                  được sử dụng CPU trong một lượt.
    """

    if time_quantum <= 0:
        raise ValueError("Time Quantum must be greater than 0")

    processes = sorted(processes, key=lambda p: p["ArrivalTime"])

    remaining = {
        p["ProcessID"]: p["BurstTime"]
        for p in processes
    }

    first_start = {}
    completion = {}
    ready_queue = deque()
    gantt_chart = []

    current_time = 0
    next_process = 0

    while next_process < len(processes) or ready_queue:

        # Đưa các tiến trình đã đến vào Ready Queue
        while (
            next_process < len(processes)
            and processes[next_process]["ArrivalTime"] <= current_time
        ):
            ready_queue.append(processes[next_process])
            next_process += 1

        # CPU rảnh: chuyển thời gian đến lúc tiến trình tiếp theo xuất hiện
        if not ready_queue:
            current_time = processes[next_process]["ArrivalTime"]
            continue

        process = ready_queue.popleft()
        pid = process["ProcessID"]

        # Ghi nhận lần đầu tiên tiến trình được sử dụng CPU
        if pid not in first_start:
            first_start[pid] = current_time

        # Thời gian chạy trong lượt hiện tại
        run_time = min(time_quantum, remaining[pid])

        start_time = current_time
        current_time += run_time
        remaining[pid] -= run_time

        gantt_chart.append({
            "ProcessID": pid,
            "Start": start_time,
            "End": current_time
        })

        # Đưa tiến trình mới đến vào hàng đợi trước khi đưa
        # tiến trình bị ngắt trở lại cuối hàng đợi
        while (
            next_process < len(processes)
            and processes[next_process]["ArrivalTime"] <= current_time
        ):
            ready_queue.append(processes[next_process])
            next_process += 1

        if remaining[pid] > 0:
            ready_queue.append(process)
        else:
            completion[pid] = current_time

    # Tính các chỉ số đánh giá
    results = []

    for process in processes:
        pid = process["ProcessID"]

        arrival = process["ArrivalTime"]
        burst = process["BurstTime"]

        turnaround = completion[pid] - arrival
        waiting = turnaround - burst
        response = first_start[pid] - arrival

        results.append({
            "ProcessID": pid,
            "CompletionTime": completion[pid],
            "TurnaroundTime": turnaround,
            "WaitingTime": waiting,
            "ResponseTime": response
        })

    return gantt_chart, results
