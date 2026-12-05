# Wednesday: accepted Russian EPUB

This archive preserves all 39 reviewed units, including 32 chapters, and
the accepted December 5, 2026 EPUB. The original inputs are unchanged.
The delivery metadata in output/manifest.json identifies the state used
for that original build; the archival commit adds the delivery files.

Rebuild with Python 3 in an isolated checkout of the canonical
Book Translator engine at the exact revision below, not with the engine
on the default branch of the book-state repository. Example (Git Bash)
from a clean working directory:

    git clone --branch archive/wednesday-ru-accepted --single-branch https://github.com/tim8es/book-translator-private.git wednesday-state
    git clone https://github.com/tim8es/book-translator.git translator-engine
    git -C translator-engine checkout --detach 151dd33ae9ddc76eb2302f0ea28029cce711db14
    cp -R wednesday-state/books/wednesday-tehlor-kay-mejia translator-engine/books/
    python translator-engine/scripts/book.py build wednesday-tehlor-kay-mejia --format epub --layout-manifest layout-inputs/layout.json

The build writes books/wednesday-tehlor-kay-mejia/output/wednesday-tehlor-kay-mejia.epub
under the isolated engine checkout. For a clean rebuild, remove the copied
output EPUB and output/manifest.json before running the last command.
No LLM or translation provider is required.

Expected EPUB SHA-256:
2cc3816ab1fc928ffa23f1f337a5eebb45bd4435763f6559527a4f2bd176a1b6

A fresh build with the pinned engine matched the accepted EPUB byte for
byte. The flag is opt-in and does not change automatic translation.
