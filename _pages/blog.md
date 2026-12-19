---
title: "Blogger"
permalink: "/blog/"
excerpt: "blog·ger: (noun) a person who writes posts for a blog."
header:
  overlay_image: "/assets/images/2025/03/cropped-wdw.jpg"
  overlay_filter: 0.5
---



## Blogger posts

{% assign entries = site.categories["Blogger"] %}
{% for post in entries %}{% include archive-single.html type="list" %}{% endfor %}
