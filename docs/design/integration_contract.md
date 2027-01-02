
# HỢP ĐỒNG TÍCH HỢP - OS_SCH_04

> **Trạng thái:** Dự thảo quy ước tích hợp mục tiêu. Các thành viên phụ trách RR, Context Switch, GUI và CSV cần xác nhận giao diện dữ liệu trước khi chốt hợp đồng. Nội dung tài liệu không đồng nghĩa với việc các chức năng đã được triển khai trong code.

## 1. Dữ liệu đầu vào (Input Data)

Dữ liệu đầu vào được đọc từ tệp CSV.

Các cột bắt buộc:

| Trường | Kiểu dữ liệu | Mô tả |
|---|---|---|
| ProcessID | String | Mã định danh duy nhất của tiến trình |
| ArrivalTime | Integer | Thời điểm tiến trình đến |
| BurstTime | Integer | Tổng thời gian CPU cần để thực thi tiến trình |

### Quy tắc kiểm tra dữ liệu

- ProcessID không được rỗng và phải duy nhất.
- ArrivalTime phải là số nguyên không âm.
- BurstTime phải là số nguyên dương.
- Các tiến trình có cùng ArrivalTime giữ nguyên thứ tự xuất hiện trong CSV.

Ví dụ:

| ProcessID | ArrivalTime | BurstTime |
|---|---:|---:|
| P1 | 0 | 5 |
| P2 | 1 | 3 |

## 2. Giao diện mô phỏng (Simulation Interface)

Hàm điều phối mô phỏng chính:

```python
run_simulation(processes, time_quantum, context_switch_cost=1)
```

Tham số:

- `processes`: Danh sách các tiến trình đầu vào.
- `time_quantum`: Khoảng thời gian CPU tối đa cho mỗi lượt chạy, phải là số nguyên dương.
- `context_switch_cost`: Chi phí chuyển ngữ cảnh, là số nguyên không âm, mặc định bằng 1.

Hàm trả về một dictionary gồm:

```python
{
    "gantt_chart": [...],
    "process_results": [...],
    "summary": {...}
}
```

## 3. Biểu đồ Gantt (Gantt Chart)

Mỗi đoạn trên biểu đồ Gantt phải có trường `Type` để xác định loại hoạt động.

Có đúng ba loại đoạn:

### 3.1. Tiến trình thực thi (PROCESS)

```python
{
    "Type": "PROCESS",
    "ProcessID": "P1",
    "Start": 0,
    "End": 2
}
```

### 3.2. Chuyển ngữ cảnh (CONTEXT_SWITCH)

```python
{
    "Type": "CONTEXT_SWITCH",
    "Start": 2,
    "End": 3
}
```

### 3.3. CPU rảnh (IDLE)

```python
{
    "Type": "IDLE",
    "Start": 0,
    "End": 2
}
```

Quy tắc chung:

- `Start`: Thời điểm bắt đầu đoạn.
- `End`: Thời điểm kết thúc đoạn.
- `Start` và `End` là số nguyên.
- `End` phải lớn hơn `Start`.
- Các đoạn phải được sắp xếp theo thứ tự thời gian và không được chồng lấn.

## 4. Kết quả từng tiến trình (Process Results)

Mỗi tiến trình hoàn thành phải có các thông tin:

| Trường | Ý nghĩa |
|---|---|
| ProcessID | Mã tiến trình |
| CompletionTime | Thời điểm tiến trình hoàn thành |
| TurnaroundTime | Tổng thời gian từ lúc đến đến lúc hoàn thành |
| WaitingTime | Tổng thời gian chờ |
| ResponseTime | Thời gian từ lúc đến đến lần đầu được CPU thực thi |

Công thức:

- `TurnaroundTime = CompletionTime - ArrivalTime`
- `WaitingTime = TurnaroundTime - BurstTime`
- `ResponseTime = FirstStartTime - ArrivalTime`

**Lưu ý:** WaitingTime bao gồm cả thời gian tiến trình phải chờ trong quá trình Context Switch.

## 5. Thống kê mô phỏng (Simulation Summary)

Thông tin thống kê gồm:

| Trường | Ý nghĩa |
|---|---|
| ProcessCount | Tổng số tiến trình |
| TimeQuantum | Giá trị Time Quantum |
| ContextSwitchCost | Chi phí của một lần chuyển ngữ cảnh |
| ContextSwitchCount | Số lần chuyển ngữ cảnh |
| OverheadTime | Tổng thời gian dành cho chuyển ngữ cảnh |
| AverageWaitingTime | Thời gian chờ trung bình |
| AverageTurnaroundTime | Thời gian hoàn thành vòng đời trung bình |
| AverageResponseTime | Thời gian phản hồi trung bình |

Công thức:

`OverheadTime = ContextSwitchCount * ContextSwitchCost`

## 6. Quy tắc Context Switch

