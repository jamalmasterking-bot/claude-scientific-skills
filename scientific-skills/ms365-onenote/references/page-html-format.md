# OneNote Page HTML Format Guide

## Supported HTML Elements

OneNote pages use a subset of HTML. The following elements are supported:

### Structure

- `<html>`, `<head>`, `<body>` — Page structure
- `<title>` — Page title (in `<head>`)
- `<div>` — Content sections
- `<p>` — Paragraphs
- `<br>` — Line breaks

### Headings

- `<h1>` through `<h6>` — Heading levels

### Text Formatting

- `<b>`, `<strong>` — Bold
- `<i>`, `<em>` — Italic
- `<u>` — Underline
- `<strike>` — Strikethrough
- `<sup>`, `<sub>` — Superscript, subscript
- `<span style="...">` — Inline styles

### Lists

- `<ul>`, `<ol>` — Unordered and ordered lists
- `<li>` — List items

### Tables

```html
<table>
    <tr>
        <th>Header 1</th>
        <th>Header 2</th>
    </tr>
    <tr>
        <td>Cell 1</td>
        <td>Cell 2</td>
    </tr>
</table>
```

### Images

```html
<!-- From URL -->
<img src="https://example.com/image.png" alt="Description" />

<!-- Base64 embedded -->
<img src="data:image/png;base64,iVBOR..." alt="Embedded image" />
```

### Links

```html
<a href="https://example.com">Link text</a>
```

## Page with Multiple Sections Example

```html
<!DOCTYPE html>
<html>
<head>
    <title>Research Notes</title>
    <meta name="created" content="2026-03-15T10:00:00Z" />
</head>
<body>
    <h1>Research Notes</h1>
    <p>Date: March 15, 2026</p>

    <h2>Key Findings</h2>
    <ul>
        <li><b>Finding 1</b>: Description here</li>
        <li><b>Finding 2</b>: Description here</li>
    </ul>

    <h2>Data Summary</h2>
    <table>
        <tr><th>Metric</th><th>Value</th><th>Change</th></tr>
        <tr><td>Accuracy</td><td>94.5%</td><td>+2.3%</td></tr>
        <tr><td>Recall</td><td>91.2%</td><td>+1.8%</td></tr>
    </table>

    <h2>Next Steps</h2>
    <ol>
        <li>Run additional experiments</li>
        <li>Update documentation</li>
        <li>Prepare presentation</li>
    </ol>
</body>
</html>
```

## Limitations

- No CSS stylesheets (only inline styles)
- No JavaScript
- No `<iframe>` elements
- No custom fonts
- Image size limited to ~50 MB per page total
- Nested tables not supported
