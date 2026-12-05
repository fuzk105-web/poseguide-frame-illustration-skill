# Accounts, purchases and cutover

Separate local photos/preferences from authenticated entitlements. Use secure session storage. Failed account restoration must not reuse a previous user's membership. Clear account-scoped work on sign-out and prevent late responses attaching to the next identity. Follow Apple's current nonce contract; never merge users just because emails resemble each other. Local sign-out is not server account deletion or provider revocation.

Trials use server-authoritative, once-per-account start/expiry, not reinstall or local clocks. Check access at camera entry and again at the shutter after countdown. Define whether already captured photos remain exportable after expiry. Keep free/trial/paid resource rules deterministic and shared across UI and enforcement.

## StoreKit

Track product loading, Apple sheet presentation, transaction verification, server ledger and entitlement unlock as separate steps. A displayed price proves only product retrieval. Render StoreKit's localized price. Device language/general account region alone does not prove the active test storefront. Review territorial price mapping; automatic conversion can collapse intended subscription/lifetime price differences.

Verify Apple-signed data server-side, including application identity and environment. Client-provided environment flags cannot grant access. Keep sandbox and production ledgers, notifications and offer inventories separate. TestFlight purchases use sandbox; App Review can exercise sandbox in a release candidate. A build profile alone is not a trusted transaction environment.

Handle pending/cancelled purchases, queued transactions after relaunch, idempotency, restores, renewal/expiry, refunds/revocation, account isolation and network failure. Recover a stuck UI without claiming Apple's transaction was cancelled. Do not repeatedly solicit passwords; collect sanitized error categories.

## Referral discounts

Define qualified invites, unique accounts, self-invite rejection, duplicate binding, timing and one-time reward rules. Enforce atomically on the server; test races. A client invite counter is not authority.

Use a currently supported Apple offer/purchase mechanism. Check actual store eligibility and availability. Separate earned eligibility, reserved inventory, delivered offer and verified discounted purchase. Sandbox redemption does not establish production availability. Do not advertise a redeemable discount when inventory cannot be issued.

## Backend migration

Treat host, public client key, issuer/audience, redirects, provider setup, SMTP and session namespace as one configuration. Changing only the URL can break login or cross account boundaries. No service-role or signing secret belongs in the app.

Verify public HTTPS, renewal, real email receipt, login/deletion, payment verification/notifications and restoreable backups before cutover. Loopback health is not public readiness. Reconcile migration state; never rerun applied migrations merely because a local tool ledger is missing. Rehearse recovery first.

Only one backend may allocate shared offer inventory. Keep rollback and the old service until acceptance. An authorized fallback requires matching keys and accurate processing-location disclosures. Verify jurisdiction-specific filing and payment requirements from official sources; a paid server or verified domain is not approval. Record missing user identity/signature steps without inventing completion.

Official starting points:
- https://developer.apple.com/documentation/storekit/testing-in-app-purchases-with-sandbox
- https://developer.apple.com/documentation/technotes/tn3186-troubleshooting-in-app-purchases-availability-in-the-sandbox
- https://developer.apple.com/documentation/appstoreserverapi
