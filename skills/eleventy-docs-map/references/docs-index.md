# Eleventy docs topic index

Snapshot of `src/docs/` in https://github.com/11ty/docs.
URL for a slug: `https://www.11ty.dev/docs/<slug>/`; source: `https://raw.githubusercontent.com/11ty/docs/main/src/docs/<slug>.md` (or `.webc`).

Each entry is `slug (source extension) — page title[: short excerpt from the page metadata]`.

## Top-level topics

- accessibility (md) — Accessibility Statement
- advanced (md) — Advanced
- advanced-order (md) — Order of Operations: How Eleventy works internally.
- api-services (md) — Runtime APIs
- assets (webc) — Add CSS, JS, Fonts: Add assets to your Eleventy project.
- cjs-esm (md) — CommonJS, ESM, TypeScript: Different flavors of JavaScript
- cms (md) — Using a CMS
- code-of-conduct (md) — Code of Conduct
- collections (md) — Collections (Using Tags): Group, reuse, and sort content in interesting ways.
- collections-api (md) — Collections API: Advanced control over collections.
- community (md) — How can I contribute?
- config (md) — Add a Configuration File
- config-preprocessors (md) — Preprocess Content: Use preprocessors to intercept and modify content (in-memory) before Eleventy builds.
- config-shapes (md) — Configuration Shapes
- copy (md) — Copy Files to Output
- create-plugin (md) — Create or use Plugins: Plugins are just configuration. Learn how to create a plugin of your own to reuse functionality or to organize your configuration file.
- credits (md) — Credits
- custom-tags (md) — Custom Tags
- data (md) — Using Data in Templates
- data-cascade (md) — Data Cascade
- data-computed (md) — Computed Data
- data-configuration (md) — Configure Templates with Data
- data-custom (md) — Custom Data File Formats
- data-deep-merge (md) — Data Deep Merge
- data-eleventy-supplied (md) — Eleventy Supplied Data
- data-frontmatter (md) — Front Matter Data
- data-frontmatter-customize (md) — Custom Front Matter
- data-global (md) — Global Data Files
- data-global-custom (md) — Config Global Data
- data-js (md) — JavaScript Data Files
- data-preprocessing (md) — Data Preprocessing
- data-template-dir (md) — Template & Directory Data Files
- data-validate (md) — Validate Data
- dates (md) — Content Dates: Assigning dates to content, using dates in front matter.
- debug-performance (md) — Analyzing Build Performance: How to analyze your Eleventy build to find bottlenecks.
- debugging (md) — Debug Mode
- deployment (md) — Deployment & Hosting
- dev-server (md) — Eleventy Dev Server
- environment-vars (md) — Environment Variables
- events (md) — Configuration Events
- filters (md) — Filters
- global-installation (md) — Install Eleventy Globally
- glossary (md) — Glossary
- i18n (md) — Internationalization (i18n): How to best deliver localized multi-language content.
- ignores (md) — Ignore Files
- images (webc) — Add Images: Add images to your Eleventy project.
- index (webc) — Get Started
- javascript-runtime (webc) — Installing JavaScript
- languages (md) — Template Languages
- layout-chaining (md) — Layout Chaining: Wrap layouts in other layouts.
- layouts (md) — Layouts: Wrap content in other content.
- leaderboards-add (md) — Add your site to the [Eleventy Leaderboards](/speedlify/)
- local-installation (md)
- migrate (md) — Importing Content
- pages-from-data (md) — Create Pages From Data: Iterate over a data set and create multiple output files.
- pagination (md) — Pagination: Iterate over a data set and create multiple files from a single template.
- permalinks (md) — Permalinks: Remap a template to a new output location (or prevent writing a file)
- pitfalls (md) — Common Pitfalls: Some common problems that people run into.
- plugins (md) — Plugins
- programmatic (md) — Programmatic API
- projects (md) — Guide
- quicktips (md) — Quick Tips: A selection of common use cases.
- samples (md) — Source Code Samples
- server-browsersync (md) — Browsersync
- server-vite (md) — Vite
- services (md) — Services
- shortcodes (md) — Shortcodes
- sidebar-11tybundle (md) — 11ty Bundle: All of the 11ty resources, curated by Bob Monsour!
- sidebar-conference (md) — 11ty Conference
- sidebar-docs (md) — Eleventy Documentation
- sidebar-ecosystem (md) — Ecosystem
- sidebar-get-started (md) — Get Started
- sidebar-learn (md) — Learn
- sidebar-meetup (md) — Eleventy Meetup
- sidebar-template-features (md) — Template Features
- single-page-applications (webc) — Single Page Applications (SPA) with Eleventy
- sites (md) — Built With Eleventy
- starter (md) — Starter Projects
- supporters (md) — Thank You Eleventy Contributors!
- template-overrides (md) — Overriding Languages
- terminal-window (md) — Opening a Terminal
- testimonials (md) — Testmonials
- transforms (md) — Postprocess Content: Use Transforms to post-process content after Eleventy builds.
- try (webc) — Playground: Edit a three-file Eleventy project and watch it build, without installing anything.
- tutorials (webc) — Tutorials
- usage (md) — Command Line Usage
- usage-incremental (md) — Incremental
- versions (md) — Release History
- virtual-templates (md) — Virtual Templates: Create a template or layout that only lives in your configuration file.
- watch-serve (md) — Watch Files and Dev Servers
- why (webc) — Why should you use Eleventy?: The case for Eleventy, from build speed to what it refuses to do.

