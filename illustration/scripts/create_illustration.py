"""Create one complete illustration with one visual self-revision.

Use a fresh output directory for each live task. ``--replay`` rebuilds an
existing run from its saved responses or from a named frozen example.
"""
from __future__ import annotations

import argparse
import fcntl
import hashlib
import json
import os
import re
import sys
import tempfile
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts import transfer_render
from scripts.transfer_names import normalize_ids
from scripts.transfer_paircheck import index_svg, measure as measure_contacts
from scripts.transfer_trial import Client, FORMAT as BASE_FORMAT, SKILL, save

ROOT = Path(__file__).resolve().parents[1]
LIGHT = ROOT / "docs/evidence/2026-12-30-light-skill"
SCENE = ROOT / "docs/evidence/2026-12-30-scene-transfer"
VERSION = 1
MARKER = ".create_illustration.json"
FORMAT = BASE_FORMAT + """
SVG补充限制：可在根元素的直接子元素 <defs> 中定义带唯一 id 的 <linearGradient> 或 <radialGradient>，每个渐变含 2 至 32 个按 offset 递增的 <stop>。渐变坐标使用 objectBoundingBox 单位。形状的 fill 或 stroke 可使用 url(#渐变id)，也可使用前述纯色或 none。渐变只允许本 SVG 内定义和引用。"""
TECHNIQUE = """通用光色表现技法：自己构思整体明暗、冷暖节奏、前后遮挡与留白。用受支持的线性或径向渐变传达焦点与空气感，动作和关键接触靠轮廓。"""
REVISE = """这是你刚才完整作品的原尺寸 768×768 渲染。请观察自己的画面，根据实际看到的结果独立修订一次，使题意和艺术表现更清楚，同时保留有效部分。只返回完整 SVG。"""
REPAIR = """上次回答未能作为有效的完整 SVG 被解析。请仅修复输出格式或 SVG 语法，使它成为一个完整且有效的 SVG。必须尽量逐项保留原回答中所有视觉内容、形状、位置、颜色和细节，不得重新构思、增删或改动图形。只返回完整 SVG。"""
CHOOSE = """你是此幅原创插画的作者。现在只做结构审查。这里是题目、你画的原尺寸图和临时编号的 SVG 源码。找出最需要接触、支承或附着的部件关系。优先核实看似悬空、断开和接触含混处。对每一对，指出两个各自独立的 data-n 整数编号，优先具体形状，避免以父组和自身子元素配对。一个部件的两端可分别检查，需涉及承重和动作道具。只返回至多 12 对的 JSON 二维整数数组，如 [[1,2],[3,4]]。不画图，不要解释。"""
EXAMPLES = {
    "egret": ("lotus_egret", "莲池里，一只白鹭展开翅膀，脚下水花刚溅起", LIGHT),
    "harbor": ("night_harbor", "夜港的灯塔亮了，一艘小帆船迎着光归来", LIGHT),
    "swing": ("swing", "杏花树下，女孩荡着秋千，笑着伸直双腿。", SCENE),
    "mill": ("mill", "风吹过金色麦田，远处的风车正在转动。", SCENE),
}


def _digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _system() -> str:
    return FORMAT + "\n" + SKILL + "\n" + TECHNIQUE


def _brief(brief: str) -> str:
    return ("请独立创作一幅完整、有艺术表现力的二维彩色插画。题意只有这一句，人物、细节、场景和画法由你自行构思。"
            "画幅 768×768，不要文字或说明，只返回完整 SVG。\n\n题意：" + brief)


def _messages(brief: str) -> list[dict[str, Any]]:
    return [{"role": "system", "content": _system()}, {"role": "user", "content": _brief(brief)}]


def _payload(messages: list[dict[str, Any]], budget: int) -> dict[str, Any]:
    return dict(model="default", messages=messages, max_tokens=budget,
                temperature=0.35, reasoning_effort="low", stream=False)


def _request_hash(messages: list[dict[str, Any]], budget: int) -> str:
    return _digest(json.dumps(_payload(messages, budget), ensure_ascii=False).encode())


