
# OS_SCH_04 – Round Robin CPU Scheduling Simulator

## 1. Giới thiệu dự án

OS_SCH_04 là dự án mô phỏng thuật toán lập lịch CPU Round Robin trong môn Hệ điều hành.

Chương trình mô phỏng cách các tiến trình được đưa vào Ready Queue và luân phiên sử dụng CPU theo một khoảng thời gian giới hạn gọi là Time Quantum.

Dự án tập trung nghiên cứu ảnh hưởng của Time Quantum đến hiệu suất lập lịch thông qua các chỉ số:

- Response Time (Thời gian đáp ứng).
- Waiting Time (Thời gian chờ).
- Turnaround Time (Thời gian hoàn thành).
- Context Switch Overhead (Chi phí chuyển đổi ngữ cảnh).

## 2. Mục tiêu

- Mô phỏng hoạt động của thuật toán Round Robin.
- Minh họa Ready Queue và Context Switch.
- Thử nghiệm với nhiều giá trị Time Quantum.
- So sánh và phân tích các chỉ số hiệu suất.
- Trực quan hóa quá trình thực thi bằng giao diện đồ họa.

## 3. Công nghệ sử dụng

| Công nghệ | Vai trò |
|---|---|
| Python 3.12 | Ngôn ngữ lập trình chính |
| PySide6 | Xây dựng giao diện Desktop GUI |
| Matplotlib | Trực quan hóa biểu đồ Gantt |
| Pytest | Kiểm thử chương trình |
| Git & GitHub | Quản lý mã nguồn và làm việc nhóm |
| CSV | Lưu trữ dữ liệu đầu vào và đầu ra |

## 4. Yêu cầu hệ thống

- Windows 10 hoặc Windows 11.
- Python 3.12 trở lên.
- Git.
- Visual Studio Code (khuyến nghị).

Các thư viện Python được liệt kê trong file `requirements.txt`.

## 5. Cài đặt dự án

### Bước 1: Clone repository

```bash
git clone https://github.com/nq1711/OS_SCH_04.git
cd OS_SCH_04
```

### Bước 2: Tạo môi trường ảo

```bash
python -m venv .venv
```

### Bước 3: Kích hoạt môi trường ảo

Trên Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Bước 4: Cài đặt thư viện

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Bước 5: Chạy chương trình

```bash
python src/main.py
```

## 6. Định dạng dữ liệu CSV

### 6.1. File đầu vào

Chương trình sử dụng file CSV chứa thông tin các tiến trình cần mô phỏng.

Tên file mẫu: `input/processes.csv`

| Cột | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|
| ProcessID | String | Mã định danh tiến trình |
| ArrivalTime | Integer | Thời điểm tiến trình đến |
| BurstTime | Integer | Tổng thời gian CPU cần sử dụng |

Ví dụ:

```csv
ProcessID,ArrivalTime,BurstTime
P1,0,5
P2,1,3
P3,2,1
P4,3,4
```

Quy tắc dữ liệu:
- ProcessID không được trùng nhau.
- ArrivalTime phải là số nguyên không âm.
- BurstTime phải là số nguyên dương.

### 6.2. File đầu ra

Chương trình dự kiến xuất kết quả mô phỏng ra CSV, bao gồm:

- ProcessID
- CompletionTime
- TurnaroundTime
- WaitingTime
- ResponseTime
- Thông tin Gantt Chart.
- Thống kê Context Switch và Overhead.

## 7. Cấu trúc thư mục

```text
OS_SCH_04/
│
├── docs/
│   ├── design/          # Tài liệu thiết kế
│   ├── progress/        # Theo dõi tiến độ
│   └── testing/         # Tài liệu kiểm thử
│
├── input/               # Dữ liệu CSV đầu vào
├── output/              # Kết quả mô phỏng
│
├── src/
│   ├── algorithms/      # Thuật toán Round Robin
│   ├── gui/             # Giao diện người dùng
│   ├── models/          # Cấu trúc dữ liệu
│   ├── simulation/      # Mô phỏng CPU và Context Switch
│   ├── utils/           # Xử lý CSV và tiện ích
│   └── main.py          # Điểm khởi chạy chương trình
│
├── tests/               # Unit test và integration test
│
├── requirements.txt     # Danh sách thư viện Python
├── .gitignore           # Các file Git bỏ qua
└── README.md            # Tài liệu dự án
```

## 8. Kiểm thử

Dự án sử dụng Pytest để kiểm thử các chức năng.

### Chạy toàn bộ unit test

```bash
python -m pytest
```

### Chạy test với kết quả chi tiết

```bash
python -m pytest -v
```

Các trường hợp kiểm thử Round Robin ban đầu bao gồm:

- Mô phỏng các tiến trình cơ bản.
- Kiểm tra Time Quantum phải lớn hơn 0.
- Kiểm tra trường hợp CPU không có tiến trình để thực thi.
- Kiểm tra Time Quantum lớn hơn Burst Time.

## 9. Trạng thái phát triển

Các chức năng đang được phát triển:

- [x] Thiết lập môi trường dự án.
- [x] Xây dựng cấu trúc thư mục.
- [x] Cài đặt thuật toán Round Robin cơ bản.
- [x] Kiểm thử thuật toán ban đầu.
- [ ] Mô phỏng Context Switch.
- [ ] Phân tích ảnh hưởng của Time Quantum.
- [ ] Xây dựng giao diện Desktop GUI hoàn chỉnh.
- [ ] Trực quan hóa biểu đồ Gantt.
- [ ] Xuất kết quả mô phỏng ra CSV.
- [ ] Hoàn thiện kiểm thử và đánh giá hiệu năng.

