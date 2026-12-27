"""Step 6. Build the memo (Word and PDF) and the slides. The wording lives in document_text.py."""
import json
import shutil
import subprocess
import tempfile
from datetime import datetime, timezone
from importlib import import_module
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn as word_name
from docx.shared import Inches as DocInches, Pt as DocPt, RGBColor as DocColor
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.opc.constants import RELATIONSHIP_TYPE
from pptx.oxml.ns import qn as slide_name
from pptx.util import Inches, Pt

charts = import_module("4_make_charts")  # A normal import cannot start with a number
minutes_text, value_by_minutes = charts.minutes_text, charts.value_by_minutes

from document_text import EXHIBITS, INPUT_NAMES, MEMO, SLIDES, SOURCE_NAMES

ROOT = Path(__file__).resolve().parent.parent
OUTPUTS = ROOT / "outputs"
CHARTS = OUTPUTS / "charts"

INK, MUTED, LINE, SOFT, WHITE = "14211C", "52615A", "D5DDD8", "F1F4F2", "FFFFFF"
DEEP, GREEN, LOSS, NEUTRAL = "0F2E25", "0B6B4F", "B0441B", "9AAAA2"
ROUGH = {"I16", "I17"}  # Time saved that we worked out from rounded percentages or a chart

# ---------- Numbers and checks ----------

def back_by_minutes(results):
    """For each published time saved, the first-year return with every other input at the base."""
    cases = [case for case in results["one_at_a_time"] if case["input"] == "minutes_saved_per_week"]
    return {case["source_id"]: case["back_per_dollar"] for case in cases}


def best_other_change(results):
    """The best single change to any input except the time saved."""
    others = [case for case in results["one_at_a_time"] if case["input"] != "minutes_saved_per_week"]
    return max(others, key=lambda case: case["back_per_dollar"])


def check_source_names(results):
    """Every setting needs a short source name for the tables."""
    used = {s["source_id"] for entry in results["inputs"].values() for s in entry["settings"]}
    missing = sorted(used - SOURCE_NAMES.keys())
    if missing:
        raise SystemExit(f"Stopped: no short source name for {', '.join(missing)}. Add one line for each to SOURCE_NAMES in "
                         "src/document_text.py, then run this step again. The memo and slides were not updated.")


def check_readme(facts):
    """README.md is written by hand, so say which results it does not show."""
    readme = (ROOT / "README.md").read_text()
    names = ("back", "raw_back", "cost", "value", "adjusted_value", "adjusted_low", "adjusted_high", "raw_value", "need", "seen", "adjusted", "raw", "short_back", "low_tested", "pilot_cost")
    missing = [str(facts[name]) for name in names if str(facts[name]) not in readme]
    if missing:
        print(f"README.md is written by hand and does not show these new results yet: {', '.join(missing)}")


def check_story(results):
    """The wording depends on these results. Stop the build if the data no longer supports it."""
    base, problem = results["base"], results["problem"]
    minutes = {s["source_id"]: s["value"] for s in results["inputs"]["minutes_saved_per_week"]["settings"]}
    returns, best_other = back_by_minutes(results), best_other_change(results)
    groups = {group["source_id"]: group for group in results["combinations"]["by_time_saved"]}
    worth = value_by_minutes(results)
    [adjusted_range] = [row for row in results["time_saved_ranges"] if row["source_id"] == "I17"]

    checks = {
        "the base case uses the UK Home Office figure and loses money in the first year":
            base["values"]["minutes_saved_per_week"] == minutes["I1"] and base["back_per_dollar"] < 1,
        "the randomized trial found no time saved": minutes["I3"] == 0,
        "one of the four estimates covers the cost":
            [worth[minutes[i]] > base["cost"] for i in ("I3", "I1", "I17", "I16")] == [False, False, False, True] and returns["I16"] > 1,
        "the studies range from no time saved to the raw survey difference":
            (min(minutes.values()), max(minutes.values())) == (minutes["I3"], minutes["I16"]),
        "the adjusted survey figure is close to break-even": 0.9 < returns["I17"] < 1.1,
        "the range of the adjusted survey figure crosses the cost":
            adjusted_range["low_benefit"] < base["cost"] < adjusted_range["high_benefit"],
        "no change to another input pays back": best_other["back_per_dollar"] < 1,
        "the best other change is a shorter course": best_other["input"] == "course_hours",
        "few combinations pay back at low time savings, and all do at the raw survey difference":
            sum(groups[i]["number_paying_back"] for i in ("I1", "I2", "I3")) < 5
            and groups["I16"]["number_paying_back"] == groups["I16"]["number_tested"],
        "the base case has no license fee": base["values"]["license_per_year"] == 0,
        "job ads mention training less when jobs are more exposed to AI":
            problem["training_mentions_high"]["value"] < problem["training_mentions_medium"]["value"]
            < problem["training_mentions_low"]["value"],
        "training spend fell": problem["training_spend_2025"]["value"] < problem["training_spend_2024"]["value"],
    }
    failed = [claim for claim, is_true in checks.items() if not is_true]
    if failed:
        raise SystemExit("Stopped: the results changed, and the memo and slides still say things that are no longer true:\n"
                         + "".join(f"  - {claim}\n" for claim in failed)
                         + "Update the wording in src/document_text.py and the checks in src/6_build_documents.py. "
                           "The memo and slides were not updated.")


