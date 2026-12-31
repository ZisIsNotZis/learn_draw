"""Bounded, declarative 2.5D painter. Model output is JSON data, never code."""
from __future__ import annotations

import json
import math
import re
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path
from typing import Any

from PIL import Image

from scripts import transfer_render

NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", NS)
COLOR = re.compile(r"#[0-9a-fA-F]{6}\Z")
MAX_POINTS = 3600
MAX_FACES = 5200


def _number(value: Any, lo: float, hi: float, label: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or not lo <= value <= hi:
        raise ValueError(f"{label} outside {lo}..{hi}")
    return float(value)


def _vector(value: Any, label: str, limit: float = 2000) -> tuple[float, float, float]:
    if not isinstance(value, list) or len(value) != 3:
        raise ValueError(f"{label} must be a three-number vector")
    return tuple(_number(x, -limit, limit, label) for x in value)


def _rgb(color: Any, label: str) -> tuple[float, float, float]:
    if not isinstance(color, str) or not COLOR.fullmatch(color):
        raise ValueError(f"{label} must be #RRGGBB")
    return tuple(int(color[i:i+2], 16) / 255 for i in (1, 3, 5))


def _hex(rgb: tuple[float, float, float]) -> str:
    return "#" + "".join(f"{max(0,min(255,round(c*255))):02x}" for c in rgb)


def _add(a, b): return tuple(x+y for x, y in zip(a, b))
def _sub(a, b): return tuple(x-y for x, y in zip(a, b))
def _mul(a, s): return tuple(x*s for x in a)
def _dot(a, b): return sum(x*y for x, y in zip(a, b))
def _cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def _length(a): return math.sqrt(_dot(a, a))
def _unit(a):
    n = _length(a)
    return (0.0, 0.0, 0.0) if n < 1e-10 else _mul(a, 1/n)


def _material(value: Any) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise ValueError("surface material must be an object")
    return {"base": _rgb(value.get("base", "#808080"), "material base"),
            "roughness": _number(value.get("roughness", .7), .03, 1, "roughness"),
            "emission": _rgb(value.get("emission", "#000000"), "material emission"),
            "emission_strength": _number(value.get("emission_strength", 0), 0, 2, "emission strength"),
            "opacity": _number(value.get("opacity", 1), .08, 1, "material opacity"),
            "two_sided": bool(value.get("two_sided", True)),
            "marks": value.get("marks")}


def _bezier4(values: list[tuple[float, float, float]], t: float) -> tuple[float, float, float]:
    q = 1-t
    weights = (q*q*q, 3*q*q*t, 3*q*t*t, t*t*t)
    return tuple(sum(weights[i]*values[i][k] for i in range(4)) for k in range(3))


def _patch_point(control, u, v):
    rows = [_bezier4(row, v) for row in control]
    return _bezier4(rows, u)


def _mesh_patch(surface: dict) -> tuple[list[tuple[float,float,float]], list[tuple[int,int,int]], int, int]:
    rows = surface.get("control")
    if not isinstance(rows, list) or len(rows) != 4 or any(not isinstance(row, list) or len(row) != 4 for row in rows):
        raise ValueError("patch control must be a 4 by 4 point grid")
    control = [[_vector(p, "patch control") for p in row] for row in rows]
    segments = int(_number(surface.get("segments", 14), 5, 24, "patch segments"))
    points = [_patch_point(control, i/segments, j/segments)
              for i in range(segments+1) for j in range(segments+1)]
    faces = []
    row = segments + 1
    for i in range(segments):
        for j in range(segments):
            a, b = i*row+j, (i+1)*row+j
            c, d = (i+1)*row+j+1, i*row+j+1
            faces.extend(((a, b, c), (a, c, d)))
    return points, faces, segments, segments


def _mesh_sweep(surface: dict) -> tuple[list[tuple[float,float,float]], list[tuple[int,int,int]], int, int]:
    path = surface.get("path")
    if not isinstance(path, list) or not 2 <= len(path) <= 20:
        raise ValueError("sweep path needs 2..20 control points")
    centers = [_vector(p, "sweep point") for p in path]
    sides = int(_number(surface.get("sides", 10), 5, 20, "sweep sides"))
    profile = surface.get("radii", surface.get("radius", 10))
    if isinstance(profile, list):
        if len(profile) != len(centers):
            raise ValueError("sweep radii must match path length")
        radii = [_number(r, .1, 250, "sweep radius") for r in profile]
    else:
        radius = _number(profile, .1, 250, "sweep radius")
        radii = [radius] * len(centers)
    points = []
    for i, center in enumerate(centers):
        tangent = _unit(_sub(centers[min(i+1, len(centers)-1)], centers[max(i-1, 0)]))
        ref = (0, 0, 1) if abs(_dot(tangent, (0, 1, 0))) > .92 else (0, 1, 0)
        side_a = _unit(_cross(tangent, ref))
        side_b = _unit(_cross(tangent, side_a))
        for j in range(sides):
            angle = math.tau * j / sides
            offset = _add(_mul(side_a, math.cos(angle)*radii[i]), _mul(side_b, math.sin(angle)*radii[i]))
            points.append(_add(center, offset))
    faces = []
    for i in range(len(centers)-1):
        for j in range(sides):
            a = i*sides+j; b = i*sides+(j+1)%sides
            c = (i+1)*sides+(j+1)%sides; d = (i+1)*sides+j
            faces.extend(((a, d, c), (a, c, b)))
    return points, faces, len(centers)-1, sides


def _mesh_raw(surface: dict) -> tuple[list[tuple[float,float,float]], list[tuple[int,int,int]], int, int]:
    vertices, faces = surface.get("vertices"), surface.get("faces")
    if not isinstance(vertices, list) or not 3 <= len(vertices) <= 1800:
        raise ValueError("mesh needs 3..1800 vertices")
    points = [_vector(p, "mesh vertex") for p in vertices]
    if not isinstance(faces, list) or not 1 <= len(faces) <= 3000:
        raise ValueError("mesh needs 1..3000 triangles")
    tris = []
    for face in faces:
        if not isinstance(face, list) or len(face) != 3 or any(isinstance(n, bool) or not isinstance(n, int) or n < 0 or n >= len(points) for n in face):
            raise ValueError("mesh faces must be vertex-index triangles")
        if len(set(face)) != 3:
            raise ValueError("mesh triangle repeats a vertex")
        tris.append(tuple(face))
    return points, tris, 0, 0


def _expand_surface(surface: Any) -> dict[str, Any]:
    if not isinstance(surface, dict):
        raise ValueError("surfaces must be objects")
    kind = surface.get("kind")
    if kind == "patch": points, faces, a, b = _mesh_patch(surface)
    elif kind == "sweep": points, faces, a, b = _mesh_sweep(surface)
    elif kind == "mesh": points, faces, a, b = _mesh_raw(surface)
    else: raise ValueError("surface kind must be patch, sweep, or mesh")
    return {"id": str(surface.get("id", "surface"))[:48], "points": points, "faces": faces,
            "material": _material(surface.get("material", {})), "grid": (a, b), "source": surface}


def _camera(data: dict) -> dict[str, Any]:
    spec = data.get("camera")
    if not isinstance(spec, dict): raise ValueError("camera is required")
    eye, target = _vector(spec.get("eye"), "camera eye"), _vector(spec.get("target"), "camera target")
    forward = _unit(_sub(target, eye))
    up_hint = _unit(_vector(spec.get("up", [0,1,0]), "camera up"))
    right = _unit(_cross(forward, up_hint))
    if _length(right) < .01: raise ValueError("camera up is parallel to its view")
    up = _unit(_cross(right, forward))
    fov = math.radians(_number(spec.get("fov", 44), 18, 100, "camera fov"))
    return {"eye": eye, "target": target, "forward": forward, "right": right, "up": up,
            "focal": 384/math.tan(fov/2), "focus": _number(spec.get("focus", _length(_sub(target,eye))), 1, 4000, "focus distance"),
            "aperture": _number(spec.get("aperture", .4), 0, 2, "aperture")}


def _project(p, camera) -> tuple[float,float,float]:
    rel = _sub(p, camera["eye"])
    depth = _dot(rel, camera["forward"])
    if depth <= 1:
        raise ValueError("scene point lies behind camera near plane")
    x = 384 + camera["focal"] * _dot(rel, camera["right"]) / depth
    y = 384 - camera["focal"] * _dot(rel, camera["up"]) / depth
    if abs(x) > 20000 or abs(y) > 20000:
        raise ValueError("projected point outside safety bounds")
    return x, y, depth


def _ambient(data):
    spec = data.get("ambient", {})
    if not isinstance(spec, dict): raise ValueError("ambient must be an object")
    return _rgb(spec.get("color", "#8090a0"), "ambient color"), _number(spec.get("strength", .22), 0, 1, "ambient strength")


def _lights(data):
    lights = data.get("lights", [])
    if not isinstance(lights, list) or len(lights) > 4: raise ValueError("use at most four lights")
    result = []
    for light in lights:
        if not isinstance(light, dict) or light.get("kind") not in ("point", "directional"):
            raise ValueError("light kind must be point or directional")
        item = {"kind": light["kind"], "color": _rgb(light.get("color", "#ffffff"), "light color"),
                "intensity": _number(light.get("intensity", 1), 0, 2.5, "light intensity")}
        if item["kind"] == "point":
            item["position"] = _vector(light.get("position"), "light position")
            item["range"] = _number(light.get("range", 500), 10, 4000, "light range")
        else:
            item["direction"] = _unit(_vector(light.get("direction"), "light direction"))
        result.append(item)
    return result


def _shade(points, face, material, camera, ambient, lights, atmosphere, lighting=True):
    p = tuple(sum(points[i][k] for i in face)/3 for k in range(3))
    normal = _unit(_cross(_sub(points[face[1]], points[face[0]]), _sub(points[face[2]], points[face[0]])))
    to_eye = _unit(_sub(camera["eye"], p))
    if material["two_sided"] and _dot(normal, to_eye) < 0: normal = _mul(normal, -1)
    amb_color, amb_power = ambient
    direct = [amb_power*c for c in amb_color]
    if lighting:
        for light in lights:
            if light["kind"] == "point":
                ray = _sub(light["position"], p); dist = _length(ray)
                direction = _unit(ray)
                attenuation = 1 / (1 + (dist/light["range"])**2)
            else:
                direction = _mul(light["direction"], -1)
                attenuation = 1
            lambert = max(0, _dot(normal, direction))
            if material["two_sided"]: lambert = abs(_dot(normal, direction))
            power = light["intensity"] * attenuation * lambert * (1.1-.15*material["roughness"])
            for k in range(3): direct[k] += power*light["color"][k]
            halfv = _unit(_add(direction, to_eye))
            spec = max(0, _dot(normal, halfv)) ** (3 + (1-material["roughness"])*45)
            spec *= light["intensity"] * attenuation * (1-material["roughness"]) * .4
            for k in range(3): direct[k] += spec*light["color"][k]
    rgb = tuple(min(1, material["base"][k]*direct[k] + material["emission"][k]*material["emission_strength"]) for k in range(3))
    depth = _dot(_sub(p, camera["eye"]), camera["forward"])
    if atmosphere:
        fogcolor, start, density = atmosphere
        fog = min(.9, max(0, 1-math.exp(-density*max(0, depth-start))))
        rgb = tuple(rgb[k]*(1-fog)+fogcolor[k]*fog for k in range(3))
    return rgb, depth


def _atmosphere(data):
    spec = data.get("atmosphere")
    if spec is None: return None
    if not isinstance(spec, dict): raise ValueError("atmosphere must be an object")
    return (_rgb(spec.get("color", "#aabbd0"), "atmosphere color"),
            _number(spec.get("start", 100), 0, 4000, "atmosphere start"),
            _number(spec.get("density", .001), 0, .02, "atmosphere density"))


def _path_from(points, camera, close=False):
    xy = [_project(p, camera) for p in points]
    if not xy: raise ValueError("empty projected path")
    return ("M " + " L ".join(f"{x:.2f} {y:.2f}" for x,y,_ in xy) + (" Z" if close else "")), sum(z for _,_,z in xy)/len(xy)


def _validate_marks(spec):
    if spec is None: return None
    if not isinstance(spec, dict) or spec.get("axis") not in ("u", "v"):
        raise ValueError("marks must give axis u or v")
    return {"axis": spec["axis"], "count": int(_number(spec.get("count", 10), 2, 32, "mark count")),
            "color": _rgb(spec.get("color", "#ffffff"), "mark color"),
            "width": _number(spec.get("width", 2), .4, 12, "mark width"),
            "opacity": _number(spec.get("opacity", .45), .08, .9, "mark opacity")}


def _surface_primitives(surface, camera, ambient, lights, atmosphere, lighting):
    points, faces, material = surface["points"], surface["faces"], surface["material"]
    entries = []
    for face in faces:
        rgb, depth = _shade(points, face, material, camera, ambient, lights, atmosphere, lighting)
        poly = [points[i] for i in face]
        path, _ = _path_from(poly, camera, True)
        entries.append({"path": path, "fill": _hex(rgb), "opacity": material["opacity"], "depth": depth})
    marks = _validate_marks(material["marks"])
    source = surface["source"]
    if marks and source.get("kind") == "patch":
        control = [[_vector(p, "patch control") for p in row] for row in source["control"]]
        count = marks["count"]
        for i in range(count):
            seed = (i+1)*2.399963 + sum(ord(c) for c in surface["id"])*.071
            frac = (i+.5 + .28*math.sin(seed)) / count
            if marks["axis"] == "u":
                fixed = max(.03, min(.97, frac)); uv = [(fixed, j/20) for j in range(1,20)]
            else:
                fixed = max(.03, min(.97, frac)); uv = [(j/20, fixed) for j in range(1,20)]
            world = [_patch_point(control,u,v) for u,v in uv]
            path, depth = _path_from(world, camera)
            entries.append({"path": path, "fill": "none", "stroke": _hex(marks["color"]),
                            "stroke-width": f"{marks['width']*(.72+.28*abs(math.sin(seed))):.2f}",
                            "stroke-linecap": "round", "opacity": marks["opacity"]*(.68+.32*abs(math.cos(seed))),
                            "depth": depth-.02})
    return entries


def _shadow_receivers(data):
    raw = data.get("shadow_receivers", [])
    if not isinstance(raw, list) or len(raw) > 4: raise ValueError("at most four shadow receivers")
    result = []
    for spec in raw:
        if not isinstance(spec, dict): raise ValueError("shadow receiver must be object")
        points = spec.get("points")
        if not isinstance(points, list) or not 3 <= len(points) <= 12: raise ValueError("receiver needs 3..12 points")
        world = [_vector(p, "receiver point") for p in points]
        e1 = _unit(_sub(world[1], world[0])); normal = _unit(_cross(e1, _sub(world[2], world[0])))
        if _length(normal) < .9: raise ValueError("receiver points must define a plane")
        e2 = _cross(normal, e1)
        coords = [(_dot(_sub(p,world[0]),e1),_dot(_sub(p,world[0]),e2)) for p in world]
        result.append({"world": world, "origin": world[0], "e1": e1, "e2": e2, "normal": normal,
                       "coords": coords, "color": _rgb(spec.get("color", "#141820"), "shadow color"),
                       "opacity": _number(spec.get("opacity", .28), .04, .7, "shadow opacity")})
    return result


def _cross2(a,b,c): return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])


