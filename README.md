# KwaziThina Publishers website

The new website for kwazithina.co.za. It is a plain website made of ordinary files: no WordPress, no plugins, no build step on the server. Cloudflare hosts it for free.

## What is in this folder

| Path | What it is |
| --- | --- |
| `site/` | The website itself. Everything in here is what visitors see. |
| `site/content/*.json` | Books, authors, news, events, gallery albums and partners. Edit them in Pages CMS. |
| `tools/build.py` | Turns the content files into pages (one page per book, author and news story). Cloudflare runs it on every change. |
| `site/assets/photos/` | Photos used in the page design. A missing photo shows the brand pattern and its file name. |
| `site/assets/covers/`, `authors/`, `gallery/`, `partners/` | Book covers, author photos, gallery photos and partner logos, uploaded through Pages CMS. |
| `site/assets/css/site.css`, `site/assets/js/site.js` | The look, and small extras (filters, photo viewer, form sending). Every page works without the script. |
| `site/_redirects` | Old addresses (WordPress and the first version of this site) sent to their new pages. |
| `.pages.yml` | Settings for the Pages CMS editor. |

## Site map

Home, About KTP, Publishing, Our Books (+ one page per book), Our Authors (+ one page per author), Literary Development (ATABI, Funda Mpondo with Research Day, Esigela SA and the IsiMpondo Language Board section, KTP Lit Gala), News & Insights (+ one page per story), Gallery, Contact, Privacy.

## Still to confirm with KTP

Search the built pages for `class="todo"` to find the yellow marks.

- The official name of "Ben Mali" (Literary Development, schools list).
- Funda Mpondo's 2024 theme.
- Approved biographies and photos for every author except Nomawele.
- The DSAC certificate photo (`site/assets/photos/dsac-certificate.jpg`).
- Partner groups, and permission for each logo.
- Publishing terms wording (what's included, what costs extra, the 90-day conditions).
- Whether "White Only" and "Whites Only" are two books, and who wrote "The Beginning Of An End".
- Web3Forms key, and Paystack links for each book.

## Putting it online (one time)

1. **GitHub.** The code lives in the private repository `kwazithina-site`.
2. **Cloudflare.** At dash.cloudflare.com, open "Workers & Pages", choose Create, then "Import a repository", pick `kwazithina-site`. Set the build command to `python3 tools/build.py` and keep the deploy command as `npx wrangler deploy`. Press Deploy. You get a test address ending in `workers.dev` to check everything.
3. **Moving the domain (last).** Only after the site is checked and the email plan is decided:
   1. Add `kwazithina.co.za` to Cloudflare (Free plan). Cloudflare shows two nameservers.
   2. Transfer the domain from the old developer to your own registrar (for example HostAfrica). For .co.za the new registrar sends the request, the registrant approves it by email, and the old developer accepts.
   3. At the registrar, set the nameservers to Cloudflare's two.
   4. In Cloudflare, open the `kwazithina` project, Settings, "Domains & Routes", Add, "Custom domain": add `kwazithina.co.za`, then `www.kwazithina.co.za`.

**Email warning.** The six mailboxes (info@, infobackup@, fundampondo@, fundampondord@, pr@, atabiss@) live on the old ValueFirst hosting. They do not move with the domain. Before changing the nameservers, set up email somewhere new and copy the old mail across, then add that provider's email records (MX) in Cloudflare.

From then on, every change saved in GitHub goes live by itself within a minute or two. GitHub keeps every earlier version, so any change can be undone.

## The contact form

The form sends messages through Web3Forms (free for up to 250 a month). Until a key is added, pressing Send opens the visitor's email app with the message ready to go to info@kwazithina.co.za, so nothing is lost.

To switch it on: get a free key at web3forms.com for the email address that should receive messages. In GitHub open `site/contact/index.html`, press the pencil, find `WEB3FORMS_KEY` and replace it with the key. Commit.

## Selling books (Paystack)

Each book has a "Buy now" button when it has a Paystack link, and an "Order on WhatsApp" button (to +27 61 446 1891) until then. To add a link: create a Product in Paystack for the book, copy its payment page address, then in Pages CMS open Books, pick the book and paste it into "Paystack link". It works the same way as Bank Your Story.

## Updating the website

Go to app.pagescms.org, sign in with GitHub and open `kwazithina-site`.

- **Books:** add, edit or remove books, change prices, mark sales, upload covers, tick "Show on the home page".
- **News and press:** add an article with its date, headline, summary and link. The newest three show on the home page.
- **Upcoming events:** add the date, name and place. Events disappear by themselves once the date has passed.
- **Gallery albums:** add an album (for example "Funda Mpondo 2025") and upload photos. Phone photos are large; shrink them first if you can.

To let Nomawele edit without GitHub, invite her email address from the project's Collaborators settings in Pages CMS.

Anything else (wording, layout, a new page): ask Claude in the Book Publishing website project.

## Old addresses

`site/_redirects` sends every old WordPress address (/shop/, /product/..., /blog/, /about-us/, the old initiative pages and so on) to its new page, so links in Google, on Facebook and in press articles keep working.

## What it costs

Cloudflare hosting, GitHub, Pages CMS and the Web3Forms free plan cost nothing. The ongoing costs are the domain renewal and the email plan.