def collect_facts(results):
    """Every number the text can use, by name."""
    base, problem = results["base"], results["problem"]
    values, best_other = base["values"], best_other_change(results)
    pilot = {name: fact["value"] for name, fact in results["pilot"]["facts"].items()}
    minutes = {s["source_id"]: s["value"] for s in results["inputs"]["minutes_saved_per_week"]["settings"]}
    groups = results["combinations"]["by_time_saved"]
    by_source = {group["source_id"]: group for group in groups}
    low_groups = [group for group in groups if group["source_id"] in ("I1", "I2", "I3")]
    dollars, cents = "${:,.0f}".format, "${:.2f}".format
    worth = value_by_minutes(results)
    [adjusted_range] = [row for row in results["time_saved_ranges"] if row["source_id"] == "I17"]
    hours_a_year = values["minutes_saved_per_week"] / 60 * values["weeks_worked"]
    return {
        "raw_value": dollars(worth[minutes["I16"]]),
        "adjusted_value": dollars(worth[minutes["I17"]]),
        "adjusted_low": dollars(adjusted_range["low_benefit"]),
        "adjusted_high": dollars(adjusted_range["high_benefit"]),
        "no_value": dollars(worth[minutes["I3"]]),
        "hours_a_year": f"{hours_a_year:.1f}",
        "hours_used": f"{hours_a_year * values['share_used']:.1f}",
        "back": cents(base["back_per_dollar"]),
        "raw_back": cents(back_by_minutes(results)["I16"]),
        "cost": dollars(base["cost"]),
        "value": dollars(base["benefit"]),
        "need": f"{base['break_even_minutes']:.0f}",
        "break_even_hours": f"{base['break_even_course_hours']:.1f}",
        "seen": minutes_text(minutes["I1"]),
        "adjusted": minutes_text(minutes["I17"]),
        "raw": minutes_text(minutes["I16"]),
        "low": minutes_text(low_groups[0]["value"]),
        "high": minutes_text(low_groups[-1]["value"]),
        "low_paying": sum(group["number_paying_back"] for group in low_groups),
        "low_tested": sum(group["number_tested"] for group in low_groups),
        "group_tested": by_source["I16"]["number_tested"],
        "adjusted_paying": by_source["I17"]["number_paying_back"],
        "weeks": f"{values['weeks_worked']:g}",
        "hourly": cents(values["hourly_cost"]),
        "learning": dollars(values["learning_cost_per_hour"]),
        "backup_inputs": list(SLIDES).index("backup_inputs") + 1,
        "share_high": f"{max(s['value'] for s in results['inputs']['share_used']['settings']):.0%}",
        "share": f"{values['share_used']:.0%}",
        "hours": f"{values['course_hours']:g}",
        "short_hours": f"{best_other['value']:g}",
        "short_back": cents(best_other["back_per_dollar"]),
        "pilot_cost": dollars(round(results["pilot"]["cost_example"]["total_cost"], -3)),
        "use_months": f"{pilot['use_measured_within_months']:g}",
        "results_months": f"{pilot['results_measured_from_months']:g}",
        "bbva_people": f"{pilot['bbva_people_per_group']:g}",
        "mentions_high": f"{problem['training_mentions_high']['value']:g}%",
        "mentions_medium": f"{problem['training_mentions_medium']['value']:g}%",
        "mentions_low": f"{problem['training_mentions_low']['value']:g}%",
        "spend_before": dollars(problem["training_spend_2024"]["value"]),
        "spend_after": dollars(problem["training_spend_2025"]["value"]),
    }


