"""IEE 引擎核心算子：本体-架构-算子三段补全。铭文：名定体生，体定用成。"""
from __future__ import annotations
from typing import Any, Dict, List


def derive(name: str, semantics: str, elements: List[str], constraints: List[str]) -> Dict[str, Any]:
    """derive：命名+语义 → 逻辑本体（要素/关系/约束）。"""
    ontology = {
        "name": name,
        "semantics": semantics,
        "elements": list(elements),
        "relations": ["要素入本体，本体承约束"],
        "constraints": list(constraints),
    }
    return {"stage": "ontology", "ontology": ontology}


def blueprint(ontology: Dict[str, Any]) -> Dict[str, Any]:
    """blueprint：本体 → 架构分层（注册层/算子层/验证层）。"""
    els = ontology.get("elements", [])
    arch = {
        "layers": [
            {"layer": "registry", "duty": "算子注册与解析", "from": els},
            {"layer": "operators", "duty": "要素映射为算子", "from": els},
            {"layer": "verify", "duty": "约束即测试", "from": ontology.get("constraints", [])},
        ],
        "from_ontology": ontology.get("name"),
    }
    return {"stage": "architecture", "architecture": arch}


def emit(architecture: Dict[str, Any]) -> Dict[str, Any]:
    """emit：架构 → 算子骨架（函数名、注册表键、测试桩名）。"""
    ops = []
    for layer in architecture.get("layers", []):
        for el in layer.get("from", []):
            ops.append({"operator": el, "layer": layer["layer"], "stub": f"def {el}(...) -> Dict[str, Any]"})
    return {"stage": "operators", "skeleton": ops, "dispatch_keys": [o["operator"] for o in ops]}


DISPATCH = {"derive": derive, "blueprint": blueprint, "emit": emit}
TOOLS_META = {
    "derive": {"desc": "命名+语义 → 逻辑本体", "schema": {"type": "object", "properties": {"name": {"type": "string"}, "semantics": {"type": "string"}, "elements": {"type": "array", "items": {"type": "string"}}, "constraints": {"type": "array", "items": {"type": "string"}}}, "required": ["name", "semantics", "elements", "constraints"]}},
    "blueprint": {"desc": "本体 → 架构分层", "schema": {"type": "object", "properties": {"ontology": {"type": "object"}}, "required": ["ontology"]}},
    "emit": {"desc": "架构 → 算子骨架", "schema": {"type": "object", "properties": {"architecture": {"type": "object"}}, "required": ["architecture"]}},
}
