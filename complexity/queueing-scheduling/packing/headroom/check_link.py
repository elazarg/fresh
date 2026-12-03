"""Independent packet, token, and interval checks for the shared-link replay."""
import argparse
import csv
import itertools
import random
import subprocess
import tempfile
from collections import Counter, deque
from datetime import datetime, timedelta, timezone
from fractions import Fraction
from heapq import heappop, heappush
from pathlib import Path

from check_one_fast_worker import ORIGIN, S, DEADLINE, align
from decode_budget import Decoder, prefill

BYTES, F = 196608, 25270


def fields(line):
    return dict(word.split("=") for word in line.split())


def token_replay(rows, cap, nprompt, ndec, buffers, rate, setup, policy, age=0, cutoff=0, bound=2048):
    # Each decoder emits at most one token per job at a grid tick. Payloads
    # are enqueued only when the job reaches a transfer in its execution.
    events = []
    order = {s:i for i,s in enumerate(("finish", "release_pair", "source_free", "prompt_end",
                                       "boost_end", "fast_admit", "ordinary_step", "fast_step", "arrival"))}
    jobs = [dict(p=p,d=d,r=ORIGIN+r,steps=0,boosted=0) for r,p,d in rows]
    inlet, prompt_q = deque(), deque()
    source = [dict(busy=False, cached={}) for _ in range(nprompt)]
    normal, pair = [dict() for _ in range(ndec)], {}
    peak = Counter()
    peak.update(requests=len(jobs), all_decode_steps=sum(j["d"] for j in jobs), fast_workers=int(cap>0),
                output_bound=bound, link_MBps=rate, copy_setup_us=setup, cap=cap, source_buffers=buffers)
    link_end = 0
    batches = Counter()

    def event(t, kind, i):
        heappush(events,(t,order[kind],i,kind))

    def size_us(tokens):
        return setup + (tokens*BYTES+rate-1)//rate

    def transfer(t,tokens):
        nonlocal link_end
        link_end = max(t,link_end)+size_us(tokens)
        peak["copies"] += 1
        peak["max_transfer_us"] = max(peak["max_transfer_us"],link_end-t)
        return link_end

    def free_source(p):
        return next((w for w,s in enumerate(source) if not s["busy"] and len(s["cached"])<buffers
                     and sum(s["cached"].values())+p<=65536),None)

    def assign_prompt(t,i,w):
        p = jobs[i]["p"]
        s = source[w]
        jobs[i]["source"] = w
        s["busy"] = True
        s["cached"][i] = p
        peak["peak_source_kv"] = max(peak["peak_source_kv"],sum(s["cached"].values()))
        peak["prefill_workers"] = max(peak["prefill_workers"],w+1)
        event(t+prefill((p+127)//128),"prompt_end",i)

    def prompts(t):
        if policy!="reserve":
            dispatch(t)
            return
        while prompt_q:
            i = prompt_q[0]
            w = free_source(jobs[i]["p"])
            if w is None:
                return
            prompt_q.popleft()
            assign_prompt(t,i,w)

    def dispatch(t):
        while inlet:
            i = min(inlet,key=lambda i:((int(jobs[i]["p"]>=cutoff) if cutoff else jobs[i]["p"]),i)) if policy=="short-ready" else inlet[0]
            if age and t-jobs[inlet[0]]["r"]>=age*1000000:
                i = inlet[0]
            src = free_source(jobs[i]["p"])
            if policy!="reserve" and src is None:
                return
            need = jobs[i]["p"]+bound
            for w,mem in enumerate(normal):
                if len(mem)<32 and sum(mem.values())+need<=65536:
                    break
            else:
                return
            inlet.remove(i)
            mem[i] = need
            jobs[i]["worker"] = w
            peak["ordinary_decode_workers"] = max(peak["ordinary_decode_workers"],w+1)
            if policy=="reserve":
                prompt_q.append(i)
                prompts(t)
            else:
                assign_prompt(t,i,src)

    def ordinary(t,i):
        j = jobs[i]
        if j["steps"]==j["d"]:
            event(t,"finish",i)
        elif j["steps"]==j["prefix"] and j["budget"] and not j.get("attempted"):
            event(t,"fast_admit",i)
        else:
            event(t,"ordinary_step",i)

    for i,j in enumerate(jobs):
        event(j["r"],"arrival",i)
    while events:
        t,_,i,kind = heappop(events)
        j = jobs[i]
        if kind=="arrival":
            inlet.append(i)
            dispatch(t)
        elif kind=="prompt_end":
            s = source[j["source"]]
            s["busy"] = False
            if not j["d"]:
                del s["cached"][i]
                event(t,"finish",i)
            else:
                end = transfer(t,j["p"])
                event(end,"source_free",i)
                start = align(end,S)
                slack = DEADLINE+j["r"]-start
                entry = size_us(j["p"]+max(0,slack)//S)+F-1
                model = Decoder(fast=F,setup=entry)
                lengths = (z for z in range(max(0,slack)//F+1)
                           if model.minimum(slack,z) is not None and model.minimum(slack,z)<=cap)
                k = max(lengths,default=0)
                h = model.minimum(slack,k) or 0
                j.update(prefix=k-h,budget=h,reserve=j["p"]+min(bound,k))
                ordinary(start,i)
            prompts(t)
        elif kind=="source_free":
            del source[j["source"]]["cached"][i]
            prompts(t)
        elif kind=="fast_admit":
            j["attempted"] = True
            if len(pair)<32 and sum(pair.values())+j["reserve"]<=65536:
                pair[i] = j["reserve"]
                peak["fast_requests"] += 1
                peak["fast_peak_slots"] = max(peak["fast_peak_slots"],len(pair))
                peak["fast_peak_reserved_kv"] = max(peak["fast_peak_reserved_kv"],sum(pair.values()))
                event(align(transfer(t,j["p"]+j["steps"]),F),"fast_step",i)
            else:
                peak["fast_denied"] += 1
                ordinary(t,i)
        elif kind in ("fast_step","ordinary_step"):
            fast = kind=="fast_step"
            duration = F if fast else S
            assert t%duration==0
            key = (-1 if fast else j["worker"],t)
            batches[key] += 1
            assert batches[key]<=32
            j["steps"] += 1
            if fast:
                j["boosted"] += 1
                peak["fast_steps"] += 1
                term = j["steps"]==j["d"] or j["boosted"]==j["budget"]
                event(t+F,"boost_end" if term else "fast_step",i)
            else:
                ordinary(t+duration,i)
        elif kind=="boost_end":
            if j["steps"]==j["d"]:
                del pair[i]
                event(t,"finish",i)
            else:
                end = transfer(t,j["p"]+j["steps"])
                event(end,"release_pair",i)
                ordinary(align(end,S),i)
        elif kind=="release_pair":
            del pair[i]
        elif kind=="finish":
            del normal[j["worker"]][i]
            peak["completed"] += 1
            lag = t-j["r"]
            peak["misses"] += lag>DEADLINE
            peak["max_latency_us"] = max(peak["max_latency_us"],lag)
            group = 0 if j["p"]<1024 else 1 if j["p"]<4096 else 2
            peak[f"group{group}_n"] += 1
            peak[f"group{group}_misses"] += lag>DEADLINE
            dispatch(t)
    assert not pair and not any(normal) and all(not s["cached"] for s in source)
    return peak


def write_trace(path, rows):
    with path.open("w") as f:
        w = csv.writer(f)
        w.writerow(["TIMESTAMP","ContextTokens","GeneratedTokens"])
        for r,p,d in rows:
            when = datetime(1970,1,1,tzinfo=timezone.utc)+timedelta(microseconds=ORIGIN+r)
            w.writerow([when.isoformat(" ",timespec="microseconds"),p,d+1])


def tests(exe):
    rng = random.Random(824)
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp)/"trace.csv"
        for limit, ndec, buffers, cap, rate, policy, age in [
            (5,4,1,301,25000,"reserve",0), (3,2,2,328,4000,"reserve",0), (48,12,2,328,22000,"reserve",0),
            (2,2,3,0,15000,"reserve",0), (4,3,2,328,24000,"short-ready",0),
            (4,3,2,328,24000,"fifo-ready",0), (48,12,2,328,22000,"short-ready",0), (3,2,2,328,4000,"short-ready",1)
        ]:
            rows = sorted([(0,6000,900)]*40 + [(rng.randrange(7_000_000),rng.randint(1,7999),
                                                  rng.choice([0,1,410,631,800,1600])) for _ in range(40)])
            write_trace(path,rows)
            cutoff = 4200 if age else 0
            bound = 8192 if age else 2048
            expected = token_replay(rows,cap,limit,ndec,buffers,rate,100,policy,age,cutoff,bound)
            cmd = [exe,str(path),str(cap),"-",str(limit),"100",str(F),"--link",str(rate),str(ndec),str(buffers),policy,str(age),str(cutoff),f"--decode-bound={bound}"]
            actual = {k:int(v) for k,v in fields(subprocess.check_output(cmd,text=True)).items()}
            assert all(actual[k]==expected[k] for k in actual), (actual,expected)
        # With cap zero, each nonterminal prefill emits exactly one known payload.
        # Check the linearithmic maximum-density audit against all intervals,
        # including simultaneous releases and ties. All prompt workers are free.
        for _ in range(24):
            rows = sorted((rng.randrange(4)*6000,rng.choice([3,118,118,350]),rng.choice([0,1,2]))
                          for _ in range(34))
            write_trace(path,rows)
            tau = rng.choice([5000,10000,60000])
            packets = sorted((ORIGIN+r+prefill((p+127)//128),p) for r,p,d in rows if d)
            ans = fields(subprocess.check_output([exe,str(path),"0","-","40",str(tau),str(F),"--fabric"],
                                                  text=True).splitlines()[0])
            peak = max(Fraction(sum(p for _,p in packets[i:j+1]),packets[j][0]-packets[i][0]+tau)
                       for j in range(len(packets)) for i in range(j+1))
            assert int(ans["copies"])==len(packets)
            assert peak==Fraction(int(ans["witness_tokens"]),int(ans["witness_span_us"]))
        # Compare the scheduler-independent bound against enumeration of every
        # subset whose whole transfer windows fit in each partition's envelope.
        rows = sorted((r,p,d) for r in [0,95_000_000] for p,d in
                      [(7900,1080),(7800,1080),(6800,1100),(7300,1500),(10,0),(8000,1070)])
        write_trace(path,rows)
        bounds = subprocess.check_output([exe,str(path),"--cut-bound","-"],text=True).splitlines()
        for line in bounds[:201:25]:
            v = {k:int(x) for k,x in fields(line).items()}
            forced,groups = 0,{}
            for r,p,d in rows:
                r += ORIGIN
                a = r+prefill((p+127)//128)
                b = r+DEADLINE-F*d
                if a>b:
                    forced += 1
                elif d:
                    groups.setdefault(r//(1_000_000*v["bin_seconds"]),[]).append((a,b,p))
            for packets in groups.values():
                avail = (max(b for _,b,_ in packets)-min(a for a,_,_ in packets))*v["link_MBps"]
                sizes = [p for _,_,p in packets]
                keep = max(k for k in range(len(sizes)+1) if any(sum(xs)*BYTES<=avail
                           for xs in itertools.combinations(sizes,k)))
                forced += len(sizes)-keep
            assert forced==v["forced_misses"]
    print("8 token-by-token linked fleets, 24 exhaustive fabric interval checks and 9 exhaustive cut checks passed.")


def verify_full_cut(path, first_date="2024-05-13", configs=((12500,7680),(17300,1920)), byte_only=False):
    # Independent implementation for the two critical payload rates. Store
    # bytes directly, then sort each bin's histogram from cheapest to dearest.
    buckets = {sec:{} for _,sec in configs}
    requests = intrinsic = 0
    epoch = datetime(1970,1,1,tzinfo=timezone.utc)
    with open(path,newline="") as f:
        rows = csv.reader(f)
        next(rows)
        for stamp,p,d in rows:
            if stamp[:10]<first_date:
                continue
            delta = datetime.fromisoformat(stamp)-epoch
            r = (delta.days*86400+delta.seconds)*1000000+delta.microseconds
            p,d = int(p),int(d)-1
            a,b = r+prefill((p+127)//128),r+DEADLINE-F*d
            if byte_only:
                a,b = r,r+DEADLINE
            requests += 1
            if a>b:
                intrinsic += 1
            elif d:
                for _,sec in configs:
                    bucket = buckets[sec]
                    key = r//(sec*1000000)
                    if key not in bucket:
                        bucket[key] = [a,b,Counter()]
                    data = bucket[key]
                    data[0] = min(data[0],a)
                    data[1] = max(data[1],b)
                    data[2][p] += 1
    for rate,sec in configs:
        forced = intrinsic
        for a,b,hist in buckets[sec].values():
            budget = rate*(b-a)
            for p,n in sorted(hist.items()):
                take = min(n,budget//(p*BYTES))
                budget -= take*p*BYTES
                forced += n-take
        print(f"requests={requests} intrinsic={intrinsic} MBps={rate} forced_misses={forced}",flush=True)


if __name__=="__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("exe")
    ap.add_argument("--full-cut",metavar="CONVERSATION_CSV")
    ap.add_argument("--full-bytes",nargs=4,metavar=("CSV","FIRST_DATE","MBPS","BIN_SECONDS"))
    args = ap.parse_args()
    tests(str(Path(args.exe).resolve()))
    if args.full_cut:
        verify_full_cut(args.full_cut)
    if args.full_bytes:
        path,day,rate,sec = args.full_bytes
        verify_full_cut(path,day,[(int(rate),int(sec))],True)