def short_value(name, value):
    """The value of an input in a table cell, such as 7 hours or $74.05."""
    if name == "share_used":
        return f"{value:.0%}"
    if name in ("hourly_cost", "learning_cost_per_hour", "license_per_year"):
        return f"${value:,.0f}" if value == int(value) else f"${value:,.2f}"
    if name == "minutes_saved_per_week":
        text = f"{minutes_text(value)} minutes"
        return text if value < 20 else f"About {text}"
    return f"{value:g} {'weeks' if name == 'weeks_worked' else 'hours'}"


def base_settings(results):
    """One row per input: its name, its base value and where the value comes from."""
    rows = []
    for name, entry in results["inputs"].items():
        [base] = [s for s in entry["settings"] if s["is_base"]]
        rows.append((name, short_value(name, base["value"]), SOURCE_NAMES[base["source_id"]]))
    return rows


def fill(text, facts):
    """Put the numbers into a sentence, or into every sentence of a list or dictionary."""
    if isinstance(text, str):
        return text.format(**facts)
    if isinstance(text, dict):
        return {key: fill(value, facts) for key, value in text.items()}
    return [fill(item, facts) for item in text]


# ---------- Memo ----------

def use_arial(style, size, color=INK, bold=False):
    style.font.name, style.font.size, style.font.bold = "Arial", DocPt(size), bold
    style.font.color.rgb = DocColor.from_string(color)
    fonts = style.element.get_or_add_rPr().get_or_add_rFonts()
    for name in list(fonts.attrib):  # Theme fonts would override Arial
        if "Theme" in name:
            del fonts.attrib[name]
    fonts.set(word_name("w:eastAsia"), "Arial")
    fonts.set(word_name("w:cs"), "Arial")


def set_borders(properties, tag, **edges):
    """Draw lines on a table or paragraph. Example: bottom=("D5DDD8", 4)."""
    borders = OxmlElement(tag)
    for edge, (color, size) in edges.items():
        line = OxmlElement(f"w:{edge}")
        for key, value in {"val": "single", "sz": str(size), "space": "4" if tag == "w:pBdr" else "0", "color": color}.items():
            line.set(word_name(f"w:{key}"), value)
        borders.append(line)
    if tag == "w:pBdr":
        properties.insert_element_before(borders, "w:shd", "w:tabs", "w:spacing", "w:ind", "w:jc", "w:rPr")
    else:
        properties.insert_element_before(borders, "w:shd", "w:tblLayout", "w:tblCellMar", "w:tblLook")


def add_input_table(doc, text, results):
    """Each input, its base value, and what comes back when only that input changes."""
    rows = []
    for name, value, source in base_settings(results):
        others = [f"{short_value(name, case['value'])}, {SOURCE_NAMES[case['source_id']]}: "
                  f"{'about ' if case['source_id'] in ROUGH else ''}${case['back_per_dollar']:.2f}"
                  for case in sorted(results["one_at_a_time"], key=lambda case: case["value"]) if case["input"] == name]
        rows.append([INPUT_NAMES[name], f"{value}, {source}", "\n".join(others) or text["table_none"]])
    widths = [DocInches(w) for w in (1.5, 2.25, 3.15)]
    table = doc.add_table(rows=0, cols=len(widths))
    table.alignment, table.autofit = WD_TABLE_ALIGNMENT.LEFT, False
    set_borders(table._tbl.tblPr, "w:tblBorders", top=(INK, 8), bottom=(INK, 8), insideH=(LINE, 4))
    for column, width in zip(table.columns, widths):
        column.width = width
    for number, values in enumerate([text["table_header"], *rows]):
        row = table.add_row()
        row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        for cell, width, value in zip(row.cells, widths, values):
            cell.width = width
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = p.paragraph_format.space_after = DocPt(1.5)
            p.paragraph_format.line_spacing = 1
            p.paragraph_format.keep_with_next = number < len(rows)
            run = p.add_run(value)
            run.font.size, run.bold = DocPt(9), number == 0
            if number == 0:
                shade = OxmlElement("w:shd")
                shade.set(word_name("w:val"), "clear")
                shade.set(word_name("w:fill"), DEEP)
                run.font.color.rgb = DocColor.from_string(WHITE)
                cell._tc.get_or_add_tcPr().append(shade)
    table.rows[0]._tr.get_or_add_trPr().append(OxmlElement("w:tblHeader"))


