"""Local demo server, intentionally bound to loopback by default."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse
from pathlib import Path
from uuid import uuid4
import json
import threading
import argparse
from .world import ReviewWorld, NOTICES, OUTCOMES
from .agents import POLICIES, run_episode
from .bench import benchmark

WEB=Path(__file__).resolve().parent.parent/"web"
WORLDS={}
LOCK=threading.RLock()

class Handler(BaseHTTPRequestHandler):
    def reply(self,obj,status=200):
        body=json.dumps(obj,ensure_ascii=False).encode()
        self.send_response(status);self.send_header("Content-Type","application/json; charset=utf-8")
        self.send_header("Content-Length",str(len(body)));self.send_header("Cache-Control","no-store")
        self.send_header("X-Content-Type-Options","nosniff");self.end_headers();self.wfile.write(body)
    def do_GET(self):
        path=urlparse(self.path).path
        if path not in ("/","/index.html","/style.css","/app.js"):
            return self.reply({"error":"Not found"},404)
        name="index.html" if path=="/" else path[1:]
        data=(WEB/name).read_bytes()
        self.send_response(200);self.send_header("Content-Type",{"html":"text/html","css":"text/css","js":"text/javascript"}[name.split(".")[-1]]+";charset=utf-8")
        self.send_header("Content-Length",str(len(data)));self.send_header("Cache-Control","no-store")
        self.send_header("Content-Security-Policy","default-src 'self'; style-src 'self' 'unsafe-inline'; script-src 'self'; connect-src 'self'; img-src 'self' data:; frame-ancestors 'none'")
        self.send_header("X-Content-Type-Options","nosniff");self.end_headers();self.wfile.write(data)
    def do_POST(self):
        path=urlparse(self.path).path
        try:
            size=int(self.headers.get("Content-Length","0"))
            if not 1<=size<=16384: return self.reply({"error":"Invalid payload size"},400)
            q=json.loads(self.rfile.read(size))
            if not isinstance(q,dict): return self.reply({"error":"Expected object"},400)
            if path=="/api/new":
                seed=int(q["seed"]);level=q.get("difficulty") or None
                if not 0<=seed<=2**31-1: raise ValueError("seed outside range")
                w=ReviewWorld(seed,level); sid=uuid4().hex
                with LOCK:
                    if len(WORLDS)>=200: WORLDS.pop(next(iter(WORLDS)))
                    WORLDS[sid]=w
                return self.reply({"session":sid,"observation":w.observation(),"notices":NOTICES,"outcomes":OUTCOMES})
            if path in ("/api/step","/api/auto"):
                with LOCK:
                    w=WORLDS[q["session"]]
                    if w.done: return self.reply({"error":"Episode ended"},409)
                    a=q.get("action") if path.endswith("step") else POLICIES[q["policy"]](w.observation())
                    obs,reward,done,info=w.step(a)
                    alk=None
                    if done:
                        try:
                            from .alk_integration import alk_grade
                            alk=alk_grade(w.report())
                        except ModuleNotFoundError:
                            alk={"unavailable":"Install requirements.txt to enable Future AGI ALK metrics."}
                        except Exception:
                            alk={"unavailable":"ALK evaluation did not complete; run the CLI to inspect."}
                    return self.reply({"observation":obs,"reward":reward,"done":done,"trace":w.trace,
                                       "total_reward":round(w.total_reward,4),"grade":w.grade() if done else None,"alk":alk})
            if path=="/api/benchmark":
                seed=int(q.get("seed",10001));n=int(q.get("count",30))
                if not 0<=seed<=2**31-500 or not 1<=n<=300: raise ValueError("benchmark input")
                return self.reply(benchmark(seed,n))
            return self.reply({"error":"Not found"},404)
        except (ValueError,TypeError,KeyError,RuntimeError) as e:
            return self.reply({"error":"Invalid or unavailable request: "+str(e)[:120]},400)
    def log_message(self,format,*args):
        if self.path.startswith("/api/"): return
        super().log_message(format,*args)
def main():
    p=argparse.ArgumentParser();p.add_argument("--port",type=int,default=8765);p.add_argument("--host",default="127.0.0.1")
    a=p.parse_args();s=ThreadingHTTPServer((a.host,a.port),Handler)
    print(f"TrustGuard running at http://{a.host}:{a.port}",flush=True);s.serve_forever()
if __name__=="__main__":main()
