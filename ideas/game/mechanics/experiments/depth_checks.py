"""Deterministic, bounded research checks for the Mechanics Lab (stdlib only).

Not production mechanics, actual physics, human difficulty, or market evidence.
Run: python depth_checks.py
"""
from collections import Counter, defaultdict, deque
from functools import lru_cache
from itertools import combinations, permutations, product
import json

N = 9
ALL = (1 << N) - 1
ADJ = tuple(
    sum(1 << j for j in range(N)
        if abs(i // 3 - j // 3) + abs(i % 3 - j % 3) == 1)
    for i in range(N)
)
BOUNDARY = ALL ^ (1 << 4)
PERMS = tuple(permutations((3, 5, 7)))


def bits(mask):
    return (i for i in range(N) if mask & (1 << i))


def remove(colors, occupied, i):
    bit = 1 << i
    if colors & bit:
        colors ^= ADJ[i] & occupied
    return colors & ~bit, occupied & ~bit


def legal_orders(removal):
    def visit(occupied, path):
        if len(path) == 4:
            yield tuple(path)
            return
        for i in bits(removal & occupied):
            if BOUNDARY & (1 << i) or ADJ[i] & (ALL ^ occupied):
                yield from visit(occupied ^ (1 << i), path + [i])
    return tuple(visit(ALL, []))


def outcome(initial, seq):
    occupied = ALL
    for i in seq:
        initial, occupied = remove(initial, occupied, i)
    return initial


def symmetries():
    coord_maps = []
    for reflect in (False, True):
        for rotations in range(4):
            mapping = []
            for i in range(N):
                r, c = divmod(i, 3)
                if reflect:
                    c = 2-c
                for _ in range(rotations):
                    r, c = c, 2-r
                mapping.append(3*r+c)
            coord_maps.append(mapping)
    return [[sum(1 << mp[i] for i in bits(mask)) for mask in range(ALL+1)]
            for mp in coord_maps]


def extraction():
    transforms = symmetries()
    stats = Counter()
    canonical = set()
    examples = {}
    for cells in combinations(range(N), 4):
        mask = sum(1 << i for i in cells)
        orders = legal_orders(mask)
        if not orders:
            continue
        stats["reachable_geometries"] += 1
        for initial in range(ALL+1):
            counts = Counter(outcome(initial, seq) for seq in orders)
            stats["initial_geometry_pairs"] += 1
            stats["targets"] += len(counts)
            if len(counts) > 1:
                stats["order_sensitive_pairs"] += 1
            if len(counts) >= 3 and len(orders) >= 8:
                for target, count in counts.items():
                    if 1 <= count <= 3:
                        stats["screened_targets_raw"] += 1
                        key = min((t[initial], t[mask], t[target]) for t in transforms)
                        canonical.add(key)
                        if count not in examples:
                            examples[count] = dict(initial=initial, removed=list(cells),
                                                   final=target, legal_orders=len(orders),
                                                   outcomes=len(counts), winning_orders=count)
    stats["screened_targets_symmetry_unique"] = len(canonical)
    return dict(stats=stats, examples=examples)


def route_depth():
    # Queries partition the belief state; repeating a used query cannot split it.
    stats = Counter()
    examples = {}
    for reveal_cost in (1, 2, 3):
        for compare_cost in (1, 2):
            quant = [(f"R{i}", reveal_cost, lambda w, i=i: w[i]) for i in range(3)]
            comp = [(f"C{i}{j}", compare_cost, lambda w, i=i, j=j: w[i] < w[j])
                    for i, j in combinations(range(3), 2)]

            def solver(queries):
                @lru_cache(None)
                def value(worlds):
                    direct = min(max(PERMS[w][i] for w in worlds) for i in range(3))
                    best = direct
                    for _, cost, query in queries:
                        groups = defaultdict(list)
                        for w in worlds:
                            groups[query(PERMS[w])].append(w)
                        if len(groups) > 1:
                            best = min(best, cost + max(value(tuple(v)) for v in groups.values()))
                    return best
                return value

            vr, vc, vb = solver(quant), solver(comp), solver(quant+comp)
            for size in range(2, 7):
                for worlds in combinations(range(6), size):
                    direct = min(max(PERMS[w][i] for w in worlds) for i in range(3))
                    r, c, b = vr(worlds), vc(worlds), vb(worlds)
                    stats["cases"] += 1
                    stats["information_strictly_helps"] += b < direct
                    stats["exact_only_better"] += r < c
                    stats["comparison_only_better"] += c < r
                    stats["mixed_strictly_better_than_either"] += b < min(r,c)
                    for name, yes in (("exact", r<c), ("comparison", c<r), ("mixed", b<min(r,c))):
                        if yes and name not in examples:
                            examples[name] = dict(worlds=[PERMS[w] for w in worlds],
                                reveal_cost=reveal_cost, compare_cost=compare_cost,
                                direct=direct, reveal=r, comparison=c, mixed=b)
    return dict(stats=stats, examples=examples)


def gate_solve(start, goals, delay, limit=10, wall=0):
    """State remembers each departure direction and the two pending-age masks."""
    # no gates uses canonical zero memory, immediate gates use no pending masks
    todo = deque([(start, 0, 0, 0, 0, 0, (start,))])
    visited = {(start, 0, 0, 0, 0, 0)}
    while todo:
        pos, stage, seen, directions, pending0, pending1, path = todo.popleft()
        if stage == len(goals):
            return path
        if len(path)-1 == limit:
            continue
        mask = 1 << pos
        active = seen & ~(pending0 | pending1) & mask
        for nxt in bits(ADJ[pos] & ~(1 << wall)):
            direction = {-3:0, 1:1, 3:2, -1:3}[nxt-pos]
            if delay >= 0 and active and (directions >> (2*pos)) & 3 != direction:
                continue
            ns, nd, p0, p1 = seen, directions, 0, pending0
            if delay < 0:
                ns = nd = p1 = 0
            elif not (seen & mask):
                ns |= mask
                nd |= direction << (2*pos)
                if delay == 2:
                    p0 = mask
            if delay != 2:
                p0 = p1 = 0
            next_stage = stage + (stage < len(goals) and nxt == goals[stage])
            key = (nxt, next_stage, ns, nd, p0, p1)
            if key not in visited:
                visited.add(key)
                todo.append((*key, path+(nxt,)))
    return None


def gate_depth():
    stats = Counter()
    gaps = Counter()
    example = {}
    start, wall, limit = 1, 0, 10
    for goals in permutations([x for x in range(N) if x not in (start, wall)], 3):
        stats["cases"] += 1
        no = gate_solve(start, goals, -1, limit, wall)
        slow = gate_solve(start, goals, 2, limit, wall)
        instant = gate_solve(start, goals, 0, limit, wall)
        assert no is not None
        stats["delayed_within_limit"] += slow is not None
        stats["immediate_within_limit"] += instant is not None
        if slow:
            gap = len(slow)-len(no)
            gaps[gap] += 1
            stats["delay_makes_shortest_longer"] += gap > 0
        if slow and (instant is None or len(slow)<len(instant)):
            stats["delay_beats_immediate"] += 1
            if not example:
                example = dict(goals=goals, baseline=no, delayed=slow, immediate=instant)
        stats["delayed_censored"] += slow is None
    return dict(stats=stats, shortest_gap=gaps, example=example, depth_limit=limit)


def aperture_runs(start, with_charge):
    """Collapse suffixes after both tokens land; horizon five, charge 1/cap 2."""
    solutions = defaultdict(set)
    for program in product("NMW", repeat=5):
        pos = list(start)
        landed = [None, None]
        energy = 1
        for step, control in enumerate(program):
            if with_charge:
                cost = {"N":0, "M":1, "W":2}[control]
                if cost > energy:
                    break
                energy = min(2, energy + 1) if control == "N" else energy-cost
            for i in range(2):
                if landed[i] is None:
                    if control == "W" or (control == "M" and i == 0):
                        landed[i] = pos[i]
                    else:
                        pos[i] += 1
            if None not in landed:
                solutions[tuple(landed)].add("".join(program[:step+1]))
                break
    return solutions


def aperture_depth():
    stats = Counter()
    examples = {}
    for start in product((0,1), repeat=2):
        base, energy = aperture_runs(start, False), aperture_runs(start, True)
        stats["start_pairs"] += 1
        stats["base_exact_target_pairs"] += len(base)
        stats["charged_exact_target_pairs"] += len(energy)
        # Each target window is two consecutive positions, within possible 0..5.
        for a,b in product(range(5), repeat=2):
            pairs = list(product((a,a+1),(b,b+1)))
            bp = set().union(*(base.get(pair,set()) for pair in pairs))
            ep = set().union(*(energy.get(pair,set()) for pair in pairs))
            stats["window_cases"] += 1
            stats["base_feasible_windows"] += bool(bp)
            stats["charged_feasible_windows"] += bool(ep)
            if ep and len(ep) < len(bp):
                stats["charged_prunes_programs_but_feasible"] += 1
                if len(ep)>1 and "pruned" not in examples:
                    examples["pruned"] = dict(start=start, windows=((a,a+1),(b,b+1)),
                                              base_count=len(bp), charged_programs=sorted(ep))
            if bp and not ep:
                stats["charge_makes_infeasible"] += 1
    return dict(stats=stats, examples=examples)


def robust_policy(worlds, occupied, removal, hidden, target):
    """Free observation of visible cells and extracted hidden color after each removal.
    Returns whether an observation-contingent policy can guarantee the target.
    """
    if not (removal & occupied):
        return all(c == target for c in worlds)
    for i in bits(removal & occupied):
        if not (BOUNDARY & (1<<i) or ADJ[i] & (ALL ^ occupied)):
            continue
        groups = defaultdict(set)
        next_occupied = occupied ^ (1<<i)
        for colors in worlds:
            after, _ = remove(colors, occupied, i)
            observed = (after & ~(1<<hidden),
                        bool(colors & (1<<hidden)) if i == hidden else None)
            groups[observed].add(after)
        if all(robust_policy(tuple(sorted(branch)), next_occupied, removal, hidden, target)
               for branch in groups.values()):
            return True
    return False


def paid_extraction():
    """Find two worlds where free adaptive observation cannot replace a paid reveal."""
    for cells in combinations(range(N), 4):
        mask = sum(1 << i for i in cells)
        orders = legal_orders(mask)
        if not orders:
            continue
        for hidden in cells:
            for first in range(ALL+1):
                if first & (1<<hidden):
                    continue
                second = first | (1<<hidden)
                sets = []
                for initial in (first,second):
                    by_target = defaultdict(list)
                    for seq in orders:
                        by_target[outcome(initial,seq)].append(seq)
                    sets.append(by_target)
                for target in sorted(sets[0].keys() & sets[1].keys()):
                    if set(sets[0][target]) & set(sets[1][target]):
                        continue
                    if not robust_policy((first,second), ALL, mask, hidden, target):
                        return dict(initial=(first,second), hidden=hidden, removal=cells,
                                    target=target, legal_orders=len(orders),
                                    winning_orders=(sets[0][target],sets[1][target]),
                                    no_query_policy=False, paid_reveal_policy=True)
    return None


def surface_depth():
    # Discrete stop position. Patch at lane position 1..4 adds one cost.
    impulses = (2, 3, 4)
    def stop(energy, patch):
        pos = 0
        while pos < 5:
            cost = 2 if pos+1 == patch else 1
            if energy < cost:
                break
            energy -= cost
            pos += 1
        return pos
    outcomes = {str(patch): [stop(e, patch) for e in impulses]
                for patch in (None,1,2,3,4)}
    reachable = {key: sorted(set(v)) for key,v in outcomes.items()}
    # This is an affordance check, not a complete multi-turn payoff/physics model.
    return dict(impulses=impulses, outcomes=outcomes, reachable=reachable)


def dissent_depth():
    # A = 0. Need AAA on even parity; exactly one B on odd parity.
    worlds = tuple(product((0,1), repeat=3))
    def correct(w, votes):
        return sum(votes) == (sum(w) % 2)
    funcs = tuple(product((0,1), repeat=2))
    no_signal = Counter()
    for fs in product(funcs, repeat=3):
        score = sum(correct(w, [fs[i][w[i]] for i in range(3)]) for w in worlds)
        no_signal[score] += 1
    # Reporter 0 announces exact bit; remaining votes depend on own bit and report.
    two_inputs = tuple(product((0,1), repeat=4))
    one_signal = Counter()
    for f0,f1,f2 in product(funcs,two_inputs,two_inputs):
        score = sum(correct(w,[f0[w[0]],f1[2*w[0]+w[1]],f2[2*w[0]+w[2]]])
                    for w in worlds)
        one_signal[score] += 1
    # If 0 and 1 reveal, 2 computes parity and is sole possible dissenter.
    two_signal = sum(correct(w,[0,0,sum(w)%2]) for w in worlds)
    return dict(worlds=len(worlds), no_signal_strategies=sum(no_signal.values()),
                no_signal_max=max(no_signal), one_signal_strategies=sum(one_signal.values()),
                one_signal_max=max(one_signal), two_signal_witness=two_signal,
                no_signal_distribution=no_signal, one_signal_distribution=one_signal)


def self_check():
    # Reproduce previous review's exact witnesses before exploring larger spaces.
    mask = sum(1 << i for i in (1,4,5,8))
    initial = sum(1 << i for i,c in enumerate("101001100") if c == "1")
    target = sum(1 << i for i,c in enumerate("1-01--10-") if c == "1")
    counts = Counter(outcome(initial, seq) for seq in legal_orders(mask))
    assert sum(counts.values()) == 16 and len(counts) == 6 and counts[target] == 5
    assert [len(gate_solve(1,(4,2,3),d))-1 for d in (-1,2,0)] == [6,8,10]
    fusion = paid_extraction()
    assert fusion and not fusion["no_query_policy"] and fusion["paid_reveal_policy"]
    assert dissent_depth()["two_signal_witness"] == 8


def main():
    self_check()
    checks = [("A34",extraction),("A32",route_depth),("A07",gate_depth),
              ("A03",aperture_depth),("C01",paid_extraction),
              ("A05",surface_depth),("C02",dissent_depth)]
    result = {}
    for name, check in checks:
        result[name] = check()
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
