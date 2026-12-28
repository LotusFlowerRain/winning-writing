# Winning Writing

A free skill that helps your AI assistant write clear English people read and answer: cold emails, work emails, company all-hands emails, op-eds and journal papers.

Built for engineers, non-native English speakers and people early in their careers.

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

> 帮我把这封邮件改成自然的英文。

Read every draft before you send it. AI can still guess a detail wrong.

## 中文

让 AI 帮你写出别人愿意读、愿意回的英文：冷邮件、工作邮件、全员信、观点文章、论文。

**安装：** 在终端粘贴上面那一行 `npx` 命令。Claude Code 用户也可以用上面的两行插件命令，两种选一种就行。不用终端的话，[下载 zip](https://github.com/LotusFlowerRain/winning-writing/releases/latest/download/winning-writing.zip)，不要解压，直接上传到 Claude 或 ChatGPT 的 Skills 页面。

**使用：** 直接用中文说你想写什么。

## Thanks

With thanks to Rachel Konrad, whose writing class inspired this skill.

[MIT License](LICENSE)
