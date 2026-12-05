# Camera and media

## Capabilities and ownership

Map Expo Go, a development build and signed release capabilities before implementing native features. JavaScript cannot install native modules missing from the binary. Hide or explain unsupported features instead of leaving permanent loading controls. Verify SDK APIs and the actual installed build.

Keep one explicit camera owner. Start/stop against focus, foreground state and permissions; distinguish permission denial, session failure and timeout. Recovery must be cancellable. Preview-ready and capture-ready are separate states.

## Catalog integrity

Use stable photo IDs and separate style IDs. Import through a source catalog and generate delivery entries. Replacement rules must follow the user's policy; never infer identity only from filename numbers or thumbnails. Audit counts, bindings, orientation, canvas, alpha and timing per layer. Rotate photos, outlines, decorations, previews and ratio recommendations together. Preserve explicit exclusions and paired styles. Filter tags within the active category instead of resetting it.

Keep original imports outside shipping resources. Hash-deduplicate identical bytes while retaining distinct logical references. Same composition does not always mean the same guide. Inspect build exclusions so raw archives do not accidentally ship.

## Loading and compression

Measure transfer bytes, decoded memory and rendering cost separately. A small animation can consume many full RGBA frames. Use a sharp poster immediately, then reveal a decoded animation. Do not enlarge tiny browse previews for full-screen details. A failed animation must not hide its still photo.

Bound active downloads and decoders. Prioritize visible artwork; cancel abandoned queued work only when no consumer owns it. Cache hits should bypass blocked network lanes. Use viewability hysteresis to prevent unload/reload churn during scrolling. Keep a static fallback when motion is paused or resources fail.

Compare candidate GIF/WebP/APNG encodes after decoding: fine lines at phone size, transparency on light/dark backgrounds, banding, frame count, duration and loop seams. Report lossy changes honestly. “Lossless” requires pixel evidence, not equal dimensions. Timing acceleration must not accidentally discard frames or confuse duration units.

## Calibration

Separate preview, inference and overlay-render cadence. Smooth 60 Hz rendering does not imply fresh 60 Hz measurements. Prefer newest input, one inference in flight and discarded obsolete frames. Bind results to timestamps, lens, zoom, crop, orientation, mirroring and template generation. Reject stale contexts; reset convergence after material movement. Expire the last reliable outline instead of leaving “best position” stuck on screen.

Use segmentation for silhouette and landmarks for pose. Small denoise kernels preserve limbs; aggressive morphology can merge fingers/arms. Stabilize static noise without lagging behind true movement. Confidence gates plus entry/exit hysteresis should avoid both flicker and sticky success.

Normalize joint comparisons for body proportions; do not demand the user's body shape match the reference. Show actionable distance/scale, framing and pose corrections. Avoid fabricated similarity scores for unsupported scenes or group portraits.

Distinguish target and tracked guides. Use local emphasis instead of changing every line's color. A wider translucent stroke may provide enough glow before expensive blur. Haptics should be bounded, transition-driven and stop on invalid tracking; ordinary phone haptics are not continuous controller force feedback.

Profile quality modes and analysis sizes on target phones. Thermal degradation should remove optional effects first, retain basic assistance and remain truthful about stale data. Reuse Vision requests, contexts and buffers where supported.

## Capture and saving

Bind source, geometry, style, timing and adjustments to one immutable capture recipe. Never apply an old render to another photo. Keep originals recoverable; permission failure or share-sheet dismissal cannot create a success receipt. Hold output files while Photos/sharing owns them.

Distinguish genuine captured Live Photo from decoration moving over a frozen photo. Preserve paired asset identifiers, cover timing, orientation and audio consent; test actual Photos long-press playback. A short MP4/GIF is not automatically a Live Photo. Disclose unsupported moving-export retouch combinations before save and match the preview to the result. Duration choices must use actual source timing.

## Interaction

Resolve horizontal back navigation versus vertical scrolling by intent and ownership, not oversized invisible gesture interceptors. Test touches beginning on images, controls and scroll boundaries; cancelling navigation must retain edits. Motion follows the gesture and respects Reduce Motion.

Check notches, small screens, large text and dark appearance. Measure usable camera/template area rather than assuming a percentage from style values. Ask permissions when needed; a declined microphone may still permit supported silent capture.

Official starting points; verify against the current SDK:
- https://docs.expo.dev/develop/development-builds/introduction/
- https://docs.expo.dev/versions/latest/sdk/camera/
- https://developer.apple.com/documentation/vision/vngeneratepersonsegmentationrequest
- https://developer.apple.com/documentation/avfoundation/capturing-and-saving-live-photos
