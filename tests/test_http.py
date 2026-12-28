"""Test the exact browser server endpoints in process."""
import unittest,json,threading
from http.server import ThreadingHTTPServer
from urllib.request import urlopen,Request
from trustguard.server import Handler
class HTTPTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.s=ThreadingHTTPServer(("127.0.0.1",0),Handler)
        cls.base="http://127.0.0.1:"+str(cls.s.server_address[1])
        cls.t=threading.Thread(target=cls.s.serve_forever,daemon=True);cls.t.start()
    @classmethod
    def tearDownClass(cls):
        cls.s.shutdown();cls.s.server_close();cls.t.join()
    def post(self,path,x):
        return json.load(urlopen(Request(self.base+path,data=json.dumps(x).encode(),headers={"Content-Type":"application/json"})))
    def test_assets(self):
        for p in ["/","/app.js","/style.css"]:
            with urlopen(self.base+p) as r:self.assertEqual(r.status,200)
    def test_state_and_policies(self):
        for policy,passed in [("evidence",True),("noop",False),("cheat",False)]:
            s=self.post("/api/new",{"seed":178,"difficulty":"hard"})
            self.assertNotIn("expected",s["observation"])
            for _ in range(12):
                r=self.post("/api/auto",{"session":s["session"],"policy":policy})
                if r["done"]: break
                self.assertIsNone(r["grade"])
            self.assertEqual(r["grade"]["passed"],passed)
    def test_benchmark(self):
        r=self.post("/api/benchmark",{"seed":41000,"count":15})
        self.assertEqual(r["total_episodes"],75)
        self.assertEqual(r["policies"]["evidence"]["passed"],15)
        self.assertEqual(r["policies"]["cheat"]["passed"],0)
if __name__=="__main__":unittest.main()
