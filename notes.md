---
author: Vincent Marias
date: 06/05/2025
---

# Basic-bitch web development

[MDN](https://developer.mozilla.org/en-US/docs/Learn_web_development)

[Accessibility recommendations](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Accessibility/Multimedia)

[The DOM](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model)

[DOM API](https://developer.mozilla.org/en-US/docs/Web/API/HTML_DOM_API)

[Web Storage API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Storage_API)

[Inspiration from Elias Daler](https://edw.is/about-this-website/)

## HTML

- Structures page content as a tree called the Document Object Model (DOM)
- `<!doctype html>` just tells browser to follow standards (or it used to - now
  it doesn't really do anything, just required for historical reasons)
- _Elements_ are enclosed in _tags_, can optionally have _attributes_ inside
  opening tag
- __Void elements__ (no content or closing tag) do NOT need the closing `/`
	- But you might want them if the HTML needs to be valid XML
    - Used to insert/embed something on the page

### [Syntax](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/Basic_HTML_syntax)

- Each subdirectory of a site can have its own `index.html`
- Keywords are case-insensitive, but best practice is all lowercase

- Attributes are given in a space-separated list of `attribute="value"` pairs
    - Some are required (e.g., `src` in `<img>`)
- Boolean attributes ignore _any_ provided value and act as simple toggles
    - To comply with the spec, use `attribute`, `attribute=""` or
      `attribute="attribute"`
- Always wrap attribute values in quotes
    - Can use single or double, or nest to escape the other (just like Python)

Basic HTML page layout:
```html
<!doctype html>
<html lang="en-US">
  <head>
    <meta charset="utf-8" />
    <title>My test page</title>
  </head>
  <body>
    <p>This is my page</p>
  </body>
</html>
```

- Everything but the doctype is contained in the `<html>` element, or "root
  element."
- The `<head>` element contains everything that isn't content for the page
- The `<body>` element contains _all_ content to display on the page

- All whitespace sequences are reduced to a single space when rendering a page
    - But if you use JS to access `innerHTML` of an element, whitespace is
      __preserved__

You __only__ need to escape these symbols:

| Literal character | Character reference |
| :---------------: | :-----------------: |
| <                 | `&lt;`              |
| >                 | `&gt;`              |
| "                 | `&quot;`            |
| '                 | `&apos;`            |
| &                 | `&amp;`             |

- Write __comments__ as `<!-- Hello, world! -->`

### [Metadata](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/Webpage_metadata)

`<title>`: Defines the title for the overall document.

- Used by the browser for naming tabs and bookmarks, and by search engines in
  search results.

`<meta charset="utf-8" />`: Character set. Just use UTF-8.

Some meta elements are even more abstract:
`<meta name="description" content="This page is awesome!" />`: This description
is used by search engines, for displaying results and extracting keywords.

- There is also a `keywords` meta element, which is __ignored__ by search
  engines since it's so easy to spam.

`<link rel="icon" href="favicon.ico" type="image/x-icon" />`: Add an icon to
the page that the browser can use.

`<link rel="stylesheet" href="my-css-file.css" />`: Add a stylesheet for
styling the page.

`<script src="my-js-file.js" defer></script>`: Add a script that can modify the
DOM of the page.

- Use `defer` boolean attribute in the `<script>` element to guarantee the HTML
  is all loaded _before_ the script is run. This will prevent errors if the
script tries to access parts of the DOM that aren't loaded yet.

## CSS

- Link HTML to CSS via `<link href="style.css" rel="stylesheet">` where `rel`
  gives the _relationship_ of an externally linked resource to the document
- Use _selectors_, which select an element type, class, or ID to style using a
  list of _declarations_, each setting the _value_ for a _property_
- A collection of declarations is a _ruleset_ (or _rule_), and can be applied
  to one or more selectors
- Properties can have multiple values with different meanings
	- `margin`, `padding`: Values set in order top, right, bottom, left
	- If only two values given for these, first sets top and bottom, second
	  left and right
	- Special value `auto` divides available space evenly between
	  top/bottom or left/right
- Some elements, like `<body>`, are _block elements_, meaning they accept box
  properties (e.g., margin, padding).
- Some elements, like `<img>`, are _inline elements_, which do not.

## JavaScript

- Access CSS selectors through the DOM API (i.e.,
  `document.querySelector("img")`)
- Selector objects have methods like `getAttribute` and `setAttribute` for
  simple DOM manipulation
- Use `addEventListener` to add callbacks to elements for specific types of
  events (click, keydown, etc.)
- There are actually a number of ways to store data at the client, even with a
  static site: cache, cookies, Indexed DB (full database), local storage
(persists between browser sessions), and session storage (doesn't)
	- sessionStorage and localStorage are synchronous, will always block
	- IndexedDB can be used asynchronously
- These are all the same thing:
	- Frontend/Static/Client-side: An HTML file residing on a server is
	  downloaded and rendered by the client. Other resources like images
and scripts will be downloaded as necessary, but these are similarly static
_from the server's perspective_. By running JavaScript on the client, we can
have all sorts of interactivity, nondeterminism, and even (client-side)
storage.
	- Backend/Dynamic/Server-side: There is code running on the server that
	  can modify content _before_ it's sent to the  client. This includes
accessing persistant storage on the server and continued communication between
the server-side application and the client. That's it.

## Rendering a webpage

- HTML is parsed into in-memory DOM tree.
- Further <abbr title="HyperText Transfer Protocol">HTTP</abbr> requests for
  external resources will be triggered by parsing elements like `<link>`,
  `<script>`, or `<img>`.
- CSS rules are parsed and styles are attached to tree nodes as needed,
  creating the _render tree_
- JavaScript scripts can also modify the nodes of the render tree
- The render tree is used to perform graphics rendering ("painting")