def _hull(points):
    pts=sorted(set((round(x,3),round(y,3)) for x,y in points))
    if len(pts)<3: return []
    lower=[]
    for p in pts:
        while len(lower)>=2 and _cross2(lower[-2],lower[-1],p)<=0: lower.pop()
        lower.append(p)
    upper=[]
    for p in reversed(pts):
        while len(upper)>=2 and _cross2(upper[-2],upper[-1],p)<=0: upper.pop()
        upper.append(p)
    return lower[:-1]+upper[:-1]


def _inside_edge(p,a,b,sign): return sign*_cross2(a,b,p)>=-1e-7


def _intersection(s,e,a,b):
    dx1,dy1=e[0]-s[0],e[1]-s[1]; dx2,dy2=b[0]-a[0],b[1]-a[1]
    den=dx1*dy2-dy1*dx2
    if abs(den)<1e-10: return e
    t=((a[0]-s[0])*dy2-(a[1]-s[1])*dx2)/den
    return (s[0]+t*dx1,s[1]+t*dy1)


def _clip_convex(subject, clip):
    if len(subject)<3 or len(clip)<3: return []
    sign=1 if sum(clip[i][0]*clip[(i+1)%len(clip)][1]-clip[(i+1)%len(clip)][0]*clip[i][1] for i in range(len(clip)))>=0 else -1
    output=subject
    for i,a in enumerate(clip):
        b=clip[(i+1)%len(clip)]; input_poly=output; output=[]
        if not input_poly: break
        s=input_poly[-1]
        for e in input_poly:
            ine=_inside_edge(e,a,b,sign); ins=_inside_edge(s,a,b,sign)
            if ine:
                if not ins: output.append(_intersection(s,e,a,b))
                output.append(e)
            elif ins: output.append(_intersection(s,e,a,b))
            s=e
    return output


