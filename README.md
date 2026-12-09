# B2B Marketing from Zero to Pipeline

A free, bilingual (English and Chinese) mini course on how B2B marketing really works. Nine short modules, each with the key ideas, a real-life note, a hands-on checklist, a three-question check and links to the full articles.

Built from my own articles and 14+ years of working in digital marketing and analytics. Open `site/index.html` in a browser. There is nothing to install.

## The modules

| # | Module | You'll be able to |
|---|---|---|
| 0 | The teams and how they work together | Explain what product marketing, demand generation, paid media, marketing operations, content, field marketing, analytics, SDRs, sales and sales ops each own, and how they hand off |
| 1 | Pick the channels | Match LinkedIn, Google, email, content syndication, events and retargeting to the funnel |
| 2 | Content strategy by funnel stage | Sort content into top, middle and bottom of the funnel (TOFU, MOFU, BOFU), and match content types to each stage |
| 3 | Account-based marketing (ABM) | Explain how ABM differs from lead generation, and name the channels and tools it typically uses |
| 4 | How B2B marketing works | Tell the marketing CRM (Marketo, HubSpot, Pardot) from the sales CRM (Salesforce, Microsoft Dynamics), and say how a lead moves between them |
| 5 | Tools and automation | Know what each tool category does, and set up simple lead scoring |
| 6 | Measure and attribute | Explain Lead Source, UTMs, Campaign Members, Contact Roles and Campaign Influence in the sales CRM. Includes an interactive lesson set |
| 7 | Marketing, sales and SDRs working together | Agree shared definitions and handoff rules, say what each team owns from lead to close, and set up a feedback loop on lead quality |
| 8 | Your 30-day plan | Turn the modules into four weeks of steps you can print or save as a PDF |

## What's in each module

1. **Why it matters**, in a few sentences.
2. **Key ideas**, in plain language.
3. **In real life**, from my own experience.
4. **Try it live**, a short hands-on activity (most modules), and **Try it**, a checklist. Your ticks are saved in your browser.
5. **Check yourself**, three questions with explanations.
6. **Go deeper**, the full articles in English (in this course) and Chinese (on acceleratorsconsulting.com).

Use the EN / 中文 buttons to switch language. Your progress and language are remembered in your browser only. Nothing is sent anywhere.

## The hands-on activities

| Module | Activity |
|---|---|
| 0 | A clickable team map, and a match-the-job-to-the-team exercise |
| 1 | Channel matchmaker, and a funnel view showing the content that fits each channel |
| 2 | A clickable TOFU / MOFU / BOFU explorer, and a match-the-content-to-the-stage exercise |
| 3 | ABM versus lead generation comparison, a step-by-step ABM walkthrough, and a match-the-tool-to-the-job exercise |
| 4 | Match six jobs to the marketing CRM, the sales CRM, or both, and a Lead versus Contact video |
| 5 | Lead scoring simulator: change the points and the threshold and see which leads reach sales |
| 6 | Six interactive lessons on attribution (separate page) |
| 7 | A handoff exercise: who picks it up next, marketing, SDR, sales or marketing operations |
| 8 | A four-week plan you can print or save as a PDF |

## Folder layout

```
site/                    the finished course (open site/index.html)
  index.html             the course page
  read/                  the English articles the course links to
  attribution/           interactive lessons for module 6
content/modules.py       all module text, English and Chinese
content/tools.py         text and answers for the hands-on activities
content/articles/        article sources for the read/ pages
attribution/             source for the interactive attribution lessons
build.py                 rebuilds site/ from the content
```

## Change the content

Edit `content/modules.py` and `content/tools.py` (everything has `en` and `zh` text), then run `python3 build.py` to rebuild `site/`. Python 3 only, no packages.

## Put it on a website

Copy the whole `site/` folder to any web host, for example into a `course/b2b-marketing/` folder on your site. Keep the folder structure so the links between pages keep working. Fonts load from Google Fonts and fall back to system fonts offline.

## About the examples

The Salesforce and attribution examples (companies, people, deal amounts, event results) are made up for teaching. Setup details differ by company and Salesforce edition, so check your own org and the Salesforce Help pages before changing anything in production.

## License

MIT. See `LICENSE`.

## Also available

A website version of this course adds an email-gated PDF cheat sheet and monthly data audit checklist. That version is not part of this repo.

The free version is also published with GitHub Pages: https://rachelhong-marketing.github.io/b2b-marketing-course/
