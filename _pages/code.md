---
title: "Coder"
permalink: "/code/"
excerpt: "coder: (noun) a person who designs, writes, and tests computer programs."
header:
  teaser: "/assets/images/2015/01/coder.jpg"
  overlay_image: "/assets/images/2015/01/coder.jpg"
  overlay_filter: 0.5
---

I [code](https://coderbits.com/developerinfra?rel=author "Mark A. Wilson on coderbits") both for a living and for fun! You can find some of my work online.

---

Feature Image: [iPad on GitHub by Peter Hellberg, on Flickr](https://www.flickr.com/photos/peterhellberg/4572432410), used under Creative Commons.

## Projects

- [Bitbucket](/code/bitbucket/)
- [GitHub](/code/github/)

## Coder posts

{% assign entries = site.categories["Coder"] %}
{% for post in entries %}{% include archive-single.html type="list" %}{% endfor %}
