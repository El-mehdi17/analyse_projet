const fs = require("fs-extra");
const MarkdownIt = require("markdown-it");
const {
    Document,
    Packer,
    Paragraph,
    TextRun
} = require("docx");

const md = new MarkdownIt();

// Lire le fichier markdown
const markdownText = fs.readFileSync("rapport_de_stage_BCN.md", "utf8");

// Convertir markdown -> HTML tokens
const tokens = md.parse(markdownText, {});

// Tableau des paragraphes DOCX
const children = [];

tokens.forEach(token => {

    // Titres
    if (token.type === "heading_open") {
        const level = token.tag.replace("h", "");

        const content =
            tokens[tokens.indexOf(token) + 1].content;

        children.push(
            new Paragraph({
                heading: `Heading${level}`,
                children: [
                    new TextRun({
                        text: content,
                        bold: true
                    })
                ]
            })
        );
    }

    // Paragraphes
    if (token.type === "inline" &&
        token.children &&
        token.level === 1) {

        children.push(
            new Paragraph({
                children: [
                    new TextRun(token.content)
                ]
            })
        );
    }
});

// Créer document DOCX
const doc = new Document({
    sections: [
        {
            children
        }
    ]
});

// Générer fichier
Packer.toBuffer(doc).then(buffer => {
    fs.writeFileSync("output.docx", buffer);
    console.log("✅ DOCX créé : output.docx");
});