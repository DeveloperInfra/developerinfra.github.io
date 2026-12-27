# developerinfra.com

[![Link check](https://github.com/DeveloperInfra/developerinfra.github.io/actions/workflows/link-check.yml/badge.svg)](https://github.com/DeveloperInfra/developerinfra.github.io/actions/workflows/link-check.yml)
[![Website](https://img.shields.io/website?url=https%3A%2F%2Fwww.developerinfra.com%2F)](https://www.developerinfra.com/)

The source for **[www.developerinfra.com](https://www.developerinfra.com/)**, the site and blog
of Mark A. Wilson, a Senior Software Engineer in Charlotte, NC. I've been blogging since 2009. In
December 2026, I moved the site from WordPress.com to [Jekyll](https://jekyllrb.com/) and
[GitHub Pages](https://pages.github.com/), and wrote about
[how the move went](https://www.developerinfra.com/2026/12/23/moving-from-wordpress-to-github-pages/).

## What's inside

- **Posts kept their WordPress.com paths,** so an old link works once the domain is changed.
- **A category filter** on the [Blogger page](https://www.developerinfra.com/blog/), in plain
  JavaScript. The filter and page number are in the URL, so views can be shared, and every post is
  listed when JavaScript is off.
- **Light and dark themes** that follow the visitor's system setting, with a switch in the header.
- **A [monthly link check](.github/workflows/link-check.yml)** that opens an issue when a link
  breaks here or on the [Abstracts](https://github.com/DeveloperInfra/Abstracts) site.
- **Accessible, fast pages.** Lighthouse scored the home page 99 for speed and 100 for
  accessibility, best practices, and SEO in December 2026.
- **Private visitor stats** from [GoatCounter](https://www.goatcounter.com/), without cookies.

The theme is [Minimal Mistakes](https://mmistakes.github.io/minimal-mistakes/), with its own
colors, fonts, and a few replaced templates. I built the site with
[Claude Code](https://claude.com/claude-code).

## Run it locally

You need Ruby 3.3, because the `github-pages` gem doesn't support Ruby 4 yet. On a Mac with
[Homebrew](https://brew.sh/):

```bash
brew install ruby@3.3
export PATH="/opt/homebrew/opt/ruby@3.3/bin:$PATH" LANG=en_US.UTF-8
bundle config set --local path vendor/bundle
bundle install
bundle exec jekyll serve
```

Then open <http://localhost:4000>. Links to `/Abstracts/` only work on the live site, because
those pages are built from [their own repo](https://github.com/DeveloperInfra/Abstracts).

## Write a post

```bash
tools/post new "My new post"
```

This creates `_drafts/my-new-post.md` with the title, categories, and tags to fill in. The file
name becomes the post's address, so rename the file if you want a different one. To see drafts
in the local preview, run `bundle exec jekyll serve --drafts`.

```bash
tools/post publish my-new-post
```

This checks that nothing is left to fill in, adds the date and time, and moves the file to
`_posts`. Commit and push to put it on the site. Without a name, `tools/post publish` lists
your drafts.

Git ignores `_drafts`, so drafts stay on your computer and aren't backed up by GitHub.

## Change the site

| To change | Edit |
|---|---|
| Site name, bio, web address, visitor stats | [`_config.yml`](_config.yml) |
| Home page | [`index.html`](index.html) |
| Coder, Organizer, and Speaker pages | [`_pages/`](_pages) |
| Project cards on the Coder page | [`_data/code_projects.yml`](_data/code_projects.yml) |
| Social links | [`_data/social.yml`](_data/social.yml) |
| Colors, fonts, and layout | [`_sass/_site-theme.scss`](_sass/_site-theme.scss) and [`assets/css/`](assets/css) |
| Sites the link check skips | [`lychee.toml`](lychee.toml) |

- **Bio, social links, or visitor stats:** the Abstracts repo has its own copy of each, so update both.
- **Post categories:** they're a fixed list in both [`blog/index.html`](blog/index.html) and
  [`tools/post`](tools/post).
- **Home page banner:** it has a second, smaller copy for phones, `cropped-wdw-phone.jpg`.

## How it's published

GitHub Pages rebuilds the site a minute or two after each push to `main`. The [`CNAME`](CNAME)
file and `url` in `_config.yml` set the address. The DNS records are at
[DNSimple](https://dnsimple.com/): `www` is a CNAME to `developerinfra.github.io`, and the bare
domain is an ALIAS to the same place, which redirects to `www`.

> **Warning:** Don't run [`tools/wp2jekyll.py`](tools/wp2jekyll.py) on this repo. It converted the
> original WordPress.com site, and running it again would overwrite the fixes made to posts and pages since. It's
> here for anyone making the same move.

## License

The code is available under the [MIT License](LICENSE). The posts, other writing, and images are
© 2009–2026 Mark A. Wilson, all rights reserved, unless credited to someone else. The theme,
fonts, and icons keep their own licenses, which are listed in the same file.
