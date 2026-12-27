# Westwood GM V2 public beta QA

**NO-GO for the current production build.** No P0 found. The isolated candidate passes automated checks. Hold the BRO announcement until the P1 fixes are approved and deployed and the mobile sharing check below passes. V1 at /index.html is unchanged. Base a4fa4e4 and origin/westwood-v2 had identical files.

## Browser results

Playwright ran against the branch over HTTP with Chromium desktop and Linux WebKit using the iPhone 15 device preset. Both passed every row below except where qualified. Run from the repository root with Playwright and its browser dependencies installed using `python qa/test.py` and `python qa/test.py webkit`.

| Area | Result and evidence |
|---|---|
| Budget | PASS. $49M cap, $19M returning plus $5M freshmen leaves $25M. A $10M cap displayed a $14M deficit. Oversized cap rejected. |
| Roster | PASS. 108 active initially. Scenario 127 active, $47.99M committed, $1.01M left. It requires 22 cuts for 105. QB filter matched active QB count. Nico's $2.6M changed to $1K, release and add reversed the cost exactly. |
| Depth | PASS. Moved DT1 to DT2, verified 22 unique starters and two DT1 reserves. Reserve names may repeat between compatible slots by design. |
| Find players | PASS. Mixed-case search, position and active/inactive filters, ascending offer order. |
| Profiles and scouting | PASS. Edited offer, rejected HTTP source, accepted HTTPS, repeated lead kept one record. Player link prefilled a fresh board without adding automatically. Checked issue draft URL without submitting. |
| Persistence | PASS. Reloaded recommended scenario, exported JSON, reset and imported. Simulated unavailable storage produced a warning. |
| Roster sharing | PASS. Captured clipboard text via test double. A fresh page with a reordered and shortened default database restored every player, cost, selection, custom lead and DT2 override from the original edition. Legacy unversioned baseline link also passed. |
| Images | PASS. Actual PNG downloads with valid signatures. Depth and roster respectively measured 412370 and 1001761 bytes in Chromium, 343346 and 926473 in WebKit. Native phone saving and forum rendering unverified. |
| Layout | PASS. All five tabs fit 320, 375, 393, 667, 734, 768, 852, 932, 1024 and 1440 CSS pixels without document overflow. Field and tables may scroll internally. |
| Errors and validation | PASS. No uncaught exceptions or console errors on the instrumented main pages. Invalid cap, oversized cost, duplicate ID, unknown edition, invalid name and HTTP source rejected without replacing state. Defensive review only. |
| Anonymous access | PASS on public build in clean Chromium. https://mhp2469.github.io/Westwood-gm/v2/ returned HTTP 200 and displayed 147 players. Downloaded HTML matched base byte for byte. No account needed for the simulator. GitHub submission requires sign-in and is public. |
| Claims | Arithmetic passed. Offers, premiums, eligibility and availability are simulation assumptions. No independent verification of underlying BRO projections or real compensation. |

## Defects and changes

| Priority | Previous behavior | Candidate |
|---|---|---|
| P1 | Offer heading failed to reverse sorting in both engines due to document.dir shadowing the handler variable | Renamed variable and verified rendered ordering |
| P1 | Earlier automatic starters could block a later manual choice | Reserve explicit choices first, move assignments exclusively and clear on release |
| P1 | Shared changes depended on mutable defaults and could silently change after a database refresh | Pin edition in links, files and saves. Preserve dec24 for legacy data. Future releases must append a new edition and advance CURRENT, never edit a published edition in place. |
| P1 | Unbounded cap could create unrestorable saves. Imported amounts could exceed editor limits. Small totals rounded away | Validate whole thousands up to 999999 and show third decimal when needed. Added file and link size guards. |
| P1 | Storage failures silent. Editing a shared roster could overwrite the visitor's save | Visible failure message and confirmation before replacing an existing save. Confirmation cancellation path reviewed only. |
| P1 | Disclosure easy to miss and share dialog omitted off-roster leads | Added dashboard and offer wording and sharing notice. Files and links include fan sources. Use public data only. |
| P2 | Philosophy page measured 357px at 320px | Contained table scrolling and retested. Increased mobile input font size to reduce Safari focus zoom. |

## Outstanding

- **P1 verification** — On physical iPhone Safari copy a scenario URL, open it from a BRO preview in a fresh tab, compare spend and starters, and save both images to Photos or Files. Check for URL truncation and text clipping. No external post was made. Repeat an anonymous smoke test after approved deployment.
- **Specification gap** — No original V2 specification located in the repository, GitHub issues or connected searches. Comparison is limited to the launch checklist and commit descriptions. Dashboard first, two PNGs, interactive sharing, fan leads and review drafts are present. Rotation backups are automatic, there is one local autosave plus JSON files, and no in-app anonymous public submission. Confirm whether manual rotations, named saves or anonymous submission were required before claiming full parity.
- **P2** — Different school spellings can bypass name-plus-school duplicate matching. Avoid automatic name-only merges of distinct people. Long links with many fan leads need forum length guidance. Test extreme canvas sizes and long names. No real device, native clipboard permissions or live GitHub submission covered.

## iPhone follow-up after 7cae0eb

The submitted independent report recorded 25/28 automated passes and a physical iPhone failure saving PNGs. This supersedes the initial download assessment for iOS. **P1 remains open for physical retest.**

- Replaced data URL downloads with PNG Blobs. File-capable browsers get native sharing and a retry button. The preview supports long press and a direct download link. Other browsers use a Blob download.
- Fixed 11px starter controls and landscape form sizing. Kept strip values intact and collapsed secondary metrics up to 1024px. Added Clear filters, 44px minimum control heights on touch screens and explicit speculative wording.
- Chromium and iPhone 15 WebKit passed the expanded local suite including both real fallback downloads, simulated file sharing with cancellation and retry, font and width checks, and filter reset. No console errors recorded. These are separate tests from the submitted suite.
- Retest both PNGs in iPhone Safari and the original in-app browser. Verify a saved file opens in Photos or Files, cancel and retry once, then check landscape budget labels and starter controls. Hold the public launch until confirmed.