def _shadow_entries(surfaces, receivers, lights, camera, lighting):
    if not lighting or not receivers: return []
    entries=[]
    for si,surface in enumerate(surfaces):
        pts=surface["points"]
        for receiver in receivers:
            for light in lights:
                projected=[]
                for p in pts:
                    if light["kind"] == "point": ray=_unit(_sub(p,light["position"]))
                    else: ray=_unit(_mul(light["direction"],-1))
                    den=_dot(ray,receiver["normal"])
                    if abs(den)<1e-8: continue
                    t=_dot(_sub(receiver["origin"],p),receiver["normal"])/den
                    if t<=.01: continue
                    hit=_add(p,_mul(ray,t))
                    projected.append((_dot(_sub(hit,receiver["origin"]),receiver["e1"]),_dot(_sub(hit,receiver["origin"]),receiver["e2"])))
                hull=_clip_convex(_hull(projected),receiver["coords"])
                if len(hull)<3: continue
                world=[_add(receiver["origin"],_add(_mul(receiver["e1"],x),_mul(receiver["e2"],y))) for x,y in hull]
                path,depth=_path_from(world,camera,True)
                entries.append({"path":path,"fill":_hex(receiver["color"]),"opacity":receiver["opacity"]*min(.7,light["intensity"]*.34),
                                "depth":depth-.08,"is_shadow":True})
    return entries


