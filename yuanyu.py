"""元域 · 源域通识库 —— 道统算子谱（yuanyu）
道统出处：元域，原点之域，万识归源
工程映射：源域通识库——知识条目分层注册、去重、冲突消解与封印验签
生长纪律：分层对应元神种子联邦记忆池（truth/long/short），封印后篡改即告警。
"""
import hashlib
import json

# 记忆分层（种子 kernel.federated_pool：tiering truth/long/short）
TIERS = ("truth", "long", "short")
# 冲突消解优先级：truth 最高，short 最低
TIER_PRIORITY = {"truth": 0, "long": 1, "short": 2}


class TamperError(Exception):
    """通识库封印校验失败：知识台账遭篡改，现形即抛。"""


class DuplicateError(ValueError):
    """同层同键重复注册：语义去重拒绝。"""


class YuanDomain:
    """源域通识库：知识条目按 truth/long/short 三层注册，去重、消解、封印。"""

    def __init__(self):
        self._entries = {}          # key -> {tier: value}
        self._resolved_log = []     # 冲突消解记录（append-only）

    def describe(self) -> dict:
        return {"name": "yuanyu", "role": "源域通识库：分层注册与冲突消解",
                "stage": "m1", "tiers": list(TIERS)}

    def register(self, tier, key, value):
        """注册知识条目：同层同键重复拒绝（去重），跨层同键允许（分层）。"""
        if tier not in TIERS:
            raise ValueError(f"未知记忆层：{tier!r}（规范层 {list(TIERS)}）")
        if not key or not str(key).strip():
            raise ValueError("知识键为空：万识须有名")
        if value is None or str(value).strip() == "":
            raise ValueError(f"知识值为空：{key!r} 须有内容")
        slot = self._entries.setdefault(str(key), {})
        if tier in slot:
            raise DuplicateError(f"语义重复：{key!r} 在 {tier} 层已有条目，拒绝重复注册")
        slot[tier] = str(value)
        return {"key": str(key), "tier": tier, "value": str(value)}

    def resolve(self, key):
        """冲突消解：同键多层取值按 truth > long > short 优先级裁决，无条目返回 None。"""
        slot = self._entries.get(str(key))
        if not slot:
            return None
        if len(slot) > 1:
            values = {t: slot[t] for t in sorted(slot, key=TIER_PRIORITY.__getitem__)}
            self._resolved_log.append({"key": str(key), "values": values,
                                       "winner": min(slot, key=TIER_PRIORITY.__getitem__)})
        return slot[min(slot, key=TIER_PRIORITY.__getitem__)]

    def conflicts(self):
        """当前存在跨层取值分歧的键清单（消解留痕，分歧不隐瞒）。"""
        return sorted(k for k, slot in self._entries.items() if len(slot) > 1)

    def resolution_log(self):
        """消解记录（只增不覆盖）。"""
        return list(self._resolved_log)

    def snapshot(self) -> dict:
        """导出全部条目（key -> {tier: value}）。"""
        return {k: dict(v) for k, v in self._entries.items()}

    def safe_mode(self, error: Exception) -> dict:
        """校验失败处置：只读安全模式，禁止写库。"""
        return {"mode": "read_only_safe", "writes": False, "reason": str(error)}


def seal_domain(domain) -> str:
    """对通识库当前快照求 sha256 指纹封印，返回封印值。

    知识台账是真值记忆：封印后任何增删改（条目、分层、取值）都会改变指纹，
    篡改现形。
    """
    payload = json.dumps(domain.snapshot(), ensure_ascii=False, sort_keys=True)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def verify_domain(domain, seal) -> None:
    """校验通识库快照与封印是否一致；不一致即篡改现形，抛 TamperError。"""
    if seal_domain(domain) != seal:
        raise TamperError("通识库与封印不符：知识台账遭篡改，现形")
