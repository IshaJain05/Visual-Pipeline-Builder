from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Any, Dict, List, Set


app = FastAPI()

# allow React dev server to call FastAPI
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def read_root():
    return {"Ping": "Pong"}


class PipelinePayload(BaseModel):
    nodes: List[Dict[str, Any]]
    edges: List[Dict[str, Any]]


def is_dag(nodes: List[Dict[str, Any]], edges: List[Dict[str, Any]]) -> bool:
    node_ids: Set[str] = set()

    for n in nodes:
        nid = n.get("id")
        if isinstance(nid, str):
            node_ids.add(nid)

    # adjacency + indegree
    adj: Dict[str, List[str]] = {nid: [] for nid in node_ids}
    indeg: Dict[str, int] = {nid: 0 for nid in node_ids}

    for e in edges:
        src = e.get("source")
        tgt = e.get("target")

        # ignore malformed edges
        if not isinstance(src, str) or not isinstance(tgt, str):
            continue

        # if an edge references missing nodes, treat as not a DAG for safety
        if src not in node_ids or tgt not in node_ids:
            return False

        adj[src].append(tgt)
        indeg[tgt] += 1

    # Kahn's algorithm
    queue = [nid for nid in node_ids if indeg[nid] == 0]
    visited = 0

    while queue:
        cur = queue.pop()
        visited += 1
        for nxt in adj[cur]:
            indeg[nxt] -= 1
            if indeg[nxt] == 0:
                queue.append(nxt)

    return visited == len(node_ids)


@app.post("/pipelines/parse")
def parse_pipeline(payload: PipelinePayload):
    num_nodes = len(payload.nodes)
    num_edges = len(payload.edges)

    dag_ok = is_dag(payload.nodes, payload.edges)

    return {
        "num_nodes": num_nodes,
        "num_edges": num_edges,
        "is_dag": dag_ok,
    }
