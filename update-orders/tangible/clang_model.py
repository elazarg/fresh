"""A faithful Python model of Clang's dataflow solver loop and of the three block orders it can use.

Modelled on llvm-project d3b54ce43f8c887787e977ffb5e406b90829c9e0 (read as data, never built):
  clang/lib/Analysis/FlowSensitive/TypeErasedDataflowAnalysis.cpp  runTypeErasedDataflowAnalysis
  clang/include/clang/Analysis/FlowSensitive/DataflowWorklist.h     ForwardDataflowWorklist / WTODataflowWorklist
  clang/lib/Analysis/PostOrderCFGView.cpp                           RPO with children reversed (since #80030)
  clang/lib/Analysis/IntervalPartition.cpp                          getIntervalWTO (interval-based WTO)
  clang/lib/Analysis/CFGBackEdges.cpp                               findCFGBackEdges (DFS, natural child order)

CFGs come from `clang --analyze -Xclang -analyzer-checker=debug.DumpCFG` (see TANGIBLE.md).
"""
import heapq, re
from collections import deque

# ---------------------------------------------------------------- CFG parsing
class CFG:
    def __init__(self, name):
        self.name = name; self.succ = {}; self.pred = {}; self.entry = None; self.exit = None
        self.has_goto = False; self.noreturn = set()

def _ids(tokens):
    out = []
    for t in tokens:
        if t == 'NULL' or t.endswith('(Unreachable)'):
            out.append(None)               # AdjacentBlock::getReachableBlock() == nullptr
        else:
            out.append(int(t[1:]))
    return out

def parse_dump(path):
    cfgs = []; cur = None; blk = None; cont = None
    hdr = re.compile(r'^ \[B(\d+)( \([A-Z ]+\))?\]')     # (ENTRY) (EXIT) (NORETURN) (INDIRECT GOTO DISPATCH)
    for line in open(path, errors='replace'):
        if line and not line[0].isspace() and line.strip() and not line.startswith('In file') \
                and 'warning:' not in line and 'error:' not in line and 'note:' not in line:
            cur = CFG(line.strip()); cfgs.append(cur); blk = None; continue
        if cur is None: continue
        m = hdr.match(line)
        if m:
            blk = int(m.group(1)); cur.succ.setdefault(blk, []); cur.pred.setdefault(blk, [])
            if m.group(2) == ' (ENTRY)': cur.entry = blk
            if m.group(2) == ' (EXIT)': cur.exit = blk
            if m.group(2) == ' (NORETURN)': cur.noreturn.add(blk)
            continue
        s = line.strip()
        if blk is None: continue
        if cont is not None and s and re.fullmatch(r'((B\d+(\(Unreachable\))?|NULL)\s*)+', s):
            cont[0].extend(_ids(s.split()))           # long Succs/Preds lists wrap onto further lines
            if len(cont[0]) >= cont[1]: cont = None
            continue
        cont = None
        if s.startswith('Succs (') or s.startswith('Preds ('):
            n = int(s[7:s.index(')')])
            lst = _ids(s.split(':', 1)[1].split())
            (cur.succ if s[0] == 'S' else cur.pred)[blk] = lst
            if len(lst) < n: cont = (lst, n)
        elif s.startswith('T: goto'):
            cur.has_goto = True
    cfgs = [c for c in cfgs if c.entry is not None and c.succ]
    for c in cfgs:                      # succ and pred lists must mirror each other
        for b, ss in c.succ.items():
            for x in ss:
                if x is not None and x in c.pred:
                    assert b in c.pred[x] or None in c.pred[x], (path, c.name, b, x)
    for c in cfgs:                      # a few dumps mention blocks they do not print (after noreturn calls)
        for ss in list(c.succ.values()) + list(c.pred.values()):
            for s in ss:
                if s is not None:
                    c.succ.setdefault(s, []); c.pred.setdefault(s, [])
    return cfgs