def _definitions(root: ET.Element, bucket_sigmas: list[float]) -> list[str]:
    defs=ET.SubElement(root,f"{{{NS}}}defs"); ids=[]
    for i,sigma in enumerate(bucket_sigmas):
        fid=f"dof{i}"; ids.append(fid)
        filt=ET.SubElement(defs,f"{{{NS}}}filter",{"id":fid,"filterUnits":"userSpaceOnUse","x":"-384","y":"-384","width":"1536","height":"1536","color-interpolation-filters":"sRGB"})
        ET.SubElement(filt,f"{{{NS}}}feGaussianBlur",{"in":"SourceGraphic","stdDeviation":f"{sigma:.2f}"})
    return ids


def compile_scene(data: Any, *, lighting: bool=True, depth_of_field: bool=True,
                  dof_scale: float=.06, blur_threshold: float=.15) -> tuple[str,dict[str,int]]:
    if not isinstance(data,dict) or data.get("version")!=1: raise ValueError("expected 2.5D scene version 1")
    raw_surfaces=data.get("surfaces")
    if not isinstance(raw_surfaces,list) or not 1<=len(raw_surfaces)<=28: raise ValueError("scene needs 1..28 surfaces")
    surfaces=[_expand_surface(s) for s in raw_surfaces]
    point_count=sum(len(s["points"]) for s in surfaces); face_count=sum(len(s["faces"]) for s in surfaces)
    if point_count>MAX_POINTS or face_count>MAX_FACES: raise ValueError("scene tessellation exceeds safe geometry budget")
    camera=_camera(data); ambient=_ambient(data); lights=_lights(data); atmosphere=_atmosphere(data)
    receivers=_shadow_receivers(data)
    entries=[]
    for surface in surfaces: entries.extend(_surface_primitives(surface,camera,ambient,lights,atmosphere,lighting))
    shadows=_shadow_entries(surfaces,receivers,lights,camera,lighting)
    entries.extend(shadows)
    # Smaller camera-space depth is nearer. Painter order gives deterministic SVG occlusion.
    entries.sort(key=lambda p:p["depth"],reverse=True)
    if depth_of_field:
        for entry in entries:
            # Scene units are model-defined, so the normalized aperture factor
            # maps authored focus separation to a legible subpixel lens blur.
            entry["sigma"]=min(8,max(0,abs(entry["depth"]-camera["focus"])*camera["aperture"]*dof_scale))
            entry["bucket"]=round(entry["sigma"]*2)/2 if entry["sigma"]>=blur_threshold else 0
    else:
        for entry in entries: entry["bucket"]=0
    buckets=[]
    for entry in entries:
        key=entry["bucket"]
        if not buckets or buckets[-1][0]!=key: buckets.append((key,[]))
        buckets[-1][1].append(entry)
    sigma_values=sorted({key for key,_ in buckets if key>0})
    root=ET.Element(f"{{{NS}}}svg",{"width":"768","height":"768","viewBox":"0 0 768 768","version":"1.1"})
    filter_ids=_definitions(root,sigma_values) if sigma_values else []
    id_for={v:filter_ids[i] for i,v in enumerate(sigma_values)}
    for bucket,items in buckets:
        parent=root
        if bucket>0:
            parent=ET.SubElement(root,f"{{{NS}}}g",{"filter":f"url(#{id_for[bucket]})"})
        for entry in items:
            attrs={"d":entry["path"],"fill":entry["fill"],"opacity":f"{entry['opacity']:.4f}"}
            if "stroke" in entry:
                attrs.update(stroke=entry["stroke"],**{"stroke-width":entry["stroke-width"],"stroke-linecap":entry["stroke-linecap"]})
            ET.SubElement(parent,f"{{{NS}}}path",attrs)
    svg=ET.tostring(root,encoding="unicode")
    if len(svg)>4_000_000: raise ValueError("compiled SVG exceeds four megabytes")
    # The output uses a tiny, compiler-owned SVG subset plus locally defined Gaussian blur filters.
    mark_count=sum((_validate_marks(s["material"]["marks"]) or {}).get("count",0) for s in surfaces)
    return svg,{"surfaces":len(surfaces),"vertices":point_count,"triangles":face_count,"shadow_shapes":len(shadows),"marks":mark_count,"filters":len(sigma_values),"lights":len(lights)}


