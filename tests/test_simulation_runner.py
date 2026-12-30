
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
