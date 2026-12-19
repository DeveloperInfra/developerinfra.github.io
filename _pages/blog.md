---
title: "Blogger"
permalink: "/blog/"
excerpt: "blog·ger: (noun) a person who writes posts for a blog."
header:
  teaser: "/assets/images/2015/01/blogger.jpg"
  overlay_image: "/assets/images/2015/01/blogger.jpg"
  overlay_filter: 0.5
---

## Blogger posts

{% assign entries = site.categories["Blogger"] %}
{% for post in entries %}{% include archive-single.html type="list" %}{% endfor %}

---

<small>Feature Image: [Remington Portable Typewriter by Anthony Albright, on Flickr](https://www.flickr.com/photos/anthonyalbright/4702430612), used under Creative Commons.</small>
