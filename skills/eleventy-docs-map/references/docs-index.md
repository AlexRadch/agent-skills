# Eleventy docs topic index

Snapshot of `src/docs/*.md` in https://github.com/11ty/docs (152 topics, 2026-12-08).
URL for a slug: `https://www.11ty.dev/docs/<slug>/`; markdown: `https://raw.githubusercontent.com/11ty/docs/main/src/docs/<slug>.md`.

Each entry is `slug — page title[: short excerpt from the page metadata]`.

## Top-level topics (83)

- accessibility — Accessibility Statement
- advanced-order — Order of Operations: How Eleventy works internally.
- advanced — Advanced
- api-services — Runtime APIs
- cjs-esm — CommonJS, ESM, TypeScript: Different flavors of JavaScript
- cms — Using a CMS
- code-of-conduct — Code of Conduct
- collections-api — Collections API: Advanced control over collections.
- collections — Collections: Group, reuse, and sort content in interesting ways.
- community — Community
- config-preprocessors — Preprocessors: Use preprocessors to intercept and modify content (in-memory) before Eleventy builds.
- config-shapes — Configuration Shapes
- config — Configuration
- copy — Passthrough File Copy
- create-plugin — Create or use Plugins: Plugins are just configuration. Learn how to create a plugin of your own to reuse functionality or to organize your configuration file.
- credits — Credits
- custom-tags — Custom Tags
- data-cascade — Data Cascade
- data-computed — Computed Data
- data-configuration — Configure Templates with Data
- data-custom — Custom Data File Formats
- data-deep-merge — Data Deep Merge
- data-eleventy-supplied — Eleventy Supplied Data
- data-frontmatter-customize — Custom Front Matter
- data-frontmatter — Front Matter Data
- data-global-custom — Config Global Data
- data-global — Global Data Files
- data-js — JavaScript Data Files
- data-preprocessing — Data Preprocessing
- data-template-dir — Template and Directory Data Files
- data-validate — Validate Data
- data — Using Data
- dates — Content Dates: Assigning dates to content, using dates in front matter.
- debug-performance — Analyzing Build Performance: How to analyze your Eleventy build to find bottlenecks.
- debugging — Debug Mode
- deployment — Deployment
- dev-server — Eleventy Dev Server
- environment-vars — Environment Variables
- events — Configuration Events
- filters — Filters
- global-installation — Install Eleventy Globally
- glossary — Glossary
- i18n — Internationalization (i18n): How to best deliver localized multi-language content.
- ignores — Ignore Files
- languages — Template Languages
- layout-chaining — Layout Chaining: Wrap layouts in other layouts.
- layouts — Layouts: Wrap content in other content.
- leaderboards-add — Add your site to the [Eleventy Leaderboards](/speedlify/)
- local-installation
- migrate — Importing Content
- pages-from-data — Create Pages From Data: Iterate over a data set and create multiple output files.
- pagination — Pagination: Iterate over a data set and create multiple files from a single template.
- permalinks — Permalinks: Remap a template to a new output location (or prevent writing a file)
- pitfalls — Common Pitfalls: Some common problems that people run into.
- plugins — Plugins
- programmatic — Programmatic API
- projects — Eleventy Projects
- quicktips — Quick Tips: A selection of common use cases.
- samples — Source Code Samples
- server-browsersync — Browsersync
- server-vite — Vite
- services — Services
- shortcodes — Shortcodes
- sidebar-11tybundle — 11ty Bundle: All of the 11ty resources, curated by Bob Monsour!
- sidebar-conference — 11ty Conference
- sidebar-docs — Eleventy Documentation
- sidebar-ecosystem — Ecosystem
- sidebar-get-started — Get Started
- sidebar-learn — Learn
- sidebar-meetup — Eleventy Meetup
- sidebar-template-features — Template Features
- sites — Built With Eleventy
- starter — Starter Projects
- supporters — Thank You Eleventy Contributors!
- template-overrides — Overriding Languages
- terminal-window — Opening a Terminal
- testimonials — Testmonials
- transforms — Transforms: Use Transforms to post-process content after Eleventy builds.
- usage-incremental — Incremental
- usage — Command Line Usage
- versions — Release History
- virtual-templates — Virtual Templates: Create a template or layout that only lives in your configuration file.
- watch-serve — Watch and Serve

## Nested topics (69)

### filters (7)

- filters/collection-items — Next or Previous Collection Item Filters: Get next or previous collection items for easy linking.
- filters/inputpath-to-url — inputPathToUrl Filter: Map a template’s input path to its output URL.
- filters/log — log Filter: <code>console.log</code> inside templates.
- filters/render-transforms — renderTransforms Filter: Render project transforms on an arbitrary block of content.
- filters/slug — slug Filter: Similar to but deprecated in favor of <code>slugify</code>
- filters/slugify — slugify Filter: <code>"My string"</code> to <code>"my-string"</code> for permalinks.
- filters/url — url Filter: Normalize absolute paths in your content, allows easily changing deploy subdirectories for your project.

### languages (17)