def add_picture_description(shape_properties, description):
    """Screen readers read this text aloud."""
    shape_properties.set("descr", description)


def build_memo(results, facts, path):
    text = fill(MEMO, facts)
    doc = Document()
    page = doc.sections[0]
    page.page_width, page.page_height = DocInches(8.5), DocInches(11)
    page.left_margin = page.right_margin = DocInches(0.8)
    page.top_margin = page.bottom_margin = DocInches(0.7)

    use_arial(doc.styles["Normal"], 10.5)
    doc.styles["Normal"].paragraph_format.space_after = DocPt(5)
    doc.styles["Normal"].paragraph_format.line_spacing = 1.12
    use_arial(doc.styles["Title"], 19, DEEP, bold=True)
    doc.styles["Title"].paragraph_format.space_after = DocPt(8)
    title_borders = doc.styles["Title"].element.pPr.find(word_name("w:pBdr"))
    if title_borders is not None:
        doc.styles["Title"].element.pPr.remove(title_borders)
    use_arial(doc.styles["Heading 1"], 12, DEEP, bold=True)
    doc.styles["Heading 1"].paragraph_format.space_before = DocPt(9)
    doc.styles["Heading 1"].paragraph_format.space_after = DocPt(3)
    for name in ("List Bullet", "List Number"):
        doc.styles[name].paragraph_format.space_after = DocPt(4)
        no_gap = doc.styles[name].element.pPr.find(word_name("w:contextualSpacing"))
        if no_gap is not None:  # Word hides the space between list items by default
            doc.styles[name].element.pPr.remove(no_gap)

    def small(sentence, after=5):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = DocPt(after)
        run = p.add_run(sentence)
        run.font.size, run.font.color.rgb = DocPt(8.5), DocColor.from_string(MUTED)
        return p

    def exhibit_title(exhibit, words):
        p = doc.add_paragraph()
        p.paragraph_format.keep_with_next = True
        p.paragraph_format.space_before, p.paragraph_format.space_after = DocPt(6), DocPt(3)
        if exhibit:
            number = p.add_run(f"{exhibit}. ")
            number.bold, number.font.color.rgb = True, DocColor.from_string(MUTED)
        p.add_run(words).bold = True

    doc.add_paragraph(text["title"], style="Title")
    for label, key in [("To", "to"), ("From", "from"), ("Date", "date"), ("Subject", "subject")]:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = DocPt(1)
        p.paragraph_format.tab_stops.add_tab_stop(DocInches(0.8))
        p.add_run(f"{label}\t").bold = True
        p.add_run(text[key])
    note = small(text["note"])
    note.paragraph_format.space_before = DocPt(6)
    set_borders(note._p.get_or_add_pPr(), "w:pBdr", top=(LINE, 6), bottom=(LINE, 6))

    doc.add_paragraph(text["problem"])
    doc.add_heading(text["recommendation_heading"], 1)
    for i, sentence in enumerate(text["recommendation"]):
        doc.add_paragraph().add_run(sentence).bold = i == 0
    doc.add_heading(text["reasons_heading"], 1)
    doc.add_paragraph(text["main_reason"])
    exhibit_title(text["chart_number"], text["chart_title"])
    picture = doc.add_paragraph()
    picture.paragraph_format.space_before = DocPt(3)
    picture.paragraph_format.space_after = DocPt(0)
    picture.paragraph_format.keep_with_next = True
    image = picture.add_run().add_picture(str(CHARTS / "value_and_cost.png"), width=DocInches(6.9))
    for side in ("distT", "distB", "distL", "distR"):  # Without these, LibreOffice adds a margin
        image._inline.set(side, "0")
    add_picture_description(image._inline.docPr, fill(SLIDES["result"]["chart_description"], facts))
    small(text["chart_note"])
    for sentence in text["reasons"]:
        doc.add_paragraph(sentence, style="List Bullet")

    doc.add_heading(text["cost_heading"], 1)
    doc.add_paragraph(text["cost"])
    doc.add_paragraph(text["combinations"])
    exhibit_title(None, text["table_title"])
    add_input_table(doc, text, results)
    small(text["table_note"]).paragraph_format.space_before = DocPt(3)

    doc.add_heading(text["limits_heading"], 1)
    for sentence in text["limits"]:
        doc.add_paragraph(sentence, style="List Bullet")
    doc.add_heading(text["next_heading"], 1)
    for sentence in text["next"]:
        doc.add_paragraph(sentence, style="List Number")
    small(text["next_note"], after=0)

    info = doc.core_properties
    info.created = info.modified = datetime.now(timezone.utc)
    info.title, info.author, info.last_modified_by, info.comments = text["title"], "", "", ""
    doc.save(path)


