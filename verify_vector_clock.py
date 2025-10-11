# verify_vector_clock.py
from vector_clock import VectorClock

def test_vector_clock():
    print("=== VERIFYING VECTOR CLOCK ===")

    # --- Initialize two client clocks ---
    a = VectorClock({"c1": 0, "c2": 0})
    b = VectorClock({"c1": 0, "c2": 0})

    # 1️⃣ Initially equal
    assert a.compare(b) == "equal (=)"
    print("[PASS] Initial clocks equal")

    # 2️⃣ Local event at A
    a.increment("c1")  # a: c1=1
    print(f"a after increment: {a}")
    assert a.compare(b) == "happens-after (←)"
    print("[PASS] Local event at A detected as happens-after")

    # 3️⃣ B merges A's clock (like receiving message)
    b.update(a.to_dict())  # no server increment
    print(f"b after merge: {b}")
    assert b.compare(a) == "equal (=)"
    print("[PASS] Merge synchronization works (no server increment)")

    # 4️⃣ Local event at B
    b.increment("c2")  # b: c2=1
    print(f"b after increment: {b}")
    assert a.compare(b) == "happens-before (→)"
    assert b.compare(a) == "happens-after (←)"
    print("[PASS] Local event at B detected correctly")

    # 5️⃣ Concurrent events
    a.increment("c1")  # a: c1=2
    print(f"a after second increment: {a}")
    assert a.compare(b) == "concurrent (‖)"
    assert b.compare(a) == "concurrent (‖)"
    print("[PASS] Concurrent events detected correctly")

    # 6️⃣ Server-style merge (increment_server=True)
    server = VectorClock({"c1": 0, "c2": 0, "server": 0})
    updated_clock = server.update(a.to_dict(), increment_server=True)
    print(f"Server after merge with a: {updated_clock}")
    assert updated_clock["server"] == 1
    print("[PASS] Server increment works correctly on merge")

    print("\n✅ All vector clock tests passed!")

if __name__ == "__main__":
    test_vector_clock()
