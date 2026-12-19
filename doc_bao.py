"""Nghiệp vụ nút Quay lại, Tiến tới trên ứng dụng đọc báo VnExpress.

current là bài đang đọc. back giữ các bài có thể quay lại (gần nhất ở cuối), là deque(maxlen=MAX_BACK): đủ chỗ thì
bài cũ nhất tự rơi ra. forward là list dùng như ngăn xếp (append, pop ở cuối) giữ các bài có thể tiến tới.
"""
from collections import deque

MAX_BACK = 5


class Reader:
    def __init__(self):
        self.current = "A100"
        self.back = deque(maxlen=MAX_BACK)
        self.forward = []


def check_code(text):
    code = text.strip().upper()
    if len(code) != 4 or code[0] != "A" or not code[1:].isdigit():
        raise ValueError("Mã bài phải có dạng A và 3 chữ số")
    return code


def visit(reader, text):
    code = check_code(text)

    if code == reader.current:
        raise ValueError("Bạn đang đọc bài " + reader.current)

    reader.back.append(reader.current)
    reader.current = code
    reader.forward.clear()

    return reader.current


def go_back(reader):
    if len(reader.back) == 0:
        raise ValueError("Không có bài để quay lại")

    reader.forward.append(reader.current)
    reader.current = reader.back.pop()

    return reader.current


def go_forward(reader):
    if len(reader.forward) == 0:
        raise ValueError("Không có bài để tiến tới")

    reader.back.append(reader.current)
    reader.current = reader.forward.pop()

    return reader.current


def history(reader, which):
    if which == "back":
        result = list(reversed(reader.back))
    elif which == "forward":
        result = list(reversed(reader.forward))
    else:
        result = []

    return result