def _svg(answer: str) -> str:
    match = re.fullmatch(r"\s*(?:```(?:svg|xml)?\s*)?(<svg\b.*</svg>)\s*(?:```)?\s*", answer, re.S)
    if not match:
        raise ValueError("response is not one complete SVG")
    normalized = normalize_ids(match.group(1))
    transfer_render.validate_svg(normalized)
    return normalized


def _write_json(path: Path, data: dict[str, Any]) -> None:
    save(path, json.dumps(data, ensure_ascii=False, indent=2).encode())


def _call(client: Any, root: Path, name: str, messages: list[dict[str, Any]], budget: int) -> str:
    path = root / f"{name}.json"
    request = _payload(messages, budget)
    save(root / f"{name}.request.json", json.dumps(request, ensure_ascii=False, indent=2).encode())
    return client.call(path, messages, budget)


def _parse_stage(client: Any, root: Path, stage: str, answer: str,
                 context: list[dict[str, Any]], budget: int) -> tuple[str, str]:
    save(root / f"{stage}.txt", answer.encode())
    try:
        return _svg(answer), answer
    except ValueError as exc:
        save(root / f"{stage}_failure.txt", f"{type(exc).__name__}: {exc}".encode())
        repaired = _call(client, root, f"{stage}_repair", context + [
            {"role": "assistant", "content": answer}, {"role": "user", "content": REPAIR},
        ], budget)
        save(root / f"{stage}_repair.txt", repaired.encode())
        return _svg(repaired), repaired


def _render_stage(root: Path, label: str, svg: str) -> bytes:
    png = transfer_render.render_svg(svg)
    save(root / f"{label}.svg", svg.encode())
    save(root / f"{label}.png", png_bytes := _png_bytes(png))
    return png_bytes


def _png_bytes(image: Any) -> bytes:
    from io import BytesIO
    stream = BytesIO()
    image.save(stream, format="PNG", optimize=False)
    return stream.getvalue()


def _manifest(brief: str, measure: bool = False) -> dict[str, Any]:
    manifest = {"version": VERSION, "brief": brief, "system_sha256": _digest(_system().encode()),
                "revision_sha256": _digest(REVISE.encode()), "budget": 16384}
    if measure:
        manifest["measure"] = True
        manifest["choose_sha256"] = _digest(CHOOSE.encode())
        manifest["measure_budget"] = 4096
    return manifest


def _open(root: Path, brief: str, measure: bool = False) -> dict[str, Any]:
    expected = _manifest(brief, measure)
    marker = root / MARKER
    if root.exists():
        if not root.is_dir():
            raise FileExistsError(f"输出路径不是目录：{root}")
        if not marker.is_file():
            if any(root.iterdir()):
                raise FileExistsError("输出目录已有内容，拒绝覆盖")
            current = {**expected, "complete": False}
            _write_json(marker, current)
            return current
        current = json.loads(marker.read_text(encoding="utf-8"))
        if any(current.get(k) != v for k, v in expected.items()):
            raise FileExistsError("输出目录属于另一题意或协议，拒绝覆盖")
        if current.get("complete"):
            raise FileExistsError("目录已有完整成果，请用 --replay 核验")
        return current
    root.mkdir(parents=True, exist_ok=False)
    current = {**expected, "complete": False}
    _write_json(marker, current)
    return current


def _measure_first(client: Any, root: Path, brief: str, svg: str, png: bytes) -> list[dict[str, Any]]:
    indexed = index_svg(svg)
    text = CHOOSE + "\n\n原始题意：" + brief + "\n" + indexed
    image = {"type": "image_url", "image_url": {
        "url": "data:image/png;base64," + __import__("base64").b64encode(png).decode()}}
    messages = [{"role": "user", "content": [{"type": "text", "text": text}, image]}]
    answer = _call(client, root, "measure", messages, 4096)
    save(root / "measure.txt", answer.encode())
    try:
        pairs = json.loads(re.sub(r"^\s*```(?:json)?\s*|\s*```\s*$", "", answer))
        if not isinstance(pairs, list) or len(pairs) > 12:
            raise ValueError("bad list")
    except (ValueError, TypeError):
        pairs = []
    reports: list[dict[str, Any]] = []
    for pair in pairs:
        try:
            reports.extend(measure_contacts(svg, [pair]))
        except (ValueError, TypeError, KeyError, IndexError) as exc:
            reports.append({"invalid": pair, "error": str(exc)})
    save(root / "measure_results.json", json.dumps(reports, ensure_ascii=False, indent=2).encode())
    return reports


