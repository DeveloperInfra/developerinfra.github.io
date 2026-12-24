---
title: "Moving from WordPress to GitHub Pages"
date: "2026-12-23 20:55:00"
categories:
  - "Blogger"
tags:
  - "DNS"
  - "GitHub Actions"
  - "GitHub Pages"
  - "Jekyll"
  - "WordPress"
---

After more than 17 years on WordPress.com, this blog has a new home. It now runs on [GitHub Pages](https://pages.github.com/) with [Jekyll](https://jekyllrb.com/) and the [Minimal Mistakes](https://mmistakes.github.io/minimal-mistakes/) theme, and every page lives in [a public repository](https://github.com/DeveloperInfra/developerinfra.github.io). Here is how the move went, including the part that fooled us.

## Why I moved

For several years, I've wanted to move to GitHub Pages, powered by Jekyll and Minimal Mistakes, but I didn't want to put in the effort to transfer my site manually. WordPress.com is easy to use and offers many advantages for blogs. However, I wasn't willing to configure my blog there to use my personal domain, because I didn't want to switch to WordPress.com's name servers or pay an annual fee. I prefer [DNSimple](https://dnsimple.com/)!

[Claude Code](https://claude.com/claude-code), Anthropic's AI coding assistant, nearly eliminated the effort I didn't want to put in. With Claude's help, I had a basic Jekyll blog up and running in just three prompts over a few minutes. I spent part of the next day tweaking the look and feel.

## Keep the old addresses

The first import brought over 123 posts, 17 pages, and 29 images. A [small Python script](https://github.com/DeveloperInfra/developerinfra.github.io/blob/main/tools/wp2jekyll.py) converted the WordPress content to Markdown and kept the categories and tags.

The most important setting was a single line in Jekyll's `_config.yml`:

```yaml
permalink: /:year/:month/:day/:title/
```

That is the same pattern WordPress.com uses, so every post kept its path. If you bookmarked one, replace `developerinfra.wordpress.com` with `www.developerinfra.com`, and it still works. The RSS feed is the exception. It moved to [/feed.xml](https://www.developerinfra.com/feed.xml), so please update your reader.

## Old links rot, and some turn bad

Next, Claude and I ran [lychee](https://lychee.cli.rs/), a link checker, across the whole site. Of 954 unique links, about 60 needed attention.

Most were simply dead, but some were worse: hijacked. Domains that once belonged to speakers and user groups had expired and been picked up by someone else. One was now an online gambling site, and another was a sign shop. My blog was still sending readers to them.

We pointed the dead links to the page's new address or to a copy in the [Internet Archive](https://web.archive.org/), and removed the hijacked ones. Now, a [GitHub Actions workflow](https://github.com/DeveloperInfra/developerinfra.github.io/blob/main/.github/workflows/link-check.yml) checks every link on the first of each month and opens an issue when something breaks.

If you have an old blog, run a link checker on it. You may be surprised by what it finds.

## It's always DNS

The last step should have been the easiest: point `www.developerinfra.com` at GitHub. I updated the records, but every check kept returning the old address, even days later. We were ready to blame DNSimple, my DNS provider, and had even drafted the support request.

It wasn't DNSimple. Something on my home network, or just beyond it, was acting like a chaos monkey: intercepting DNS lookups and answering them itself, often with stale results, no matter which server we asked. The giveaway was sending a lookup to `192.0.2.1`, an address reserved for documentation where no DNS server exists. We got an answer anyway.

```bash
dig @192.0.2.1 www.developerinfra.com
```

If that command returns anything but a timeout, don't trust the DNS checks you run from that network. Ask over HTTPS instead:

```bash
curl "https://dns.google/resolve?name=www.developerinfra.com&type=A"
```

The lesson: before you blame the server, make sure you're really talking to it.

## What's new

- The [Blogger](/blog/) page lists every post, with a filter for each category.
- The site follows your light or dark mode setting, and you can switch it in the header if you disagree.
- My [talks](/Abstracts/) have their own pages with abstracts, slides, and resources.
- I filled in some gaps, including the last 15 Enterprise Developers Guild meetings I never posted here.

If you find something broken, please [open an issue](https://github.com/DeveloperInfra/developerinfra.github.io/issues). And if you've been thinking about moving your own blog, go for it. Just check your links, and check your DNS twice.
