# AIMC Dual-Environment Architecture Review Revision 3
CONDITIONAL PASS方向接受，未批准實作。全部DESIGNED，測試WRITTEN未EXECUTED/PASSED/INDEPENDENTLY VERIFIED。

每項含Design/Threats/Failure/Security Invariants/Negative Tests/Acceptance:
1 Token Signing Key Lifecycle: 非對稱簽章、金鑰輪替撤銷。Threat金鑰外洩。Invariant aud綁定過期拒絕。
2 Delegation Approval Record: owner核准紀錄、scope效期。Invariant無紀錄不執行。
3 Atomic Nonce: SQLite UNIQUE原子、重啟恢復。Invariant重放拒絕。
4 Audit Integrity: hash chain非絕對不可竄改，外部錨定失敗停高風險任務。
5 Revocation Race: 撤銷與執行競態，進行中UNKNOWN_OUTCOME不自動重試。
6 Signed Task Envelope: 完整簽章、exp、task_type allowlist，禁止任意Shell/Python命令。
7 Idempotency: key+payload hash，duplicate回原結果，衝突422。
8 Loopback Process Auth: Host/Origin非程序身分，需token+程序綁定評估。
9 Windows FS/Process Isolation: 核准目錄allowlist、最小權限、無AIMC外預設存取。
10 Separate State Machines: Execution與Reconciliation分開，UNKNOWN_OUTCOME進對帳不重試。

Negative Tests WRITTEN: 偽造簽章、aud不符、重放、撤銷競態、任意命令、路徑穿越、audit竄改、duplicate衝突。
Acceptance: GPT第三輪審查、Phase1A驗收、使用者核准後才實作。
限制遵守不啟動1B不操作Windows不費用不改main。