def _revision_messages(brief: str, answer: str, png: bytes,
                       measure_context: tuple[str, list[dict[str, Any]]] | None = None) -> list[dict[str, Any]]:
    prompt = REVISE
    if measure_context is not None:
        indexed, reports = measure_context
        prompt += ("\n\n以下是原图的临时编号 SVG 副本，只用于对应你刚才选择的部件关系。请勿将 data-n 写入成品，也不要更改或另画指定内容。\n"
                   + indexed + "\n\n你选择的部件关系：" + json.dumps([r.get("pair", r.get("invalid")) for r in reports], ensure_ascii=False)
                   + "\n实测结果：" + json.dumps(reports, ensure_ascii=False))
    return _messages(brief) + [
        {"role": "assistant", "content": answer},
        {"role": "user", "content": [
            {"type": "text", "text": prompt},
            {"type": "image_url", "image_url": {"url": "data:image/png;base64," + __import__("base64").b64encode(png).decode()}},
        ]},
    ]


def _copy_first_from(source: Path, root: Path, brief: str) -> None:
    marker = source / MARKER
    if marker.is_symlink() or not marker.is_file():
        raise FileNotFoundError("配对来源缺少插画清单")
    state = json.loads(marker.read_text(encoding="utf-8"))
    if state.get("brief") != brief:
        raise ValueError("配对来源题意不同")
    if not state.get("complete") or state.get("measure", False):
        raise ValueError("配对来源必须是已完成的默认模式成果")
    recorded = state.get("outputs")
    first_names = {"first.json", "first.request.json", "first.txt", "first.svg", "first.png"}
    if not isinstance(recorded, dict) or not first_names.issubset(recorded):
        raise ValueError("配对来源缺少完整首稿文件")
    for name in first_names:
        path = source / name
        if path.is_symlink() or not path.is_file() or _digest(path.read_bytes()) != recorded[name]:
            raise ValueError(f"配对首稿校验失败：{name}")
    messages = _messages(brief)
    raw = json.loads((source / "first.json").read_text(encoding="utf-8"))
    if raw.get("request") != _request_hash(messages, 16384) or raw.get("model") != "default":
        raise ValueError("配对首稿请求或模型不匹配")
    source_svg = (source / "first.svg").read_text(encoding="utf-8")
    try:
        effective = _svg(raw["content"])
    except (ValueError, KeyError, TypeError):
        repair_path = source / "first_repair.json"
        if not repair_path.is_file():
            raise ValueError("配对首稿曾格式失败且没有成功修复")
        repair = json.loads(repair_path.read_text(encoding="utf-8"))
        repair_messages = messages + [
            {"role": "assistant", "content": raw["content"]}, {"role": "user", "content": REPAIR},
        ]
        if repair.get("request") != _request_hash(repair_messages, 16384) or repair.get("model") != "default":
            raise ValueError("配对首稿修复请求或模型不匹配")
        effective = _svg(repair.get("content", ""))
        for extra in ("first_failure.txt", "first_repair.json", "first_repair.request.json", "first_repair.txt"):
            if extra in recorded:
                if not (source / extra).is_file() or _digest((source / extra).read_bytes()) != recorded[extra]:
                    raise ValueError(f"配对首稿校验失败：{extra}")
                save(root / extra, (source / extra).read_bytes())
    if effective.encode() != source_svg.encode():
        raise ValueError("配对来源首稿 SVG 与缓存回答不一致")
    png = _png_bytes(transfer_render.render_svg(effective))
    if png != (source / "first.png").read_bytes():
        raise ValueError("配对来源首稿图像与 SVG 不一致")
    for name in first_names:
        save(root / name, (source / name).read_bytes())


