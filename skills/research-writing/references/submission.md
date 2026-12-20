# YU's submission checks

Apply to the actual submission copy. For review only, report findings with
page locations and leave files untouched. These are YU's requirements.
Verify the current official call, track, review stage and template. Follow
binding rules and explain any conflict with a specific link.

## Check the research

Verify [experimental coverage and ablations](experiments-writing.md#full-study-requirements)
against the tables and run records for the final simplified design. Check
the primary metric, rank, margin and scope. Verify that the one-sentence
idea matches the evaluated implementation and that the cited appendix
exists. Report incomplete checks. Never adjust evidence to make a paper
look ready.

## Check the rendered pages

1. Establish exactly what counts toward the main-text limit, including
   figures and any mandatory sections. Track references and appendices
   separately when excluded. The PDF's total page count alone cannot
   answer this question.
2. Put an overview figure at the opening of the Introduction on **page 1**.
   Check the rendered placement, caption and first callout. The reader
   should grasp the problem, what changes and the outcome at a glance.
3. Use **exactly the maximum allowed main-text pages**. Inspect the last
   main-text page at print size. Fill the last usable line with no empty
   lines left at the bottom. Check both columns in a two-column template.
   Preserve mandatory margins, footers and reserved space. A reference
   spilling into unused body space does not satisfy this target.
4. Fit the content by clarifying a comparison, restoring useful detail,
   cutting repetition or reflowing figures and text. Preserve the official
   font, spacing and margins. Avoid filler and layout hacks. Recompile,
   render and inspect again. Without the final PDF, mark fit unverified.

## Clean the submission copy

- Remove literal hashes, filenames and filesystem paths from the body,
  including captions, tables, footnotes and screenshots. Use a descriptive
  name, documented version or citation. Keep raw identifiers in internal
  reproduction records. Preserve required disclosures, attribution and
  legitimate references. Check identifying URLs and link destinations.
- Fix visible text in the source and rebuild. Inspect the rendered pages
  and extracted text for wrapped strings. An automated search can miss
  figures, split tokens or unusual names and can flag valid technical terms.
- After the final build, strip PDF document information and XMP metadata.
  Work on a separate copy and preserve the source. If required metadata
  must remain, keep only those required entries and report the exception.
  Review comments, attachments, embedded assets and identifying links
  separately. Apply the venue's anonymity rules to the entire submission.

With PyMuPDF installed, run the [local helper](../scripts/submission_pdf.py)
from this skill's directory on an unsigned PDF. Omit the output option for
read-only review. The helper flags likely strings across **all** pages for
manual review and writes its report in UTF-8. It never edits visible content.
The clean copy removes Info and Metadata entries, including those inside
nested dictionaries and arrays. The helper rejects the copy if it still
finds a metadata stream after rewriting. Check embedded files and images
separately for their own metadata.

```sh
python scripts/submission_pdf.py paper.pdf
python scripts/submission_pdf.py paper.pdf --clean-copy submission.pdf
python scripts/submission_pdf.py submission.pdf
```

Reopen the exact file to be submitted. Verify metadata removal, page count,
rendered appearance, text, cross-references and links. Repeat after any
rebuild or conversion. Report outstanding items separately from completed
checks. Preparing a file does not authorize uploading it.