1. Không thực hiện Context Switch trước khi tiến trình đầu tiên bắt đầu chạy.
2. Chỉ thực hiện Context Switch khi CPU chuyển từ một tiến trình sang một tiến trình khác.
3. Nếu cùng một tiến trình tiếp tục chạy thì không phát sinh Context Switch.
4. Không thực hiện Context Switch khi CPU chuyển từ trạng thái IDLE sang PROCESS.
5. Không thực hiện Context Switch sau khi tiến trình cuối cùng hoàn thành.
6. Tiến trình tiếp theo được chọn từ Ready Queue trước khi Context Switch bắt đầu.
7. Các tiến trình đến trong thời gian Context Switch được thêm vào cuối Ready Queue, không thay thế tiến trình đã được chọn.
8. Context Switch Cost mặc định bằng 1 đơn vị thời gian.

## 7. Quy tắc Round Robin

1. Ready Queue hoạt động theo nguyên tắc FIFO (First In, First Out).
2. Mỗi tiến trình được sử dụng CPU tối đa trong một khoảng Time Quantum ở mỗi lượt.
3. Nếu tiến trình chưa hoàn thành sau một lượt, tiến trình được đưa về cuối Ready Queue.
4. Khi Time Quantum kết thúc, các tiến trình mới đến được đưa vào Ready Queue trước tiến trình vừa bị ngắt.
5. Các tiến trình có cùng ArrivalTime giữ nguyên thứ tự trong CSV.
6. Time Quantum phải là số nguyên dương.

## 8. Phân công trách nhiệm giữa các module

| Module | Trách nhiệm |
|---|---|
| models | Định nghĩa cấu trúc dữ liệu dùng chung |
| utils | Đọc, kiểm tra và xuất dữ liệu CSV |
| algorithms | Cài đặt thuật toán Round Robin |
| simulation | Điều phối mô phỏng, xử lý Context Switch và tính toán chỉ số |
| gui | Xây dựng giao diện và xử lý tương tác người dùng |

GUI phải gọi module simulation để thực hiện mô phỏng, không tự cài đặt lại thuật toán Round Robin.

## 9. Quy tắc tích hợp

1. Tất cả module phải sử dụng thống nhất tên trường và kiểu dữ liệu.
2. Các module phải tuân thủ cấu trúc dữ liệu đầu vào và đầu ra đã thống nhất.
3. Không tự ý thay đổi cấu trúc dữ liệu dùng chung hoặc quy tắc lập lịch.
4. Nếu cần thay đổi giao diện hàm hoặc quy tắc xử lý, thành viên đề xuất phải trao đổi với nhóm.
5. Sau khi thống nhất thay đổi, cập nhật tài liệu này và thông báo cho các thành viên trước khi tích hợp.
6. Mỗi thành viên làm việc trên branch riêng và tạo Pull Request vào branch `develop`.
7. Code cần được kiểm tra và chạy test trước khi merge.
8. Branch `main` chỉ chứa phiên bản ổn định đã được tích hợp và kiểm thử.


## 10. Quy ước dữ liệu đầu ra CSV (CSV Output)

Sau khi mô phỏng hoàn tất, hệ thống hỗ trợ xuất ba tệp CSV:

### 10.1. Gantt Chart (`gantt_chart.csv`)

Lưu các đoạn hoạt động của CPU theo thứ tự thời gian.

Các cột:

| Trường | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|
| Type | String | PROCESS, CONTEXT_SWITCH hoặc IDLE |
| ProcessID | String | Mã tiến trình; để trống nếu không phải PROCESS |
| Start | Integer | Thời điểm bắt đầu |
| End | Integer | Thời điểm kết thúc |

### 10.2. Process Results (`process_results.csv`)

Lưu kết quả thực thi của từng tiến trình.

Các cột:

| Trường | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|
| ProcessID | String | Mã tiến trình |
| CompletionTime | Integer | Thời điểm hoàn thành |
| TurnaroundTime | Integer | Tổng thời gian hoàn thành vòng đời |
| WaitingTime | Integer | Tổng thời gian chờ |
| ResponseTime | Integer | Thời gian phản hồi |

### 10.3. Simulation Summary (`simulation_summary.csv`)

Lưu các chỉ số tổng hợp của lần mô phỏng.

Các cột:

| Trường | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|
| ProcessCount | Integer | Tổng số tiến trình |
| TimeQuantum | Integer | Giá trị Time Quantum |
| ContextSwitchCost | Integer | Chi phí một lần chuyển ngữ cảnh |
| ContextSwitchCount | Integer | Số lần chuyển ngữ cảnh |
| OverheadTime | Integer | Tổng thời gian chuyển ngữ cảnh |
| AverageWaitingTime | Float | Thời gian chờ trung bình |
| AverageTurnaroundTime | Float | Thời gian hoàn thành vòng đời trung bình |
| AverageResponseTime | Float | Thời gian phản hồi trung bình |

### 10.4. Quy tắc xuất dữ liệu

1. Tên cột trong CSV phải thống nhất với dữ liệu trả về từ module simulation.
2. Dữ liệu Gantt Chart phải giữ nguyên thứ tự thời gian.
3. Các giá trị số phải được xuất đúng kiểu dữ liệu và không bị chuyển thành chuỗi không cần thiết.
4. Ba tệp CSV phải tương ứng với cùng một lần mô phỏng.
