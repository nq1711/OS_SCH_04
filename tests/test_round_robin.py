
from src.algorithms.round_robin import round_robin


def test_round_robin_basic():
    processes = [
        {"ProcessID": "P1", "ArrivalTime": 0, "BurstTime": 5},
        {"ProcessID": "P2", "ArrivalTime": 1, "BurstTime": 3},
        {"ProcessID": "P3", "ArrivalTime": 2, "BurstTime": 1},
        {"ProcessID": "P4", "ArrivalTime": 3, "BurstTime": 4},
    ]

    gantt, results = round_robin(processes, 2)

    assert gantt == [
        {"ProcessID": "P1", "Start": 0, "End": 2},
        {"ProcessID": "P2", "Start": 2, "End": 4},
        {"ProcessID": "P3", "Start": 4, "End": 5},
        {"ProcessID": "P1", "Start": 5, "End": 7},
        {"ProcessID": "P4", "Start": 7, "End": 9},
        {"ProcessID": "P2", "Start": 9, "End": 10},
        {"ProcessID": "P1", "Start": 10, "End": 11},
        {"ProcessID": "P4", "Start": 11, "End": 13},
    ]

    assert [p["WaitingTime"] for p in results] == [6, 6, 2, 6]
    assert [p["ResponseTime"] for p in results] == [0, 1, 2, 4]

def test_time_quantum_must_be_positive():
    processes = [
        {"ProcessID": "P1", "ArrivalTime": 0, "BurstTime": 5},
    ]

    try:
        round_robin(processes, 0)
        assert False, "Expected ValueError"
    except ValueError:
        pass

def test_cpu_idle_time():
    processes = [
        {"ProcessID": "P1", "ArrivalTime": 3, "BurstTime": 2},
        {"ProcessID": "P2", "ArrivalTime": 8, "BurstTime": 1},
    ]

    gantt, results = round_robin(processes, 2)

    assert gantt == [
        {"ProcessID": "P1", "Start": 3, "End": 5},
        {"ProcessID": "P2", "Start": 8, "End": 9},
    ]

    assert [p["WaitingTime"] for p in results] == [0, 0]
    assert [p["ResponseTime"] for p in results] == [0, 0]

def test_time_quantum_larger_than_burst():
    processes = [
        {"ProcessID": "P1", "ArrivalTime": 0, "BurstTime": 3},
        {"ProcessID": "P2", "ArrivalTime": 0, "BurstTime": 2},
    ]

    gantt, results = round_robin(processes, 10)

    assert gantt == [
        {"ProcessID": "P1", "Start": 0, "End": 3},
        {"ProcessID": "P2", "Start": 3, "End": 5},
    ]

    assert [p["WaitingTime"] for p in results] == [0, 3]
    assert [p["ResponseTime"] for p in results] == [0, 3]