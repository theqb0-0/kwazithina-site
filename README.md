# KwaziThina Publishers website

The new website for kwazithina.co.za. It is a plain website made of ordinary files: no WordPress, no plugins, no build step on the server. Cloudflare hosts it for free.

## What is in this folder

| Path | What it is |
| --- | --- |
| `site/` | The website itself. Everything in here is what visitors see. |
| `site/index.html` | The home page. |
| `site/publish/`, `books/`, `authors/`, `initiatives/`, `about/`, `gallery/`, `news/`, `contact/`, `privacy/` | The other pages, one folder each. |
| `site/initiatives/atabi/`, `funda-mpondo/`, `esigela/`, `lit-gala/` | One page per programme. |
| `site/content/books.json` | The books, prices and buy links. Edit with Pages CMS. |
| `site/content/news.json`, `events.json`, `gallery.json` | News, upcoming events and photo albums. Edit with Pages CMS. |
| `site/assets/photos/` | The photos used in the page design (see the list below). |
| `site/assets/covers/` | Book covers, uploaded through Pages CMS. |
| `site/assets/gallery/` | Gallery photos, uploaded through Pages CMS. |
| `site/assets/css/site.css`, `site/assets/js/site.js` | The look and the small bits of interaction. |
| `site/_redirects` | Sends the old WordPress addresses to the new pages, so old links keep working. |
| `tools/build.py` | Rebuilds the pages from one template (shared header, footer, menu). Only Claude or a developer needs this. |
| `tools/photos.py` | Shrinks photos to web size before they go into `site/assets/photos/`. |
| `wrangler.jsonc` | Tells Cloudflare to publish the `site` folder. |
| `.pages.yml` | Settings for the Pages CMS editor. |

Files starting with a dot (`.pages.yml`, `.gitignore`) are hidden on Mac and Windows. On a Mac, press Cmd + Shift + . in Finder to see them.

## Photos: the names the design looks for

Every photo in the design is a "slot". Until a photo with the right name is in `site/assets/photos/`, the slot shows the brand pattern and a small label with the file name it is waiting for. Drop in a JPG with that exact name and it appears.

| File name | Where it shows | Best shape |
| --- | --- | --- |
| `home-1.jpg`, `home-2.jpg` | Home: inside the red K and blue T tiles (shown in red and blue) | Square, a face or a crowd |
| `home-3.jpg` | Home: inside the yellow P tile | Upright |
| `founder-wide.jpg` | Home and About: big photo behind the founder section | Wide, Nomawele on one side |
| `reel-1.jpg` to `reel-8.jpg` | Home: the moving strip of event photos | Landscape |
| `atabi.jpg`, `funda-mpondo.jpg`, `esigela.jpg`, `lit-gala.jpg` | Programme cards and programme pages | Landscape (cards) |
| `lit-gala-2.jpg` | Lit Gala page: second gala | Landscape |
| `publish.jpg` | Publish page: "Who it's for" | Upright |
| `books.jpg` | Books page: "How buying works" | Landscape |
| `about.jpg` | About page, beside the timeline | Upright |
| `author-nomawele.jpg`, `author-kwazi.jpg`, `author-thina.jpg`, `author-asive.jpg` | Authors page | Upright or square |
| `publish-hero.jpg`, `books-hero.jpg`, `authors-hero.jpg`, `initiatives-hero.jpg`, `atabi-hero.jpg`, `funda-hero.jpg`, `esigela-hero.jpg`, `gala-hero.jpg`, `about-hero.jpg`, `gallery-hero.jpg`, `news-hero.jpg`, `contact-hero.jpg`, `privacy-hero.jpg` | The big coloured banner at the top of each page (the photo sits behind a colour wash) | Wide |

Before launch, if some slots still have no photo, hide the little file-name labels by adding this line to the end of `site/assets/css/site.css`: `.ph-label{display:none}`.

## Still to fill in

Search the site for `class="todo"` to find each one. They show as yellow boxes on the page.

- Package prices (Publish page).
- Thina's book and a line about him; Asive's surname, a line about her and her book (Authors page).
- Funda Mpondo: the 2024 theme and the next festival's dates and venue.
- Books: authors for Ensnare, I Dare You To Love, The Beginning Of An End, Love Child, Wars Within and Memoirs of a Teen; covers for every book; whether "White Only" and "Whites Only" are two editions or one book.
- Contact form key (see below).

## Putting it online (one time)

1. **GitHub.** The code lives in the private repository `kwazithina-site`.
2. **Cloudflare.** At dash.cloudflare.com, open "Workers & Pages", choose Create, then "Import a repository", pick `kwazithina-site`. Leave the build command empty and keep the deploy command as `npx wrangler deploy`. Press Deploy. You get a test address ending in `workers.dev` to check everything.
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