- languages/custom — Custom: Use your own template language
- languages/ejs — EJS: Embedded JavaScript
- languages/haml — HAML: Shorthand syntax for HTML
- languages/handlebars — Handlebars: A logicless templating engine similar to Mustache
- languages/html — HTML: Pre-processed by default as Liquid templates
- languages/javascript — JavaScript: Run JavaScript to generate content
- languages/jstl — JavaScript Template Literals
- languages/jsx — JSX
- languages/liquid — Liquid: Simple language also used by Jekyll and Shopify
- languages/markdown — Markdown: Most common language for authoring content
- languages/mdx — MDX
- languages/mustache — Mustache: Fast, minimal template language
- languages/nunjucks — Nunjucks: Popular language for generating HTML and more
- languages/pug — Pug: Shorthand syntax for HTML
- languages/sass — Sass: CSS extension language
- languages/typescript — TypeScript
- languages/webc — WebC: Web components with server rendering

### migrate (1)

- migrate/wordpress — Migrating from WordPress

### pagination (1)

- pagination/nav — Pagination Navigation: Create a list of links to every paginated page on a pagination template.

### plugins (25)

- plugins/bundle — Bundle: A plugin to create small plain-text bundles of code (CSS, JS, HTML, SVG, etc)
- plugins/community — Community Plugins
- plugins/directory-output — Directory Output: A plugin to group and sort console output by directory, with file size and benchmarks.
- plugins/edge — Edge: A plugin to run Eleventy in an Edge Function to add dynamic content to your Eleventy sites.
- plugins/fetch — Fetch: A utility to fetch and cache network requests.
- plugins/html-base — HTML Base: Emulate the <code>&lt;base&gt;</code> element by adding a prefix to all URLs in <code>.html</code> output files.
- plugins/i18n — Internationalization (i18n): Utilities to manage pages and linking between localized content on Eleventy projects.
- plugins/id-attribute — Id Attribute: A plugin to add `id` attributes to headings.
- plugins/image-datafiles — Image Data Files: Use images to populate data in the Data Cascade.
- plugins/image-js — Image JavaScript API: Low-level JavaScript API works independent of Eleventy.
- plugins/image-shortcodes — Image Shortcodes: Use universal shortcodes in Nunjucks, Liquid, or 11ty.js templates.
- plugins/image-webc — Image WebC: ~~Use a WebC component for WebC templates.~~
- plugins/image — Image: A utility to resize and generate images.
- plugins/inclusive-language — Inclusive Language: A plugin to check for inclusive language in markdown files.
- plugins/inputpath-to-url — InputPath to URL: Maps an Eleventy input file path to its output URL.
- plugins/is-land — Partial Hydration: A plugin to smartly and efficiently load and initialize client-side components to your website.
- plugins/link-getbundle — getBundle
- plugins/link-getbundlefileurl — getBundle
- plugins/navigation — Navigation: A plugin for creating hierarchical navigation in Eleventy projects. Supports breadcrumbs too!
- plugins/render — Render: A plugin to add shortcodes to render an Eleventy template string (or file) inside of another template.
- plugins/retired — Retired Plugins
- plugins/rss — RSS: Generate an RSS or Atom feed to allow others to subscribe to your content using a feed reader.
- plugins/serverless — Serverless: A plugin to run Eleventy in a serverless function for server side rendering or to speed up builds for very large sites.
- plugins/syntaxhighlight — Syntax Highlighting: Code syntax highlighting using PrismJS without client-side JavaScript.
- plugins/upgrade-help — Upgrade Helper: A plugin to help you upgrade your Eleventy project between major version releases.

### quicktips (12)

- quicktips/cache-api-requests — Cache Data Requests
- quicktips/concatenate — Super Simple CSS Concatenation
- quicktips/create-multiple-computed-data-elements — Transform Global Data using an `eleventyComputed.js` Global Data File
- quicktips/draft-posts — Draft Posts using Computed Data
- quicktips/edit-on-github-links — Add Edit on GitHub Links to All Pages
- quicktips/eliminate-js — Fetch GitHub Stargazers Count (and More) at Build Time
- quicktips/inline-css — Inline Minified CSS
- quicktips/inline-js — Inline Minified JavaScript
- quicktips/local-plugin — Use local plugins to reduce config file size
- quicktips/netlify-ifttt — Trigger a Netlify Build Every Day
- quicktips/not-found — Adding a 404 Not Found Page to your Static Site
- quicktips/tag-pages — Zero Maintenance Tag Pages for your Blog

### services (6)

- services/builtwith — Hosting Image: Returns the hosting provider’s logo that was used to host a site at given URL.
- services/generator — Generator Image: Returns the site generator’s logo that was used to build a site at given URL.
- services/indieweb-avatar — IndieWeb Avatar: Returns an avatar representing a URL.
- services/opengraph — OpenGraph Image: Returns the OpenGraph image from a URL.
- services/screenshots — Screenshots: Returns a screenshot image from a URL.
- services/sparklines — Sparklines: Returns a Sparkline image given a set of numbers.
