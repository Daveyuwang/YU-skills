# Check the File That Ships

Run these checks on every figure before reporting it as done. For a review
without changes, run items 1 to 7 and 9. Items 8, 10, and 11 follow a
change. A sharp PNG preview passed several review rounds while the PDF in
the paper had blurred pictures, so the checks start from the file the paper
includes. When a venue version of the figure exists, check that one for the
venue's draft.

1. **Inspect the PDF or SVG that goes into the paper.** Rasterise it at high
   resolution (1200 dpi works) and look at portraits, icons, thin lines, and
   small text under zoom. The PNG preview is not that file.
2. **Check embedded bitmaps.** Matplotlib stores `imshow` pictures in a PDF
   or SVG at the save dpi, not at the preview's dpi. Set the save dpi for
   vector outputs (600 works) and list the sizes of the embedded images.
3. **Check the fonts.** List the fonts in the PDF and confirm that all are
   embedded and that the typeface matches the paper's other figures.
4. **Compile it into the real template.** Place the figure and its caption
   in the venue's class at the real column or text width, in a scratch
   folder, and look at the page.
5. **State that something fits only after compiling.** Otherwise call it an
   estimate. Three estimates in one review were wrong after compiling: a
   size that would fit, a note that would take two lines, and a float that
   would sit in one column. Type commands differ between classes too. A
   command that gives 8 pt in a 12 pt report class can give 7 pt in a
   conference class.
6. **Look at print size.** View the page at 100% and confirm the smallest
   text against the floor.
7. **Check grayscale and colour vision.** Render a grayscale version and a
   red-green simulation and confirm that every distinction still reads.
8. **Compare what should not have changed.** After editing a shared script
   or style file, compare the other outputs with their earlier files pixel
   by pixel.
9. **Check where the float lands.** In a two-column class, a one-column
   float that follows full-width floats of the same kind waits for them and
   can end up alone in a column of a float page. A float barrier before a
   short section can leave a nearly empty page. Moving the float in the
   source is often the fix.
10. **Rebuild the paper.** A paper PDF compiled before the figure changed
    does not show the new figure. Rebuild, then rerun the project's checks.
11. **Leave a record.** Keep the files from before the change, a before and
    after image, what changed, and what was looked at and left alone.

Report what was not checked. An automated check does not replace looking at
the page.
