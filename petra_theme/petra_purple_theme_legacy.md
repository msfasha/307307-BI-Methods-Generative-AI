# Petra purple teaching theme (legacy)

Preserved on **1 December 2026**, before moving teaching material to the Petra burgundy theme (`#7a1f3d`, approved 23 November 2026).

This is the look used in the Databricks lecture deck and lab notebook (`databricks_medallion_lecture.pptx` and `databricks_medallion_pipeline_lab.ipynb`). It comes from the `university-teaching-material` skill, plus the extra colors and layout patterns added while building those two files. It is a teaching-material style inspired by the University of Petra context, not an official identity manual.

## Context

- **Institution:** University of Petra
- **Courses:** Intro to Artificial Intelligence, Intro to Big Data, Intro to Generative AI, Intro to Statistical Analysis
- **Student level:** introductory, no prior knowledge assumed
- **Output types:** PowerPoint slides (`.pptx` via pptxgenjs), Markdown lecture notes, Jupyter notebooks (`.ipynb`), R Markdown (`.Rmd`)

## Palette

### Core brand colors (from the skill)

| Role | Hex | Usage |
|---|---|---|
| Brand purple | `#A83296` (RGB 168, 50, 168) | Headings, bars, title and section backgrounds, primary accent |
| Light purple accent | `#D070D0` | Highlights, outlines, secondary fills |
| Background white | `#FFFFFF` | Content slides |
| Background light gray-lilac | `#F8F4F8` | Cards, alternate background |
| Body text | `#1A1A1A` | Dark text on white |
| Heading text | `#A83296` | Headings on white (bar text is white) |
| Subtitle on purple | `#F0D0F0` | Subtitles on purple panels in notebooks |

### Colors added while building the Databricks deck

| Role | Hex | Usage |
|---|---|---|
| Deep violet | `#5B2A86` | Secondary emphasis, strips, captions, one chart bar |
| Bronze | `#B87333` | Bronze layer |
| Silver | `#8D99A6` | Silver layer |
| Gold | `#D4A017` | Gold layer |
| Muted caption gray | `#6B5A6B` | Footer text, captions |
| Code box background | `#2B1B2B` | Dark code panels |
| Code text | `#F0D0F0` | Text inside code panels |
| Table border | `#D9C4D9` | Light purple-gray table lines |

### PowerPoint theme definition used (applied with `applyTheme`)

```js
const THEME = {
  name: "University of Petra",
  headFontFace: "Calibri",
  bodyFontFace: "Calibri",
  colors: {
    dk1: "1A1A1A", lt1: "FFFFFF", dk2: "5B2A86", lt2: "F8F4F8",
    accent1: "A83296", accent2: "D070D0", accent3: "5B2A86",
    accent4: "B87333", accent5: "8D99A6", accent6: "D4A017",
    hlink: "A83296", folHlink: "5B2A86",
  },
};
```

Fonts: Calibri or Arial (safe across platforms). Code: Courier New.

## Slides (.pptx)

### Layouts

| Layout | Treatment |
|---|---|
| Title slide | Full-bleed `#A83296` background, white title text, **not bold**, subtitle in light lilac, "[Lecture date]" placeholder, course name and University of Petra |
| Section divider | Full-bleed `#A83296` background, white title (40 pt), lilac subtitle |
| Content slide | White background, solid purple bar across the top (0.8 in high) with a white title (26 pt, not bold) |
| Closing slide | Same as section divider |
| Footer (content slides) | "University of Petra  |  Intro to Big Data" at bottom left, 10 pt muted gray, slide number at bottom right |

Slide size: 16:9 (10 x 5.625 in).

### Required structure of every deck

1. Title slide: topic, course name, University of Petra, date placeholder
2. Learning objectives: 3 to 5 plain-language bullets
3. Content slides: one idea per slide, at most 5 bullets, visuals preferred
4. Key takeaways
5. Q&A / discussion

### Content patterns used

