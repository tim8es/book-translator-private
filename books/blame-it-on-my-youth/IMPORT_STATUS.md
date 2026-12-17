# Blame It on My Youth — intake handoff

Status: BLOCKED BEFORE CANONICAL INITIALIZATION. This document is a diagnostic handoff, not a canonical workspace, lifecycle state, source manifest, review or Auto request. Do not dispatch literary work from it.

- Title: Blame It on My Youth
- Author: youreyestheyglow
- Source: user-provided `Blame_It_on_My_Youth.html` (AO3 HTML export)
- Source language: en
- Target language: ru
- Chapter headings: 138; author end-note containers: 102
- Original byte size: 9879552
- Original SHA-256: `ace4bbfb706386e6ddff904601fef1a80239936d1432556ffd76badb5ab4e013`
- Original Git blob SHA-1: `4677422335a7ba9e411ed18fad9afa2899a4de39`
- Requested workflow ref: main
- Selected workflow revision for this intake: `8135a26b91156bc57542ccb1eb1282a7ae4b7127`
- Default output format: Markdown; no alternative explicitly requested.

## Blocking findings

The exact original was inspected locally. It contains 40 `sup` elements, all unadorned ordinal suffixes (33 th, 4 nd, 2 rd, 1 st). The selected canonical `scripts/book.py` BlockHTMLParser lists sup in UNSUPPORTED_SEMANTICS and raises BookError for such an element. This is a source/code compatibility finding, not a claimed execution of the canonical CLI. The original must not be edited to bypass it. A supported lossless extraction path or explicitly authorized canonical workflow improvement is required.

The current environment can read/write GitHub through its API, but a local git ls-remote failed because github.com could not resolve. The destination repository visibility is public; the full source and draft excerpts have not been published. The user previously accepted public-repository operation, but no separate authorization from the source rights holder for public redistribution is established here.

## Resume

Use the exact user-supplied original identified above. A local import package exists in the originating conversation, but is not the durable canonical corpus. Resolve the supported source-handling path; preserve original bytes, chapter order, notes and formatting semantics. Run the selected compatible canonical extract, seal, validate and corpus verify commands, then verify durable repository readback of metadata, progress, original and sealed corpus. Record actual workflow provenance in metadata only through canonical initialization; do not fabricate it here. No translation, review, Auto job or paid model call has been initiated. No shared workflow change was made.


## 2026-12-17 — parser fix integrated; source transport still blocked

Canonical engine PR: https://github.com/tim8es/book-translator/pull/253
Merged workflow revision: `196acd51017f49f2d1a606f0c6b1b00c8c490ac3` (main verified).
CI: https://github.com/tim8es/book-translator/actions/runs/50063583756 — success, 1184 tests.

The bounded standalone HTML extractor, independent inventory and EPUB renderer now
support plain ordinal superscripts, plain underlines and simple ordered lists.
The original has 40 superscripts, 4 underline elements and 2 ordered lists.
No original bytes were changed. This is a reviewed engine change with synthetic
regression coverage, not a claim that the complete book was canonically extracted.
The earlier selected revision was only a diagnostic candidate: metadata.json
does not yet exist. Use the new merged revision for initial canonical setup.

The exact original was verified again: 9,879,552 bytes; SHA-256 and Git blob
SHA-1 match the identity above. Local Git cannot resolve github.com. The authorized
temporary private Drive relay successfully received the exact original and
returned the entire base64 payload (13,172,736 characters). Both direct GitHub
create_blob attempts (base64 and decoded UTF-8) failed at connector transport
with "h2 protocol error: error reading a body from connection". Subsequent
GitHub Git Data reads returned 404 for the expected blob, so no source upload
or admission is claimed. The local original remains intact.

The existing generic Pi HTML workflow already provides initialization-only
mode (continue_automatically=false, initialize_only=true) with zero model calls.
For that path, stage the exact original, immutable intake request with explicit
merged workflow pin, and source-bound Pi executor marker. Relocate this
diagnostic handoff outside books/<slug>/ atomically before dispatch: the
initialization-only entrypoint refuses an existing book directory. Verify
the resulting metadata, progress, review ledger, source manifest and corpus
before admitting any translation. No intake request or automatic translation
was created and no existing book pins or executor runtime locks were changed.
