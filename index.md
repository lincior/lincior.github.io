---
title: Riccardo Lincetto
---
{%- assign cv = site.data["curriculum-vitae"] -%}
{%- assign b = cv.basics -%}

# {{ b.name }}

<img src="{{ "/assets/profile.jpeg" | relative_url }}" alt="{{ b.name }}" width="140" style="border-radius: 50%; float: right; margin-left: 1em;">

**{{ b.label }}**{% if b.experienceSince %} · {% include years.html since=b.experienceSince %} years of experience{% endif %} · {% include location.html location=b.location %}

{{ b.summary }}

{% for p in b.profiles %}[{{ p.network }}]({{ p.url }}) · {% endfor %}[Email](mailto:{{ b.email }}) · [CV (PDF)](assets/curriculum-vitae.pdf) · [CV (JSON)](assets/curriculum-vitae.json) · [Resume (PDF)](assets/resume.pdf)

## Experience
{% for w in cv.work %}
### {{ w.position }} · [{{ w.name }}]({{ w.url }})
{% include period.html start=w.startDate end=w.endDate %} · {{ w.location }}

{% if w.summary %}{{ w.summary }}{% endif %}
{% for h in w.highlights %}
- {{ h }}
{%- endfor %}
{% endfor %}

## Education
{% for e in cv.education %}
### {{ e.studyType }}'s degree in {{ e.area }} · [{{ e.institution }}]({{ e.url }})
{% include period.html start=e.startDate end=e.endDate %}{% if e.score %} · Score: {{ e.score }}{% endif %}
{% if e.thesis %}
Thesis: *{{ e.thesis.title }}*{% if e.thesis.partner %}, with {{ e.thesis.partner }}{% endif %}
{% endif %}
{% endfor %}

{% if cv.publications %}
## Publications
{% for p in cv.publications %}
- {% if p.url %}[*{{ p.name }}*]({{ p.url }}){% else %}*{{ p.name }}*{% endif %}, {{ p.publisher }}, {% include month.html date=p.releaseDate %}
{%- endfor %}
{% endif %}

## Skills
{% for s in cv.skills %}
- **{{ s.name }}** ({{ s.level }}): {{ s.keywords | join: ", " }}
{%- endfor %}

## Languages
{% for l in cv.languages %}
- {{ l.language }}: {{ l.fluency }}
{%- endfor %}

{% if cv.interests %}
## Interests

{% for i in cv.interests %}{{ i.name }}{% unless forloop.last %} · {% endunless %}{% endfor %}
{% endif %}
