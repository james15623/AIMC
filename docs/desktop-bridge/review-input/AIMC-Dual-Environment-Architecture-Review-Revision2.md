# AIMC Dual-Environment Architecture Review Revision 2
Status: DESIGNED only unless noted. IMPLEMENTED: Local Mock初版. TESTED: 自測32項. VERIFIED: 無正式驗收. APPROVED: 架構方向有條件接受，未批准實作。

1 Token Claims DESIGNED: iss,aud=aimc-bridge-local,sub=agent,owner,scope,exp,iat,jti,task_id。簽章驗證、audience binding、過期拒絕。
2 Nonce DESIGNED: SQLite UNIQUE(token_id,nonce)原子插入，timestamp ±300s，持久化至窗口外。
3 Audit DESIGNED: append-only hash chain，外部錨定選項定期hash上傳雲端/簽章備份。
4 Revocation DESIGNED: 撤銷清單即時檢查，進行中任務標記UNKNOWN_OUTCOME，不自動重試。
5 Cloud Task Schema DESIGNED: 固定task_type allowlist，schema嚴格驗證，body上限。
6 Loopback DESIGNED: 綁127.0.0.1，Host/Origin檢查，token驗證，防本機偽造。
7 Polling DESIGNED: TLS endpoint，任務簽章完整性，exp檢查，過期拒絕。

Threat Model DESIGNED: 本機其他程序、token外洩、重放、SSRF、DB竄改、polling冒充。
Trust Boundary DESIGNED: Cloud意圖 -> Polling -> Local Bridge授權 -> 核准目錄/測試。
Agent Identity Lifecycle DESIGNED: 建立、綁owner、輪替、撤銷、銷毀。
Delegation Lifecycle DESIGNED: 申請、核准、範圍、效期、撤銷。
Token Lifecycle DESIGNED: 發行、驗證、過期、撤銷。
Task State Machine DESIGNED: QUEUED-DISPATCHED-RUNNING-VERIFYING-COMPLETED/FAILED/UNKNOWN_OUTCOME-RECONCILIATION。
Revocation State Machine DESIGNED: ACTIVE-REVOKING-REVOKED，進行中轉MANUAL_REVIEW。
Negative Test Matrix DESIGNED: 錯誤token、aud不符、重放、過期、scope外、畸形輸入、DB trigger移除。
Failure Handling DESIGNED: 失敗停下、記錄audit、不擴權、不盲目重試。
Audit Event Schema DESIGNED: event_id,time,actor,owner,task_id,action,result,hash,prev_hash。

限制遵守: 不啟動1B、不操作Windows、不真實Key、不費用、不改main、不擴大代理。等待GPT第二輪審查。