def create_illustration(output: str | Path, brief: str, client: Any | None = None,
                        *, measure: bool = False, from_first: str | Path | None = None) -> Path:
    if not brief.strip():
        raise ValueError("短意图不能为空")
    if from_first is not None and not measure:
        raise ValueError("--from-first 只能与 --measure 一起使用")
    root = Path(output).resolve()
    root.mkdir(parents=True, exist_ok=True)
    fd = os.open(root, os.O_RDONLY | os.O_DIRECTORY)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        state = _open(root, brief, measure)
        active = client if client is not None else Client()
        budget = state["budget"]
        first_context = _messages(brief)
        if from_first is not None:
            _copy_first_from(Path(from_first).resolve(), root, brief)
            state["paired_first_sha256"] = _digest((root / "first.json").read_bytes())
            _write_json(root / MARKER, state)
        if from_first is None:
            first_answer = _call(active, root, "first", first_context, budget)
            first_svg, first_context_answer = _parse_stage(active, root, "first", first_answer, first_context, budget)
            first_png = _render_stage(root, "first", first_svg)
        elif (root / "first.json").is_file():
            raw_first = json.loads((root / "first.json").read_text(encoding="utf-8"))
            first_answer = raw_first["content"]
            try:
                first_svg = _svg(first_answer)
                first_context_answer = first_answer
            except ValueError:
                first_context_answer = json.loads((root / "first_repair.json").read_text(encoding="utf-8"))["content"]
                first_svg = _svg(first_context_answer)
            first_png = (root / "first.png").read_bytes()
        else:
            raise ValueError("配对首稿缓存缺失")
        measure_context = None
        if measure:
            indexed = index_svg(first_svg)
            reports = _measure_first(active, root, brief, first_svg, first_png)
            measure_context = (indexed, reports)
        revision_context = _revision_messages(brief, first_context_answer, first_png, measure_context)
        revision_answer = _call(active, root, "revision", revision_context, budget)
        final_svg, _ = _parse_stage(active, root, "final", revision_answer, revision_context, budget)
        _render_stage(root, "final", final_svg)
        names = sorted(p.name for p in root.iterdir() if p.is_file() and p.name != MARKER)
        state["complete"] = True
        state["outputs"] = {name: _digest((root / name).read_bytes()) for name in names}
        _write_json(root / MARKER, state)
        return root
    finally:
        os.close(fd)


class _ReplayClient:
    def __init__(self, source: Path):
        self.source = source
        self.phase = ""

    def call(self, path: Path, messages: list[dict[str, Any]], budget: int) -> str:
        filename = path.name
        sample = self.source / filename
        if not sample.is_file():
            raise FileNotFoundError(f"离线响应缺失：{sample}")
        data = json.loads(sample.read_text(encoding="utf-8"))
        expected = _request_hash(messages, budget)
        if data.get("request") != expected or data.get("model") != "default":
            raise ValueError(f"离线响应请求哈希或模型不匹配：{sample}")
        save(path, sample.read_bytes())
        return data["content"]


def _required_outputs(measure: bool) -> set[str]:
    required = {"first.json", "first.request.json", "first.txt", "first.svg", "first.png",
                "revision.json", "revision.request.json", "final.txt", "final.svg", "final.png"}
    if measure:
        required.update({"measure.json", "measure.request.json", "measure.txt", "measure_results.json"})
    return required


def _validate_output_map(root: Path, recorded: Any, measure: bool) -> dict[str, str]:
    if not isinstance(recorded, dict) or not recorded:
        raise ValueError("清单中缺少输出哈希")
    required = _required_outputs(measure)
    allowed = required | {f"{stage}_{suffix}" for stage in ("first", "final")
                         for suffix in ("failure.txt", "repair.json", "repair.request.json", "repair.txt")}
    if not required.issubset(recorded) or not set(recorded).issubset(allowed):
        raise ValueError("清单输出缺失或包含未知项")
    for name, digest in recorded.items():
        if (not isinstance(name, str) or Path(name).name != name or name in (".", "..")
                or "/" in name or "\\" in name
                or not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest)):
            raise ValueError("清单包含无效输出路径或哈希")
        path = root / name
        if path.is_symlink() or not path.is_file() or _digest(path.read_bytes()) != digest:
            raise ValueError(f"保存成果哈希不匹配：{name}")
    return recorded


