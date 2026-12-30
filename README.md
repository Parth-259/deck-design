# BECon 2027 deck design

A Claude skill with the design system for BECon 2027 sponsorship and partnership decks: colours, type, backgrounds, 15 slide layouts and a delivery checklist. It covers design only. Every partner name, number and price in the template is a placeholder.

## Install

**Claude Code:** clone this repository into your skills folder.

    git clone https://github.com/Parth-259/deck-design ~/.claude/skills/becon-deck-design

**Claude app:** download the repository as a ZIP and upload it in the Skills settings.

Then ask Claude for a BECon 2027 deck and give it the partner's details.

## Preview the layouts

    scripts/render.sh assets/template.html out

The backgrounds in `assets/bg` are faded BECon and IIT Delhi photos. The blue panels in the template mark where a full photo goes. To make a background from another photo, run `scripts/make_backgrounds.py`.
