# JMAC Applied Solutions — Integrated Business Website & Operations Platform

A full-stack application combining professional web design, secure customer relationships, project management, commercial workflows and internal financial oversight.

Designed and directed by J.D. McCali · December 2026

## The business challenge

A customer approves an estimate by email, sends a photograph by text and asks for a change over the phone. The owner keeps the receipt for materials in a truck and the invoice in a separate accounting system. When the customer asks what the final price covers, both parties have to reconstruct the agreement from scattered records.

A small business needs one place to find the approved scope, correspondence, photographs, contracts, invoices and receipts. Customers need access to their own project history while the owner needs a private view of costs.

## The solution

JMAC Applied Solutions was designed as a digital-first service business serving residential and commercial property owners in the Jacksonville area, alongside remote software development, web design and technology consulting clients.

JMAC developed two complementary full-stack applications: a customer-facing marketing website and a private client and operations portal. Together, they cover the practical lifecycle of a service engagement, from the first inquiry and written estimate to signed agreements, progress documentation, invoices and internal financial review.

The project demonstrates how a small business can benefit from its own purpose-built software without adopting several disconnected subscription platforms or maintaining an on-premises server.

| Application | Purpose |
| --- | --- |
| JMAC business website | Establish a professional presence, explain services and receive prospective customer inquiries. |
| Client portal | Give customers a secure, persistent account for their assigned projects, documents, approvals and communications. |
| Operations workspace | Give the business owner a centralized environment for managing customers, jobs, commercial records and expenses. |
| Managed cloud backend | Store and protect business records, deliver notifications and maintain recoverable backups. |

**Development status** — Feature-complete private release candidate. The platform is deployed in a restricted pre-launch environment; public access, final owner acceptance and applicable contract-template review remain separate launch requirements.

## Marketing website

The business website is the intended public entry point of the system. It helps prospective customers understand the services and begin a project.

The responsive interface presents two distinct service divisions:

- Local services: Residential and commercial property maintenance, practical improvements, mechanical troubleshooting, project planning and estimates within the business's permitted scope.
- Digital solutions: Professional websites, custom software and full-stack applications, cloud infrastructure, technology consulting and applied AI automation.

A reusable visual system provides consistent typography, branding, navigation, service cards, buttons and layouts throughout the website. Dedicated Home, Services, About and Contact pages guide visitors toward a structured inquiry instead of relying exclusively on phone calls or informal messages.

The contact form is backed by a server-side API. It validates submitted information, limits request sizes, verifies Cloudflare Turnstile and passes accepted inquiries to Resend for email delivery. The interface provides appropriate success and failure feedback rather than presenting an email-delivery request as a guaranteed inbox receipt.

The marketing application does not require direct access to confidential customer or financial records. A customer inquiry becomes a portal engagement only when the business creates the appropriate customer and project records.

## The service lifecycle

A business owner may spend much of the day away from a desk: inspecting a property, collecting materials, meeting a customer or delivering technical work remotely. The portal is designed to keep the associated administration accessible from a phone, tablet or desktop.

![Inquiry and project setup, estimate approval, signed agreement, project updates and changes, invoice and recorded settlement](../../docs/assets/images/journey.svg)

The application maintains independent project, estimate, agreement and invoice states so the business can manage exceptions without losing historical records.

## Customer portal

A customer receives a branded account invitation by email. After verifying their email address and establishing their own password, they can sign into a persistent private account. Customers with multiple jobs can return to the same dashboard throughout their relationship with the business.

Their workspace provides:

- Active and historical assigned projects, scopes of work, schedules and milestones.
- Itemized estimates, downloadable PDFs and clear acceptance, rejection or revision-request controls.
- Service agreements, electronic signatures, signed documents and change orders.
- Project progress photographs, important notices and two-way correspondence.
- Invoices, recorded payment history, outstanding balances and optional external payment links.

A customer does not need to search through old email threads to find the latest estimate or determine whether additional work was approved. Documents and updates remain associated with the relevant project.

## Business administration

The administrative workspace brings operational information together while preserving complete business oversight.

| Workspace | Everyday value |
| --- | --- |
| Customer directory | Manage customer profiles, representatives, invitations and account access. |
| Project management | Create jobs, assign customers, track schedules and manage milestones. |
| Estimates | Build itemized proposals, revise drafts and preserve issued versions. |
| Agreements and change orders | Document authorized work and preserve the exact accepted commercial records. |
| Project collaboration | Publish updates, organize photographs and maintain project-specific messages. |
| Invoicing | Issue invoices, record payments and monitor outstanding balances. |
| Expense management | Document purchases, capture receipts and review operating costs. |
| Financial overview | Compare recorded revenue and expenses, track project contribution and export records. |

Private business notes, expenses, receipts and internal financial summaries remain separate from the customer's view.

## Built for business owners on the go

![A business owner photographing a purchase receipt at a renovation site](../../docs/assets/images/field.webp)

Consider a typical property maintenance engagement. The owner receives an inquiry through the website, creates a customer account, and prepares an itemized estimate. The customer approves the proposal from their own device, reviews the service agreement and documents their acceptance.

During the job, the owner can photograph progress and publish an update from a mobile browser. If additional work is needed, the corresponding change order can be reviewed and approved before the scope changes. After purchasing supplies, the owner can record the expense and photograph the receipt in the separate administrative ledger. From the same phone, the owner can retrieve the signed agreement, message the customer and check the project’s recorded costs.

At completion, the owner can issue an invoice, record settlement and review the project's recorded direct costs alongside revenue.

The same workflow can accommodate digital engagements such as website development or custom application projects. Milestones, deliverables and project correspondence replace job-site photographs where appropriate.