def replay(output: str | Path, brief: str, example: str | None = None,
           measure: bool | None = None) -> Path:
    root = Path(output).resolve()
    if example and measure:
        raise ValueError("--example 仅支持默认模式")
    marker = root / MARKER
    if example and not marker.exists():
        if example not in EXAMPLES:
            raise ValueError(f"未知示例：{example}")
        sample_key, sample_brief, evidence = EXAMPLES[example]
        if brief != sample_brief:
            raise ValueError("示例的题意与传入题意不一致")
        source = evidence / "outputs" / sample_key / "B"
        create_illustration(root, brief, _ReplayClient(source))
        return replay(root, brief)
    if marker.is_symlink() or not marker.is_file():
        raise FileNotFoundError("找不到本工具的断点标记")
    state = json.loads(marker.read_text(encoding="utf-8"))
    stored_measure = state.get("measure", False)
    if type(stored_measure) is not bool:
        raise ValueError("清单未记录有效测量模式")
    if measure is not None and measure != stored_measure:
        raise ValueError("--measure 与保存的运行模式不一致")
    if example and stored_measure:
        raise ValueError("--example 仅支持默认模式")
    if any(state.get(k) != v for k, v in _manifest(brief, stored_measure).items()):
        raise ValueError("题意或协议与原任务不一致")
    if not state.get("complete"):
        raise ValueError("成果尚未完整，不能复建")
    outputs = _validate_output_map(root, state.get("outputs"), stored_measure)
    if "paired_first_sha256" in state:
        if (not isinstance(state["paired_first_sha256"], str)
                or state["paired_first_sha256"] != _digest((root / "first.json").read_bytes())):
            raise ValueError("配对首稿校验和不匹配")
    if example:
        if example not in EXAMPLES:
            raise ValueError(f"未知示例：{example}")
        sample_key, sample_brief, evidence = EXAMPLES[example]
        if brief != sample_brief:
            raise ValueError("示例的题意与传入题意不一致")
        source = evidence / "outputs" / sample_key / "B"
    else:
        source = root
    with tempfile.TemporaryDirectory(prefix="illustration-replay-") as temporary:
        rebuilt = Path(temporary)
        create_illustration(rebuilt / "result", brief, _ReplayClient(source), measure=stored_measure)
        result = rebuilt / "result"
        for name, digest in outputs.items():
            if (result / name).read_bytes() != (root / name).read_bytes():
                raise ValueError(f"离线复建内容不同：{name}")
    return root


def main() -> None:
    parser = argparse.ArgumentParser(description="创作并自修一幅完整插画")
    parser.add_argument("output", type=Path, help="隔离输出目录")
    parser.add_argument("brief", help="短创作意图")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--live", action="store_true", help="调用配置好的绘图模型")
    mode.add_argument("--replay", action="store_true", help="离线复建已保存成果")
    parser.add_argument("--example", choices=sorted(EXAMPLES), help="从冻结 B 组原始回答离线验证")
    parser.add_argument("--measure", action="store_true", help="额外请求作者自选部件接触测量")
    parser.add_argument("--from-first", type=Path, help="配对复用另一目录中已完成默认模式的首稿")
    args = parser.parse_args()
    if args.example and (args.live or args.measure or args.from_first):
        parser.error("--example 只可与默认模式的 --replay 一起使用")
    if args.from_first and (not args.live or not args.measure):
        parser.error("--from-first 只可与 --live --measure 一起使用")
    if args.from_first and args.replay:
        parser.error("--from-first 不能与 --replay 一起使用")
    if args.replay:
        print(f"离线复建通过：{replay(args.output, args.brief, args.example,
                                 measure=True if args.measure else None)}")
    else:
        if args.example:
            parser.error("--example 仅可与 --replay 一起使用")
        print(f"完成：{create_illustration(args.output, args.brief, measure=args.measure,
                                         from_first=args.from_first) / 'final.png'}")


if __name__ == "__main__":
    main()
