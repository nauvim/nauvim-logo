---
name: logo-update
description: Check the Nauvim logo exports and publish updates to the logo repository and four Nauvim repositories. Use for $logo-update or the maintainer's Updated dst reply.
---

# Publish a Nauvim logo update

Use the [repository README](../../../README.md#export-the-logo) for the
Illustrator settings and [publishing procedure](../../../README.md#publish-a-logo-update).

## Check freshness

1. Fetch the central repository's configured upstream. Identify the most
   recent commit on that branch that changed `src/nauvim-logo.ai`. Confirm
   that the local source matches the upstream file. If the source is missing,
   changed locally, or awaiting a push, tell the maintainer what to commit and
   push before exporting.
2. Find the recorded export commit whose `Logo-Source` trailer matches that
   source commit. Both exports at the upstream tip must match the recorded
   blobs. A local export commit prepared by an interrupted run can also
   supply the record if it passes the checks in the publishing reference.
   For the first publication, use an initial commit that added all three
   files together if both exports still match that commit.
3. For `$logo-update`, check both exports with
   `python3 .agents/skills/logo-update/scripts/check_exports.py` from the
   repository root. If the checkout is clean for both export paths and is
   behind the upstream, use the fetched exports for a matching upstream
   record. Run the script by its absolute path from a temporary directory
   containing those files under `dst/`. If either export is missing, fails
   the check, or has unconfirmed freshness, identify the source commit, give
   the following export instructions, and wait for `Updated dst`.

   - Open `src/nauvim-logo.ai` in Adobe Illustrator and choose
     **File > Export > Export As** for each format. For both PNG and SVG,
     check **Use Artboards**, select **Range**, and enter `1`.
   - Export `dst/nauvim-logo.png` at **300 dpi**.
   - For `dst/nauvim-logo.svg`, use **Presentation Attributes** for
     **Styling**, **Convert to Outlines** for **Font**, **Preserve** for
     **Images**, and **Minimal** for **Object IDs**. Set **Decimal** to
     **4** and enable **Minify** and **Responsive**.
   - If Illustrator adds an artboard suffix, rename the exports to the exact
     paths above.

## Verify and publish

Continue here when `$logo-update` finds current exports or the maintainer
replies `Updated dst`.

1. On `Updated dst`, fetch again and confirm that the source is still the
   revision the maintainer exported. If the source advanced during the export
   step, ask for exports from the new source. When resuming without that chat
   context, use the maintainer's confirmation for the current pushed source
   if its identity is clear.
2. On `Updated dst`, check the working copies of both exports with the same
   script. Check that the PNG and SVG have the same artboard framing.
   Inspect the images against the source or the previous exports for visible
   errors before publishing. Use the maintainer's confirmation for
   Illustrator settings that cannot be recovered from the files. If a check
   fails, report the affected file and request a corrected export.
3. Read [publishing.md](references/publishing.md). Commit and push the verified
   exports and coordinate the downstream pull requests from that commit.
   When both exports already have a matching record, resume from that commit.
