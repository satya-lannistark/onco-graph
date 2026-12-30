from pathlib import Path
import argparse,json
from .core import run
def main():
    parser=argparse.ArgumentParser(description="Independent synthetic-data research prototype")
    parser.add_argument("--serve",action="store_true",help="Serve local FastAPI dashboard")
    parser.add_argument("--port",type=int,default=8000)
    parser.add_argument("--input",type=Path,help="Synthetic JSON payload only")
    args=parser.parse_args()
    if args.serve:
        import uvicorn
        uvicorn.run("lab.api:app",host="127.0.0.1",port=args.port)
    else:
        path=args.input or Path(__file__).with_name("example.json")
        print(json.dumps(run(json.loads(path.read_text(encoding="utf-8"))),indent=2,ensure_ascii=False,allow_nan=False))
if __name__=="__main__":main()
