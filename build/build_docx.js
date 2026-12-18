/**
 * APA-style project document builder.
 * Source files use a small markup:
 *   # Heading 1
 *   ## Heading 2
 *   ### Heading 3
 *   blank-line paragraphs
 *   | table | rows |
 *   FIGURE file.png | caption
 *   TABLECAP Table N | title
 *   CENTER text
 *   PAGEBREAK
 *   REF reference paragraph (hanging indent)
 */

const fs = require("fs");
const path = require("path");
const {
  Document, Packer, Paragraph, TextRun, Header, Footer, ImageRun,
  AlignmentType, HeadingLevel, PageNumber, PageBreak, BorderStyle, Table, TableRow,
  TableCell, WidthType, VerticalAlign, Tab, TabStopType, ShadingType,
} = require("docx");

const ROOT = path.resolve(__dirname, "..");
const FIG = path.join(ROOT, "figures");
const PAGE_W = 9360;

const thin = { style: BorderStyle.SINGLE, size: 6, color: "000000" };
const none = { style: BorderStyle.NONE, size: 0, color: "FFFFFF" };

function pngSize(buf) {
  return { w: buf.readUInt32BE(16), h: buf.readUInt32BE(20) };
}

function runsFrom(text, opts = {}) {
  // Supports *italic* markers.
  const parts = String(text).split(/(\*[^*]+\*)/g).filter(Boolean);
  return parts.map((part) => {
    const italic = part.startsWith("*") && part.endsWith("*") && part.length > 2;
    const value = italic ? part.slice(1, -1) : part;
    return new TextRun({
      text: value,
      font: "Times New Roman",
      size: opts.size || 24,
      bold: !!opts.bold,
      italics: italic || !!opts.italics,
      color: "000000",
    });
  });
}

function bodyPara(text, extra = {}) {
  return new Paragraph({
    spacing: { line: 480, lineRule: "auto", before: 0, after: 0 },
    indent: extra.indent === false ? undefined : { firstLine: 720 },
    alignment: extra.align || AlignmentType.JUSTIFIED,
    children: runsFrom(text, extra),
  });
}

function heading(text, level) {
  const map = {
    1: { heading: HeadingLevel.HEADING_1, align: AlignmentType.CENTER, before: 360 },
    2: { heading: HeadingLevel.HEADING_2, align: AlignmentType.LEFT, before: 280 },
    3: { heading: HeadingLevel.HEADING_3, align: AlignmentType.LEFT, before: 200 },
  };
  const spec = map[level];
  return new Paragraph({
    heading: spec.heading,
    alignment: spec.align,
    spacing: { line: 480, lineRule: "auto", before: spec.before, after: 120 },
    children: [new TextRun({ text, font: "Times New Roman", size: 24, bold: true, color: "000000" })],
  });
}

function captionPara(text, italics) {
  return new Paragraph({
    spacing: { line: 360, lineRule: "auto", before: 160, after: 80 },
    alignment: AlignmentType.LEFT,
    children: runsFrom(text, { italics, size: 24 }),
  });
}

function makeTable(rows) {
  const cols = rows[0].length;
  const colW = Math.floor(PAGE_W / cols);
  const widths = Array(cols).fill(colW);
  widths[cols - 1] = PAGE_W - colW * (cols - 1);
  return new Table({
    width: { size: PAGE_W, type: WidthType.DXA },
    columnWidths: widths,
    rows: rows.map((row, rIdx) => new TableRow({
      tableHeader: rIdx === 0,
      cantSplit: true,
      children: row.map((cell, cIdx) => new TableCell({
        width: { size: widths[cIdx], type: WidthType.DXA },
        verticalAlign: VerticalAlign.CENTER,
        margins: { top: 40, bottom: 40, left: 60, right: 60 },
        borders: {
          top: rIdx === 0 ? thin : none,
          bottom: rIdx === 0 || rIdx === rows.length - 1 ? thin : none,
          left: none,
          right: none,
        },
        children: [new Paragraph({
          spacing: { line: 240, lineRule: "auto", before: 20, after: 20 },
          alignment: cIdx === 0 ? AlignmentType.LEFT : AlignmentType.RIGHT,
          children: runsFrom(cell, { bold: rIdx === 0, size: 20 }),
        })],
      })),
    })),
  });
}

function figureBlock(file, caption) {
  const buf = fs.readFileSync(path.join(FIG, file));
  const { w, h } = pngSize(buf);
  const width = 560;
  const height = Math.round(width * (h / w));
  return [
    new Paragraph({
      alignment: AlignmentType.CENTER,
      spacing: { before: 200, after: 80 },
      children: [new ImageRun({ type: "png", data: buf, transformation: { width, height } })],
    }),
    new Paragraph({
      spacing: { line: 360, lineRule: "auto", before: 40, after: 160 },
      alignment: AlignmentType.LEFT,
      children: runsFrom(caption, { size: 22 }),
    }),
  ];
}

