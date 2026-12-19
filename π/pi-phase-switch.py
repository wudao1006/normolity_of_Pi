#!/usr/bin/env python3
"""核验 pi-phase-switch.md 的有限算术和小例；不扫描 π 前缀。"""

import argparse
import json
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from urllib.request import urlopen


WORD = "5918289042"
END = 241_641_121_048
N = END - len(WORD) + 1
Q = 10**len(WORD)
MIDDLE = WORD[1:-1]
TAIL_LO = Fraction(2215024, 10**7)
TAIL_HI = Fraction(2215025, 10**7)


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def check_endpoint():
    # 接口第 0 位为整数位。这里只查最后一个窗口及其后 16 位。
    size = len(WORD) + 16
    url = f"https://api.pi.delivery/v1/pi?start={N}&numberOfDigits={size}"
    with urlopen(url, timeout=30) as response:
        digits = json.load(response)["content"]
    require(isinstance(digits, str) and len(digits) == size
            and digits.isascii() and digits.isdigit(), "端点格式")
    require(digits.startswith(WORD) and digits.find(WORD, 1) == -1, "端点窗口")
    tail = digits[len(WORD) - 1:]
    scale = 10**len(tail)
    require(TAIL_LO * scale <= int(tail) and int(tail) + 1 <= TAIL_HI * scale,
            "末接缝的无限尾数区间")
    print("Pi Delivery：末窗口、尾数区间和随后 16 个起点通过。")


def loss(z):
    """精确计算 sum_{i>=1} min(2, z/10^i)，包括未截断的几何尾项。"""
    count = 0
    while z > 20:
        count += 1
        z /= 10
    return 2 * count + z / 9


def check_bounds():
    require(N == 241_641_121_039 and WORD[0] == "5" and WORD[-1] == "2", "下标")
    m = len(MIDDLE)
    require(all(MIDDLE[:i] != MIDDLE[-i:] for i in range(1, m)), "中间串有自重叠")
    require(MIDDLE[0] != "1", "中间串可紧贴")
    far = Fraction("0.12151")
    near = Fraction("0.01250002")
    require(Fraction(2, 10) < TAIL_LO < TAIL_HI < Fraction(1, 10) + far, "远接缝")
    require(Fraction(1, 10 * (9 - 1)) + Fraction(2, 10**(m + 1)) < near, "近接缝")
    # 右端均以 10^-16 为单位，严格比较不使用舍入后的数。
    for h, ceiling in ((10**8, 7386), (Q, 272000), (2 * Q, 378300), (8 * Q, 499000)):
        z = Fraction(44 * h, 7 * 10**m)
        bound = (2 * loss(z * far) + loss(z * near)) / N
        scaled = bound * 10**16
        require(scaled < ceiling, ("相位上界", h))
        print(f"H={h}: 误差 < {ceiling} * 10^-16")


def audit_switch():
    """对二进制五位窗口穷举三处相同的内部三位，含接缝紧贴和重叠。"""
    checks = 0
    for n in range(5, 14):
        for bits in product("01", repeat=n):
            s = "".join(bits)
            cuts = defaultdict(list)
            for i in range(1, n - 3):
                cuts[s[i:i + 3]].append(i)
            for positions in cuts.values():
                for a, b, c in combinations(positions, 3):
                    t = s[:a] + s[b:c] + s[a:b] + s[c:]
                    require((s[:4], s[-4:]) == (t[:4], t[-4:]), "首尾四位")
                    expected = Counter(s[i:i + 5] for i in range(n - 4))
                    for left, right in ((a, b), (b, c), (c, a)):
                        expected[s[left - 1:left + 4]] -= 1
                        expected[s[left - 1] + s[right:right + 4]] += 1
                    actual = Counter(t[i:i + 5] for i in range(n - 4))
                    require(min(expected.values()) >= 0 and +expected == actual, "接缝计数")
                    checks += 1
    require(checks == 24_088, "小例总数")
    # 仅为局部合成例子，重复第二个供体会让它在减一次后仍有剩余。
    u = MIDDLE
    donor = "0" + u + "1"
    for extra, missing in (("", {WORD, donor}), (donor, {WORD})):
        a, b, c, d = extra + "1", u + "10", u + "15", u + "2"
        old, new = a + b + c + d, a + c + b + d
        require(old[:9] == new[:9] and old[-9:] == new[-9:], "首尾九位")
        before, after = (Counter(z[i:i + 10] for i in range(len(z) - 9))
                         for z in (old, new))
        require(before - after == Counter([WORD, donor])
                and after - before == Counter(["5" + u + "1", "0" + u + "2"])
                and set(before) - set(after) == missing, "同时消失的词")
    print(f"接缝：{checks} 个小例及消失一串、两串的合成例通过。")


