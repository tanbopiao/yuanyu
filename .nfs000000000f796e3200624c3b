#!/usr/bin/env python3
"""元域 CLI —— 注册、消解、封印、验签一条龙。

用法：
    python3 yuanyu_cli.py self   # 六项自检断言
    python3 yuanyu_cli.py demo   # 演示：知识条目分层注册并封印验签
"""
import sys

from yuanyu import DuplicateError, TamperError, YuanDomain, seal_domain, verify_domain


def demo() -> None:
    d = YuanDomain()
    d.register("truth", "本源", "规则即本体，真值即记忆")
    d.register("long", "本源", "元极恒一本体论第一条")
    d.register("short", "本源", "R=O")
    print("== 分层注册 ==")
    for k, slot in d.snapshot().items():
        print(f"  {k}: " + " | ".join(f"{t}={v}" for t, v in slot.items()))
    print(f"== 消解 == {d.resolve('本源')}（truth 优先，分歧留痕 {len(d.resolution_log())} 条）")
    seal = seal_domain(d)
    print(f"== 通识库封印 == {seal[:16]}…")
    verify_domain(d, seal)
    print("== 验签 == 通过，知识台账与封印一致")


def self_test() -> None:
    d = YuanDomain()
    # 1. 描述：定名与角色
    desc = d.describe()
    assert desc["name"] == "yuanyu" and desc["stage"] == "m1", desc
    # 2. 分层注册与快照
    d.register("truth", "裁决", "天心唯一")
    d.register("short", "裁决", "待定")
    assert d.snapshot()["裁决"]["truth"] == "天心唯一"
    # 3. 同层重复拒绝
    try:
        d.register("truth", "裁决", "另一条")
        raise AssertionError("重复未被拒绝")
    except DuplicateError as ex:
        assert "语义重复" in str(ex), ex
    # 4. 消解优先级 truth > long > short
    assert d.resolve("裁决") == "天心唯一" and d.conflicts() == ["裁决"]
    # 5. 未知层拒绝
    try:
        d.register("中层", "键", "值")
        raise AssertionError("未知层未被拒绝")
    except ValueError as ex:
        assert "未知记忆层" in str(ex), ex
    # 6. 封印验签：未篡改静默、篡改现形
    seal = seal_domain(d)
    assert verify_domain(d, seal) is None
    d.register("long", "裁决", "私增")
    try:
        verify_domain(d, seal)
        raise AssertionError("篡改未现形")
    except TamperError:
        pass
    print("self: 6/6 assertions passed")


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "demo"
    if mode == "self":
        self_test()
    else:
        demo()
