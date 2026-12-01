#!/usr/bin/env python3
"""示例：知识条目分层注册、冲突消解、封印验签与篡改现形。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from yuanyu import TamperError, YuanDomain, seal_domain, verify_domain  # noqa: E402


def main() -> None:
    d = YuanDomain()
    d.register("truth", "记忆分层", "truth/long/short")
    d.register("long", "记忆分层", "联邦记忆池三层口径")
    d.register("short", "记忆分层", "三层")
    d.register("truth", "三最原则", "风险最小>成本最小>收益最大")

    print("分层注册结果：")
    for k, slot in d.snapshot().items():
        print(f"  {k}: " + " | ".join(f"{t}={v}" for t, v in slot.items()))

    print(f"\n消解「记忆分层」→ {d.resolve('记忆分层')}（truth 优先）")
    print(f"存在分歧的键：{d.conflicts()}（消解留痕 {len(d.resolution_log())} 条）")

    seal = seal_domain(d)
    print(f"\n通识库封印：{seal}")
    verify_domain(d, seal)
    print("验签：通过，知识台账与封印一致。")

    # 演示篡改现形：封印后私增条目
    d.register("short", "三最原则", "收益最大优先")
    try:
        verify_domain(d, seal)
    except TamperError as ex:
        print(f"篡改现形：{ex}")
        print(f"处置：{d.safe_mode(ex)}")


if __name__ == "__main__":
    main()