def reachable(cfg):
    seen = {cfg.entry}; st = [cfg.entry]
    while st:
        b = st.pop()
        for s in cfg.succ[b]:
            if s is not None and s not in seen:
                seen.add(s); st.append(s)
    return seen

# ---------------------------------------------------------------- orders
def postorder(cfg, reverse_children):
    """llvm PostOrderTraversal from the entry; children in succ order, or reversed (CFGLoopBodyFirstTraits)."""
    seen = {cfg.entry}; out = []
    kids = lambda b: [s for s in (reversed(cfg.succ[b]) if reverse_children else cfg.succ[b])]
    st = [(cfg.entry, iter(kids(cfg.entry)))]
    while st:
        b, it = st[-1]
        for s in it:
            if s is not None and s not in seen:
                seen.add(s); st.append((s, iter(kids(s)))); break
        else:
            st.pop(); out.append(b)
    return out

def rpo_priority(cfg, reverse_children):
    po = postorder(cfg, reverse_children)
    # ReversePostOrderCompare: the queue top is the block with the largest post-order number
    return {b: len(po) - i for i, b in enumerate(po)}       # smaller = dequeued first

def back_edges(cfg):
    """findCFGBackEdges: textbook DFS (natural child order) with pre/post clocks."""
    pre, post = {}, {}; clock = 0; be = []
    pre[cfg.entry] = clock; clock += 1
    st = [(cfg.entry, iter(cfg.succ[cfg.entry]))]
    while st:
        b, it = st[-1]
        nxt = next(it, 'END')
        if nxt == 'END':
            post[b] = clock; clock += 1; st.pop(); continue
        if nxt is None: continue
        if nxt in pre:
            if nxt not in post: be.append((b, nxt))
        else:
            pre[nxt] = clock; clock += 1; st.append((nxt, iter(cfg.succ[nxt])))
    return be

def interval_wto(cfg):
    """getIntervalWTO: repeated interval partitioning; None if irreducible.
    Interval successor sets are SmallDenseSets of pointers in Clang (hash order); insertion order here."""
    R = reachable(cfg)
    # level-0 nodes: blocks
    nodes = {b: [b] for b in R}
    succ = {b: [s for s in cfg.succ[b] if s is not None] for b in R}
    pred = {b: [p if (p is None or p in R) else None for p in cfg.pred[b]] for b in R}
    entry = cfg.entry
    prev = len(cfg.succ)
    while True:
        part = set(); index = {}; graph = []        # graph: list of (header, members, succset)
        succq = deque()
        def build(h):
            members = [h]; part.add(h)
            wl = deque(); ws = set()
            for s in succ[h]:
                if s not in part: wl.append(s); ws.add(s)
            maybe = []
            while wl:
                b = wl.popleft(); ws.discard(b)
                if all(p is not None and p in members for p in pred[b]):
                    members.append(b); part.add(b)
                    for s in succ[b]:
                        if s not in part and s not in ws: wl.append(s); ws.add(s)
                else:
                    maybe.append(b)
            outs = []
            for b in maybe:
                if b not in members and b not in outs: outs.append(b)
            return members, outs
        def fill(h):
            members, outs = build(h)
            for s in outs: succq.append(s)
            gid = len(graph); graph.append((h, members))
            for m in members: index[m] = gid
        fill(entry)
        while succq:
            b = succq.popleft()
            if b in part: continue
            fill(b)
        # interval graph
        nsucc = {g: [] for g in range(len(graph))}; npred = {g: [] for g in range(len(graph))}
        for g, (h, members) in enumerate(graph):
            for p in pred[h]:
                if p is None: continue
                q = index.get(p)
                if q is None: continue
                if q != g and q not in npred[g]:
                    npred[g].append(q); nsucc[q].append(g)
        newnodes = {g: [blk for m in members for blk in nodes[m]] for g, (h, members) in enumerate(graph)}
        size = len(graph)
        nodes, succ, pred, entry = newnodes, nsucc, npred, 0
        if not (size > 1 and size < prev):
            break
        prev = size
    if len(nodes) > 1:
        return None
    order = nodes[0]
    return {b: i + 1 for i, b in enumerate(order)}

