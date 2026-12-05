# Release evidence

Identify the exact version, source, profile, backend, signing identity and target. Verify generated resources, types, scoped lint, regressions and bindings. A scoped lint pass is not a whole-repository pass. Record source, native build, backend, store setup and physical acceptance separately, with time/build/scope/outcome and limitations. Keep secrets and signed upload URLs out of ordinary reports.

Count logical references/styles separately from unique delivery bytes. Archive, compressed IPA, uncompressed app payload and installed device storage are different sizes. Check actual packaged resources, not just folder totals.

Freeze source before upload. Check existing builds/submissions, retain IDs and inspect remote state before retrying an ambiguous failure. Separate network upload from native compile failure. Do not bypass approval rejection, restart shared services or silently update dependencies to force progress. New native modules require a new compatible binary, not merely OTA JavaScript.

Inspect the signed artifact for identity, distribution entitlements, permissions, privacy declarations, model/template resources and size. Filename scanning is not a complete secret audit or signature verification.

Run the read-only helper:

```sh
python scripts/audit_ipa.py candidate.ipa --expected-version VERSION --max-bytes BYTES --manifest expected.json
```

The optional manifest is `{"sha256": ["64-character lowercase hex digest", ...]}` of accepted delivery resources. This checks unchanged bytes, not correct visual bindings. Intentionally transcoded assets need digests from the accepted delivery files. No extraction, signing, uploading or mutation occurs. The scan bounds declared uncompressed bytes; malformed archives fail. Review local reports before sharing them.

## TestFlight and phone acceptance

Distinguish upload success, Apple processing, internal availability, external approval, invitation sent and tester installed. Verify the intended group/version. Avoid duplicate invitations or public links as a workaround. TestFlight delivery is not public release.

Test the changed flows on a supported physical phone:
- Cold launch, login/restore/sign-out, denied/restored permissions.
- Sustained template scrolling/style changes, background/foreground and crash behavior.
- Lens, crop, ratio, orientation, stale calibration after movement and shutter during state changes.
- Original/decorated photo, GIF/video duration, actual Live playback/audio, cancel/retry/share and Photos save.
- Successful purchase and unlocked entitlement, restore, interrupted/pending/cancelled purchase, account isolation, expiry and referral redemption where offered.

Record device, OS and duration for performance claims. Desktop export and mock payments do not satisfy device acceptance.

## Public release

Prepare actual-build screenshots, accurate copy, reachable privacy/support pages, matching data declarations, deletion, review access, licenses and relevant regulatory requirements. AI-generated artwork does not establish rights for every bundled photograph/font/model. Retain provenance rather than making blanket ownership claims.

Use platform secret stores. Credential handoffs need separate encryption/recovery-key handling and never belong in a public skill. Publish fictional examples only: no real email addresses, backend endpoints, account IDs, private media, logs or signed URLs.

Report remaining blockers. When the user wants to test before release, deliver the candidate and acceptance list; do not publish before acceptance.

Official starting points:
- https://docs.expo.dev/build/introduction/
- https://docs.expo.dev/build-reference/easignore/
- https://developer.apple.com/help/app-store-connect/test-a-beta-version/testflight-overview/
- https://developer.apple.com/app-store/app-privacy-details/
