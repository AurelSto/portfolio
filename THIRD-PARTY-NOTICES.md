# AUREL.OS | Third-party notices

Version: 0.1.3\
Date: 2026-12-27\
Status: Font assets verified; final distribution review pending  
Task: PORT-05.1.2

## Selected production assets

The feature branch includes the following font and notice pairs. Verify both pairs again in the release package.

- `html/assets/fonts/modern-dos/` holds `ModernDOS8x16.ttf` and `LICENSE.txt`.
- `html/assets/fonts/ibm-plex-mono/` holds `IBMPlexMono-Regular.ttf` and `OFL.txt`.

| Asset | Author / rights holder | License | Source and package evidence | Treatment |
|---|---|---|---|---|
| Modern DOS 8×16 Regular | Jayvee Enaguas (project selection attribution) | CC0-1.0 | https://www.dafont.com/modern-dos.font ; uploaded modern_dos.zip contains ModernDOS8x16.ttf and LICENSE.txt | Self-host original TTF; retain bundled CC0 notice |
| IBM Plex Mono Regular | IBM Corp. | OFL-1.1 | https://github.com/IBM/plex ; uploaded IBM_Plex_Mono.zip contains IBMPlexMono-Regular.ttf and OFL.txt | Self-host original TTF; distribute full copyright and license notice |

IBM package copyright notice: Copyright © 2017 IBM Corp. with Reserved Font Name "Plex".

License references: https://creativecommons.org/publicdomain/zero/1.0/ and https://openfontlicense.org/ . The original bundled license texts must accompany the respective font assets; this summary is not a substitute. The package listings and license headers were inspected locally. On 2026-12-27, both font binaries were verified against the original uploaded archives. Embedded versions: Modern DOS 20190101.02 and IBM Plex Mono 2.3. Both original licence notices match after line-ending normalization. The Modern DOS author describes ROM-font-derived origins; underlying third-party rights have not been independently cleared. No font conversion or modification is planned for the baseline.

## Historical implementation

Stellar by HTML5 UP (html5up.net | @ajlkn), Creative Commons Attribution 3.0 Unported: https://creativecommons.org/licenses/by/3.0/ . The supplied existing README, template JavaScript header and LICENSE.txt text establish this attribution. Retain the existing license and credits for distributed historical versions and any retained template-derived material. No Stellar frontend code is planned for migration.

| Legacy material | Status |
|---|---|
| jQuery, Scrollex, Scrolly, browser/breakpoint utilities, Font Awesome | Identified in prior assessment; individual licenses and versions not inventoried here. Not planned for reuse. |
| Existing photographs and other images | Provenance and reuse permissions pending individual review if selected. |

The above is not a complete historical dependency inventory. Existing notices must not be deleted or replaced on the basis of this inventory.

## New artwork and icons

The dashboard uses an AI-assisted inline SVG computer in `html/index.html`. Its cursor is styled in `html/assets/css/artwork.css`. The owner selected the simplified desktop design. Commit `fa4f930` removed the superseded terminal and homelab WebP files. The module cards use text labels.

Review the SVG’s provenance and potential similarity to external material before distribution. Apply the [licensing policy](LICENSING.md) to the artwork and reusable code separately.

## Release review

Before publication, reconcile this inventory against the actual distributable files and dependencies, record exact sources and versions where available, preserve required original notices, and resolve or exclude unknown assets. No formal CNT-03 verification or legal clearance is claimed.
