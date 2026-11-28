"""Check the export properties that can be read from the logo files."""

from io import BytesIO
from math import isfinite
from pathlib import Path
from struct import unpack
from xml.etree import ElementTree
from zlib import crc32


def check_png(path):
    image = BytesIO(path.read_bytes())
    if image.read(8) != b"\x89PNG\r\n\x1a\n":
        raise ValueError("expected a PNG signature")

    first_chunk = True
    has_image_data = False
    density = None

    while header := image.read(8):
        if len(header) != 8:
            raise ValueError("truncated PNG chunk header")

        length, kind = unpack(">I4s", header)
        data = image.read(length)
        checksum = image.read(4)
        if len(data) != length or len(checksum) != 4:
            raise ValueError("truncated PNG chunk")
        if crc32(data, crc32(kind)) != int.from_bytes(checksum, "big"):
            raise ValueError("invalid PNG chunk checksum")

        if first_chunk:
            if kind != b"IHDR" or length != 13:
                raise ValueError("expected a PNG image header")
            width, height = unpack(">II", data[:8])
            if not width or not height:
                raise ValueError("expected positive PNG dimensions")
            first_chunk = False

        if kind == b"pHYs" and length == 9:
            density = unpack(">IIB", data)
        if kind == b"IDAT" and data:
            has_image_data = True
        if kind == b"IEND":
            if not has_image_data or data or image.read(1):
                raise ValueError("invalid PNG image data or end chunk")
            # 300 dots per inch rounds to 11,811 pixels per metre.
            if density != (11811, 11811, 1):
                raise ValueError("expected 300 dpi in the PNG resolution metadata")
            return

    raise ValueError("missing PNG end chunk")


def check_svg(path):
    svg = "{http://www.w3.org/2000/svg}"
    root = ElementTree.parse(path).getroot()
    if root.tag != svg + "svg":
        raise ValueError("expected an SVG root element")
    if "width" in root.attrib or "height" in root.attrib:
        raise ValueError("expected a responsive SVG without fixed dimensions")

    view_box = root.get("viewBox", "").replace(",", " ").split()
    try:
        x, y, width, height = map(float, view_box)
    except ValueError as error:
        raise ValueError("expected a four-number SVG viewBox") from error
    if not all(map(isfinite, (x, y, width, height))) or min(width, height) <= 0:
        raise ValueError("expected a finite SVG viewBox with positive dimensions")
    if any(element.tag == svg + "text" for element in root.iter()):
        raise ValueError("expected text converted to outlines")


def main():
    failed = False
    for extension, check in (("png", check_png), ("svg", check_svg)):
        path = Path("dst") / f"nauvim-logo.{extension}"
        try:
            check(path)
        except (OSError, ValueError, ElementTree.ParseError) as error:
            print(f"{path}: {error}")
            failed = True
        else:
            print(f"{path}: OK")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
