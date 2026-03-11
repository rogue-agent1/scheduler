#!/usr/bin/env python3
"""Process scheduler: FIFO, Round Robin, SJF, Priority."""
import sys
class Process:
    def __init__(self,pid,arrival,burst,priority=0):
        self.pid,self.arrival,self.burst,self.priority=pid,arrival,burst,priority
        self.remaining=burst; self.start=-1; self.finish=0
def fifo(procs):
    t=0; order=sorted(procs,key=lambda p:p.arrival)
    for p in order:
        t=max(t,p.arrival); p.start=t; t+=p.burst; p.finish=t
    return order
def round_robin(procs,quantum=2):
    t=0; queue=sorted(procs[:],key=lambda p:p.arrival); ready=[]; done=[]
    while queue or ready:
        while queue and queue[0].arrival<=t: ready.append(queue.pop(0))
        if not ready: t=queue[0].arrival; continue
        p=ready.pop(0)
        if p.start<0: p.start=t
        run=min(p.remaining,quantum); t+=run; p.remaining-=run
        while queue and queue[0].arrival<=t: ready.append(queue.pop(0))
        if p.remaining>0: ready.append(p)
        else: p.finish=t; done.append(p)
    return done
def sjf(procs):
    t=0; remaining=sorted(procs[:],key=lambda p:p.arrival); done=[]
    while remaining:
        avail=[p for p in remaining if p.arrival<=t]
        if not avail: t=remaining[0].arrival; continue
        p=min(avail,key=lambda p:p.burst); remaining.remove(p)
        p.start=t; t+=p.burst; p.finish=t; done.append(p)
    return done
procs=[Process('P1',0,6),Process('P2',1,4),Process('P3',2,2),Process('P4',3,3)]
for algo,fn in [('FIFO',fifo),('SJF',sjf)]:
    ps=[Process(p.pid,p.arrival,p.burst) for p in procs]
    fn(ps)
    avg_wait=sum(p.start-p.arrival for p in ps)/len(ps)
    avg_turn=sum(p.finish-p.arrival for p in ps)/len(ps)
    print(f"\n{algo}: avg wait={avg_wait:.1f}, avg turnaround={avg_turn:.1f}")
    for p in ps: print(f"  {p.pid}: arrive={p.arrival} start={p.start} finish={p.finish}")
