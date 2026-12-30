"""Optional, local-only OpenAI-compatible inference. Never executes model text."""
import json,os,urllib.request,urllib.parse,urllib.error
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):return None
def complete(prompt,image_data_url=None):
    url=os.getenv("LAB_MODEL_ENDPOINT","")
    model=os.getenv("LAB_MODEL_ID","")
    if not url or not model: raise ValueError("Set LAB_MODEL_ENDPOINT and LAB_MODEL_ID for optional local model mode")
    parsed=urllib.parse.urlparse(url)
    if parsed.scheme!="http" or parsed.hostname not in {"127.0.0.1","localhost","::1"} or parsed.username or parsed.password or parsed.path!="/v1/chat/completions":
        raise ValueError("Only a local HTTP /v1/chat/completions endpoint is supported")
    content=prompt if image_data_url is None else [{"type":"text","text":prompt},{"type":"image_url","image_url":{"url":image_data_url}}]
    body=json.dumps({"model":model,"messages":[{"role":"user","content":content}],"temperature":0,"max_tokens":450}).encode()
    opener=urllib.request.build_opener(urllib.request.ProxyHandler({}),NoRedirect())
    try:
        with opener.open(urllib.request.Request(url,data=body,headers={"Content-Type":"application/json"}),timeout=120) as response:
            result=json.loads(response.read(2_000_000))
        content=result["choices"][0]["message"]["content"]
    except (OSError,ValueError,KeyError,IndexError,TypeError) as exc:
        raise ValueError("Local model call failed or returned an unsupported response") from exc
    if not isinstance(content,str):raise ValueError("Expected text model output")
    return content