def convert_to_pdf(path):
    soffice = shutil.which("soffice")
    if not soffice:
        print("LibreOffice was not found, so the memo PDF was not updated. Install LibreOffice and run this step again.")
        return
    # A temporary profile lets this work even when LibreOffice is already open
    with tempfile.TemporaryDirectory() as profile:
        subprocess.run([soffice, f"-env:UserInstallation={Path(profile).as_uri()}", "--headless", "--convert-to", "pdf",
                        "--outdir", str(path.parent), str(path)], check=True, capture_output=True, timeout=180)
    print(f"Saved {path.with_suffix('.pdf').relative_to(ROOT)}")


# ---------- Slides ----------

def write(shape, paragraphs, size=20, color=INK, bold=False, gap=10, anchor=MSO_ANCHOR.TOP):
    """Fill a text box with one paragraph per item."""
    frame = shape.text_frame
    frame.word_wrap, frame.vertical_anchor = True, anchor
    frame.margin_left = frame.margin_right = frame.margin_top = frame.margin_bottom = 0
    for i, sentence in enumerate(paragraphs):
        p = frame.paragraphs[0] if i == 0 else frame.add_paragraph()
        p.space_before = Pt(gap if i else 0)
        run = p.add_run()
        run.text = sentence
        run.font.name, run.font.size, run.font.bold = "Arial", Pt(size), bold
        run.font.color.rgb = RGBColor.from_string(color)
    return shape


def add_text(slide, box, paragraphs, **style):
    return write(slide.shapes.add_textbox(*map(Inches, box)), paragraphs, **style)


def add_block(slide, box, color):
    block = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, *map(Inches, box))
    block.fill.solid()
    block.fill.fore_color.rgb = RGBColor.from_string(color)
    block.line.fill.background()
    block._element.remove(block._element.find(slide_name("p:style")))  # The default style adds a shadow
    return block


def new_deck():
    """A 16:9 deck in Arial with one simple layout: a title and free space."""
    deck = Presentation()
    deck.slide_width, deck.slide_height = Inches(13.333), Inches(7.5)
    master = deck.slide_master
    theme = master.part.part_related_by(RELATIONSHIP_TYPE.THEME)
    theme._blob = theme.blob.replace(b'typeface="Calibri"', b'typeface="Arial"')
    layout = next(item for item in deck.slide_layouts if item.name == "Title Only")
    for other in list(deck.slide_layouts):
        if other is not layout and other.name != layout.name:
            deck.slide_layouts.remove(other)
    for page in (master, layout):
        for shape in list(page.placeholders):
            if shape.placeholder_format.type == 1:  # Title
                shape.left, shape.top, shape.width, shape.height = map(Inches, (0.7, 0.45, 11.9, 1.15))
            else:
                shape._element.getparent().remove(shape._element)
    return deck, layout


