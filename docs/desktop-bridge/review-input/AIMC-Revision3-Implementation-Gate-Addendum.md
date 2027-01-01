# Revision3 Implementation Gate Addendum
DESIGNED only. Tests WRITTEN, not EXECUTED/PASSED/INDEPENDENTLY VERIFIED. APPROVED: conditional design baseline, not implementation.

1 Crypto: Ed25519/ES256 allowlist, kid, rotation/revocation, canonical JSON, delegation record簽章完整性, downgrade拒絕未知alg。
2 Atomic Auth/Revocation: commit point原子檢查revocation+scope+exp, race進行中UNKNOWN_OUTCOME, audit ordering序號, recovery不自動重試。
3 Windows Identity/Isolation: process identity驗證, client auth token綁定, reparse/symlink/junction拒絕或解析後allowlist, child process限制, FS/network隔離, Windows acceptance tests WRITTEN。
4 Idempotency/Reconciliation: same key same payload回原結果, different拒422, in-progress duplicate回既有, UNKNOWN_OUTCOME對帳, 無確認安全不自動重試。

Security Invariants: 無核准不執行、撤銷後不啟動、任意命令禁止、路徑不逃逸、audit可偵測竄改非絕對。
Negative Test Matrix WRITTEN: downgrade,kid撤銷,revocation race,symlink escape,child spawn,duplicate conflict,unknown retry。
Acceptance: GPT最終設計審查、使用者核准、Phase1A驗收。
Traceability: Req1->Crypto tests, Req2->Revocation tests, Req3->Windows tests, Req4->Idempotency tests。
