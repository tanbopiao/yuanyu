import unittest
from yuanyu import TIERS, DuplicateError, TamperError, YuanDomain, seal_domain, verify_domain


class T(unittest.TestCase):
    def test_register_and_snapshot(self):
        d = YuanDomain()
        d.register("truth", "本源", "规则即本体")
        d.register("short", "本源", "R=O（速记）")
        snap = d.snapshot()
        self.assertEqual(snap["本源"], {"truth": "规则即本体", "short": "R=O（速记）"})

    def test_unknown_tier_rejected(self):
        d = YuanDomain()
        with self.assertRaises(ValueError) as cm:
            d.register("中层", "键", "值")
        self.assertIn("未知记忆层", str(cm.exception))

    def test_empty_key_value_rejected(self):
        d = YuanDomain()
        with self.assertRaises(ValueError):
            d.register("truth", "  ", "值")
        with self.assertRaises(ValueError):
            d.register("truth", "键", "")

    def test_duplicate_same_tier_rejected(self):
        d = YuanDomain()
        d.register("long", "闸口", "玄圭闸")
        with self.assertRaises(DuplicateError) as cm:
            d.register("long", "闸口", "玄圭闸二")
        self.assertIn("语义重复", str(cm.exception))

    def test_resolve_priority(self):
        d = YuanDomain()
        d.register("short", "裁决", "待定")
        d.register("truth", "裁决", "天心唯一")
        d.register("long", "裁决", "候选")
        self.assertEqual(d.resolve("裁决"), "天心唯一")            # truth 最高
        self.assertEqual(len(d.conflicts()), 1)

    def test_resolve_missing_none(self):
        d = YuanDomain()
        self.assertIsNone(d.resolve("无此键"))

    def test_conflicts_listed_and_logged(self):
        d = YuanDomain()
        d.register("truth", "出口", "正反合")
        d.register("long", "出口", "正反合")                        # 同值跨层
        d.register("short", "出口", "PR")
        self.assertEqual(d.conflicts(), ["出口"])
        self.assertEqual(d.resolution_log(), [])                    # 未消解不留痕
        self.assertEqual(d.resolve("出口"), "正反合")
        log = d.resolution_log()
        self.assertEqual(len(log), 1)
        self.assertEqual(log[0]["winner"], "truth")

    def test_resolution_log_append_only(self):
        d = YuanDomain()
        d.register("truth", "键", "一")
        d.register("long", "键", "二")
        d.resolve("键")
        first = len(d.resolution_log())
        d.resolve("键")
        self.assertEqual(len(d.resolution_log()), first + 1)        # 只增不覆盖

    def test_describe(self):
        d = YuanDomain().describe()
        self.assertEqual(d["name"], "yuanyu")
        self.assertEqual(d["stage"], "m1")
        self.assertEqual(d["tiers"], list(TIERS))

    def test_seal_deterministic_and_sensitive(self):
        a, b = YuanDomain(), YuanDomain()
        a.register("truth", "锚", "Ω₀⊂⊙∞⊂Ω")
        b.register("truth", "锚", "Ω₀⊂⊙∞⊂Ω")
        self.assertEqual(seal_domain(a), seal_domain(b))
        b.register("short", "锚", "另记")
        self.assertNotEqual(seal_domain(a), seal_domain(b))

    def test_verify_ok_silent_and_tamper_raises(self):
        d = YuanDomain()
        d.register("truth", "分层", "truth/long/short")
        seal = seal_domain(d)
        self.assertIsNone(verify_domain(d, seal))                   # 未篡改静默通过
        d.register("short", "分层", "私改")                          # 封印后私增条目
        with self.assertRaises(TamperError):
            verify_domain(d, seal)
        with self.assertRaises(TamperError):
            verify_domain(YuanDomain(), seal)                       # 清空也现形

    def test_safe_mode_read_only(self):
        d = YuanDomain()
        verdict = d.safe_mode(TamperError("台账遭篡改"))
        self.assertEqual(verdict["mode"], "read_only_safe")
        self.assertFalse(verdict["writes"])
        self.assertIn("篡改", verdict["reason"])


if __name__ == "__main__":
    unittest.main()