- **Cards:** rounded rectangle, `#F8F4F8` fill, `#D070D0` outline (0.75 pt), purple bold heading (16 pt), dark body text (14 pt)
- **Icon circles:** solid `#A83296` circle with a white icon inside (react-icons, rendered to PNG)
- **Numbered steps:** `#A83296` circle with a white number, 16 to 20 pt text beside it
- **Strips and call-outs:** solid `#5B2A86` rounded bar with white text (16 pt)
- **Stat call-outs:** 40 pt bold number, 14 pt label beneath
- **Code panels:** `#2B1B2B` rectangle, Courier New 12 pt, text `#F0D0F0`
- **Screenshots:** thin `#D070D0` frame, caption beneath in 10 pt gray
- **Tables:** header row filled with the layer or brand color and white bold text, `#F8F4F8` cells, `#D9C4D9` borders
- **Medallion layers:** Bronze `#B87333` (white text), Silver `#8D99A6` (dark text), Gold `#D4A017` (dark text)
- **Charts:** bars in `#A83296`, `#D070D0`, `#5B2A86`, with value labels and no gridlines
- **Type sizes:** titles 26 pt, body 14 to 16 pt, captions 10 pt, section titles 40 pt

### Speaker notes (every content slide)

Three parts, always in this order:

```
EXPLAIN: plain explanation of the concept, as if speaking to beginners
ANALOGY: a real-world analogy or example
ASK THE CLASS: a question to pose to the class
```

## Jupyter notebooks (.ipynb)

### Structure

1. Markdown: title header, course, instructions
2. Markdown: objectives and background
3. Code: imports and setup
4. Alternating Markdown (explain the step) and Code (exercise)
5. Markdown: summary and further reading

### Header blocks

Title header (first cell):

```html
<div style="background-color:#A83296; padding:15px; border-radius:8px">
<h1 style="color:white; margin:0">Lab: [Topic]</h1>
<p style="color:#F0D0F0; margin:4px 0 0 0">Intro to [Course] - University of Petra</p>
</div>
```

Section header (Objectives, Background, every Step, every Exercise, Summary):

```html
<div style="background-color:#A83296; padding:10px; border-radius:6px; margin-top:10px">
<h2 style="color:white; margin:0">[Section Name]</h2>
</div>
```

### Rules

- Every code cell that produces output has a comment explaining what it does.
- Student exercises use `# YOUR CODE HERE`, with a complete solution in a commented block below.
- Charts use `color="#A83296"` in matplotlib or seaborn.
- No emojis anywhere.

## R notebooks (.Rmd)

Same header divs as above, placed in Markdown between chunks. Chunks are short, one concept each. Charts use `fill="#A83296"` or `scale_color_manual(values=c("#A83296"))`. Every statistical output is followed by a Markdown interpretation. No emojis.

## Lecture notes (.md)

```markdown
# [Topic] - Lecture Notes
**Course**: [Course Name] | **University of Petra**

## Learning Objectives
## 1. Introduction
## 2. Core Concepts
## 3. Real-World Examples (at least 2)
## 4. Common Misconceptions (2 to 3)
## 5. Summary
## Review Questions
```

## Tone and language (all output types)

- No emojis in slides, notes, notebooks or R files
- Plain language first: define every technical term on first use
- Pair every new concept with a real-world analogy
- Encouraging phrasing: "Let's explore...", "Don't worry if...", "By the end of this..."
- Culturally neutral, globally relatable examples (social media, weather, health, shopping, bakeries)
- Never assume prerequisites ("as you know", "obviously")

## Visual signature in one paragraph

Magenta-purple bars and panels, white text on them, light lilac cards with a pink-purple outline, rounded corners, solid purple icon circles, a dark plum code panel, and bronze, silver and gold used to color-code the three medallion layers.

## How this differs from the Petra burgundy theme

| Aspect | Purple (this file) | Burgundy (approved 23 November 2026) |
|---|---|---|
| Brand color | `#A83296` | `#7a1f3d` |
| Headings | Filled bars and panels | Burgundy text on white with a thin gray rule |
| Title slides | Full-bleed colored panel | No panel, text on white |
| Cards, diagrams, tables | Purple-tinted fills and headers | Neutral grays only |
| Chart colors | Purple family | Charcoal, light gray, muted blue and orange |
| Layer colors | Bronze, silver, gold | Not used (neutral, labeled) |

## Files built with this theme

- `databricks_medallion_lecture.pptx`: 31 slides, speaker notes on every slide
- `databricks_medallion_pipeline_lab.ipynb`: 51 cells, 4 exercises, 6 automated checks
- Build scripts: `build_deck.js` and `build_notebook.py` (kept in the working folder of the session that produced them)
