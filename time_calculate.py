from datetime import (
    datetime as dt
)


def evaluate_flex_time(
    attendance_book
):
    """
    Evaluate flex time attendance.
    """

    standard_limit = dt.strptime(
        "10:00",
        "%H:%M"
    )

    for employee in attendance_book:

        clock_in = (
            employee["times"][0]
        )

        clock_out = (
            employee["times"][1]
        )

        if clock_out is None:

            print(
                f"{employee['id']} "
                f"- Chưa hoàn thành "
                f"ca làm việc."
            )

            continue

        in_time = dt.strptime(
            clock_in,
            "%H:%M"
        )

        out_time = dt.strptime(
            clock_out,
            "%H:%M"
        )

        if in_time > standard_limit:

            print(
                f"{employee['id']} "
                f"- Vi phạm: "
                f"Đến muộn quá "
                f"90 phút."
            )

            continue

        working_hours = (
            out_time - in_time
        ).seconds / 3600

        if working_hours < 9:

            print(
                f"{employee['id']} "
                f"- Vi phạm: "
                f"Về sớm, chưa "
                f"hoàn thành đủ "
                f"9 tiếng bù giờ."
            )

        else:

            print(
                f"{employee['id']} "
                f"- Hợp lệ: "
                f"Hoàn thành "
                f"ca làm việc."
            )