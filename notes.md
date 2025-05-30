---
tite: Notes
author: Vincent Marias
date: May 24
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
- `<!doctype html>` just tells browser to follow standards
- _Elements_ are enclosed in _tags_, can optionally have _attributes_ inside
  opening tag
- Void elements (no content or closing tag) do NOT need the closing `/`
	- But you might want them if the HTML needs to be valid XML

### Syntax

- Each subdirectory of a site can have its own `index.html`
- Keywords are case-insensitive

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

```cpp
#include <print>

int main(int argc, char** argv) {
	std::print("Hello, world!\n");
}
```
