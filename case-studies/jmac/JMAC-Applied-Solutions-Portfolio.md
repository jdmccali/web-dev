# JMAC Applied Solutions — Integrated Business Website & Operations Platform

What happens after someone requests an estimate on your website? This case study follows a JMAC project from the first inquiry through approval, billing and the owner’s review of job costs.

Designed and directed by J.D. McCali · December 2026

## The business challenge

Imagine a customer calls about an invoice. They remember approving the original estimate, but they’re unsure when the extra work was added. Can you pull up the approved change, show them what it covered and explain the difference in price while you’re still on the phone?

That’s hard to do when the estimate is in an email, the approval is in a text thread and the invoice is in a separate system. It gets harder when you have several jobs underway and a truck full of receipts.

If you’re planning a new website, it’s worth asking where customers will go to check those details after they get in touch.

## The solution

JMAC Applied Solutions needed a website for two kinds of work. Local customers in the Jacksonville area can inquire about property maintenance and repairs. Remote clients can ask about web development, custom software or technology consulting.

Both groups need a clear way to describe a project. Once work begins, they also need a place to review estimates, approve changes and keep track of what they owe.

The design connects a business website with a private portal. The owner decides when an inquiry becomes a project and who gets access.

| What you need to do | How the system helps |
| --- | --- |
| Explain your services | The website gives visitors a clear route to the right service and a way to request an estimate. |
| Keep customers informed | Each customer has a private account for their projects, documents and messages. |
| Manage the work | The owner can prepare estimates, schedule milestones, post updates and issue invoices. |
| Review costs | A private ledger connects purchases and receipts to the jobs they belong to. |

**Project status** — The website and portal are in private pre-launch review. The examples below show how the system is designed to work.

## Marketing website

A homeowner looking for help with a repair and a business owner planning a new website arrive on the same home page. Each can go straight to the services that matter to them.

The home page gives visitors two choices. **Explore Our Services** leads to separate pages for local work and digital projects. **Request an Estimate** takes visitors directly to the contact form. The same navigation and button styles carry through the site, and the layout adjusts to a phone screen.

The form checks the information a visitor enters and explains what needs correcting. The server validates the request, limits its size and uses Cloudflare Turnstile to screen automated submissions. Resend then handles the email notification.

For the owner, this means a prospective customer can describe the work before the first call. The website can handle that inquiry without access to anyone’s project files or financial records.

## The service lifecycle

Suppose a customer asks for an estimate to repair a damaged wall. After discussing the work, the owner creates a project and sends an invitation. The customer reviews the estimate, signs an agreement and follows the work from the same account.

![From inquiry and project setup through estimate approval, signed agreement, project updates, change orders, invoicing and payment](../../docs/assets/images/journey.svg)

If the repair reveals more damage, the owner can send a change order for approval. The customer can see the additional work and price alongside the original agreement. Both parties can return to those records when the invoice arrives.

## Customer portal

A customer follows an email invitation, verifies their address and sets a password. If they come back for another job, they can use the same account to see both projects.

From the project dashboard, a customer can:

- Check the scope of work, schedule and upcoming milestones.
- Download an itemized estimate, accept it, decline it or ask for a revision.
- Sign a service agreement electronically and review proposed changes.
- View progress photos, read notices and message the business about the job.
- Find invoices, recorded payments and outstanding balances. The owner can also include an external payment link.

For a repeat customer, the useful detail is that each conversation stays with the job it concerns. A question about last year’s repair can be answered from that project’s history.

## Business administration

The owner works from a separate view of the same project. That’s where a business can prepare a draft, decide when to share it and see what the customer has approved.

| Everyday task | What the owner can do |
| --- | --- |
| Set up a customer | Manage contact details, representatives, invitations and account access. |
| Plan a job | Assign customers, set dates and track milestones. |
| Prepare an estimate | Itemize the work, revise the draft and keep a copy of each version sent. |
| Document an agreement | Retain signed agreements and approved change orders. |
| Share progress | Post photos and updates and reply to project messages. |
| Bill for the work | Issue invoices, record payments and see what remains due. |
| Track expenses | Attach receipts to purchases and review costs by project or category. |
| Prepare for bookkeeping | Export records for reconciliation with the business’s accounts. |

Customers see the information shared with them. The owner’s notes, receipts and financial reports stay private.

