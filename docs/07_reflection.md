# Reflection (400-600 words)

## From first prompt to launch

I started differently from how I would normally build a website: before any code existed I wrote
the requirements, the privacy classification and the design, and only then gave an AI agent one
long, context-engineered prompt. That prompt named the requirement IDs, the true facts about me,
the markers the grading script needs and the files to create. The first output was surprisingly
complete: a working page in three languages, a mobile menu and a validated contact form. However,
"working" was not the same as "correct". The school name was not translated, the 404 page broke on
nested URLs, the navigation used GitHub's trademarked logo while my licence file claimed only my own
artwork, and a long Kazakh message produced a GitHub link of almost ten thousand characters.

Between the first prompt and the launch the site therefore changed in many small but important
ways rather than in one big rewrite. The message limit went down to 1000 characters and a URL
guard was added, the 404 page got root-relative paths, the icon was replaced, long Russian words
now wrap on 320 px screens, and the agentic review led to HSTS, live-region error messages,
colour tokens and a stronger checker. The content also became more precise: my real role in the
Student Marketplace team project, frontend and design, was added at the end.

## What I verified

I did not accept any AI claim without checking it. Every language was compared key by key with
the dictionary, both locally and on the hosted site. I measured the page width at 320, 375, 768
and 1920 pixels, pressed Tab through the whole page, tried script injection in the form and on
the `?lang=` parameter, and scanned the whole git history for secrets. When the review agent
criticised my checker, I proved the criticism with a mutation test: the old checker passed even
after I deleted the HTTPS rule. Some of my own tests were wrong at first, for example one measured
a heading during smooth scrolling, and I recorded those mistakes instead of hiding them. Finally a
friend tested the live site and reported no problems.

## Remaining limitations

The site depends on JavaScript for Kazakh and Russian; without it visitors and search engines see
only English. The contact form needs a GitHub account and makes messages public. InfinityFree adds
a browser check and its own cookie, which blocks command-line tools. I tested only in
Chromium-based browsers, not in Safari or Firefox, and the manual test had a single tester who gave
free-text feedback. No teacher checkpoint meeting took place, so all gates were self-reviews.

## Next improvement

The most valuable next step is to generate static `/kk/`, `/ru/` and `/en/` pages from the same
dictionary with a small build script. This would keep the single source of truth for texts but
make every language work without JavaScript and be indexed by search engines. After that I would
run a structured usability test with three people on iPhone Safari and Android Chrome, and add an
automated browser test suite so that the language and form checks run on every commit.
