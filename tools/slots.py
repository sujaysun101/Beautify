
"""Appointment slot conflict detection."""
from dataclasses import dataclass
@dataclass
class Slot: day:str; start:int; end:int  # minutes from midnight
def overlaps(a,b): return a.day==b.day and a.start<b.end and b.start<a.end
def conflicts(slots):
    out=[]
    for i in range(len(slots)):
        for j in range(i+1,len(slots)):
            if overlaps(slots[i],slots[j]): out.append((i,j))
    return out
def is_free(slots, candidate): return all(not overlaps(candidate,s) for s in slots)