The result is a centralized record of what was proposed, what was approved, what was delivered, what was paid and what it cost the business.

## Financial oversight

The expense ledger is intentionally independent of the commercial transaction system. It gives the owner a practical place to document expenditures without automatically modifying customer invoices or requiring bank-account synchronization.

Expenses can be classified by vendor, category, business division, date and payment method, with optional project association and business-use allocation. Supporting receipts are stored privately, and review history helps the owner identify missing documentation, duplicate entries or corrections.

The financial overview combines read-only commercial revenue records with recorded expenses to provide useful operating indicators:

- Invoiced revenue versus recorded customer payments.
- Recorded expenditures by period, category and business division.
- Outstanding invoice balances and recurring financial commitments.
- Project direct costs, projected contribution and collected-revenue contribution.
- Filtered CSV exports and receipt inventories for external reconciliation.

The reports support operational decisions and external reconciliation. Project contribution excludes unallocated overhead, unrecorded costs, owner labor and taxes.

For a small business, the advantage is straightforward: the owner can monitor whether recorded revenue is keeping pace with operating costs before discovering a problem at the end of a quarter or tax year.

## Full-stack architecture

The two applications are independently deployed using a shared technology approach. Their separation minimizes unnecessary coupling between the marketing surface and the confidential operational environment.

![The website validates inquiries and sends email. The portal authenticates customers and staff separately, authorizes projects, generates PDFs and uses D1 and private R2 storage with encrypted backups.](../../docs/assets/images/architecture.svg)

 Each application runs on its own Cloudflare Worker through OpenNext. The public inquiry system and private operational backend have distinct access boundaries.

### Frontend engineering
| Technology | Application responsibility |
| --- | --- |
| Next.js App Router | Page routing, rendering, application layouts and server-side endpoints. |
| React | Interactive forms, dashboards, document workflows and administrative controls. |
| TypeScript | Typed application models, shared interfaces and maintainable business logic. |
| Tailwind CSS | Consistent responsive layouts and reusable visual design tokens. |
| Lucide icons and brand assets | Clear navigation and a cohesive JMAC visual identity. |

The interfaces are designed for ordinary mobile browsers as well as desktops. Owners and customers can use the system directly in a browser.

### Backend engineering
| Technology | Application responsibility |
| --- | --- |
| Cloudflare Workers and OpenNext | Serverless application hosting and server-side business logic. |
| Cloudflare D1 and Drizzle ORM | Relational storage, structured queries and versioned schema migrations. |
| Cloudflare R2 | Private storage of preserved commercial PDFs, photographs, receipts and backup objects. |
| Better Auth | Customer email/password accounts, activation, recovery and sessions. |
| Cloudflare Access | Separate identity-based administrative access. |
| Cloudflare Turnstile | Abuse prevention for contact and authentication workflows. |
| Resend | Account invitations, recovery messages and commercial notifications. |
| pdf-lib | Server-generated, branded commercial documents. |
| Cloudflare Cron Triggers | Automated backup execution and backup-health checks. |

The server enforces access permissions, document workflows and financial calculations.

## Security and business continuity

A business management application must preserve more than a successful login. Its records need to remain reliable, private and recoverable over time.

The portal's design includes:

- Project-scoped access: Customers can retrieve only explicitly assigned and appropriately published records. Administrators have a separate authentication boundary.
- Protected files: Project documents, customer media and expense receipts are stored privately and served through authorized application endpoints.
- Commercial record integrity: Issued and executed document bytes are preserved with SHA-256 checksums; approvals reference the exact version reviewed.
- Financial consistency: Monetary calculations use integer cents and server-side validation, with duplicate-payment and invalid-state protections.
- Audit history: Significant customer, commercial and expense actions are recorded for administrative review.
- Recoverability: Native D1 point-in-time recovery is supplemented by scheduled AES-256-GCM encrypted database and media backups, integrity manifests and documented restoration procedures.

The backup design retains rolling database snapshots and preserves active encrypted media backups independently of document age. Recovery testing and backup health checks help the owner assess whether records can be restored.

Production media and remote backups share a provider account. Independent encrypted recovery material and offline copies help protect against loss of account access.

## Project outcome

The private release candidate brings the full service engagement into one project record. An owner can trace an invoice back to the scope the customer approved and compare the payment with the costs recorded on the job.

The project was developed as a series of bounded implementation phases, beginning with authentication and customer/project management, then expanding into commercial documentation, project collaboration, financial records, recovery and internal expense management.

The engineering process combines version-controlled source code, local automated qualification, additive database migrations, Cloudflare-compatible builds and staged live verification. Independent review and remediation were incorporated during development.

This approach avoids requiring a separate server or a complex continuous integration system merely to operate a small-business platform. Infrastructure is managed around actual application requirements, with usage-based costs assessed as the business grows.

## Commercial applications

The JMAC platform demonstrates a type of custom solution that can be tailored to businesses such as property maintenance companies, construction service providers, landscapers, cleaning and restoration businesses, independent consultants, small professional service firms and digital agencies.

Instead of requiring owners to coordinate a website, separate customer management software, document folders, ad hoc messaging and disconnected expense records, a purpose-built system can concentrate the essential information around each business relationship.

Potential client deployments could incorporate their own branding, domain, service workflows, commercial templates, customer permissions and securely separated infrastructure. Each would be a separate custom development engagement.

## About this case study

The marketing website and contact API were reviewed directly. The portal description draws on engineering closeout reports through Phase 8, with selected features checked against the implementation and recovery documentation. The diagrams explain the system and the interface artwork is illustrative.

[Discuss a project with J.D. McCali](https://jdmccali.com/contact)
