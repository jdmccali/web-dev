# JMAC Applied Solutions

I led the design of the JMAC website and its private client portal. My goal was to make it easy to request an estimate and follow the job from a phone.

J.D. McCali · Lead designer · December 2026

[Visit jmacapplied.com](https://jmacapplied.com/) · Sign-in required
{: .visit}

## Designing the website

JMAC handles property maintenance around Jacksonville and builds software for clients remotely. I gave each line of work its own page and put two choices up front: **Request an Estimate** and **Explore Our Services**.

I used bronze against dark graphite to draw attention to the estimate button. On a phone, I stacked the two service descriptions so visitors can read each one without zooming in.

## Following a project

I designed the portal around a question a customer might ask halfway through a job: *Did we agree to that extra work?*

The customer can open the project, see the original estimate and check which changes they approved. The signed agreement, messages, progress photos and invoices stay with the job.

![A project moves from inquiry and estimate through agreement, work, invoicing and payment.](../../docs/assets/images/journey.svg)

On site, the owner can send a photo to the customer and use the same phone to record a purchase. I kept receipts in a private ledger so the owner can compare costs with payments without sharing internal expenses.

![An owner photographing a receipt on a phone at a renovation site.](../../docs/assets/images/field.webp)

## Behind the scenes

I used Next.js, React and TypeScript for both applications. Each runs on its own Cloudflare Worker. The website checks the contact form and sends the inquiry by email. The owner decides when to create a project and invite the customer.

The portal checks access for each project, keeps signed documents in private storage and runs scheduled encrypted backups. It’s a private release candidate under review.

![The website handles inquiries separately from the portal, which manages access, documents, business records and backups.](../../docs/assets/images/architecture.svg)

[Visit the JMAC website](https://jmacapplied.com/) · [Discuss a project with me](https://jdmccali.com/contact)
