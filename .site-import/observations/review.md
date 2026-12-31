# Import review: blocked

Source: https://theugandanjobline.com/

Permission: user confirmed ownership or the owner's permission.

## Capture results
- Initial importer capture returned only `Forbidden`, no stylesheets or media.
- Batch capture of home, `/jobs-in-uganda`, `/companies`, `/employer/pricing` and `/2026/12/internal-control-officer-jobs-ugafode-microfinance.html` failed with `page index: captured stylesheet not found`; no batch files were changed.
- Gateway markdown provided readable home text, but that does not provide a faithful visual or interactive clone.
- Desktop browser source request returned HTTP 403 and a Cloudflare challenge; source-blocked.png records this at 1280×1800.
- Preview reproduced only `Forbidden`; failed-preview.png records that failed capture. Restored the original template rather than presenting this as an import.

## Primary controls
| Route | Layout | Control / section | Status | Reason |
| --- | --- | --- | --- | --- |
| / | Desktop / phone | Navigation and nested menus | Blocked | Source browser access denied; actual controls cannot be observed. |
| / | Desktop / phone | Main sections, scrolling, media and motion | Blocked | Import capture contains no actual page content or assets. |
| / | Desktop / phone | CTA destinations and popup next steps | Blocked | No actual controls captured. |
| Remaining four requested batch routes | Desktop / phone | All sections and controls | Blocked | Batch could not be combined; no pages imported. |

No visual equivalence, phone navigation, form submission, media playback or motion checks passed. No static media fallbacks or normal-flow panel repairs were introduced. Import needs source capture access or an owner-provided source export.