## Nested topics

### filters

- filters/collection-items (md) — get*CollectionItem: Get next or previous collection items for easy linking.
- filters/inputpath-to-url (md) — inputPathToUrl: Map a template’s input path to its output URL.
- filters/log (md) — log: console.log inside templates.
- filters/render-transforms (md) — renderTransforms: Render project transforms on an arbitrary block of content.
- filters/slug (md) — slug: Similar to but deprecated in favor of slugify
- filters/slugify (md) — slugify: "My string" to "my-string" for permalinks.
- filters/url (md) — url: Normalize absolute paths in your content, allows easily changing deploy subdirectories for your project.

### languages

- languages/custom (md) — Custom: Use your own template language
- languages/ejs (md) — EJS: Embedded JavaScript
- languages/haml (md) — HAML: Shorthand syntax for HTML
- languages/handlebars (md) — Handlebars: A logicless templating engine similar to Mustache
- languages/html (md) — HTML: Pre-processed by default as Liquid templates
- languages/javascript (md) — JavaScript: Run JavaScript to generate content
- languages/jstl (md) — JavaScript Template Literals
- languages/jsx (md) — JSX
- languages/liquid (md) — Liquid: Simple language also used by Jekyll and Shopify
- languages/markdown (md) — Markdown: Most common language for authoring content
- languages/mdx (md) — MDX
- languages/mustache (md) — Mustache: Fast, minimal template language
- languages/nunjucks (md) — Nunjucks: Popular language for generating HTML and more
- languages/pug (md) — Pug: Shorthand syntax for HTML
- languages/sass (md) — Sass: CSS extension language
- languages/typescript (md) — TypeScript
- languages/webc (md) — WebC: Web components with server rendering

### migrate

- migrate/wordpress (md) — Migrating from WordPress

### pagination

- pagination/nav (md) — Pagination Navigation: Create a list of links to every paginated page on a pagination template.

### plugins

