# AUREL.OS | Licensing

Version: 0.1.2\
Date: 2026-12-20\
Status: Approved policy with release inventory pending  
Task: PORT-05.1.2

## Scope

AUREL.OS is the human-directed, AI-assisted personal engineering portfolio of Aurel Stoicescu. The licensing policy separates reusable software from personal content and third-party materials. Grants and reservations apply only to rights held by the relevant rights holder.

| Material | License or treatment |
|---|---|
| Original reusable HTML, CSS, JavaScript, components, CRT effects, automation and associated software documentation | MIT, see LICENSE |
| Personal biography, career narrative, photographs, AUREL.OS branding and original decorative artwork | All rights reserved to the extent protected and owned by the portfolio owner |
| Third-party fonts, code and other assets | Their respective original licenses; see THIRD-PARTY-NOTICES.md |
| Historical Stellar implementation | Existing licensing and attribution obligations remain intact |

## Applying the boundary

The MIT grant covers original reusable software, not every item in the repository. In mixed HTML files, the grant covers reusable markup structure, styling and behavior, not embedded protected personal copy, branding or decorative artwork. For production, prefer separating personal content and artwork from reusable components, and identify exceptions at file or section level. Use the following path guide when reviewing release files.

- `html/index.html` and `html/license.html` may mix reusable markup with personal content. Apply the distinction above to each section.
- Review original code under `html/assets/css/`, `html/assets/js/` and `tests/` under the MIT policy. Check third-party material separately.
- The decorative computer is embedded in `html/index.html` as `svg.terminal-art`. The reusable layout and cursor styles live in `html/assets/css/artwork.css`. Keep font notices beside the fonts under `html/assets/fonts/`.
- Preserve the legacy `LICENSE.txt` separately from the MIT `LICENSE`.

This mapping describes the feature branch at `fa4f930`. Check the final release package separately before publication.

Anyone may reuse MIT-covered software, including commercially, subject to the MIT notice requirements. This grant does not authorize use of protected personal content or branding, imply endorsement, or grant trademark rights. It does not restrict lawful uses, public-domain materials or rights independently granted under third-party licenses.

## AI-assisted development

The owner directs requirements, design choices and review. AI assists with implementation and artwork. Record material provenance and human review before publication; do not assume generated material is exclusive, copyrightable or free of third-party rights. The MIT grant and rights reservations apply only to rights that can lawfully be granted or reserved. No trademark registration or independent legal clearance is claimed.

## Migration and publication

Replace Stellar frontend code rather than copying it into the new implementation. Retain the original notices for any retained legacy material, including historical versions; never replace their license with MIT. Verify the origin and license of each retained or new external asset, including photographs, before publication. Keep the original font notices with distributed font packages. Keep private engineering records and sensitive infrastructure details outside the public web root. Review the repository README and public license link so neither implies a blanket MIT grant over excluded material.

This policy supports CNT-03 of [the requirements](docs/REQUIREMENTS.md). Publication requires an actual asset and file-scope review. The approved visual prototype v0.4 is not a licensing audit or production release.

## Proposed public notice

© 2026 Aurel Stoicescu. Original reusable source code: MIT. Personal content and branding: all rights reserved where protected. Third-party materials retain their own licenses. Human directed / AI assisted.