## Built for business owners on the go

![A business owner photographing a purchase receipt at a renovation site](../../docs/assets/images/field.webp)

Picture a stop at the supply store on the way to a job. You can open the portal in your phone’s browser, photograph the receipt and assign the purchase to the project while you still remember what it was for.

At the job site, you can pull up the signed agreement, check the scope and send the customer a progress photo. If they request more work, you can document the change and send it for review before proceeding.

A web design project can follow the same pattern. A client might review a homepage draft, approve an additional page and refer back to that approval when the final invoice arrives.

## Financial oversight

How much have you billed? How much have you collected? What did you spend to complete the work? Those three figures tell different parts of the story.

The owner can review invoices and payments alongside expenses for a chosen period. Purchases can be grouped by vendor, category, business division, date or payment method. For a shared purchase, the owner can record the portion used for business.

The ledger keeps receipts with their entries and retains a history of corrections. Recording a purchase leaves the customer’s invoice intact. The owner can also list upcoming commitments such as hosting renewals separately from expenses already paid.

For an individual job, the owner can compare the agreed price and payments received with recorded direct costs. That gives a working estimate of the job’s contribution before overhead, owner labor, taxes and any costs still to be entered.

Filtered CSV exports and receipt inventories give a bookkeeper the records needed to reconcile the figures.

## Full-stack architecture

The website and portal run separately. That lets the business update its service pages while keeping access to customer files and financial records within the portal.

![The website handles inquiries. The portal signs in customers and staff separately, checks project access and stores records and documents with encrypted backups.](../../docs/assets/images/architecture.svg)

### Website and interface

| Technology | What it does for the business |
| --- | --- |
| Next.js and React | Provide the website pages, interactive forms and project dashboards. |
| TypeScript | Helps developers catch errors when changing how forms and records work together. |
| Tailwind CSS and Lucide | Keep layouts, controls and icons consistent across phones and desktops. |

### Hosting and integrations

| Technology | What it handles |
| --- | --- |
| Cloudflare Workers and OpenNext | Run the website and portal independently without an on-site server. |
| Cloudflare D1 and Drizzle ORM | Organize customer, project, billing and expense records. |
| Cloudflare R2 | Stores private documents, photos, receipts and backup copies. |
| Better Auth and Cloudflare Access | Provide separate sign-in systems for customers and administrators. |
| Cloudflare Turnstile and Resend | Screen automated submissions and deliver invitations, recovery emails and notifications. |
| pdf-lib | Generates branded PDF estimates, agreements and invoices. |
| Cloudflare Cron Triggers | Schedule encrypted backups and checks for missed backups. |

## Security and business continuity

**Who can see a project?** The server checks each request against the customer’s assigned projects and the records the business has shared. A customer who receives a link to someone else’s document still needs permission to open it.

**Which version did the customer approve?** The portal preserves the exact document they reviewed. A digital fingerprint helps verify its integrity. The owner can also review a history of key actions, including approvals and expense corrections.

**What happens if a record is lost?** The database can be restored to an earlier point in time. Scheduled encrypted backups cover both the database and private files. Recovery checks and documented procedures help the owner verify that the records can be restored.

The primary files and remote backups share a cloud provider account. Keeping encrypted recovery material and offline copies separately gives the business another option if it loses account access.

## Project outcome

When a customer asks about an invoice, the owner can look up the original estimate, the approved change and the recorded payment in one place.

That same project gives the owner a way to answer a second question after the call. Did the amount collected cover the direct costs of the work?

The illustrations show how the system works. The interface artwork is conceptual.

## What this could look like for your business {#commercial-applications}

A landscaping company might want customers to approve seasonal work and see before-and-after photos. A restoration company could organize progress updates and signed changes by property. A consultant or agency might use the same approach to manage proposals, deliverables and client approvals.

The starting point for a custom project is the part of your day that takes the most follow-up. Where do customers get stuck? Which details do you enter twice? What do you need to look up when someone calls?

Those answers help shape the website, the customer experience and the tools your team needs behind the scenes.

[See JMAC in action ↗](https://jmacapplied.com/){: .button .site-link} Sign-in required
{: .site-action}

[Discuss a project with J.D. McCali](https://jdmccali.com/contact)
{: .resources}
