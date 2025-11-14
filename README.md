# Research Digests

I am a software engineer focused on securing AI systems.

Herein I build tools, workflows, and possibly AI agents for digesting research papers and ebooks on key topics of interest into AI-generated podcasts.

There are plenty of tools out that will do this for you, plug and play. I'm rolling some of my own here to get familiar with some new tooling. :)

## What's In Here?

This fetches batches of research papers from ArXiv.org's site, clustered around topics that I'm focused on learning, which are hard-coded in groups in a YAML file.

It indexes the PDF links into a TinyDB database, to track those that have been downloaded and processed into podcasts already, to avoid duplicates.

This is all manual for the moment; I may end up automating this once I have the workflow nailed down.