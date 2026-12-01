# 回归册 · yuanyu

## R1 封印面须覆盖全库
封印指纹必须覆盖通识库全部条目（键、层、值）：封印后私增条目、清空库、任何增删改都须验签现形抛 TamperError；未篡改必须静默通过。回归：test_seal_deterministic_and_sensitive、test_verify_ok_silent_and_tamper_raises。

## R2 注册契约回归
未知记忆层、空键、空值、同层同键重复注册均须编译期拒绝并指明原因；跨层同键允许（分层不冲突）；render 语义上快照与注册一一对应。回归：test_unknown_tier_rejected、test_empty_key_value_rejected、test_duplicate_same_tier_rejected、test_register_and_snapshot。

## R3 消解留痕只增不覆盖
同键多层取值按 truth > long > short 优先级消解，分歧键列入 conflicts 不隐瞒；每次消解追加记录（append-only），消解记录不得覆盖历史。回归：test_resolve_priority、test_conflicts_listed_and_logged、test_resolution_log_append_only。
