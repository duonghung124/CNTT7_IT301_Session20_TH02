"""Lịch khám trong ngày của Bệnh viện Tâm Anh: list xếp theo (mã bác sĩ, giờ); tra mọi lượt khám của một bác sĩ bằng tìm kiếm nhị phân."""


def make_visits():
    """Có sẵn. Dữ liệu mẫu: list (mã bác sĩ, giờ khám, mã bệnh nhân) đã xếp theo (mã bác sĩ, giờ)."""
    return [("BS101", "08:00", "BN2001"), ("BS101", "09:30", "BN2005"), ("BS104", "08:30", "BN2002"),
            ("BS104", "10:00", "BN2006"), ("BS104", "14:00", "BN2009"), ("BS108", "07:30", "BN2003"),
            ("BS112", "08:00", "BN2004"), ("BS112", "13:30", "BN2008")]


def check_time(text):
    """Có sẵn. Giờ khám dạng HH:MM từ 07:00 đến 17:00; sai thì ValueError."""
    t = text.strip()
    if not (len(t) == 5 and t[2] == ":" and t[:2].isdigit() and t[3:].isdigit()) or int(t[3:]) > 59 \
            or not "07:00" <= t <= "17:00":
        raise ValueError("Giờ khám phải có dạng HH:MM từ 07:00 đến 17:00")
    return t

def check_doctor(code):
    """Kiểm tra mã bác sĩ; trả về mã đã bỏ khoảng trắng và viết hoa."""
    doctor = code.strip().upper()
    if len(doctor) != 5 or doctor[:2] != "BS" or not doctor[2:].isdigit():
        raise ValueError("Mã bác sĩ phải có dạng BS và 3 chữ số")
    return doctor


def check_patient(code):
    """Kiểm tra mã bệnh nhân; trả về mã đã bỏ khoảng trắng và viết hoa."""
    patient = code.strip().upper()
    if len(patient) != 6 or patient[:2] != "BN" or not patient[2:].isdigit():
        raise ValueError("Mã bệnh nhân phải có dạng BN và 4 chữ số")
    return patient


def first_position(visits, doctor):
    """Tìm vị trí đầu tiên có mã bác sĩ lớn hơn hoặc bằng doctor bằng tìm kiếm nhị phân."""
    low = 0
    high = len(visits)

    while low < high:
        middle = (low + high) // 2

        if visits[middle][0] >= doctor:
            high = middle
        else:
            low = middle + 1

    return low


def after_last(visits, doctor):
    """Tìm vị trí đầu tiên có mã bác sĩ lớn hơn doctor bằng tìm kiếm nhị phân."""
    low = 0
    high = len(visits)

    while low < high:
        middle = (low + high) // 2

        if visits[middle][0] > doctor:
            high = middle
        else:
            low = middle + 1

    return low


def visits_of(visits, doctor):
    """Trả vị trí đầu và một list mới chứa các lượt khám của bác sĩ."""
    start = first_position(visits, doctor)
    end = after_last(visits, doctor)
    return start, visits[start:end]


def add_visit(visits, doctor, time_text, patient):
    """Kiểm tra dữ liệu và chèn lượt khám đúng thứ tự (mã bác sĩ, giờ); trả vị trí chèn."""
    doctor = check_doctor(doctor)
    time_text = check_time(time_text)
    patient = check_patient(patient)

    # Xác định đoạn liên tiếp thuộc bác sĩ cần thêm.
    start = first_position(visits, doctor)
    end = after_last(visits, doctor)

    # Tìm vị trí theo giờ trong đoạn của bác sĩ bằng tìm kiếm nhị phân.
    low = start
    high = end

    while low < high:
        middle = (low + high) // 2

        if visits[middle][1] < time_text:
            low = middle + 1
        else:
            high = middle

    # Nếu giờ tại vị trí tìm được trùng nhau thì không thay đổi lịch.
    if low < end and visits[low][1] == time_text:
        raise ValueError(f"Bác sĩ {doctor} đã có lịch lúc {time_text}")

    visits.insert(low, (doctor, time_text, patient))
    return low