def render_native(svg: str) -> Image.Image:
    """Render compiler-owned SVG, including local Gaussian blur filters, through librsvg."""
    if len(svg)>4_000_000: raise ValueError("SVG exceeds safe render limit")
    if re.search(r"<!\s*(?:DOCTYPE|ENTITY)",svg,re.I): raise ValueError("XML declarations are not accepted")
    # Reparse and whitelist exactly the elements and attributes emitted above.
    root=ET.fromstring(svg)
    allowed={"svg","defs","filter","feGaussianBlur","g","path"}
    attr_allowed={"svg":{"width","height","viewBox","version"},"defs":set(),
      "filter":{"id","filterUnits","x","y","width","height","color-interpolation-filters"},
      "feGaussianBlur":{"in","stdDeviation"},"g":{"filter"},
      "path":{"d","fill","opacity","stroke","stroke-width","stroke-linecap"}}
    nodes=list(root.iter())
    if len(nodes)>MAX_FACES*2+128: raise ValueError("SVG node limit")
    ids=set()
    refs=[]
    for node in nodes:
        tag=node.tag.rsplit("}",1)[-1]
        if tag not in allowed: raise ValueError("unexpected compiler SVG element")
        if node.text and node.text.strip(): raise ValueError("text content is not accepted")
        if node.tail and node.tail.strip(): raise ValueError("text content is not accepted")
        if set(node.attrib)-attr_allowed[tag]: raise ValueError("unexpected compiler SVG attribute")
        if tag=="filter":
            fid=node.get("id")
            if not fid or not re.fullmatch(r"dof\d+",fid) or fid in ids: raise ValueError("invalid local filter id")
            ids.add(fid)
            if node.get("filterUnits")!="userSpaceOnUse": raise ValueError("unsafe filter units")
        if tag=="feGaussianBlur":
            sigma=_number(float(node.get("stdDeviation","0")),0,8,"blur sigma")
            if node.get("in")!="SourceGraphic" or len(node): raise ValueError("unsupported blur")
        if tag=="g":
            ref=node.get("filter","")
            if not re.fullmatch(r"url\(#dof\d+\)",ref): raise ValueError("external group filter rejected")
            refs.append(ref[5:-1])
    if any(ref not in ids for ref in refs): raise ValueError("unknown local filter reference")
    if not root.tag.endswith("svg") or root.get("viewBox")!="0 0 768 768": raise ValueError("invalid root canvas")
    rsvg,cairo,gobject,glib=transfer_render._libraries()
    raw=svg.encode(); buf=__import__('ctypes').create_string_buffer(raw); ctypes=__import__('ctypes')
    error=ctypes.c_void_p(); handle=rsvg.rsvg_handle_new_from_data(buf,len(raw),ctypes.byref(error))
    if not handle: raise ValueError(transfer_render._gerror_message(error,glib))
    surface=cairo.cairo_image_surface_create(0,768,768)
    context=cairo.cairo_create(surface)
    try:
        viewport=transfer_render._CairoRectangle(0,0,768,768); error=ctypes.c_void_p()
        if not rsvg.rsvg_handle_render_document(handle,context,ctypes.byref(viewport),ctypes.byref(error)):
            raise ValueError(transfer_render._gerror_message(error,glib))
        payload=bytearray()
        @transfer_render._WRITE_CALLBACK
        def write_png(_closure,data,length):
            payload.extend(ctypes.string_at(data,length)); return 0
        if cairo.cairo_surface_write_to_png_stream(surface,write_png,None)!=0: raise ValueError("PNG encoding failed")
        from io import BytesIO
        return Image.open(BytesIO(payload)).convert("RGBA")
    finally:
        cairo.cairo_destroy(context); cairo.cairo_surface_destroy(surface); gobject.g_object_unref(handle)


def parse_scene(text: str) -> Any:
    raw=text.strip()
    if raw.startswith("```"): raw=re.sub(r"\A```(?:json)?\s*|\s*```\Z","",raw).strip()
    if len(raw)>500_000: raise ValueError("scene response exceeds 500 KB")
    return json.loads(raw)


def save_variant(data: Any, folder: Path, name: str, *, lighting: bool=True, depth_of_field: bool=True,
                 dof_scale: float=.06, blur_threshold: float=.15) -> dict[str,int]:
    svg,counts=compile_scene(data,lighting=lighting,depth_of_field=depth_of_field,
                             dof_scale=dof_scale,blur_threshold=blur_threshold)
    (folder/f"{name}.svg").write_text(svg,encoding="utf-8")
    render_native(svg).save(folder/f"{name}.png",format="PNG",optimize=False)
    (folder/f"{name}.counts.json").write_text(json.dumps(counts,ensure_ascii=False,indent=2),encoding="utf-8")
    return counts
