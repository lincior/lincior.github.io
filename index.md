---
title: Riccardo Lincetto
---
{%- assign cv = site.data["curriculum-vitae"] -%}
{%- assign b = cv.basics -%}

# {{ b.name }}

<img src="{{ "/assets/profile.jpeg" | relative_url }}" alt="{{ b.name }}" width="140" style="border-radius: 50%; float: right; margin-left: 1em;">

**{{ b.label }}** · {% include location.html location=b.location %}

{{ b.summary }}

{% for p in b.profiles %}[{{ p.network }}]({{ p.url }}) · {% endfor %}[Email](mailto:{{ b.email }}) · [CV (PDF)](assets/curriculum-vitae.pdf) · [CV (JSON)](assets/curriculum-vitae.json) · [Resume (PDF)](assets/resume.pdf){% if site.data["reading-log"].size > 0 %} · [Reading log](reading-log/){% endif %}

## Experience

<p class="tl-toggle">Click an entry to see the details · <button type="button" data-expand="all">Expand all</button></p>

<div class="timeline">
{%- for w in cv.work %}
<details class="tl-item">
  <summary>
    <span class="tl-when">{% include period.html start=w.startDate end=w.endDate %}</span>
    <span class="tl-title"><strong>{{ w.position }}</strong> · {{ w.name }}<span class="tl-more" aria-hidden="true"></span></span>
    {%- if w.description %}<span class="tl-sub">{{ w.description }}</span>{% endif %}
  </summary>
  <div class="tl-body">
    {%- if w.location or w.url %}<p class="tl-meta">{{ w.location }}{% if w.location and w.url %} · {% endif %}{% if w.url %}<a href="{{ w.url }}">{{ w.url | remove: "https://" | remove: "www." | remove: "/" }}</a>{% endif %}</p>{% endif %}
    {%- if w.summary %}<p>{{ w.summary }}</p>{% endif %}
    {%- if w.highlights %}
    <ul>{% for h in w.highlights %}<li>{{ h }}</li>{% endfor %}</ul>
    {%- endif %}
  </div>
</details>
{%- endfor %}
</div>

## Skills
{% for s in cv.skills %}
- **{{ s.name }}** ({{ s.level }}): {{ s.keywords | join: ", " }}
{%- endfor %}

## Education

<div class="timeline">
{%- for e in cv.education %}
<details class="tl-item">
  <summary>
    <span class="tl-when">{% include period.html start=e.startDate end=e.endDate %}</span>
    <span class="tl-title"><strong>{{ e.studyType }}'s degree in {{ e.area }}</strong> · {{ e.institution }}<span class="tl-more" aria-hidden="true"></span></span>
  </summary>
  <div class="tl-body">
    {%- if e.score %}<p class="tl-meta">Score: {{ e.score }}</p>{% endif %}
    {%- if e.thesis %}<p>Thesis: <em>{{ e.thesis.title }}</em>{% if e.thesis.partner %}, with {{ e.thesis.partner }}{% endif %}</p>{% endif %}
  </div>
</details>
{%- endfor %}
</div>

<script>
  document.addEventListener('DOMContentLoaded', function () {
    var btn = document.querySelector('.tl-toggle button');
    if (!btn) return;
    btn.addEventListener('click', function () {
      var open = btn.getAttribute('data-expand') === 'all';
      document.querySelectorAll('details.tl-item').forEach(function (d) { d.open = open; });
      btn.setAttribute('data-expand', open ? 'none' : 'all');
      btn.textContent = open ? 'Collapse all' : 'Expand all';
    });
  });
</script>

{% if cv.publications %}
## Publications
{% for p in cv.publications %}
- {% if p.url %}[*{{ p.name }}*]({{ p.url }}){% else %}*{{ p.name }}*{% endif %}, {{ p.publisher }}, {% include month.html date=p.releaseDate %}
{%- endfor %}
{% endif %}

## Languages
{% for l in cv.languages %}
- {{ l.language }}: {{ l.fluency }}
{%- endfor %}

{% if cv.interests %}
## Interests

{% for i in cv.interests %}{{ i.name }}{% unless forloop.last %} · {% endunless %}{% endfor %}
{% endif %}