def check_support():
    edge = int(WORD)
    period = 2**10
    r = edge % period
    delta = [0] * period
    for i, sign in ((r, -1), (r + 1, 1), (r + 512, 1), (r + 513, -1)):
        delta[i] = sign
    require(r == 146 and delta[edge % period] == -1, "指定词")
    for v in range(period):
        require(sum(delta[(10 * v + y) % period] for y in range(10)) == 0, "出度")
        require(sum(delta[(x * (Q // 10) + v) % period] for x in range(10)) == 0, "入度")
        y = 2 if v % 2 else 0
        require(delta[(10 * v + y) % period] == 0, "通往全零顶点的边")
    # 在 1024 次单位根 z 上，单周期为 z^r (z-1) (1-z^512)。
    changed = sum(k % period != 0 and (512 * k) % period != 0 for k in range(period))
    orders = []
    for i, j in product(range(11), repeat=2):
        d = 2**i * 5**j
        if (Q // 10) % d:
            phi = d
            for p in (2, 5):
                if d % p == 0:
                    phi -= phi // p
            orders.append((phi, d))
    require(len(orders) == 21 and min(orders) == (changed, period)
            and changed == 512, "最小非零谱支撑")
    print(f"离散谱：{len(orders)} 种候选阶，最小支撑 {changed}，"
          f"减一的格数 {delta.count(-1) * (Q // period)}。")


def check_precision():
    # 状态为五行当前的行和，逐列枚举所有合法的 0-1 列。
    states = Counter({(0,) * 5: 1})
    for y in range(9):
        new = Counter()
        for ones in combinations(range(5), 2 if y < 2 else 3):
            col = tuple(int(i in ones) for i in range(5))
            for row, count in states.items():
                new[tuple(a + b for a, b in zip(row, col))] += count
        states = new
    choices = states[(5,) * 5]
    require(choices == 6_944_700, "局部编码数")
    for h in range(10):
        phases = [(h * x) % 10 for x in range(10)]
        if h % 2 == 0:
            require(all(phases[x] == phases[(x + 5) % 10] for x in range(0, 10, 2)),
                    "偶频率配对")
        if h % 5 == 0:
            require(len(set(phases[::2])) == len(set(phases[1::2])) == 1, "五倍频率分组")
    groups = 10**len(MIDDLE)
    coords = 2 * 10**6
    bins = 2**1136
    mass = 5 * 9 * groups
    # 每 64 个实坐标用 3199 个可变组，余下的组足以固定末窗和后续窗口。
    blocks, remainder = divmod(coords, 64)
    reserved = groups - blocks * 3199
    require(remainder == 0 and reserved == 31_250 and choices**3199 > bins**64,
            "预留窗口后的抽屉数量")
    require(WORD[-1] != "9", "抽走末窗后须保留所有通往全九顶点的边")
    require(3 * mass * 10**330 < bins, "复距离")
    print(f"高精度：{choices}^3199 > (2^1136)^64，可预留末窗及其后 {reserved - 1} 窗，"
          "任选百万个本原频率的复距离严格小于 10^-330。")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--online", action="store_true", help="另从 Pi Delivery 核对端点")
    args = parser.parse_args()
    check_bounds()
    audit_switch()
    check_support()
    check_precision()
    if args.online:
        check_endpoint()
    print("首次覆盖及最后补齐的词采用 Bellard 的记录，未复扫。")


if __name__ == "__main__":
    main()
