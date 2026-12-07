# Truecrime
Tracking how real-life crime news migrates from socio-political reporting into pop-culture and fandom content. Analyzing whether true-crime popularity stems from the romanticization of violence or serves as a defense mechanism to distance from traumatic reality.
#### Computational Social Science 
#### National University of Kyiv-Mohyla Academy, 2026
# Team TrueSlay
Anopko Sofiia - s.anopko@ukma.edu.ua

Anastasia Bezkorovaina - aa.bezkorovaina@ukma.edu.ua

Marharyta Bondarenko - ms.bondarenko@ukma.edu.ua

# Structure
```text
css-truecrime/
├── final-analysis/
│   ├── LLM/                                #LLM
│   │   ├── 2_llm_timeline.ipynb
│   │   ├── 3_llm_communities.ipynb
│   │   ├── regexes.py
│   │   ├── timeline_sample.csv
│   │   ├── timeline_labeled.csv
│   │   ├── communities_sample_v2.csv       # Sample across 4 subreddit domains
│   │   ├── communities_labeled_v2.csv
│   │   ├── disagreements_labeled2.csv
│   │   └── human_validation_filled.csv
│   ├── clean/
│   │   ├── comments.ipynb                  # Cleaning comments
│   │   ├── submissions.ipynb               # Cleaning submissions
│   │   └── finalmerge.ipynb                # Union comments and submissions
│   ├── report/
│   │   └── 4_2.pdf                         # Report
│   ├── visualisations/
│   │   ├── Part1.ipynb                     # Visuals  part 1
│   │   ├── visual_part2.ipynb              # Visuals  part 2
│   │   └── README.md
│   ├── metrix.ipynb
│   └── README.md                           # Analysis overview
├── .gitignore
├── LICENSE
├── README.md                               # Final overview
└── requirements.txt
````

# Research overview

this repository contains only the last past of project (homework 4), although everything, which was needed to be done in previous parts, is included in this piece of work. Why are previous ones are not here? We had problems with previous data, so result of our work was not actual and every analysis must have been adjusted according to our new data.

## Topic
Analysis of how real-life crime news migrates from socio-political reporting into entertainment, pop-culture, and fandom spaces on Reddit over an 8-month period (October 2025 – May 2026), examining content moderation (18+ / NSFW tags), temporal attention dynamics, narrative framing, and audience sentiment toward perpetrators versus victims.

## Hypotheses and criteria



## Datasets
Pushshift Reddit dataset (Academic Torrents) - monthly dumps of comments and submissions, October 2025 - May 2026

Our processed dataset (Parquet): https://drive.google.com/drive/u/0/folders/1xFq-90Qc1tP-tQzTy_o-GjxuGRmLhpLI 

## Selected subreddits:
### - worldnews, politics, truecrime:
      an analysis of the initial stage of the discussion regarding actual violence, focusing on facts, investigations, and news, without the influence of fiction

### - creepy, movies, books, art:
      research into how real criminal cases are adapted into pop culture narratives, shifting the audience’s  focus and an examination of whether such storytelling leads to romanticization or moral condemnation

### Final dataset: 48,268,522 comments, 2,939,908 submissions, 17 columns.

## Reports
- HW 2: Dataset collection and understanding	reports/H2_TrueSlay.pdf reports/3_0_2.pdf
- HW 3: Exploratory data analysis	reports/3_2.pdf
- HW 4: True Crime - genre that balances on the edge	reports/4_2.pdf

## Key findings
- 94.85% of comments and 83.55% of posts related to crimes are published without an 18+ / NSFW label.
- In news communities, attention flares up in sharp spikes and fades within 2–3 weeks, whereas media and cultural discussions maintain a stable share for about 7 weeks following the release of documentary projects or podcasts.
- Fictional narratives place a 15.8 percentage-point greater focus on perpetrators than discussions of real-life events do, whereas specialized true-crime communities maintain a balance between mentions of perpetrators and victims (49.20%).
- A lexical analysis of over 1.52 million comments revealed that markers of moral condemnation and contempt appear 1.85 times more frequently than markers of mythologization or admiration for the criminal's intellect.

## Limitations
- Our regex-based lexical approach captures explicit vocabulary but may miss contextdependent meanings such as sarcasm, irony, black humour, and negation.
- LLM-based classification showed limited agreement with manual annotation during validation, so these results must be interpreted with caution rather than as definitive representations of user attitudes. 
- Because our dataset covers selected Reddit communities and sample ddiscussions, the findings cannot be automatically generalised to all true crime audiences or other platforms, nor do they establish causality or prove that individual users change their attitudes over time.

## How to reproduce 

## How to reproduce



## Our perspectives
Future research should expand manual validation, refine contextual classification with fine-tuned Transformer models or carefully validated LLM annotation, and analyse complete discussion threads rather than isolated comments, while drawing larger, cross-platform samples to test whether these patterns hold beyond Reddit.
