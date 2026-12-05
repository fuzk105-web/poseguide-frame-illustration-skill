---
name: expo-ios-camera-release
description: Develop and prepare Expo/React Native iOS camera apps for TestFlight and release, especially animated template libraries, native capture/export, account entitlements and StoreKit. Use for integrated camera-app work, not generic frontend styling or image generation.
---

# Expo iOS Camera Release

Deliver a verifiable camera-app candidate without confusing a browser demo, Expo Go, a native build and a released app. This skill contains reusable methods, not an existing app, template collection or production credentials.

## Establish the real starting point

Read repository instructions and current release evidence. Identify the active source directory, version, installed build, backend, asset catalog and native capabilities. Old handoff notes are leads, not live state. Preserve uncommitted work and user-selected template bindings.

For every critical feature distinguish: implemented, locally checked, natively compiled, physically accepted and externally configured. A price displayed is not a purchase completed. A website preview is not a camera, Photos or iPhone performance test.

Read only the relevant reference:
- [Camera and media](references/camera-media.md): loading, tracking, geometry, capture, export and gestures.
- [Accounts and purchases](references/account-store.md): entitlements, referrals, environments and migration.
- [Release evidence](references/release.md): builds, artifact checks, TestFlight and shipping gates.

Verify version-specific APIs against the installed SDK and current official documentation. Do not upgrade dependencies simply because a CLI advertises an update.

## Diagnose before changing

For “slow”, isolate network transfer, cache lookup, decode, scheduling, JS/native rendering, inference or export. Record a reproducible baseline, change the responsible layer and measure again on the same fixture/device. Desktop timing does not establish an iPhone speedup.

Trace one reference through its stable photo/style IDs, preview, full artwork, camera guide, capture recipe, export and saved result. Changing template, crop, lens, account or page must invalidate obsolete asynchronous work. A late result cannot authorize stale access or overwrite another photo.

Preserve originals, recognition guides, transparent decorations and compact browse previews separately. Preview optimization must not silently reduce saved quality or remove a paired style. Respect Reduce Motion, background transitions, memory warnings and denied permissions.

Prefer bounded queues, cancellation, shared resource ownership and fail-closed account recovery over extra models and blanket retries. Keep decorative motion separate from recognition confidence. Preserve the user's composition and actual visual requirements rather than adding perpetual flashing.

## Verify and deliver

Run relevant checks, then required release checks once the candidate stabilizes. Record failed, skipped and stopped checks honestly. Freeze source before upload and retain build IDs. Inspect the signed artifact, not just source-folder sizes. `scripts/audit_ipa.py` provides read-only identity, size and required-resource hash checks; it does not validate Apple's signature or hardware behavior.

Use existing user authorization without unnecessary confirmation loops, but do not interpret build authorization as permission to publish publicly, delete a backend or invite new recipients. Give the user a short physical acceptance list tied to changes. If compilation or acceptance fails, repair the demonstrated issue rather than calling the candidate final anyway.
