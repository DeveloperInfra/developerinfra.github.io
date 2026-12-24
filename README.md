# Mark A. Wilson — Jekyll site

This site was migrated from `developerinfra.wordpress.com` and uses the
[Minimal Mistakes](https://mmistakes.github.io/minimal-mistakes/) theme on GitHub Pages.

- `_posts/`: the 123 posts, with WordPress categories and tags kept
- `_pages/`: the 17 pages plus the archive pages (year, category, tag)
- `assets/images/`: every image from `wp-content/uploads`, in the same folder layout
- `tools/wp2jekyll.py`: the converter. Run it again to re-import the site.
- `tools/post`: starts a draft and publishes it (see [Writing new posts](#writing-new-posts))

Every old URL keeps its path (`/2019/06/17/slug/`, `/organize/codestock/`, …).
The feed has moved from `/feed/` to `/feed.xml`.

## Deploy to GitHub Pages

1. Create a repository named **`DeveloperInfra.github.io`** on GitHub. This name serves the
   site at `https://developerinfra.github.io/`. If you use a different repository name, set
   `baseurl: "/<repo-name>"` in `_config.yml`.
2. Push this folder:
   ```bash
   git init -b main
   git add .
   git commit -m "Migrate site from WordPress"
   git remote add origin https://github.com/DeveloperInfra/DeveloperInfra.github.io.git
   git push -u origin main
   ```
3. In the repository, go to **Settings → Pages → Build and deployment**. Choose
   **Deploy from a branch**, then pick `main` and `/ (root)`. The site is live a minute or two later.
4. Optional: to use a custom domain, add it under Settings → Pages and set `url:` in `_config.yml` to match.

## Run locally

The `github-pages` gem needs Ruby 3.x (it does not support Ruby 4 yet):

```bash
brew install ruby@3.3
export PATH="/opt/homebrew/opt/ruby@3.3/bin:$PATH" LANG=en_US.UTF-8
bundle config set --local path vendor/bundle
bundle install
bundle exec jekyll serve
```

Then open http://localhost:4000.

## Writing new posts

```bash
tools/post new "My new post"
```

This creates `_drafts/my-new-post.md` with the title, categories and tags to fill in. The file
name becomes the post's address, so rename the file if you want a different one. Git ignores
`_drafts`, so drafts stay on your computer and aren't backed up by GitHub.

To see drafts in the local preview, run `bundle exec jekyll serve --drafts`.

```bash
tools/post publish my-new-post
```

This checks that nothing is left to fill in, adds the date and time, and moves the file to
`_posts`. Commit and push to put it on the site. Without a name, `tools/post publish` lists
your drafts.

## Custom domain

The site is served at `https://www.developerinfra.com/`. The `CNAME` file and `url:` in
`_config.yml` name that address. DNS (at DNSimple): `www` is a CNAME to
`developerinfra.github.io`, and the bare domain is an ALIAS to `developerinfra.github.io`, so
it redirects to `www`.
