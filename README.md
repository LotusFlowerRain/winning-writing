# Winning Writing

A free skill that helps your AI assistant write clear English people read and answer: cold emails, work emails, company all-hands emails, op-eds and journal papers.

Built for engineers, non-native English speakers and people early in their careers.

It also takes an AI draft and makes it sound like you.

## Before and after

A graduate student writes to an engineering director. (The people, places and numbers are invented.)

**Before**

> **Subject:** Job opportunity inquiry
>
> Dear Ms. Ortiz, I hope this email finds you well. My name is Mei Lin and I am currently a master student in civil engineering. I am very interested in your company because it is a leading company in the bridge industry. I have strong passion and solid knowledge of structural health monitoring. I was wondering if we could have a coffee chat so I can pick your brain? Sorry to bother you.

**After**

> **Subject:** The Carver Street alarms you described in Denver
>
> Dear Ms. Ortiz,
>
> In your Denver talk you said the Carver Street sensors raise 400 alarms a week, and nearly all are false. I spent last year on that problem. My filter cut false alarms by 70% on a test bridge, using the sensors already installed.
>
> I would like to run it on one month of your data. You would get a ranked list of the alarms worth a site visit.
>
> I finish my master's in May and want to work on monitoring with your team. Could you point me to the person who owns the Carver Street data?
>
> Mei Lin

**What changed:** it opens with her problem, proves one thing with one number, and asks for something she can answer in a minute. The facts have to come from you. If one is missing, the skill tells the AI to leave a gap, not to make it up.

## Sound like you, not like AI

Paste a draft and say "humanize this". The skill works out what kind of writing it is and picks the edit to match:

| You are writing | What it does |
|---|---|
| Work email | Puts the request first and drops the filler |
| Cold email | Swaps stock praise for one real question |
| Team or all-hands email | Drops the slogans and says who did what |
| Paper or abstract | Stays neutral, cuts the hype, matches each claim to your evidence |
| Op-ed or article | Opens on what you saw, after checking the outlet's AI rule |
| LinkedIn post | Keeps your story and drops the stock lessons |

![Before: an AI thank-you email full of slogans, 116 words. After: the same facts in 67 plain words, with a direct thank you to Ines.](examples/3-thank-you-email.png)

[See all six comparisons](examples/README.md). It does not promise to beat AI detectors, and it is not for hiding AI use where that is banned.

## Install

Paste this into a terminal (needs [Node.js](https://nodejs.org)):

```
npx skills add LotusFlowerRain/winning-writing -g
```

It works with Claude Code, Codex, Cursor and other agents that support skills.

**Claude Code plugin?** Type these two lines in Claude Code instead:

```
/plugin marketplace add LotusFlowerRain/winning-writing
/plugin install winning-writing@winning-writing
```

**No terminal?** [Download the zip](https://github.com/LotusFlowerRain/winning-writing/releases/latest/download/winning-writing.zip) and upload it on the Skills page of Claude or ChatGPT. Do not unzip it.

## Use

Ask in any language:

> Write a cold email to a professor whose paper I just read.

> Make this email shorter.

> This sounds like AI. Make it sound like me.

> 帮我把这封邮件改成自然的英文。

Read every draft before you send it. AI can still guess a detail wrong.

## 中文

让 AI 帮你写出别人愿意读、愿意回的英文：冷邮件、工作邮件、全员信、观点文章、论文。也能去掉 AI 味：它会先看你在写什么（工作邮件、冷邮件、全员信、论文、文章、领英），再用适合这个场合的改法。[看六张对比图](examples/README.md)。

**安装：** 在终端粘贴上面那一行 `npx` 命令。Claude Code 用户也可以用上面的两行插件命令，两种选一种就行。不用终端的话，[下载 zip](https://github.com/LotusFlowerRain/winning-writing/releases/latest/download/winning-writing.zip)，不要解压，直接上传到 Claude 或 ChatGPT 的 Skills 页面。

**使用：** 直接用中文说你想写什么。

## Thanks

With thanks to Rachel Konrad, whose writing class inspired this skill.

The part that makes text sound human learns from [humanizer](https://github.com/blader/humanizer), [stop-slop](https://github.com/hardikpandya/stop-slop), [academic-humanizer](https://github.com/AIScientists-Dev/academic-humanizer) and [sepia](https://github.com/Nanako0129/sepia).

[MIT License](LICENSE)
