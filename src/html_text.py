"""Plain text from HTML, with no model calls: stripping tags, and small tables as prose."""

import re

from bs4 import BeautifulSoup, NavigableString, Tag

# Substack's calls to action, which every Substack post carries: the
# "Subscribe now" and "Share" buttons, a button's caption ("Share this
# Transformer article with a friend or colleague") and the subscribe box.
SUBSTACK_WIDGETS = ".button-wrapper, .captioned-button-wrap, .subscription-widget-wrap-editor"

# The elements drop_blocks matches against a pattern.
_BLOCKS = ["p", "h1", "h2", "h3", "h4", "h5", "h6"]


def clean_html(html_content: str, *, preserve_paragraphs: bool = False) -> str:
    """Extract clean text from HTML content, without Substack's buttons and subscribe box."""
    soup = BeautifulSoup(html_content, "html.parser")

    # Remove script and style elements
    for element in soup(["script", "style", "nav", "footer", "header"]):
        element.decompose()
    for element in soup.select(SUBSTACK_WIDGETS):
        element.decompose()

    if preserve_paragraphs:
        # Preserve inline punctuation, stanza breaks and section headings. Newlines
        # in HTML source are ordinary spaces unless introduced by a block or <br>.
        for node in soup.find_all(string=True):
            if type(node) is NavigableString:
                node.replace_with(re.sub(r"\s+", " ", node))
        for br in soup.find_all("br"):
            br.replace_with("\n")
        for block in soup.find_all(_BLOCKS + ["div", "li", "blockquote", "pre", "hr", "tr", "td", "th"]):
            block.insert_before("\n\n")
            block.insert_after("\n\n")
        text = re.sub(r"[^\S\n]*\n[^\S\n]*", "\n", soup.get_text())
        return re.sub(r"\n{3,}", "\n\n", text).strip()

    # Get text
    text = soup.get_text(separator="\n")

    # Clean up whitespace
    lines = (line.strip() for line in text.splitlines())
    chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
    text = "\n".join(chunk for chunk in chunks if chunk)

    # Remove excessive newlines
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()


def drop_blocks(html_content: str, patterns: list[str]) -> tuple[str, int]:
    """`html_content` without the paragraphs and headings whose whole text matches a pattern.

    A block's text is matched with its whitespace collapsed to single spaces,
    and the match ignores case. Returns the HTML and the number of blocks dropped.
    """
    soup = BeautifulSoup(html_content, "html.parser")
    dropped = 0
    for block in soup.find_all(_BLOCKS):
        if any(re.fullmatch(p, _block_text(block), re.IGNORECASE) for p in patterns):
            block.decompose()
            dropped += 1
    return str(soup), dropped


def drop_captions(html_content: str) -> tuple[str, int]:
    """`html_content` without its picture captions (<figcaption>), and the number dropped."""
    soup = BeautifulSoup(html_content, "html.parser")
    captions = soup.find_all("figcaption")
    for caption in captions:
        caption.decompose()
    return str(soup), len(captions)


def opening_byline(html_content: str) -> tuple[list[str], str]:
    """The writers a post's first paragraph names when it is a byline, such as
    "By Ada Lovelace and Grace Hopper", and the post without that paragraph;
    ([], `html_content`) when it is not one.

    Each name must be two to five words, the first and last capitalised, so
    a sentence that happens to begin "By" is not taken for a byline.
    """
    soup = BeautifulSoup(html_content, "html.parser")
    first = next((p for p in soup.find_all("p") if _block_text(p)), None)
    match = re.fullmatch(r"By (.+?)\.?", _block_text(first)) if first else None
    if not match:
        return [], html_content
    names = re.split(r",? and |, ", match.group(1))
    for name in names:
        words = name.split()
        if not (2 <= len(words) <= 5 and words[0][0].isupper() and words[-1][0].isupper()):
            return [], html_content
    first.decompose()
    return names, str(soup)


def _block_text(block: Tag) -> str:
    """A block's text with its whitespace collapsed to single spaces."""
    return " ".join(block.get_text(" ").split())


def small_table_to_prose(table: Tag) -> str:
    """Convert a small HTML table to inline prose (Header: value pairs)."""
    rows = table.find_all("tr")
    if not rows:
        return ""

    # Extract headers from first row
    headers = [th.get_text(strip=True) for th in rows[0].find_all(["th", "td"])]

    prose_parts = []
    for row in rows[1:]:
        cells = [td.get_text(strip=True) for td in row.find_all(["td", "th"])]
        pairs = []
        for i, cell in enumerate(cells):
            if i < len(headers) and headers[i]:
                pairs.append(f"{headers[i]}: {cell}")
            else:
                pairs.append(cell)
        prose_parts.append(", ".join(pairs))

    return ". ".join(prose_parts) + "."
