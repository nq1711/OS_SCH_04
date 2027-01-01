
import pytest

from src.simulation.runner import run_simulation


def test_run_simulation_basic():
    processes = [
        {"ProcessID": "P1", "ArrivalTime": 0, "BurstTime": 5},
        {"ProcessID": "P2", "ArrivalTime": 1, "BurstTime": 3},
    ]

    result = run_simulation(processes, 2)

    assert "gantt_chart" in result
    assert "process_results" in result

    assert result["gantt_chart"] == [
        {"ProcessID": "P1", "Start": 0, "End": 2},
        {"ProcessID": "P2", "Start": 2, "End": 4},
        {"ProcessID": "P1", "Start": 4, "End": 6},
        {"ProcessID": "P2", "Start": 6, "End": 7},
        {"ProcessID": "P1", "Start": 7, "End": 8},
    ]

    assert len(result["process_results"]) == 2


def test_run_simulation_empty_processes():
    with pytest.raises(ValueError):
        run_simulation([], 2)


def test_run_simulation_invalid_time_quantum():
    processes = [
        {"ProcessID": "P1", "ArrivalTime": 0, "BurstTime": 5},
    ]

    with pytest.raises(ValueError):
        run_simulation(processes, 0)

@pytest.mark.parametrize("time_quantum", [-1, 2.5, True, 0])
def test_run_simulation_invalid_time_quantum_values(time_quantum):
    processes = [
        {"ProcessID": "P1", "ArrivalTime": 0, "BurstTime": 5},
    ]

    with pytest.raises(ValueError):
        run_simulation(processes, time_quantum)

def test_run_simulation_single_process():
    processes = [
        {"ProcessID": "P1", "ArrivalTime": 0, "BurstTime": 5},
    ]

    result = run_simulation(processes, 2)

    assert result["gantt_chart"] == [
        {"ProcessID": "P1", "Start": 0, "End": 2},
        {"ProcessID": "P1", "Start": 2, "End": 4},
        {"ProcessID": "P1", "Start": 4, "End": 5},
    ]

    assert result["process_results"] == [
        {
            "ProcessID": "P1",
            "CompletionTime": 5,
            "TurnaroundTime": 5,
            "WaitingTime": 0,
            "ResponseTime": 0,
        }
    ]

def test_run_simulation_same_arrival_time():
    processes = [
        {"ProcessID": "P1", "ArrivalTime": 0, "BurstTime": 3},
        {"ProcessID": "P2", "ArrivalTime": 0, "BurstTime": 2},
        {"ProcessID": "P3", "ArrivalTime": 0, "BurstTime": 1},
    ]

    result = run_simulation(processes, 2)

    assert result["gantt_chart"] == [
        {"ProcessID": "P1", "Start": 0, "End": 2},
        {"ProcessID": "P2", "Start": 2, "End": 4},
        {"ProcessID": "P3", "Start": 4, "End": 5},
        {"ProcessID": "P1", "Start": 5, "End": 6},
    ]

def test_run_simulation_summary():
    processes = [
        {"ProcessID": "P1", "ArrivalTime": 0, "BurstTime": 5},
        {"ProcessID": "P2", "ArrivalTime": 1, "BurstTime": 3},
    ]

    result = run_simulation(processes, 2)

    assert result["summary"] == {
        "ProcessCount": 2,
        "TimeQuantum": 2,
        "AverageWaitingTime": 3.0,
        "AverageTurnaroundTime": 7.0,
        "AverageResponseTime": 0.5,
    }

def test_run_simulation_time_quantum_greater_than_burst_time():
    processes = [
        {"ProcessID": "P1", "ArrivalTime": 0, "BurstTime": 3},
        {"ProcessID": "P2", "ArrivalTime": 1, "BurstTime": 2},
    ]

    result = run_simulation(processes, 8)

    assert result["gantt_chart"] == [
        {"ProcessID": "P1", "Start": 0, "End": 3},
        {"ProcessID": "P2", "Start": 3, "End": 5},
    ]

    assert result["process_results"] == [
        {
            "ProcessID": "P1",
            "CompletionTime": 3,
            "TurnaroundTime": 3,
            "WaitingTime": 0,
            "ResponseTime": 0,
        },
        {
            "ProcessID": "P2",
            "CompletionTime": 5,
            "TurnaroundTime": 4,
            "WaitingTime": 2,
            "ResponseTime": 2,
        },
    ]