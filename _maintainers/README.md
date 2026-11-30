---
clny_guidance:
  reviewed: 2026-11-30
  responsibilities:
    - id: publishing
      interview: complete
---

# Maintaining jeffdeville.com

## Publishing charter

| Responsibility | Ambition | Interview state |
| --- | --- | --- |
| Publish writing that shows readers what Jeff can do. The professional profile supports that purpose. | Starter. Jeff can check results and read comments when curious. | Approved wording stays in the repository. Reach and comments stay on each platform. Jeff approves new services and connections. Paid promotion declined. Flag sensitive passages during editorial approval. All eight concerns are settled. |

Jeff plans to distribute posts on LinkedIn and Reddit, with other channels possible later. The [configuration](../_config.yml) contains a LinkedIn sharing flag from the older theme. Its effect on the rendered site is unverified.

### Reader expectations

Readers should be able to discover who Jeff is and what he can do wherever they encounter his writing. A full piece may stand on its own on LinkedIn or Reddit. A profile or homepage link can help readers learn more. A reader who stays on the platform can still represent a successful outcome.

### Editorial authority

Assistants may prepare drafts. Jeff approves changes to his writing, including platform adaptations, before publication. Reader comments go to Jeff for his response. Revisit the approval rule when Jeff judges that drafts reliably sound like him.

### Verification

For each new post, the assistant checks factual claims, links and formatting, then gives Jeff the finished wording. Jeff makes the final judgment on whether it says what he means and sounds like him.

### Delivery

Once Jeff approves both the wording and the destination, the assistant publishes that version there without asking again. Changed wording or an additional destination needs Jeff’s approval. The [Pages workflow](../.github/workflows/pages.yml) handles site deployment. A procedure for publishing to social platforms has yet to be established.

### Measuring effectiveness

When Jeff wants to see how a post did, show its reach on each platform and the actual comments readers left there. The scan found no procedure in this repository for retrieving those results.

### What to keep

Keep the exact approved wording in the platform’s repository folder, currently [LinkedIn](../_social/linkedin/) or [Reddit](../_social/reddit/). Use a post-specific Markdown filename so versions of the same piece can be found across folders. These examples may help refine future drafts in Jeff’s voice. The [site configuration](../_config.yml) excludes the archive from publication.

Consult reach and comments on the platform that hosts each post, for as long as the platform makes them available.

### Platform dependencies

If a platform changes what can be published or measured, tell Jeff which posts, channels or results are affected and continue with existing access where possible. Obtain Jeff’s approval before using a new third-party service or connecting an account.

### Spending and disclosure

Publish organically. Jeff has declined paid promotion and foresees no need for it. Revisit only if he raises it. During ordinary editorial approval, identify any specific passage that discloses a client’s identity, another person’s private details or unpublished work, so Jeff can decide before publication.

## Repository map

The following describes the checkout. The owner has yet to assess the practices listed here.

| Area | What it supports | Where to start |
| --- | --- | --- |
| Articles and discovery | Five posts, the home page and tags page support discovery. The build enables jekyll-feed and excludes the checked-in feed.xml. | [Posts](../_posts/), [home](../index.html), [tags](../tags.html), [feed](../feed.xml) |
| Professional profile | The biography describes Jeff's experience and technical skills. Configuration supplies navigation and social links. | [About me](../aboutme.md), [site settings](../_config.yml), [social network definitions](../_data/SocialNetworks.yml) |
| Shared presentation | The tracked layouts and includes contain legacy theme markup. The settings select different directories, _local_layouts and _local_includes, both absent. CSS, JavaScript and images supply styling, interaction and media. The checkout also contains Bootstrap and jQuery assets, minified copies and CSS source maps. | [Layouts](../_layouts/), [includes](../_includes/), [styles](../css/), [scripts](../js/), [images](../img/), [404 page](../404.html) |
| Build and publication | Ruby and Bundler supply Jekyll and the theme. The container starts a local preview. The Pages workflow builds and uploads the site, then deploys it. CNAME names the site's domain. | [Gemfile](../Gemfile), [dependency lock](../Gemfile.lock), [Ruby version](../.mise.toml), [container](../Dockerfile), [Pages workflow](../.github/workflows/pages.yml), [domain](../CNAME) |
| Maintenance and provenance | The root README and changelog document Beautiful Jekyll. The license and Git settings cover reuse, ignored build output and checkout conventions. | [README](../README.md), [changelog](../CHANGELOG.md), [license](../LICENSE), [ignore rules](../.gitignore), [file attributes](../.gitattributes) |

The [configuration](../_config.yml) selects Chirpy, while local layouts and includes still contain Beautiful Jekyll markup. Check rendered output before relying on these legacy files. The build also excludes the checked-in 404 page. The scan inspected source and workflow definitions. Rendered pages and live deployment remain unverified.

## Contributor checks

For direct editing and review in Codex and Claude, read this guide in full before changing publishing behavior. Both use the same checkout and local charter. Check the applicable decision against the actual edit. Update this map when ownership, procedures or validation change. The publishing charter is the project’s editorial reference. Revisit the technical map when the theme, build workflow or distribution channels change.

From the repository root, use Ruby 3.2 and the locked gems. Run `bundle install`, then `bundle exec jekyll build --trace`, as in the Pages workflow. Inspect the generated article and its links in `_site`, and confirm the social archive is absent. A local build checks generated files. The Pages deployment job supplies separate evidence of publication. Native social publishing, results retrieval and theme rendering still need verification in their respective environments.

For a committed change, record its base and start time before editing, then hand off the head, end time, files and the charter decisions applied. Review the exact diff and any attributable author evidence. Use a direct read of the registered charter for guidance-read tracing. Record missing author evidence as unknown. The project has yet to demonstrate a native trace in either client or a handoff on a committed change.
