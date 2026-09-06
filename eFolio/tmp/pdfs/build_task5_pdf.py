from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas


PROJECT = Path(r"D:\Github_project\FIT5032\eFolio")
OUTPUT = PROJECT / "output" / "pdf" / "FIT5032_eFolio_Task_5.pdf"
TASK51_VALIDATION_SCREENSHOT = Path(
    r"C:\Users\11763\AppData\Local\Temp\codex-clipboard-d93fe329-b65b-4b2c-9fd2-4cf11546175a.png"
)
TASK51_DEVTOOLS_SCREENSHOT = Path(
    r"C:\Users\11763\AppData\Local\Temp\codex-clipboard-ec6ffd5e-309e-4aac-96bd-a4f38336c4ed.png"
)
HOME_SCREENSHOT = Path(
    r"C:\Users\11763\AppData\Local\Temp\codex-clipboard-ea083b1a-4fb8-4a39-becc-76e5542819d4.png"
)
ABOUT_SCREENSHOT = Path(
    r"C:\Users\11763\AppData\Local\Temp\codex-clipboard-5c779c0d-4a0e-4552-a68e-b0d46d1f5359.png"
)
ACCESS_DENIED_SCREENSHOT = Path(
    r"C:\Users\11763\AppData\Local\Temp\codex-clipboard-eb1e2c1b-de7f-48c0-ac19-556f893821a9.png"
)
INVALID_LOGIN_SCREENSHOT = Path(
    r"C:\Users\11763\AppData\Local\Temp\codex-clipboard-842ae7e7-752c-4ec3-8cb2-f53e02fe5eae.png"
)

PAGE_WIDTH, PAGE_HEIGHT = A4
MARGIN = 42
HEADER_HEIGHT = 54
FOOTER_HEIGHT = 28
TOTAL_PAGES = 9


def draw_page_frame(pdf, title, page_number):
    pdf.setFillColor(colors.HexColor("#17365D"))
    pdf.rect(0, PAGE_HEIGHT - HEADER_HEIGHT, PAGE_WIDTH, HEADER_HEIGHT, fill=1, stroke=0)
    pdf.setFillColor(colors.white)
    pdf.setFont("Helvetica-Bold", 15)
    pdf.drawString(MARGIN, PAGE_HEIGHT - 34, title)

    pdf.setStrokeColor(colors.HexColor("#D6DEE8"))
    pdf.line(MARGIN, FOOTER_HEIGHT, PAGE_WIDTH - MARGIN, FOOTER_HEIGHT)
    pdf.setFillColor(colors.HexColor("#5B6573"))
    pdf.setFont("Helvetica", 8.5)
    pdf.drawString(MARGIN, 14, "FIT5032 eFolio Task 5")
    page_text = f"Page {page_number} of {TOTAL_PAGES}"
    pdf.drawRightString(PAGE_WIDTH - MARGIN, 14, page_text)


def fit_code_font(lines, max_width, start_size=9.0, min_size=6.5):
    size = start_size
    while size > min_size:
        widest = max((stringWidth(f"{idx:>3}  {line}", "Courier", size) for idx, line in enumerate(lines, 1)), default=0)
        if widest <= max_width:
            return size
        size -= 0.25
    return min_size


def add_code_page(pdf, title, source_path, page_number):
    draw_page_frame(pdf, title, page_number)
    lines = source_path.read_text(encoding="utf-8").splitlines()
    content_top = PAGE_HEIGHT - HEADER_HEIGHT - 26
    content_bottom = FOOTER_HEIGHT + 18
    available_height = content_top - content_bottom
    line_height = min(14, available_height / max(len(lines), 1))
    font_size = min(fit_code_font(lines, PAGE_WIDTH - 2 * MARGIN - 22), line_height - 2)

    box_top = content_top + 12
    box_bottom = max(content_bottom - 8, content_top - len(lines) * line_height - 12)
    pdf.setFillColor(colors.HexColor("#F6F8FA"))
    pdf.setStrokeColor(colors.HexColor("#D0D7DE"))
    pdf.roundRect(MARGIN, box_bottom, PAGE_WIDTH - 2 * MARGIN, box_top - box_bottom, 6, fill=1, stroke=1)

    y = content_top
    for idx, line in enumerate(lines, 1):
        pdf.setFillColor(colors.HexColor("#77808C"))
        pdf.setFont("Courier", font_size)
        pdf.drawRightString(MARGIN + 24, y, str(idx))
        pdf.setFillColor(colors.HexColor("#1F2328"))
        pdf.drawString(MARGIN + 32, y, line)
        y -= line_height
    pdf.showPage()


def add_image_page(pdf, title, image_path, page_number):
    draw_page_frame(pdf, title, page_number)
    image = ImageReader(str(image_path))
    image_width, image_height = image.getSize()

    box_x = MARGIN
    box_y = FOOTER_HEIGHT + 20
    box_width = PAGE_WIDTH - 2 * MARGIN
    box_height = PAGE_HEIGHT - HEADER_HEIGHT - box_y - 18
    scale = min(box_width / image_width, box_height / image_height)
    draw_width = image_width * scale
    draw_height = image_height * scale
    draw_x = box_x + (box_width - draw_width) / 2
    draw_y = box_y + box_height - draw_height - 12

    pdf.setFillColor(colors.HexColor("#F6F8FA"))
    pdf.setStrokeColor(colors.HexColor("#D0D7DE"))
    pdf.roundRect(box_x, box_y, box_width, box_height, 6, fill=1, stroke=1)
    pdf.drawImage(image, draw_x, draw_y, width=draw_width, height=draw_height, preserveAspectRatio=True, mask="auto")
    pdf.showPage()


def main():
    for required in [
        PROJECT / "src" / "router" / "index.js",
        PROJECT / "src" / "App.vue",
        PROJECT / "src" / "views" / "HomeView.vue",
        TASK51_VALIDATION_SCREENSHOT,
        TASK51_DEVTOOLS_SCREENSHOT,
        HOME_SCREENSHOT,
        ABOUT_SCREENSHOT,
        ACCESS_DENIED_SCREENSHOT,
        INVALID_LOGIN_SCREENSHOT,
    ]:
        if not required.exists():
            raise FileNotFoundError(required)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    pdf = canvas.Canvas(str(OUTPUT), pagesize=A4)
    pdf.setTitle("FIT5032 eFolio Task 5")
    pdf.setAuthor("Xiangyu Sun")

    add_image_page(pdf, "Task 5.1: Password confirmation validation", TASK51_VALIDATION_SCREENSHOT, 1)
    add_image_page(pdf, "Task 5.1: Vue DevTools testing", TASK51_DEVTOOLS_SCREENSHOT, 2)
    add_code_page(pdf, "Task 5.2 file: src/router/index.js", PROJECT / "src" / "router" / "index.js", 3)
    add_code_page(pdf, "Task 5.2 file: src/App.vue", PROJECT / "src" / "App.vue", 4)
    add_code_page(pdf, "Task 5.2 file: src/views/HomeView.vue", PROJECT / "src" / "views" / "HomeView.vue", 5)
    add_image_page(pdf, "Task 5.2 screenshot: Home page", HOME_SCREENSHOT, 6)
    add_image_page(pdf, "Task 5.2 screenshot: About page - authenticated", ABOUT_SCREENSHOT, 7)
    add_image_page(pdf, "Optional Step 6: Access denied", ACCESS_DENIED_SCREENSHOT, 8)
    add_image_page(pdf, "Optional Step 6: Invalid login", INVALID_LOGIN_SCREENSHOT, 9)

    pdf.save()
    print(OUTPUT)


if __name__ == "__main__":
    main()
