from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Any

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class Pipeline(BaseModel):
    nodes: list[Any]
    edges: list[Any]

@app.get('/')
def read_root():
    return {'Ping': 'Pong'}

@app.post('/pipelines/parse')
def parse_pipeline(pipeline: Pipeline):
    nodes = pipeline.nodes
    edges = pipeline.edges

    graph = {n['id']: [] for n in nodes}
    for e in edges:
        if e['source'] in graph:
            graph[e['source']].append(e['target'])

    def has_cycle():
        visited, rec = set(), set()
        def dfs(node):
            visited.add(node)
            rec.add(node)
            for nb in graph.get(node, []):
                if nb not in visited:
                    if dfs(nb): return True
                elif nb in rec:
                    return True
            rec.remove(node)
            return False
        return any(dfs(n) for n in graph if n not in visited)

    return {
        'num_nodes': len(nodes),
        'num_edges': len(edges),
        'is_dag': not has_cycle()
    }
