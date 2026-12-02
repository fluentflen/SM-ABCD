"""验证固定时段预约的一个 SQLite 映射；所有数据均位于临时目录。"""
import sqlite3
import tempfile
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from pathlib import Path
from threading import Barrier
from time import perf_counter


def reserve(database, student, device, slot):
    with closing(sqlite3.connect(database, timeout=1.5)) as connection, connection:
        booking = connection.execute(
            """INSERT INTO booking(student, device, slot) VALUES (?, ?, ?)
               ON CONFLICT(device, slot) DO NOTHING RETURNING number""",
            (student, device, slot),
        ).fetchone()
    if booking is None:
        return {"result": "时段已占用"}
    return {"result": "已确认", "number": booking[0], "device": device, "slot": slot}


def check(database):
    with closing(sqlite3.connect(database)) as connection:
        connection.execute("""CREATE TABLE booking (
            number INTEGER PRIMARY KEY,
            student TEXT NOT NULL, device TEXT NOT NULL, slot TEXT NOT NULL,
            UNIQUE(device, slot)
        )""")
    start_together = Barrier(2)

    def compete(student):
        start_together.wait(timeout=5)
        start = perf_counter()
        result = reserve(database, student, "K1", "2026-12-07-AM")
        return student, result, perf_counter() - start

    with ThreadPoolExecutor(max_workers=2) as workers:
        attempts = list(workers.map(compete, ["甲", "乙"]))
    confirmed = [(s, r) for s, r, _ in attempts if r["result"] == "已确认"]
    declined = [r for _, r, _ in attempts if r == {"result": "时段已占用"}]
    assert len(confirmed) == len(declined) == 1, attempts
    winner, receipt = confirmed[0]
    with closing(sqlite3.connect(database)) as connection:
        rows = connection.execute("SELECT number, student, device, slot FROM booking").fetchall()
    assert rows == [(receipt["number"], winner, "K1", "2026-12-07-AM")], rows
    assert (receipt["device"], receipt["slot"]) == ("K1", "2026-12-07-AM")
    assert reserve(database, "乙", "K2", "2026-12-07-AM")["result"] == "已确认"
    assert reserve(database, "乙", "K1", "2026-12-07-PM")["result"] == "已确认"
    assert reserve(database, "乙", "K1", "2026-12-14-AM")["result"] == "已确认"
    longest = max(elapsed for _, _, elapsed in attempts)
    assert longest <= 2, longest
    return longest


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as directory:
        times = [check(Path(directory) / f"round-{i}.db") for i in range(20)]
    print(f"20 轮通过；每轮同一设备时段一人成功一人被拒。最慢响应 {max(times):.4f} 秒。")