- plugins/bundle (md) — Bundle: A plugin to create small plain-text bundles of code (CSS, JS, HTML, SVG, etc)
- plugins/community (md) — Community Plugins
- plugins/directory-output (md) — Directory Output: A plugin to group and sort console output by directory, with file size and benchmarks.
- plugins/edge (md) — Edge: A plugin to run Eleventy in an Edge Function to add dynamic content to your Eleventy sites.
- plugins/fetch (md) — Fetch: A utility to fetch and cache network requests.
- plugins/html-base (md) — HTML &lt;base&gt;: Emulate the &lt;base&gt; element by adding a prefix to all URLs in .html output files.
- plugins/i18n (md) — Internationalization (i18n): Utilities to manage pages and linking between localized content on Eleventy projects.
- plugins/id-attribute (md) — Id Attribute: A plugin to add `id` attributes to headings.
- plugins/image (md) — Image: A utility to resize and generate images.
- plugins/image-datafiles (md) — Image (as Data Files): Use images to populate data in the Data Cascade.
- plugins/image-js (md) — Image (JavaScript API): Low-level JavaScript API works independent of Eleventy.
- plugins/image-shortcodes (md) — Image (Shortcodes): Use universal shortcodes in Nunjucks, Liquid, or 11ty.js templates.
- plugins/image-webc (md) — Image (WebC): ~~Use a WebC component for WebC templates.~~
- plugins/inclusive-language (md) — Inclusive Language: A plugin to check for inclusive language in markdown files.
- plugins/inputpath-to-url (md) — InputPath to URL: Maps an Eleventy input file path to its output URL.
- plugins/is-land (md) — &lt;is-land&gt;: A plugin to smartly and efficiently load and initialize client-side components to your website.
- plugins/link-getbundle (md) — getBundle
- plugins/link-getbundlefileurl (md) — getBundleFileUrl
- plugins/navigation (md) — Navigation: A plugin for creating hierarchical navigation in Eleventy projects. Supports breadcrumbs too!
- plugins/render (md) — Render: A plugin to add shortcodes to render an Eleventy template string (or file) inside of another template.
- plugins/retired (md) — Retired Plugins
- plugins/rss (md) — RSS: Generate an RSS or Atom feed to allow others to subscribe to your content using a feed reader.
- plugins/serverless (md) — Serverless: A plugin to run Eleventy in a serverless function for server side rendering or to speed up builds for very large sites.
- plugins/syntaxhighlight (md) — Syntax Highlighting: Code syntax highlighting using PrismJS without client-side JavaScript.
- plugins/upgrade-help (md) — Upgrade Helper: A plugin to help you upgrade your Eleventy project between major version releases.

### quicktips

- quicktips/cache-api-requests (md) — Cache Data Requests
- quicktips/concatenate (md) — Super Simple CSS Concatenation
- quicktips/create-multiple-computed-data-elements (md) — Transform Global Data using an `eleventyComputed.js` Global Data File
- quicktips/draft-posts (md) — Draft Posts using Computed Data
- quicktips/edit-on-github-links (md) — Add Edit on GitHub Links to All Pages
- quicktips/eliminate-js (md) — Fetch GitHub Stargazers Count (and More) at Build Time
- quicktips/inline-css (md) — Inline Minified CSS
- quicktips/inline-js (md) — Inline Minified JavaScript
- quicktips/local-plugin (md) — Use local plugins to reduce config file size
- quicktips/netlify-ifttt (md) — Trigger a Netlify Build Every Day
- quicktips/not-found (md) — Adding a 404 Not Found Page to your Static Site
- quicktips/tag-pages (md) — Zero Maintenance Tag Pages for your Blog

### services

- services/builtwith (md) — Hosting Image: Returns the hosting provider’s logo that was used to host a site at given URL.
- services/generator (md) — Generator Image: Returns the site generator’s logo that was used to build a site at given URL.
- services/indieweb-avatar (md) — IndieWeb Avatar: Returns an avatar representing a URL.
- services/opengraph (md) — OpenGraph Image: Returns the OpenGraph image from a URL.
- services/screenshots (md) — Screenshots: Returns a screenshot image from a URL.
- services/sparklines (md) — Sparklines: Returns a Sparkline image given a set of numbers.
