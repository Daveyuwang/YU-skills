"""Inspect manuscript PDFs. Optionally strip Info and XMP in a new, unsigned copy."""
import argparse
from pathlib import Path
import re
import sys

import pymupdf
from pymupdf import mupdf


SUSPECT = re.compile(
    r"(?<![a-z0-9])[0-9a-f]{7,128}(?![a-z0-9])"
    r"|(?:[a-z]:[\\/]|\\\\|~[/\\]|\.\.?[/\\]|(?<![\w/])/)[^\s]+"
    r"|\b[\w.-]+[/\\][\w.-]+(?:[/\\][^\s]+)?"
    r"|\b[\w.-]+\.(?:py|ipynb|sh|bat|ps1|tex|bib|log|txt|md|jsonl?|ya?ml|csv|tsv|"
    r"arrow|parquet|npy|npz|bin|pt|pth|ckpt|safetensors|zip|tar|gz|pdf|png|jpe?g|svg)\b",
    re.IGNORECASE,
)


def metadata_owners(doc):
    """Visit direct dictionaries inside each object, including arrays and streams."""
    pdf = mupdf.PdfDocument(doc.this)
    for index in range(doc.xref_length()):
        stack = [mupdf.pdf_load_object(pdf, index) if index else mupdf.pdf_trailer(pdf)]
        while stack:
            obj = stack.pop()
            # Indirect objects have their own xref entry. Following them here
            # would revisit shared resources and loop through page parents.
            if mupdf.pdf_is_indirect(obj):
                continue
            if mupdf.pdf_is_dict(obj):
                if not mupdf.pdf_is_null(mupdf.pdf_dict_gets(obj, "Metadata")):
                    yield obj
                stack.extend(mupdf.pdf_dict_get_val(obj, i) for i in range(mupdf.pdf_dict_len(obj)))
            elif mupdf.pdf_is_array(obj):
                stack.extend(mupdf.pdf_array_get(obj, i) for i in range(mupdf.pdf_array_len(obj)))


def metadata_streams(doc):
    """Check stream types independently of the keys that point to them."""
    for ref in range(1, doc.xref_length()):
        if doc.xref_is_stream(ref) and doc.xref_get_key(ref, "Type")[1] == "/Metadata":
            yield ref


def has_info(doc):
    return doc.xref_get_key(-1, "Info")[0] != "null"


def inspect(doc):
    print(f"{len(doc)} pages, Info present {has_info(doc)}, "
          f"Metadata references {sum(1 for _ in metadata_owners(doc))}, "
          f"metadata streams {sum(1 for _ in metadata_streams(doc))}")
    for page in doc:
        for line in page.get_text().splitlines():
            if SUSPECT.search(line):
                print(f"Review page {page.number + 1} | {line.strip()}")


def clean_copy(doc, destination):
    if doc.get_sigflags() > 0 or doc.xref_get_key(-1, "Encrypt")[0] != "null":
        raise SystemExit("Use the unsigned, unencrypted source PDF.")
    doc.xref_set_key(-1, "Info", "null")
    for owner in metadata_owners(doc):
        mupdf.pdf_dict_dels(owner, "Metadata")
    data = doc.tobytes(garbage=4, deflate=True)
    with pymupdf.open(stream=data, filetype="pdf") as checked:
        if (has_info(checked) or checked.get_xml_metadata() or any(metadata_streams(checked))
                or next(metadata_owners(checked), None) is not None):
            raise SystemExit("Metadata remains. No copy written.")
        if len(checked) != len(doc):
            raise SystemExit("Page count changed. No copy written.")
    with destination.open("xb") as output:
        output.write(data)
    print(f"Wrote {destination}. Check the rendered pages and links.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paper", type=Path)
    parser.add_argument("--clean-copy", type=Path, metavar="NEW_PDF")
    args = parser.parse_args()
    with pymupdf.open(args.paper) as doc:
        if not doc.is_pdf or doc.needs_pass:
            parser.error("Expected a readable PDF.")
        inspect(doc)
        if args.clean_copy:
            if args.clean_copy.exists():
                parser.error("Output exists. Choose a new filename.")
            clean_copy(doc, args.clean_copy)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    main()
