import unittest,os,json
from io import BytesIO
from unittest.mock import patch
from lab.local_model import complete
class LocalAdapterTests(unittest.TestCase):
    def test_reject_remote(self):
        with patch.dict(os.environ,{"LAB_MODEL_ENDPOINT":"http://example.org/v1/chat/completions","LAB_MODEL_ID":"synthetic"}):
            with self.assertRaises(ValueError):complete("fictional")
    def test_missing_config(self):
        with patch.dict(os.environ,{"LAB_MODEL_ENDPOINT":"","LAB_MODEL_ID":""}):
            with self.assertRaises(ValueError):complete("fictional")

    def test_request_contract(self):
        class Response(BytesIO):
            def __enter__(self):return self
            def __exit__(self,*args):self.close()
        with patch.dict(os.environ,{"LAB_MODEL_ENDPOINT":"http://127.0.0.1:9999/v1/chat/completions","LAB_MODEL_ID":"fixture-model"}):
            with patch("urllib.request.build_opener") as build:
                build.return_value.open.return_value=Response(b'{"choices":[{"message":{"content":"fictional reply"}}]}')
                self.assertEqual(complete("synthetic prompt"),"fictional reply")
                request=build.return_value.open.call_args.args[0]
                body=json.loads(request.data)
                self.assertEqual(body["model"],"fixture-model")
                self.assertEqual(body["messages"][0]["content"],"synthetic prompt")
                build.return_value.open.return_value=Response(b'{"choices":[{"message":{"content":"fixture image reply"}}]}')
                self.assertEqual(complete("image question","data:image/png;base64,fixture"),"fixture image reply")
                body=json.loads(build.return_value.open.call_args.args[0].data)
                self.assertEqual(body["messages"][0]["content"][1]["type"],"image_url")
