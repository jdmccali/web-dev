# Hearth OS — Technical Product Website & Infrastructure Showcase

How do you explain a self-hosted platform to someone choosing their first server and to the engineer who will maintain it? HearthOS.dev gives both readers a way to follow the same system from an everyday task down to the software that makes it possible.

Product design and architecture by J.D. McCali · December 2026

## Project overview

A small team runs a file service, a project tracker and a publishing site on its own server. When someone joins the team, who gives them access? When an application moves, what happens to its address? If the server fails, which files and settings need to come back?

Hearth OS is Telozion’s systems management product for people who run their own infrastructure. It brings the administration of applications, accounts, network routes, storage and recovery into one place.

J.D. McCali originated Hearth OS, led its product design and directed its architecture. He also led the design and engineering of HearthOS.dev, using AI-assisted development under his direction. The website introduces the product, explains its design choices and guides readers toward the operator documentation.

**Project status** — Hearth OS is in pre-launch development. The product website is under restricted review, and the public demo is in preparation.

## The design challenge

The same feature can mean very different things to two visitors. A business owner wants to know whether a new employee needs a separate password for every application. An administrator wants to know where the account lives, which applications support single sign-on and who can grant access.

HearthOS.dev answers those questions in stages. The home page introduces the problem of managing separate services. Six short sections explain what the platform brings together. A table then identifies which software handles each responsibility and what Hearth adds.

That table is especially useful when evaluating a product. A reader can trace the promise of shared sign-in to a specific directory and authentication service, then decide what to investigate in the documentation.

## Product identity and web design

The name Hearth suggests a place where people gather. The home page carries that idea into its artwork, with rooms arranged around a warm central light. The fireplace emblem and amber accents give the product a recognizable identity across the site.

Playfair Display gives the large headings a distinctive shape. Inter keeps the longer explanations and navigation easy to scan. Deep blue-black backgrounds separate sections, while amber draws attention to the product name, selected links and key actions.

![Two sections of HearthOS.dev showing its opening message and the table explaining the roles of Caddy, LLDAP, Dex, Medusa and Hearth.](../../docs/assets/images/hearth-os-site.webp)

*The home page and architecture table, captured from the local website export. The server artwork at the top of this case study is an illustration.*

On a wide screen, visitors see the opening message and artwork side by side. On a phone, the text comes first and the artwork follows. The desktop navigation becomes a compact menu, and the architecture table can scroll horizontally so its columns stay readable.

The tour starts with **Summary** and **Features**. Visitors can check the **Demo** page for availability, explore the responsibilities of running a server in **Build Your Own**, or see how developers can extend the platform in **Build the Future**. Each tour page offers a way forward and a way back.

## Understanding Hearth OS

Consider what happens when an operator adds a project tracker to an existing server. The application needs a place to run, a web address, a way to identify users and a plan for recovering its data. Hearth brings those tasks together while leaving each underlying tool responsible for its own work.

![HearthOS.dev serves static pages and links to documentation. Separately, the operator’s Linux host runs Hearth OS with Docker Compose, Caddy, LLDAP and Dex.](../../docs/assets/images/hearth-os-architecture.svg)

| Operator’s question | How the platform addresses it |
| --- | --- |
| How do I install and maintain the application? | Docker Compose describes the services that run together. Hearth provides workflows for adding, configuring and inspecting applications and complete stacks. |
| How will people reach it? | Caddy directs requests to the right service and manages HTTPS certificates. The operator decides which services stay internal. |
| Who can sign in? | LLDAP manages users and groups. Dex connects compatible applications to that directory for single sign-on. |
| What survives a container replacement? | Persistent storage keeps application data separate from the container. The operator can review storage, backups and recovery options. |

The website also explains how these responsibilities extend to publishing and commerce. For example, Medusa handles checkout. Hearth coordinates what follows a purchase, such as granting access to a protected publication.

The operator still chooses the host, configures the environment and decides how to protect the data. A backup becomes useful when someone can restore it. The operator guidance therefore includes testing recovery on a separate system.

## Frontend architecture

HearthOS.dev uses **Next.js 16, React 19, TypeScript and Tailwind CSS 4**. The App Router gives each part of the tour its own address. A shared layout supplies the header, footer, fonts and page navigation.

The page templates reuse a common opening layout for the title, introduction and artwork. The navigation reads from an ordered list of pages, so the menu and tour follow the same sequence. Feature groups and the architecture table are built from structured content.

Most of the reading experience is prepared at build time. Browser-side React handles interactions such as opening the mobile menu, closing it with Escape and highlighting the current page. The site uses Lucide icons and reusable controls built with Radix UI primitives.

The site serves local WebP images and bundles its typefaces through Next.js. The shared layout defines the default page title and description, and the home page supplies its own search summary.

## Hosting and cloud infrastructure

The website builds as a **static export**. Next.js generates HTML and supporting assets ahead of time. Cloudflare Pages serves those files at HearthOS.dev through a Git-connected deployment. Prepared images can be delivered directly from the site without an image-processing service on each request.

The domain gives readers a stable address for the product. Cloudflare Access currently restricts entry to the website during review. The site links to documentation and the demo information page.

A Hearth installation has its own infrastructure. An operator prepares a Linux host, chooses domain names for the applications and configures DNS to direct traffic to the appropriate services. The operator manages that installation through Hearth’s administrative tools. Reading the website gives a visitor no control over the server.

## Engineering and documentation

A product page can explain why an administrator might want shared sign-in. An operator guide needs to explain which services support it and what to check before relying on it. HearthOS.dev gives each kind of information a place.

The site points to a getting-started guide, installation instructions, an operator manual and a changelog. These resources are maintained separately from the proprietary product source. The documentation is also under pre-launch review.

Release status matters here. The demo page describes a planned sandbox and makes clear that it is still in preparation. The website also identifies future work, including broader application framework support. The architecture overview describes the product design and documented capabilities. Production readiness has yet to be established.

## What this could look like for your business

A software startup might need a product site that lets a buyer understand the value of a service in a few minutes and gives an engineer enough detail to evaluate it. An infrastructure vendor might need an architecture diagram that shows exactly where its responsibility ends and the customer’s begins.

The same design approach could support a SaaS marketing site, a developer portal with searchable guides, or a release and download center where customers can find the right version and its installation notes. A consistent visual identity helps readers recognize the product as they move from the first introduction to the technical reference.

For a prospective client, a useful starting point is a question your sales or support team answers repeatedly. That question can guide the first page, the example that follows and the documentation a reader needs next.

## Project outcome

HearthOS.dev gives Telozion a dedicated product website with a guided tour, a feature reference and a clear account of how the underlying systems fit together. Its design lets a visitor start with a practical task, follow it to a specific piece of software and find the next place to learn more.

The site demonstrates how J.D. McCali’s product and architectural decisions translate into a responsive website that a technical team can maintain as the product develops.

[Take the Hearth OS tour ↗](https://hearthos.dev/){: .button .site-link} Sign-in required
{: .site-action}

[Learn about Telozion](https://telozion.com/) [Discuss a project with J.D. McCali](https://jdmccali.com/contact)
{: .resources}
