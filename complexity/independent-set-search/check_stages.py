"""IS6. Independent small trees with no archive."""
from functools import cache

from check_delay import formula, tri


@cache
def options(i, caps, whole):
    """Minimal local resources for 2**(i-1) vertices in one part."""
    w = (len(caps)+1)//2
    n = 1 << (i-1)
    paths = []
    for leaf in range(w,2*w):
        path = []
        while leaf:
            path.append(leaf-1)
            leaf //= 2
        paths.append(path)

    @cache
    def fits(x,s,mask):
        counts = [(1<<sum(s[j] for j in path))-1+((mask>>a)&1)
                  for a,path in enumerate(paths)]
        if whole:
            return (max(counts) if x else counts[0]) >= n
        return counts[0]+sum(sorted(counts[1:],reverse=True)[:(1<<x)-1]) >= n

    out = set()
    seen = set()
    # Add one first test, node slot or zero owner at a time. Stop
    # expanding when a part fits. Every minimal vector is visited.
    def visit(x,s,mask):
        # Prefix slots and zeros used on disjoint subtrees require
        # distinct instructions. Count their deepest required nodes.
        needed = 0 if whole and x else 1
        for a in range(w):
            if s[w-1+a] or (mask >> a)&1:
                needed |= 1<<a
        for j in reversed(range(w-1)):
            if s[j]:
                children = [a for a,path in enumerate(paths) if j in path]
                if not any((needed>>a)&1 for a in children):
                    needed |= 1<<children[0]
        if needed.bit_count() > (1 if whole else 1<<x):
            return
        item = (x,s,mask)
        if item in seen:
            return
        seen.add(item)
        if fits(x,s,mask):
            if x and fits(x-1,s,mask):
                return
            if any(mask>>a&1 and fits(x,s,mask^(1<<a)) for a in range(w)):
                return
            if any(num and fits(x,s[:j]+(num-1,)+s[j+1:],mask)
                   for j,num in enumerate(s)):
                return
            out.add(item)
            return
        if x < (1 if whole else w.bit_length()-1):
            visit(x+1,s,mask)
        for j,num in enumerate(s):
            if num < min(i,caps[j]):
                visit(x,s[:j]+(num+1,)+s[j+1:],mask)
        for a in range(w):
            if not mask>>a&1:
                visit(x,s,mask|1<<a)
    visit(0,(0,)*len(caps),0)
    fits.cache_clear()
    return tuple(out)


def exact(d, stages, whole=False):
    # stages[j] slots with j instruction bits. Full instruction
    # slots are chosen by the optimizer. B=1 throughout.
    wait = sum(stages)
    ans = tri(d)
    for last in range(ans-wait):
        if wait+last >= ans:
            break
        caps = tuple(x for j,x in enumerate((*stages,last)) for _ in range(1<<j))

        @cache
        def place(i,slots,used,budget):
            if i<0:
                return 0
            if budget < 0 or sum(slots)+budget < tri(i):
                return ans
            best = ans
            for x,s,mask in options(max(1,i),tuple(min(max(1,i),cap) for cap in caps),whole):
                if x>budget or mask & used or x>=best or any(a>b for a,b in zip(s,slots)):
                    continue
                rem = tuple(b-a for a,b in zip(s,slots))
                best = min(best,x+place(i-1,rem,used|mask,budget-x))
                if best == 0:
                    break
            return best

        ans = min(ans,wait+last+place(d,caps,0,ans-wait-last-1))
        place.cache_clear()
    return ans


if __name__ == '__main__':
    for d in range(1,6):
        for ell in range(d+1):
            for whole in (True,False):
                assert exact(d,(ell,),whole) == formula(d,1,ell,not whole)
        print('one-bit check',d,flush=True)
    for d,expected in [(3,[4,4,4,4,5,4]),(4,[5,5,6,6,6,6]),(5,[7,7,7,8,8,8])]:
        stages = [(0,0),(0,1),(0,2),(0,3),(2,0),(1,1)]
        for whole in (False,True):
            found = [exact(d,s,whole) for s in stages]
            assert found == expected,(d,whole,found)
        print('IS6 two-bit costs, d',d,expected,flush=True)
