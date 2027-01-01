# AIMC Muse Dual-Environment Delegation Architecture Review

Executive Summary: C方案可行但Cloud權限不得繼承Windows。Phase1A未驗收、1B未開始，不得宣稱Bridge可安全控制Windows。

已實作: Local Mock初版、32測試自測、Grok CONDITIONAL PASS。已測試: 自測正向路徑。已驗證: 無正式驗收。僅設計: v0.2身份/replay/idempotency/audit、polling、簽章、revocation。

通訊設計: Windows outbound polling至雲端假endpoint起步，loopback服務，fake token，Mock Provider。Cloud只送任務意圖，Local Bridge做授權檢查、allowlist、approval_required。

身份隔離: token綁agent identity+human owner+delegation_scope+expiry，本文sender不作授權，不一致403。最小權限: 讀核准目錄、跑核准測試、feature branch修改分開scope，短效、可撤銷、單任務綁定。

Audit/Revocation: append-only hash chain、nonce持久化、token撤銷清單即時生效、撤銷後拒絕新任務並標記進行中unknown outcome。Replay timestamp+nonce 5分鐘。

風險: 本機管理員改DB、loopback其他程序、token外洩、polling通道、時鐘偏差。緩解短效token、綁loopback、allowlist、外部錨定評估。

Windows驗收前置: Phase1A PASS、Grok第二輪、DeepSeek分級驗證、使用者核准、測試資料隔離、失敗停下不擴權。

結論: 先雲端審查，等待Human Owner確認，不啟動1B。