function parse(markdown) {
  const lines = markdown.replace(/\r\n/g, "\n").split("\n");
  const children = [];
  let i = 0;
  let para = [];
  const flush = () => {
    const text = para.join(" ").trim();
    para = [];
    if (text) children.push(bodyPara(text));
  };
  while (i < lines.length) {
    const line = lines[i];
    const trimmed = line.trim();
    if (trimmed === "") {
      flush();
      i += 1;
      continue;
    }
    if (trimmed === "PAGEBREAK") {
      flush();
      children.push(new Paragraph({ children: [new PageBreak()] }));
      i += 1;
      continue;
    }
    if (trimmed.startsWith("# ")) {
      flush();
      children.push(heading(trimmed.slice(2), 1));
      i += 1;
      continue;
    }
    if (trimmed.startsWith("## ")) {
      flush();
      children.push(heading(trimmed.slice(3), 2));
      i += 1;
      continue;
    }
    if (trimmed.startsWith("### ")) {
      flush();
      children.push(heading(trimmed.slice(4), 3));
      i += 1;
      continue;
    }
    if (trimmed === "CENTER") {
      flush();
      children.push(new Paragraph({
        spacing: { line: 480, lineRule: "auto", before: 0, after: 0 },
        children: [new TextRun({ text: "", font: "Times New Roman", size: 24 })],
      }));
      i += 1;
      continue;
    }
    if (trimmed.startsWith("CENTER ")) {
      flush();
      children.push(new Paragraph({
        alignment: AlignmentType.CENTER,
        spacing: { line: 480, lineRule: "auto", before: 0, after: 0 },
        children: runsFrom(trimmed.slice(7)),
      }));
      i += 1;
      continue;
    }
    if (trimmed.startsWith("NOINDENT ")) {
      flush();
      children.push(bodyPara(trimmed.slice(9), { indent: false }));
      i += 1;
      continue;
    }
    if (trimmed.startsWith("REF ")) {
      flush();
      children.push(new Paragraph({
        spacing: { line: 480, lineRule: "auto", before: 0, after: 0 },
        indent: { left: 720, hanging: 720 },
        alignment: AlignmentType.LEFT,
        children: runsFrom(trimmed.slice(4)),
      }));
      i += 1;
      continue;
    }
    if (trimmed.startsWith("TABLECAP ")) {
      flush();
      const rest = trimmed.slice(9);
      const [num, title] = rest.split("|").map((s) => s.trim());
      children.push(captionPara(num, false));
      children.push(captionPara(title, true));
      i += 1;
      continue;
    }
    if (trimmed.startsWith("FIGURE ")) {
      flush();
      const rest = trimmed.slice(7);
      const bar = rest.indexOf("|");
      const file = rest.slice(0, bar).trim();
      const cap = rest.slice(bar + 1).trim();
      children.push(...figureBlock(file, cap));
      i += 1;
      continue;
    }
    if (trimmed.startsWith("|")) {
      flush();
      const rows = [];
      while (i < lines.length && lines[i].trim().startsWith("|")) {
        const cells = lines[i].trim().replace(/^\|/, "").replace(/\|$/, "").split("|").map((c) => c.trim());
        if (!cells.every((c) => /^-+$/.test(c))) rows.push(cells);
        i += 1;
      }
      children.push(makeTable(rows));
      children.push(new Paragraph({ spacing: { before: 80, after: 80 }, children: [] }));
      continue;
    }
    para.push(trimmed);
    i += 1;
  }
  flush();
  return children;
}

function headerPara(left) {
  return new Paragraph({
    tabStops: [{ type: TabStopType.RIGHT, position: PAGE_W }],
    border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: "1F4E79", space: 1 } },
    spacing: { after: 80 },
    children: [
      new TextRun({ text: left, font: "Times New Roman", size: 20, italics: true }),
      new TextRun({ children: [new Tab(), PageNumber.CURRENT], font: "Times New Roman", size: 20 }),
    ],
  });
}

async function build(src, dest, running) {
  const md = fs.readFileSync(src, "utf8");
  const doc = new Document({
    styles: {
      default: {
        document: { run: { font: "Times New Roman", size: 24 } },
      },
      paragraphStyles: [
        { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true,
          run: { font: "Times New Roman", size: 24, bold: true, color: "000000" },
          paragraph: { spacing: { before: 360, after: 120 }, alignment: AlignmentType.CENTER } },
        { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true,
          run: { font: "Times New Roman", size: 24, bold: true, color: "000000" },
          paragraph: { spacing: { before: 280, after: 120 } } },
        { id: "Heading3", name: "Heading 3", basedOn: "Normal", next: "Normal", quickFormat: true,
          run: { font: "Times New Roman", size: 24, bold: true, color: "000000" },
          paragraph: { spacing: { before: 200, after: 80 } } },
      ],
    },
    sections: [{
      properties: {
        titlePage: true,
        page: {
          size: { width: 12240, height: 15840 },
          margin: { top: 1440, right: 1440, bottom: 1440, left: 1440, header: 720, footer: 720 },
        },
      },
      headers: {
        first: new Header({ children: [headerPara("Running head: " + running)] }),
        default: new Header({ children: [headerPara(running)] }),
      },
      footers: {
        default: new Footer({ children: [new Paragraph({ children: [] })] }),
        first: new Footer({ children: [new Paragraph({ children: [] })] }),
      },
      children: parse(md),
    }],
  });
  const buf = await Packer.toBuffer(doc);
  fs.writeFileSync(dest, buf);
  console.log("wrote", dest, buf.length);
}

const jobs = process.argv.slice(2);
(async () => {
  if (jobs.length < 3 || jobs.length % 3 !== 0) {
    console.error("usage: node build_docx.js src dest RUNNING [src dest RUNNING...]");
    process.exit(1);
  }
  for (let i = 0; i < jobs.length; i += 3) {
    await build(jobs[i], jobs[i + 1], jobs[i + 2]);
  }
})();