# ---------------------------------------------------------------- solver loop
def run_solver(cfg, prio, analysis, widen_nodes, max_visits=20000):
    """runTypeErasedDataflowAnalysis with a priority worklist.  Returns (states, trace, visits, timed_out);
    trace = list of (block, effective?)."""
    state = {cfg.entry: analysis.init()}
    heap = []; inq = set()
    def enqueue_succs(b):
        for s in cfg.succ[b]:
            if s is not None and s not in inq:
                inq.add(s); heapq.heappush(heap, (prio[s], s))
    enqueue_succs(cfg.entry)
    trace = []; visits = 0
    while heap:
        _, b = heapq.heappop(heap); inq.discard(b)
        visits += 1
        if visits > max_visits:
            return state, trace, visits, True
        ins = [analysis.edge(p, b, state[p]) for p in cfg.pred[b]
               if p is not None and p in state and p not in cfg.noreturn]   # computeBlockInputState
        new = analysis.transfer(b, analysis.join(ins))
        old = state.get(b)
        if old is not None:
            if b in widen_nodes:
                new = analysis.widen(old, new)
                if new == old:
                    trace.append((b, False)); continue
            elif new == old:
                trace.append((b, False)); continue
        state[b] = new; trace.append((b, True))
        if b not in cfg.noreturn:                 # hasNoReturnElement(): successors not enqueued
            enqueue_succs(b)
    return state, trace, visits, False


# ---------------------------------------------------------------- not in Clang: for comparison
def bourdoncle_wto(cfg):
    """Bourdoncle's recursive weak topological ordering (1993, Fig. 4), flattened; children in succ order.
    Every component (loop) is contiguous and starts with its head."""
    import sys
    sys.setrecursionlimit(max(10000, sys.getrecursionlimit()))
    INF = float('inf'); dfn = {}; stack = []; num = [0]
    succ = lambda v: [s for s in cfg.succ[v] if s is not None]
    def visit(v, part):
        stack.append(v); num[0] += 1; dfn[v] = num[0]; head = dfn[v]; loop = False
        for w in succ(v):
            m = visit(w, part) if dfn.get(w, 0) == 0 else dfn[w]
            if m <= head: head = m; loop = True
        if head == dfn[v]:
            dfn[v] = INF; el = stack.pop()
            if loop:
                while el != v:
                    dfn[el] = 0; el = stack.pop()
                part.insert(0, component(v))
            else:
                part.insert(0, v)
        return head
    def component(v):
        part = []
        for w in succ(v):
            if dfn.get(w, 0) == 0: visit(w, part)
        return [v] + part
    top = []; visit(cfg.entry, top)
    flat = []
    def fl(x):
        if isinstance(x, list):
            for y in x: fl(y)
        else: flat.append(x)
    fl(top)
    return {b: i + 1 for i, b in enumerate(flat)}

def natural_loops(cfg, R, be):
    """one loop per header: the union of the natural loops of its back edges"""
    out = {}
    for t, h in be:
        body = out.setdefault(h, {h}); body.add(t); st = [t]
        while st:
            x = st.pop()
            for p in cfg.pred[x]:
                if p is not None and p in R and p not in body:
                    body.add(p); st.append(p)
    return list(out.values())

def loop_closed(cfg, R, be, prio):
    """every block of every natural loop is dequeued-before every exit target of that loop"""
    for L in natural_loops(cfg, R, be):
        m = max(prio[x] for x in L)
        for x in L:
            for y in cfg.succ[x]:
                if y is not None and y in R and y not in L and prio[y] < m:
                    return False
    return True
