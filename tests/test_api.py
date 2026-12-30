import unittest,json
from pathlib import Path
from fastapi.testclient import TestClient
from lab.api import app
class ApiTests(unittest.TestCase):
    def test_api_roundtrip(self):
        client=TestClient(app)
        self.assertEqual(client.get("/health").status_code,200)
        sample=client.get("/api/example").json()
        self.assertEqual(sample,json.loads(Path("data/synthetic/example.json").read_text()))
        self.assertEqual(client.post("/api/run",json={"synthetic_only":True,"payload":sample}).status_code,200)
        self.assertEqual(client.get("/").status_code,200)
        self.assertIn("Research use only",client.get("/").text)
    def test_requires_ack(self):
        client=TestClient(app)
        self.assertEqual(client.post("/api/run",json={"payload":{}}).status_code,400)
