"""Nghiên cứu so sánh sắp xếp nối lại nút trực tiếp và chép ra list + sorted()."""

import random
import timeit
from chuoi_don import OrderChain


def build_chain(pairs):
    chain = OrderChain()
    for code, minutes in pairs:
        chain.add(code, minutes)
    return chain


def sort_via_list(chain):
    """Chép các nút ra list, dùng sorted(..., key=...) rồi nối lại."""
    if chain.head is None or chain.head.next is None:
        return
    nodes = []
    cur = chain.head
    while cur is not None:
        nodes.append(cur)
        cur = cur.next
    nodes = sorted(nodes, key=lambda node: node.minutes)
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    nodes[-1].next = None
    chain.head = nodes[0]
    chain.tail = nodes[-1]


if __name__ == "__main__":
    nearly_sorted = [(f"LZ{k:04d}", k) for k in range(3000)] + [("LZ9999", 1500)]
    rng = random.Random(20)
    shuffled = [(f"LZ{k:04d}", rng.randint(0, 5000)) for k in range(3000)]

    for label, pairs in (("3.001 nút gần xếp xong", nearly_sorted), ("3.000 nút xáo trộn", shuffled)):
        t_in_place = min(
            timeit.repeat(
                "c.sort_by_time()",
                setup="c = build_chain(pairs)",
                globals={"build_chain": build_chain, "pairs": pairs},
                repeat=3,
                number=1,
            )
        )
        t_list = min(
            timeit.repeat(
                "sort_via_list(c)",
                setup="c = build_chain(pairs)",
                globals={"build_chain": build_chain, "sort_via_list": sort_via_list, "pairs": pairs},
                repeat=3,
                number=1,
            )
        )
        print(f"{label} | nối lại nút: {t_in_place * 1000:.2f} ms | chép ra list + sorted: {t_list * 1000:.2f} ms")
