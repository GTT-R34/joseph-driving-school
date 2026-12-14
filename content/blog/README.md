# Driving tips blog: how to add an article

Articles live here as Markdown files and are built into `/blog` by `python3 scripts/build.py`.
This folder is not deployed (see `.vercelignore`); only the built pages in `/blog` are.

## File format

Name: `YYYY-MM-DD-slug.md` (the date is the publish date). Start with:

```
---
title: Clear title with the main search phrase (under ~70 characters if possible)
description: One sentence, 120-160 characters, for Google and social previews.
date: 2026-12-21
slug: short-url-slug
---
```

Supported Markdown: `##` and `###` headings, paragraphs, `- ` and `1. ` lists, `> ` tip boxes,
`**bold**` and `[links](url)`. Nothing else (no tables, images or HTML).
Articles with 3+ `##` headings get an automatic "In this guide" contents box.
Every article automatically gets the booking box, disclaimer, related articles and call-to-action band.
Don't add your own "call us" section at the end; one natural mention of Joseph Driving School is fine.

## Who it's for

Learner drivers in NSW (mostly 16-24) and their parents, plus older learners, overseas licence
holders and nervous drivers in Western Sydney (Fairfield, Liverpool, Parramatta, Cabramatta,
Blacktown and nearby). The goal is to answer what they search for, and win their trust so they
book lessons.

## Writing rules

1. **Accuracy first.** Check every rule, number, age, fee and time limit against the official source
   (nsw.gov.au, service.nsw.gov.au, transport.nsw.gov.au, the NSW Road User Handbook) on the day you
   write. Link to the official page for the key rules. If you can't confirm a fact, leave it out.
2. **No made-up specifics:** no invented statistics, pass rates, prices, testimonials, student
   stories, quotes, or claims about Joseph's experience or lesson prices. Facts about the school you may use:
   lessons are in an automatic car; learners of all ages and levels; beginner lessons, test preparation,
   refreshers and lessons for overseas licence holders; each 1-hour structured lesson counts as 3 log
   book hours (up to 10 lessons); areas listed in `scripts/build.py`.
3. **Australian English** (licence, practise as a verb, kerb, tyre, centre, colour) and NSW terms
   (Ls, P plates, log book, HPT, DKT, Service NSW, Transport for NSW).
4. **Plain, friendly and direct.** Short paragraphs, second person ("you"), no fluff, no hype,
   no "in today's fast-paced world". Explain the rule, then the practical tip.
5. **Length:** about 800-1,400 words. Useful beats long.
6. **Structure:** a 2-3 sentence intro that says what the reader will learn; 5-9 `##` sections with
   descriptive headings that match real questions; end with a "Quick answers" section of 3-5 bolded
   questions with one-line answers.
7. **Local where it's genuine:** mention Western Sydney roads, suburbs or situations only when it's
   relevant and correct. Don't name specific test centres or routes unless confirmed on an official source.
8. **Links:** 1-3 links to official sources, plus a link to one other article on this blog if relevant
   (`/blog/slug`) or a suburb page (`/driving-lessons/fairfield`).
9. **Don't repeat a topic** already covered. Check existing files first.

## Publishing checklist

1. Write the file, then run `python3 scripts/build.py` (it fails loudly on bad front matter).
2. Check `blog/<slug>/index.html` exists and the page reads well.
3. Mark the topic as done in `TOPICS.md` (move it to "Published" with the date and slug).
4. Commit with a message like `Blog: <title>` and push.
