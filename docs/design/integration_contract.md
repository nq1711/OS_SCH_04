# Integration Contract - OS_SCH_04

## 1. Input Data

Dữ liệu đầu vào được đọc từ CSV.

Các cột bắt buộc:
- ProcessID: Mã tiến trình.
- ArrivalTime: Thời điểm tiến trình đến.
- BurstTime: Tổng thời gian CPU cần sử dụng.

Ví dụ:

| ProcessID | ArrivalTime | BurstTime |
|---|---:|---:|
| P1 | 0 | 5 |
| P2 | 1 | 3 |

## 2. Algorithm Output

### Gantt Chart

Mỗi lần CPU thực thi một tiến trình được biểu diễn:

{
    "ProcessID": "P1",
    "Start": 0,
    "End": 2
}

### Process Results

Mỗi tiến trình có các thông tin:

- ProcessID
- CompletionTime
- TurnaroundTime
- WaitingTime
- ResponseTime

## 3. Simulation Summary

Thông tin thống kê mô phỏng:

- ContextSwitchCount
- ContextSwitchCost
- OverheadTime

## 4. Module Responsibilities

- utils: Đọc và xử lý dữ liệu CSV.
- algorithms: Cài đặt thuật toán Round Robin.
- simulation: Mô phỏng và thống kê Context Switch, Overhead.
- gui: Giao diện người dùng.
- models: Cấu trúc dữ liệu dùng chung.

## 5. Integration Rules

- Các module phải sử dụng thống nhất tên trường dữ liệu.
- Không tự ý thay đổi cấu trúc dữ liệu đầu vào và đầu ra.
- GUI không tự cài đặt thuật toán Round Robin.
- Khi cần thay đổi quy ước, phải trao đổi với nhóm trước.