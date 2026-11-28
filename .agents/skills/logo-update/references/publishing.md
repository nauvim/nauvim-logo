# Publish verified logo exports

## Record and push the exports

Use the export commit as the shared record for the source revision, export
files, and pull request branch number. Reuse a matching record from the
central upstream on retry. Require the record to include both trailers below
and both verified exports in its tree.

For a new record, use the next positive integer after the largest logo update
ID. Check the `Logo-Update-ID` trailers on the central upstream and the
`chore/update-logo-<id>` branches and pull request head names in all four
downstream repositories, including closed and merged pull requests. Start at
`1` when there is no prior ID. All four repositories use the same ID for this
update. The number identifies the branches and is independent of version
numbers.

Base a new commit on the fetched central upstream tip. Include only
`dst/nauvim-logo.png` and `dst/nauvim-logo.svg` and preserve any unrelated
working tree and index changes. When the validated exports are byte-identical
to the files already on the upstream, make an empty commit to record their
association with the source.

```text
Update Nauvim logo exports

Logo-Source: <full commit SHA of the latest source change>
Logo-Update-ID: <id>
```

Push the export commit normally and confirm that it reached the upstream
before writing to the downstream repositories. If a push was interrupted,
reuse the prepared local commit if its parent is the current upstream tip
and it matches the source and exports. If the upstream moved, fetch again
and check the source, existing records, and next ID before retrying. Stop
if publishing would require rewriting history or pushing unrelated commits.

## Open downstream pull requests

- `nauvim/nauvim-spec`
- `nauvim/nauvim-core`
- `nauvim/nauvim-plugin`
- `nauvim/nauvim`

For each repository:

1. Read its instructions and inspect its current default branch for uses of
   the Nauvim logo. Start from that branch in an isolated checkout or use
   the GitHub connector. Preserve any existing local work in that repository.
2. Update the existing logo uses with the matching files from the pushed
   export commit. A repository with no logo use gets a copy of
   `dst/nauvim-logo.svg` at `assets/nauvim-logo.svg` and an image under its
   README title. Include or retain credit to Masato Nakata and links to the
   central source and [CC BY 4.0 license](https://creativecommons.org/licenses/by/4.0/)
   wherever the artwork is redistributed. Check that the files or links resolve.
3. Verify that the diff contains only the logo and changes needed to display
   and credit it. Use `chore/update-logo-<id>` as the head branch and the
   repository's default branch as the base. Reference the central export
   commit in the downstream commit and link to it in the pull request. Use
   pull requests only and leave version fields and release metadata untouched.
4. On retry, check the existing branch and pull request first. Reuse an open
   pull request for this export commit and count an already merged update as
   complete. If a branch for this update already has the correct diff, use it
   to open the missing pull request. If it contains a verified partial
   update for the same export commit, finish the branch and open the pull
   request. If its contents conflict or the pull request was closed without
   merging, report that repository's status and continue with the others.
   If the default branch already has the intended assets and references,
   report it as current.

Return the central commit, the four downstream results, and any manual
release work. When a repository needs a version change to distribute the
updated logo, tell the maintainer to increment the version and publish it
after merging. The maintainer reviews and merges the pull requests and handles
version increments and releases.
