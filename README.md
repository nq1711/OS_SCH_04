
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
