from collections import deque
from .local_model import complete
import json
NODES={"MARKER-A":"fictional biomarker alpha","GENE-X":"fictional gene X","COHORT-1":"synthetic cohort","STUDY-42":"fictional study 42","STUDY-43":"fictional study 43","MARKER-B":"fictional biomarker beta"}
EDGES=[("MARKER-A","associated_with","GENE-X","fixture-1"),("GENE-X","represented_in","COHORT-1","fixture-2"),("COHORT-1","described_by","STUDY-42","fixture-3"),("MARKER-B","described_by","STUDY-43","fixture-4")]
def run(payload):
    start=str(payload.get("start","MARKER-A")).upper()
    max_hops=int(payload.get("max_hops",3))
    if not 1<=max_hops<=5:raise ValueError("Use 1–5 hops")
    if start not in NODES:return {"synthetic":True,"status":"no_match","paths":[]}
    queue=deque([(start,[],{start})]);paths=[]
    while queue:
        node,path,seen=queue.popleft()
        if node.startswith("STUDY-"):
            paths.append({"target":node,"label":NODES[node],"edges":path,"source_ids":[e["source"] for e in path]})
            continue
        if len(path)>=max_hops:continue
        for a,p,b,s in EDGES:
            if a==node and b not in seen:
                queue.append((b,path+[{"from":a,"relation":p,"to":b,"source":s}],seen|{b}))
    result={"synthetic":True,"status":"found" if paths else "no_match","paths":paths,"qualification":"Entire graph is fictional; no medical evidence"}
    if payload.get("use_local_model") is True and paths:
        result["unverified_model_draft"]=complete("Summarize only these fictional graph paths and preserve source IDs. "+json.dumps(paths))
    return result
