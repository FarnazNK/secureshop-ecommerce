# SecureShop targeted code review

Static review of main at 9ab8cbd6842957c8031f3c78ee990fce51b2bec5. Not a penetration test or PCI certification.

Proposed fixes: serialize refresh rotation and login counters; protect reserved JWT claims and require expiry; reject bcrypt truncation; handle concurrent registration; serialize account cart and checkout; cap cumulative cart quantity; reprice checkout; prevent stale refund events from lowering totals; do not mark pending refunds as completed; share frontend refresh requests and exclude auth endpoints from automatic 401 retries.

Remaining: durable checkout outbox/reconciliation for provider success followed by DB failure; explicit per-refund client idempotency keys (current amount-based key does not protect replay after local commit); pending refund lifecycle and reconciliation; browser cross-tab refresh coordination; CSRF and production cookie/origin policy audit; rate-limit and dependency audit; currency-specific minor units; concurrency integration tests. Do not treat this PR as comprehensive security certification.