def add_slide(deck, layout, text, exhibit=None, title_color=INK, source_color=MUTED):
    slide = deck.slides.add_slide(layout)
    write(slide.shapes.title, [text["title"]], size=28, color=title_color, bold=True)
    title = slide.shapes.title.text_frame.paragraphs[0]
    title.alignment = PP_ALIGN.LEFT
    if exhibit:
        number = title.runs[0]
        words, number.text = number.text, f"{exhibit}. "
        number.font.color.rgb = RGBColor.from_string(MUTED)
        run = title.add_run()
        run.text = words
        run.font.name, run.font.size, run.font.bold = "Arial", Pt(28), True
        run.font.color.rgb = RGBColor.from_string(title_color)
    slide.notes_slide.notes_text_frame.text = text["notes"]
    if title_color == INK:
        add_block(slide, (0.7, 6.72, 11.9, 0.012), LINE)
    add_text(slide, (0.7, 6.82, 11.1, 0.42), [text["source"]], size=11, color=source_color)
    page = add_text(slide, (12.0, 6.82, 0.6, 0.3), [str(len(deck.slides))], size=11, color=source_color)
    page.text_frame.paragraphs[0].alignment = PP_ALIGN.RIGHT
    return slide


def add_chart(slide, name, description, left, top, width):
    picture = slide.shapes.add_picture(str(CHARTS / name), Inches(left), Inches(top), width=Inches(width))
    add_picture_description(picture._element.nvPicPr.cNvPr, description)


def add_slide_table(slide, rows, widths, top, height):
    frame = slide.shapes.add_table(len(rows), len(widths), Inches(0.7), Inches(top), Inches(sum(widths)),
                                   Inches(height * len(rows)))
    table = frame.table
    table.horz_banding = False
    for column, width in zip(table.columns, widths):
        column.width = Inches(width)
    for y, values in enumerate(rows):
        table.rows[y].height = Inches(height)
        for x, value in enumerate(values):
            cell = table.cell(y, x)
            cell.fill.solid()
            cell.fill.fore_color.rgb = RGBColor.from_string(DEEP if y == 0 else WHITE if y % 2 else SOFT)
            cell.margin_top = cell.margin_bottom = Inches(0.03)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            if x == 1:  # Figures line up on the right
                cell.text_frame.paragraphs[0].alignment = PP_ALIGN.RIGHT
                cell.margin_right = Inches(0.35)
            run = cell.text_frame.paragraphs[0].add_run()
            run.text = value
            run.font.name, run.font.size, run.font.bold = "Arial", Pt(18), y == 0
            run.font.color.rgb = RGBColor.from_string(WHITE if y == 0 else INK)


def add_key_figures(slide, figures, left, top, width, color=INK, label_color=MUTED, rule_color=LINE):
    """Figures in one row, separated by thin vertical rules."""
    step = width / len(figures)
    for i, (figure, label) in enumerate(figures):
        x = left + i * step
        if i:
            add_block(slide, (x, top, 0.012, 1.25), rule_color)
            x += 0.3
        add_text(slide, (x, top, step - 0.45, 0.6), [figure], size=32, color=color, bold=True)
        add_text(slide, (x, top + 0.65, step - 0.45, 0.65), [label], size=18, color=label_color)


