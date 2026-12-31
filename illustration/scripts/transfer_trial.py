"""Blind fresh-context SVG trials. No model-supplied program is executed."""
import argparse, base64, hashlib, json, os, re, subprocess, sys, time
from pathlib import Path
from urllib import request, error

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT/"docs/evidence/2026-12-30-transfer"
FORMAT = """请独立创作完整、有艺术表现力的二维彩色矢量插画。禁止文字、外部素材、参考图、代码执行。只返回一个完整 SVG，不要解释或 Markdown。画幅 768×768，根 svg 有 xmlns="http://www.w3.org/2000/svg" viewBox="0 0 768 768"。仅可用 g、path、rect、circle、ellipse、polygon、polyline、line，颜色用 fill/stroke 的 #RRGGBB 或 none，可用 opacity、stroke-width、stroke-linecap、stroke-linejoin、transform。不要 style、引用或脚本。每个形至多四个手定地标，复杂轮廓通过有意义的部件分组与局部坐标变换构造。每组用简短唯一英文 id 标注用途。禁止用文字介绍画面。"""
SKILL = """通用画法：先决定画面最先读到的关系，给主体群留出可辨的外轮廓和负形。先在局部坐标中指出承重处、动作起讫、接触边界，沿这些共同锚点搭建部件。需要连接的形确实相接，有因果距离的形确实分离。用连续方向、遮挡和前后比例传达动作及空间，遮挡需留可追溯的露出端。让主要明暗和色温分组服务情绪，把最强反差与精细节奏留在焦点。下笔前在心中验证第一眼和缩略图是否还能读懂。"""
CHECK = """看你自己的首稿，找出最妨碍题意或艺术表达的一项问题。根据看到的实际画面独立修订，保留有效部分。交付完整第二稿 SVG，格式同前。"""

class NoRedirect(request.HTTPRedirectHandler):
    def redirect_request(self,*args):
        return None

def save(path, data):
    tmp=path.with_suffix(".part")
    tmp.write_bytes(data)
    tmp.replace(path)

class Client:
    def __init__(self):
        config=Path(os.getenv("XDG_CONFIG_HOME",Path.home()/".config"))/"learn_draw/model.env"
        settings=dict(line.split("=",1) for line in config.read_text().splitlines()
                      if line.startswith("LEARN_DRAW_") and "=" in line)
        self.key=settings["LEARN_DRAW_API_KEY"].strip().strip('"').strip("'")
        self.urls=settings["LEARN_DRAW_BASE_URLS"].strip().strip('"').strip("'").split(",")
        self.http=request.build_opener(request.ProxyHandler({}),NoRedirect())

    def call(self, path, messages, budget):
        payload=dict(model="default",messages=messages,max_tokens=budget,
                     temperature=0.35,reasoning_effort="low",stream=False)
        body=json.dumps(payload,ensure_ascii=False).encode()
        tag=hashlib.sha256(body).hexdigest()
        if path.exists():
            data=json.loads(path.read_text())
            if data["request"]!=tag:
                raise ValueError("existing trial has different inputs")
            return data["content"]
        attempt=0
        while True:
            url=self.urls[attempt%len(self.urls)].strip().rstrip("/")
            req=request.Request(url+"/chat/completions",data=body,headers={
                "Content-Type":"application/json","Authorization":"Bearer "+self.key,
                "Idempotency-Key":tag})
            try:
                with self.http.open(req,timeout=3600) as r:
                    reply=json.load(r)
                c=reply["choices"][0]
                data=dict(request=tag, model=reply["model"],finish=c["finish_reason"],
                          usage=reply.get("usage"),time=time.time(),content=c["message"].get("content") or "")
                save(path,json.dumps(data,ensure_ascii=False,indent=2).encode())
                print(path.parent.name,path.stem,data["finish"],len(data["content"]),flush=True)
                return data["content"]
            except error.HTTPError as e:
                if e.code not in (408,429,500,502,503,504):
                    raise RuntimeError(f"HTTP {e.code}") from None
            except (error.URLError,TimeoutError,ConnectionError):
                pass
            attempt+=1
            time.sleep(min(120,2**min(7,attempt)))