def add_calculation(slide, text, results):
    """Two rows: the numbers that are multiplied, then a bar for the result. Both bars start at zero and share one scale."""
    rows = [(text["value_name"], text["value_blocks"], ["→", "→", "×"], text["value_result"], results["base"]["benefit"], INK),
            (text["cost_name"], text["cost_blocks"], ["× (", "+", ")"], text["cost_result"], results["base"]["cost"], NEUTRAL)]
    zero, scale = 8.9, 2.35 / max(row[4] for row in rows)
    for number, (name, blocks, signs, result, amount, color) in enumerate(rows):
        top = 2.05 + number * 1.85
        add_text(slide, (0.7, top, 1.0, 0.45), [name], size=20, bold=True)
        for i, (figure, label) in enumerate(blocks):
            left = 1.75 + i * 1.8
            add_text(slide, (left, top, 1.5, 0.45), [figure], size=18, bold=True)
            add_text(slide, (left, top + 0.42, 1.45, 0.8), [label], size=16, color=MUTED)
            if i < len(signs):
                add_text(slide, (left + 1.4, top, 0.4, 0.45), [signs[i]], size=18, color=MUTED)
        add_block(slide, (zero, top, amount * scale, 0.75), color)
        add_text(slide, (zero + amount * scale + 0.12, top, 1.3, 0.75), [result], size=24, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    add_block(slide, (zero - 0.01, 1.8, 0.02, 3.1), INK)
    add_text(slide, (zero - 0.3, 4.92, 0.6, 0.3), ["$0"], size=15, color=MUTED).text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    add_block(slide, (0.7, 3.55, 7.7, 0.012), LINE)


def add_icon(slide, kind, left, top):
    """A tick, a cross or a dash, so that color is never the only signal."""
    size = 0.3
    if kind == "yes":
        x, y = Inches(left), Inches(top)
        path = slide.shapes.build_freeform(x, y + Inches(0.16))
        path.add_line_segments([(x + Inches(0.11), y + Inches(0.27)), (x + Inches(0.31), y + Inches(0.03))], close=False)
        icon = path.convert_to_shape()
        icon._element.remove(icon._element.find(slide_name("p:style")))
        icon.fill.background()
        icon.line.color.rgb, icon.line.width = RGBColor.from_string(GREEN), Pt(4)
        return
    shape = MSO_SHAPE.MATH_MULTIPLY if kind == "no" else MSO_SHAPE.MATH_MINUS
    icon = slide.shapes.add_shape(shape, *map(Inches, (left - 0.05, top - 0.05, size + 0.1, size + 0.1)))
    icon._element.remove(icon._element.find(slide_name("p:style")))
    icon.fill.solid()
    icon.fill.fore_color.rgb = RGBColor.from_string(LOSS if kind == "no" else MUTED)


def add_study_grid(slide, columns, rows):
    label_width, width, top, height = 3.5, 2.8, 1.75, 0.98
    for i, column in enumerate(columns):
        add_text(slide, (0.7 + label_width + i * width, top, width - 0.15, 0.7), [column], size=18, bold=True,
                 anchor=MSO_ANCHOR.BOTTOM)
    for y, (label, cells) in enumerate(rows):
        row_top = top + 0.85 + y * height
        add_block(slide, (0.7, row_top, 11.9, 0.02), LINE)
        add_text(slide, (0.7, row_top, label_width - 0.2, height), [label], size=18, bold=True, anchor=MSO_ANCHOR.MIDDLE)
        for i, (kind, words) in enumerate(cells):
            left = 0.7 + label_width + i * width
            add_icon(slide, kind, left, row_top + height / 2 - 0.15)
            add_text(slide, (left + 0.48, row_top, width - 0.6, height), [words], size=18, anchor=MSO_ANCHOR.MIDDLE)


def add_timeline(slide, groups, milestones):
    start, decide, end = 2.3, 9.9, 12.6
    lanes = [(0, start, end, DEEP, WHITE), (1, start, decide, SOFT, INK), (2, decide, end, DEEP, WHITE)]
    for number, left, right, color, text_color in lanes:
        name, words = groups[number]
        top = 1.95 if number == 0 else 2.85
        if name:
            add_text(slide, (0.7, top, 1.5, 0.7), [name], size=20, bold=True, anchor=MSO_ANCHOR.MIDDLE)
        add_block(slide, (left, top, right - left, 0.7), color)
        add_text(slide, (left + 0.2, top, right - left - 0.3, 0.7), [words], size=18, color=text_color, anchor=MSO_ANCHOR.MIDDLE)
    add_block(slide, (start, 4.0, end - start, 0.04), INK)
    for i, (when, what) in enumerate(milestones):
        left = start + i * (decide - start) / 3
        dot = slide.shapes.add_shape(MSO_SHAPE.OVAL, *map(Inches, (left, 3.91, 0.22, 0.22)))
        dot._element.remove(dot._element.find(slide_name("p:style")))
        dot.fill.solid()
        dot.fill.fore_color.rgb = RGBColor.from_string(INK)
        add_text(slide, (left, 4.3, 2.4, 0.4), [when], size=18, bold=True)
        add_text(slide, (left, 4.68, 2.3, 1.0), [what], size=18)


def build_slides(results, facts, path):
    text = fill(SLIDES, facts)
    plan = iter(text.items())
    deck, layout = new_deck()

    def next_slide(expected, **colors):
        name, words = next(plan)
        assert name == expected, "The slides in document_text.py are out of order"
        return words, add_slide(deck, layout, words, EXHIBITS.get(name), **colors)

    t, slide = next_slide("title", title_color=WHITE, source_color=LINE)
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = RGBColor.from_string(DEEP)
    title = slide.shapes.title
    title.left, title.top, title.width, title.height = map(Inches, (0.7, 1.75, 11.6, 2.3))
    title.text_frame.paragraphs[0].runs[0].font.size = Pt(44)
    add_text(slide, (0.7, 0.9, 11.6, 0.6), [t["question"]], size=24, color=LINE)
    add_key_figures(slide, t["figures"], 0.7, 4.3, 11.9, color=WHITE, label_color=LINE, rule_color=MUTED)
    add_text(slide, (0.7, 6.1, 11.6, 0.4), [t["byline"]], size=18, color=LINE)

    t, slide = next_slide("problem")
    figure, label = t["cost"]
    add_text(slide, (0.7, 2.45, 4.7, 1.2), [figure], size=72, bold=True)
    add_text(slide, (0.7, 3.75, 4.5, 0.8), [label], size=20, color=MUTED)
    add_block(slide, (5.75, 2.1, 0.012, 3.1), LINE)
    for i, (finding, study) in enumerate(t["findings"]):
        add_text(slide, (6.2, 2.1 + i * 1.75, 6.4, 0.6), [finding], size=32, bold=True)
        add_text(slide, (6.2, 2.75 + i * 1.75, 6.4, 0.75), [study], size=18, color=MUTED)
    add_text(slide, (0.7, 5.75, 11.9, 0.6), t["points"], size=24, bold=True)

    t, slide = next_slide("method")
    add_calculation(slide, t, results)
    add_text(slide, (0.7, 5.75, 11.9, 0.6), t["points"], size=22, bold=True)

    t, slide = next_slide("result")
    add_chart(slide, "value_and_cost.png", t["chart_description"], 0.7, 1.65, 11.9)
    add_text(slide, (0.7, 5.95, 11.9, 0.7), t["points"], size=20)

    t, slide = next_slide("combinations")
    add_chart(slide, "combinations.png", t["chart_description"], 0.7, 1.55, 11.9)
    add_text(slide, (0.7, 5.95, 11.9, 0.7), t["points"], size=20)

    t, slide = next_slide("limits")
    add_study_grid(slide, t["columns"], t["rows"])

    t, slide = next_slide("pilot")
    add_timeline(slide, t["groups"], t["milestones"])
    add_text(slide, (0.7, 5.95, 11.9, 0.6), t["points"], size=20)

    t, slide = next_slide("backup_inputs")
    rows = [(INPUT_NAMES[name], value, source[0].upper() + source[1:]) for name, value, source in base_settings(results)]
    add_slide_table(slide, [t["table_header"], *rows], widths=[4.6, 2.0, 5.3], top=1.9, height=0.55)

    t, slide = next_slide("backup_changes")
    add_chart(slide, "what_matters.png", t["chart_description"], 0.7, 1.8, 11.9)

    t, slide = next_slide("backup_job_ads")
    add_chart(slide, "training_mentions.png", t["chart_description"], 0.7, 1.95, 7.2)
    for i, (figure, label) in enumerate(t["figures"]):
        add_text(slide, (8.7, 2.1 + i * 1.85, 3.9, 0.7), [figure], size=40, bold=True)
        add_text(slide, (8.7, 2.8 + i * 1.85, 3.9, 0.7), [label], size=18, color=MUTED)
    add_block(slide, (8.35, 2.0, 0.012, 3.7), LINE)

    info = deck.core_properties
    info.created = info.modified = datetime.now(timezone.utc)
    info.comments = info.keywords = ""
    info.title, info.author, info.last_modified_by = text["title"]["question"], "", ""
    deck.save(path)


def main():
    results = json.loads((OUTPUTS / "results.json").read_text())
    check_source_names(results)
    check_story(results)
    facts = collect_facts(results)
    memo, slides = OUTPUTS / "executive_memo.docx", OUTPUTS / "slides.pptx"
    build_memo(results, facts, memo)
    build_slides(results, facts, slides)
    print(f"Saved {memo.relative_to(ROOT)} and {slides.relative_to(ROOT)}")
    convert_to_pdf(memo)
    check_readme(facts)


if __name__ == "__main__":
    main()
